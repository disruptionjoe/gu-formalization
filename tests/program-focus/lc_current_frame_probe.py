#!/usr/bin/env python3
"""Exact insertion-only tensor-symbol tangent. Not a passive frame or physical law."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,itertools,time,signal
sys.dont_write_bytecode=True
from native_graph_preservation_probe import fixture
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-current-frame-certificates.json'
def pack(v):return [[list(k) if isinstance(k,tuple) else k,str(c)] for k,c in sorted(v.items()) if c]
def digest(v):return hashlib.sha256(json.dumps(pack(v),sort_keys=True).encode()).hexdigest()
def plus(a,b,c=F(1)):
 out=dict(a)
 for k,v in b.items():
  w=out.get(k,F(0))+c*v
  if w:out[k]=w
  elif k in out:del out[k]
 return out
def solve(rows,cols):
 """Rows=(coefficient-key, sparse vector, rhs); exact incremental row elimination."""
 piv={}
 for key,vec,rhs in rows:
  v=dict(vec);comb={key:F(1)};b=rhs
  while v:
   j=min(v)
   if j not in piv:
    c=v[j];v={i:x/c for i,x in v.items()};b/=c;comb={k:x/c for k,x in comb.items()};piv[j]=(v,b,comb);break
   w,d,cc=piv[j];c=v[j];v=plus(v,w,-c);b-=c*d;comb=plus(comb,cc,-c)
  if not v and b:return {'consistent':False,'witness':comb,'pairing':b,'pivot_count':len(piv)}
 x={}
 for j,(v,b,_) in sorted(piv.items(),reverse=True):
  a=b-sum(v[k]*x.get(k,F(0)) for k in v if k!=j)
  if a:x[j]=a
 return {'consistent':True,'solution':x,'pivot_count':len(piv)}
def run():
 start=time.monotonic();checks=[]
 def ck(k,v):assert v,k;checks.append(k)
 # Failing controls exercise both branches of the verifier before native data.
 sol=solve([((0,),{0:F(1),1:F(1)},F(2)),((1,),{0:F(1),1:F(-1)},F(0))],2)
 ck('synthetic consistent',sol['consistent'] and sol['solution']=={0:F(1),1:F(1)})
 bad=solve([((0,),{0:F(1)},F(1)),((1,),{0:F(1)},F(2))],1)
 ck('synthetic inconsistent',not bad['consistent'] and bad['pairing'])
 import sympy as s
 t=s.symbols('t');O=s.Matrix([[1,0]]);P=s.diag(0,1);L=s.Matrix([[0,1],[0,0]]);A=s.diag(2,3);S=s.Matrix([[0,0],[1,0]])
 # R=e^(tS)=I+tS, at0. Ltilde=L+S and Adot=[S,A].
 orig=O*(A*L-L*A)*P
 passive=O*(S*A-A*S+A*(L+S)-(L+S)*A)*P
 ck('passive frame time connection cancels',orig==passive and orig!=s.zeros(1,2))
 R=s.eye(2)+t*S;Ri=s.eye(2)-t*S
 Ac=s.Matrix([[2,1],[0,3]])
 ck('finite passive nonzero defect covariance',O*Ac*P!=s.zeros(1,2) and s.simplify((O*Ri)*(R*Ac*Ri)*(R*P*Ri)-O*Ac*P*Ri)==s.zeros(1,2))
 ck('time normalization differential',s.diff((s.eye(2)+t*S).inv()*(A+t*L),t).subs(t,0)==L-S*A)
 n,ops,_,_,_,_,N=fixture();comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];I=n['qI'];O,J=n['O'],n['J'];L=ops['L'];IE={(i,i):I for i in range(15)};P=add(IE,scale(comp(J,O),-1))
 ck('N0 identity',N[0]==IE);ck('OP zero',not comp(O,P));ck('P projector',comp(P,P)==P)
 def comm(A,B):return add(comp(A,B),scale(comp(B,A),-1))
 def compress(A):return comp(comp(O,A),P)
 def flat(op,a):return {(a,i,j,m):F(c) for (i,j),b in op.items() for m,c in b.items() if c}
 def joint(fun):
  out={}
  for a in range(1,6):out.update(flat(compress(fun(a)),a))
  return out
 target=joint(lambda a:scale(comm(N[a],L),-1))
 old=json.loads((ROOT/'lab/process/lc-moving-flux-certificates.json').read_text())
 for a in range(1,6):
  ck('initial current descent '+str(a),not compress(N[a]));jet=compress(comm(N[a],L));row=old['native']['N'+str(a)]['first_block'][0];i,j,blade=row;ck('old native witness '+str(a),all(str(jet[i,j][m])==c for m,c in blade))
 ck('arbitrary commutator control',not joint(lambda a:add(comm(L,N[a]),comm(N[a],L))))
 columns=[];names=[]
 def put(name,col):names.append(name);columns.append(col)
 # Block-diagonal tensor factor changes: no form/scalar mixing.
 for i,j in itertools.product(range(14),repeat=2):
  S={(i,j):I};put('form:'+str(i)+','+str(j),joint(lambda a:comm(S,N[a])))
 S={(14,14):I};put('scalar',joint(lambda a:comm(S,N[a])))
 for i,j in itertools.combinations(range(14),2):
  S={(r,r):{(1<<i)|(1<<j):F(1)} for r in range(15)};put('spin:'+str(i)+','+str(j),joint(lambda a:comm(S,N[a])))
 # Spatial/current columns and the shared time column, all fixed before computing.
 for a in range(1,6):
  for b in range(14):put('covector:'+str(b)+','+str(a),flat(compress(N[b]),a))
 for b in range(14):put('time:'+str(b),joint(lambda a:scale(comp(N[b],N[a]),-1)))
 ck('declared372coordinates',len(columns)==372)
 rows={}
 for j,col in enumerate(columns):
  for k,v in col.items():rows.setdefault(k,{})[j]=v
 allkeys=sorted(set(rows)|set(target))
 # Prefer a one-coefficient separator if available; no coordinate is omitted.
 zero=[k for k in allkeys if not rows.get(k) and target.get(k)]
 if zero:answer={'consistent':False,'witness':{zero[0]:F(1)},'pairing':target[zero[0]],'pivot_count':0}
 else:answer=solve([(k,rows.get(k,{}),target.get(k,F(0))) for k in allkeys],len(columns))
 if answer['consistent']:
  x=answer['solution'];res={}
  for j,c in x.items():res=plus(res,columns[j],c)
  ck('explicit complete joint solution',res==target)
  result={'consistent':True,'solution':[[names[j],str(c)] for j,c in sorted(x.items())],'image_rank':answer['pivot_count']}
 else:
  w=answer['witness']
  def pairing(v):return sum(c*v.get(k,F(0)) for k,c in w.items())
  ck('separator annihilates all372 columns',all(pairing(c)==0 for c in columns));value=pairing(target)
  ck('separator nonzero target',value==answer['pairing'] and value!=0)
  firstcol=next(c for c in columns if c);changed=plus(w,{min(firstcol):F(1)})
  ck('corrupted annihilator rejected',any(sum(v*c.get(k,F(0)) for k,v in changed.items())!=0 for c in columns))
  ck('corrupted target rejected',pairing(plus(target,{next(iter(w)):F(1)}))!=value)
  result={'consistent':False,'separator':pack(w),'target_pairing':str(value),'pivot_count_before_witness':answer['pivot_count'],'warning':'pivot count is not full image rank'}
 deps=['tests/program-focus/lc_current_frame_probe.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_admission_defects_probe.py','tests/program-focus/john_view_transfer_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','lab/process/lc-moving-flux-certificates.json','lab/process/lc-current-frame-preregistration.json']
 print('computed',len(rows),'rows',len(target),'target coefficients',time.monotonic()-start,'seconds',flush=True)
 return {'outcome':'RULED OUT' if answer['consistent'] else 'ESTABLISHED','checks':checks,'coordinate_count':len(columns),'joint_row_count':len(allkeys),'zero_column_count':sum(not c for c in columns),'target_sha256':digest(target),'columns':[{'name':name,'sha256':digest(c),'coefficients':len(c)} for name,c in zip(names,columns)],'answer':result,'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'scope':'Insertion-only formal tensor-symbol tangent at fixed L and canonical Q transport. Not actual passive frame change, full U(64,64), physical metric response or an admitted-state law.'}
if __name__=='__main__':
 signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('preregistered1200s producer cap')));signal.alarm(1200)
 d=run();signal.alarm(0)
 if '--verify' in sys.argv:assert json.loads(OUT.read_text())==d
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(d['outcome'],len(d['checks']),d['answer'])
