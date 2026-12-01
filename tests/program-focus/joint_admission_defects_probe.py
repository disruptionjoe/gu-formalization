#!/usr/bin/env python3
"""Exact admission/domain controls. No physical ambient CW space inferred."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from dirac_dressed_quotient_probe import native
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/joint-admission-defects-certificates.json'

def run():
 checks=[]
 def ck(name,v):
  assert v,name
  checks.append(name)
 n,_,_,_,ops=native(ROOT)
 I,g,qs,comp,add,scale=[n[k]for k in ['qI','qg','qs','qcomp','qoadd','qos']]
 qm=n['qm'];Id={(i,i):I for i in range(15)}
 ck('native completed A0 left inverse all slots',n['qinv'](n['qraw'](0))==Id)
 O=dict(n['Fop']);J={(0,0):qs(g[0],F(1,3))}
 for col,b in enumerate(range(4,14),1):
  O.update({(col,j):v for(_,j),v in n['FN'][b].items()})
  for a in range(4,14):
   v=qs(qm(g[a],qm(g[b],g[0])),F(1,48))
   if a==b:v=n['qa'](v,qs(g[0],F(-n['signs'][a],6)))
   if v:J[a,col]=v
 W={(0,0):qs(g[0],F(5,3)),(14,0):I,**{(a,0):qs(g[a],F(-1,12))for a in range(4,14)}}
 M=dict(O);M[11,14]=I;J.update({(a,11):v for(a,_),v in W.items()})
 H={(j,j-1):I for j in [1,2,3]};H.update({(0,j-1):qs(qm(g[0],g[j]),-1)for j in [1,2,3]})
 X={(j-1,j):I for j in [1,2,3]}
 ck('record rank1536 right inverse',comp(M,J)=={(j,j):I for j in range(12)})
 ck('horizontal kernel embedding',not comp(M,H))
 ck('horizontal extraction',comp(X,H)=={(j,j):I for j in range(3)})
 ck('full direct split',add(Id,scale(comp(J,M),-1))==comp(H,X))
 ck('zero horizontal part of J',not comp(X,J))
 owner=json.loads((ROOT/'lab/process/john-view-transfer.json').read_text())
 prior=json.loads((ROOT/'lab/process/john-view-transfer-certificates.json').read_text())
 ck('owned certificate custody',hashlib.sha256((ROOT/owner['certificates'][0]).read_bytes()).hexdigest()==owner['verification']['certificate_sha256'])
 ck('owned probe custody',hashlib.sha256((ROOT/owner['probes'][0]).read_bytes()).hexdigest()==owner['verification']['probe_sha256'])
 for p,h in prior['dependencies'].items():ck('owned native dependency '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
 sig1=s.Matrix([[0,1],[1,0]]);sig2=s.Matrix([[0,-s.I],[s.I,0]]);sig3=s.diag(1,-1);ii=s.eye(2)
 gh=[s.I*s.kronecker_product(sig3,ii),s.kronecker_product(sig1,sig1),s.kronecker_product(sig1,sig2),s.kronecker_product(sig1,sig3)]
 def rep(cl):
  out=s.zeros(4)
  for blade,c in cl.items():
   assert blade<16
   mat=s.eye(4)
   for i in range(4):
    if blade>>i&1:mat=mat*gh[i]
   out+=s.Rational(c)*mat
  return out
 rows=[]
 for i,task in enumerate(prior['quadratic_tasks']):
  row={(a,b):{m:s.Rational(c)for m,c in cl}for a,b,cl in task['normalized_horizontal_defect']}
  mat=s.Matrix.hstack(*(rep(row.get((0,j),{}))for j in range(3)))
  ck('task '+str(i)+' surjects on horizontal kernel',mat.rank()==4)
  rows.append(mat)
 stack=s.Matrix.vstack(*rows)
 ck('three responses injective on kerM',stack.det()==8294400 and stack.rank()==12)
 # Same-record, distinct-response native vectors persist as local free lower jets.
 jets=[H]
 for r in range(3):jets.append(scale(comp(ops['L'],jets[-1]),F(1,r+1)))
 for r in range(3):ck('native lower tangent recurrence '+str(r),scale(jets[r+1],r+1)==comp(ops['L'],jets[r]))
 ck('time0 full kernel retained',jets[0]==H and not comp(M,jets[0]))
 # Two distinct graph controls; neither is selected, stable or physical.
 for label,Q in [('zero',{}),('nonzero',{(0,0):I})]:
  JQ=add(J,comp(H,Q))
  ck(label+' graph preserves all summary values',comp(M,JQ)=={(j,j):I for j in range(12)})
  ck(label+' graph has designated horizontal part',comp(X,JQ)==Q)
 ck('one hidden spinor restores a defect',rows[0][:,:4].det()!=0)
 # Joint-range controls: first equation alone is insufficient; with Jprime=Kc=0,
 # Du=0 suffices by a=0 but never forces the initial value to vanish.
 B=s.Matrix([[1,0],[0,0]]);K=s.zeros(2);u=s.Matrix([3,5]);a=s.zeros(2,1)
 ck('zero-current tangent joint range accepts Du0',B*a==s.zeros(2,1) and K*a==s.zeros(2,1))
 ck('nonzero Du cannot lie in second range',K.rank()==0 and u!=s.zeros(2,1))
 # Calibrate Taylor recursion on nonnormal, time-dependent, noncommuting controls.
 G={(0,0):s.Matrix([[1,1],[0,-1]]),(1,0):s.Matrix([[0,1],[1,0]]),(1,1):s.Matrix([[1,0],[0,0]]),(2,0):s.Matrix([[0,0],[1,0]])}
 v={(n,0):(s.Matrix([s.Symbol('x'),s.Symbol('y')])if n==0 else s.zeros(2,1))for n in range(3)}
 for r in range(4):
  for n0 in range(3):
   rhs=sum((G.get((j,m),s.zeros(2))*v[n0-j,r-m]for j in range(n0+1)for m in range(r+1)),s.zeros(2,1))
   v[n0,r+1]=rhs/(r+1)

 t,e=s.symbols('t e')
 U=sum((coeff*t**r*e**n0 for (n0,r),coeff in v.items()),s.zeros(2,1))
 GP=sum((mat*t**r*e**n0 for (n0,r),mat in G.items()),s.zeros(2))
 residual=(s.diff(U,t)-GP*U).applyfunc(s.expand)
 for n0 in range(3):
  for r in range(4):ck('independent polynomial residual '+str((n0,r)),residual.applyfunc(lambda z:z.coeff(e,n0).coeff(t,r))==s.zeros(2,1))
 malformed=U-e*t*G[1,0]*v[0,0]
 bad=(s.diff(malformed,t)-GP*malformed).applyfunc(s.expand)
 ck('planted missing interaction term fails residual',bad.applyfunc(lambda z:z.coeff(e,1).coeff(t,0))!=s.zeros(2,1))
 # Singular A alone is insufficient: explicit DAE A uprime=u imposes u2=0.
 x,y,dx,dy=s.symbols('x y dx dy')
 dae=s.diag(1,0)*s.Matrix([dx,dy])-s.Matrix([x,y])
 ck('explicit singular DAE algebraic restriction',dae[1]==-y and dae[1].subs(y,1)==-1)
 deps=['tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','lab/process/john-view-transfer.json','lab/process/john-view-transfer-certificates.json','lab/process/fermion-instability-origin.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'native_domain_ranks_complex':{'E':1920,'M':1536,'kerM':384,'joint_defect':384,'max_common_linear_domain_decoding_all_three':1536},'scope':'Completed local fermion tangent trajectories and finite perturbative Fourier class; joint full ambient physical CW domain not modeled. Graph controls are not selected rules.', 'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks'],'ranks':d['native_domain_ranks_complex']}))
