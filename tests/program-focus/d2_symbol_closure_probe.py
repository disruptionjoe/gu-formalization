"""Bounded exact source orbit; cap exhaustion is not a nonexistence result."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations_with_replacement
import sys,json,hashlib
import sympy as s
sys.dont_write_bytecode=True
import d2_kernel_feedback_probe as old
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
def frac(v):return {k:F(x)for k,x in v.items()if x}
def add(v,w):
 out=dict(v)
 for k,x in w.items():
  out[k]=out.get(k,F(0))+x
  if not out[k]:del out[k]
 return out
def minus(v):return {k:-x for k,x in v.items()}
def serial(v):return [[a,b,str(x)]for (a,b),x in sorted(v.items())]
def digest(v):return hashlib.sha256(json.dumps(serial(v)).encode()).hexdigest()
class Span:
 def __init__(self):self.piv={};self.vectors=[];self.records=[]
 def reduce(self,v):
  v=frac(v)
  for p,b in sorted(self.piv.items()):
   c=v.get(p,F(0))
   if c:v=add(v,{k:-c*x for k,x in b.items()})
  return v
 def insert(self,v,origin):
  w=self.reduce(v)
  if not w:return False
  p=min(w);c=w[p];w={k:x/c for k,x in w.items()};self.piv[p]=w;self.vectors.append(w)
  self.records.append(dict(index=len(self.vectors)-1,pivot=list(p),normalizer=str(c),origin=origin,sha256=digest(w),support=len(w)))
  return True

def run():
 t=old.old.t;y=s.diag(-2,3,5,7);fr,K,G,m=t.frame(y,(1,0,0,0));rho=(fr.T*s.Matrix([1,0,0,0]+[0]*10))[0]
 Q=lambda v:frac(t.project_and_act(v,m,0)[0]);Pi=lambda v:add(frac(v),minus(Q(v)))
 P0=old.old.engine(m)[1];Praw=old.principal_engine(m);P=lambda j,v:frac(Praw(j,v))
 bs=[Q(t.source(p,(1,0,0,0),y,fr,K,G,m))for p in t.n.BASIS];ps=[{k:rho*x for k,x in t.project_and_act(b,m,0)[1].items()}for b in bs]
 span=Span()
 for i,v in enumerate(bs+ps):span.insert(v,dict(seed=i))
 ck('initial source rank12',len(span.vectors)==12)
 ck('normal normalization',all(P(0,v)==frac(P0(v))for v in bs+ps))
 generators=[('A',j)for j in range(14)]+[('B',j,k)for j,k in combinations_with_replacement(range(1,14),2)]
 ck('105 fixed generators',len(generators)==105)
 def apply(g,v):
  if g[0]=='A':return Q(P(g[1],v))
  _,j,k=g;w=P(j,Pi(P(k,v)))
  if j!=k:w=add(w,P(k,Pi(P(j,v))))
  return minus(Q(w))
 cursor=0;applications=0;history=[];stopped=None
 while cursor<len(span.vectors) and stopped is None:
  v=span.vectors[cursor]
  for gi,g in enumerate(generators):
   if applications>=6000:stopped='application_cap';break
   out=apply(g,v);applications+=1
   ck('output image '+str(applications),Q(out)==out)
   if span.insert(out,dict(parent=cursor,generator=list(g),application=applications)):
    if len(span.vectors)>=512:stopped='dimension_cap';break
  if cursor%5==0:print('exact orbit',cursor,'rank',len(span.vectors),'applications',applications,flush=True)
  history.append(dict(parent=cursor,rank=len(span.vectors),applications=applications,completed_all_generators=stopped is None))
  if stopped is None:cursor+=1
 closed=stopped is None and cursor==len(span.vectors)
 ck('triangular independence',all(min(b)==p and b[p]==1 for p,b in span.piv.items()))
 ck('independent Sympy rank first32',old.old.rank(span.vectors[:32])==min(32,len(span.vectors)))
 ck('seeds retained',all(not span.reduce(v)for v in bs+ps))
 ck('basis remains image',all(Q(v)==v for v in span.vectors))
 # A tiny known invariant-orbit control and planted truncation control.
 toy=Span();toy.insert({(0,0):1},{'seed':0});swap=lambda v:{(1-a,b):x for(a,b),x in v.items()}
 toy.insert(swap(toy.vectors[0]),{'parent':0});ck('two dimensional control closes',len(toy.vectors)==2 and all(not toy.reduce(swap(v))for v in toy.vectors))
 wrong=Span();wrong.insert({(0,0):1},{'seed':0});ck('premature singleton closure rejected',bool(wrong.reduce(swap(wrong.vectors[0]))))
 # Each new vector is an exact reduced image of an earlier generated vector.
 ck('provenance acyclic',all('seed'in x['origin']or x['origin']['parent']<x['index']for x in span.records))
 grades=sorted({b.bit_count()for v in span.vectors for a,b in v})
 allowed=[k for k in range(15)if (-1)**(k*(k+1)//2)==-1]
 ck('Clifford conjugation sector',set(grades)<=set(allowed))
 ck('negative Clifford conjugation coefficient dimension',sum(s.binomial(14,k)for k in allowed)==8128)
 ck('triple is conjugation even',(-1)**(3*4//2)==1)
 deps=['lab/process/d2-symbol-closure-preregistration-2026-12-19.json','tests/program-focus/d2_kernel_feedback_probe.py','tests/program-focus/d2_source_leakage_probe.py','tests/program-focus/d2_normal_transfer_probe.py','tests/program-focus/d2_fourth_normal_probe.py','tests/program-focus/shiab_graded_derivation_probe.py']
 return dict(outcome='ESTABLISHED'if closed else 'UNDETERMINED',basis_revision='79c2fa0ad525e37b6213c8044784360f7bd6d40f',closed=closed,dimension=len(span.vectors),applications=applications,stop=stopped,completed_basis_vectors=cursor,generators=[list(g)for g in generators],history=history,generated_basis=span.records,observed_clifford_grades=grades,clifford_conjugation_negative_grades=allowed,unprojected_sector_upper_bound=14*8128,resume=dict(parent=applications//105,next_generator_index=applications%105),checks=checks,check_count=len(checks),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),ceiling='Fixed native coefficient orbit only. A capped rank is a lower bound, not closure or a physical count. Full finite-h, transport, metric row and domain remain separate.')
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/d2-symbol-closure-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['dimension'],out['applications'],out['stop'],out['check_count'],'checks',out['observed_clifford_grades'])
 print(out['history'])
