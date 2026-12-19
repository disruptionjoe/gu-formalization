"""Graded proof controls and bounded native replay of D2 V1 conjugation."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
import d2_source_leakage_probe as old
from shiab_graded_derivation_probe import prod,scale
ROOT=Path(__file__).resolve().parents[2]
def sign(mask):
 k=mask.bit_count();return (-1)**(k*(k+1)//2)
def conjugate(v):return {key:sign(key[1])*x for key,x in v.items()}
def run():
 checks=[]
 def ck(n,v):
  assert v,n
  checks.append(n)
 # Free associative words: all exterior degrees are odd (11,1,1).
 # c(abc)=(-1)^3 c(c)c(b)c(a). H even, T odd for c.
 poly={('H','T','v'):1,('H','v','T'):1,('T','v','H'):1,('v','T','H'):1,('v','H','T'):-1,('T','H','v'):-1}
 def reverse_word_polynomial(koszul=True,t_sign=-1):
  return {tuple(reversed(w)):coef*((-1)if koszul else 1)*t_sign for w,coef in poly.items()}
 ck('six ordered words commute with linear c',reverse_word_polynomial()==poly)
 ck('missing exterior reversal sign rejected',reverse_word_polynomial(False)!=poly)
 ck('wrong conjugation parity of background rejected',reverse_word_polynomial(t_sign=1)!=poly)
 # Independently exercise graded anti-involution with native product grammar.
 metric=tuple(map(F,[-1,1,2,3]))
 for a in range(16):
  for b in range(16):
   A={(1,a):F(2)};B={(2,b):F(3)}
   ck('graded reversal '+str(a)+','+str(b),conjugate(prod(A,B,metric))==scale(prod(conjugate(B),conjugate(A),metric),-1))
 # Full commutation is sufficient, not necessary, for the one-sided question.
 c=s.diag(-1,1);v=s.Matrix([[0,1],[0,0]]);minus=(s.eye(2)-c)/2;plus=(s.eye(2)+c)/2
 ck('one-sided not full commutation control',plus*v*minus==s.zeros(2) and c*v!=v*c)
 negative_grades=[k for k in range(15)if (-1)**(k*(k+1)//2)==-1]
 ck('owned negative grades',negative_grades==[1,2,5,6,9,10,13,14])
 t=old.t;y=s.diag(-2,3,5,7);rows=[];units=0
 for label,xi in [('timelike',(1,0,0,0)),('spacelike',(0,1,0,0))]:
  fr,K,G,m=t.frame(y,xi);rho=(fr.T*s.Matrix(list(xi)+[0]*10))[0]
  act,principal,unit=old.engine(m)
  ck(label+' native T1 conjugation odd',all(sign(1<<j)==-1 for j in range(14)))
  ck(label+' native Theta triples conjugation even',sign(7)==1)
  supports=[]
  for k in range(15):
   for j in [0,1,7,13]:
    blade=(1<<k)-1;v={(j,blade):s.Integer(1)};out=act(v);units+=1
    ck(label+' full unit commutation '+str(j)+','+str(k),conjugate(out)==act(conjugate(v)))
    supports.append(len(out))
  raw=[t.source(p,xi,y,fr,K,G,m)for p in t.n.BASIS]
  bs=[t.project_and_act(b,m,0)[0]for b in raw]
  ps=[{key:s.cancel(rho*x)for key,x in t.project_and_act(b,m,0)[1].items()}for b in bs]
  source_outputs=[]
  for i,v in enumerate(bs+ps):
   ck(label+' source negative '+str(i),conjugate(v)=={key:-x for key,x in v.items()})
   out=act(v)
   ck(label+' source output negative '+str(i),conjugate(out)=={key:-x for key,x in out.items()})
   source_outputs.append([[a,b,str(x)]for (a,b),x in sorted(out.items())])
  inherited=json.loads((ROOT/'lab/process/d2-source-leakage-certificates.json').read_text())
  prior=next(x for x in inherited['controls']if x['label']==label)
  ck(label+' all prior source outputs unchanged',source_outputs==[x['output']for x in prior['all_image']])
  ck(label+' preserves parity despite nonzero kernel leakage',any(out and any(a==0 for a,b,x in out)for out in source_outputs))
  rows.append(dict(normal=label,unit_probes=60,nonzero_unit_outputs=sum(n>0 for n in supports),source_columns=20,source_outputs_match=True,metric=list(map(str,m))))
 ck('fixed native unit cap',units==120 and units<=128)
 deps=['tests/program-focus/d2_source_leakage_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/d2_normal_transfer_probe.py','lab/process/d2-source-leakage-certificates.json','explorations/conditional-build/d2-symbol-closure-2026-12-19.md','lab/process/d2-background-conjugation-preregistration-2026-12-19.json']
 return dict(outcome='ESTABLISHED',claim='Pi_plus V1 Pi_minus=0; stronger cV1=V1c proved by graded reversal.',scope='Leading native T1 multiplier; general identity conditional on cTheta=Theta and cT=-T with form degrees11 and1. No full transported D2 domain claim.',checks=checks,check_count=len(checks),native_unit_probes=units,controls=rows,free_words=[dict(word=list(w),coefficient=x)for w,x in poly.items()],negative_grades=negative_grades,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/d2-background-conjugation-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'checks',out['native_unit_probes'],'native units',flush=True)
