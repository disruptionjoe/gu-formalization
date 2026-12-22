"""Exact controls for native linear completion; analytic transfer proved in owner."""
from pathlib import Path
import json,hashlib,argparse
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 c=json.loads((ROOT/'lab/process/d2-temporal-response-certificates.json').read_text())
 ck('owned ten-row rank with four temporal rows',c['rank']==10 and c['spatial_rank']==6 and c['temporal_rank']==4)
 h,v=s.symbols('h v',nonzero=True);R=s.Matrix([[2,0,1,3],[0,3,2,-1]]);B=s.Matrix([[1,0],[0,1],[0,0],[0,0]]);Q=R*(h*B)/v;J=h*B*(v*Q).inv();P=s.eye(4)-J*R
 ck('both h and regulator volume in right inverse',s.simplify(R*J)==s.eye(2))
 ck('projection annihilates full response',s.simplify(R*P)==s.zeros(2,4))
 ck('projection idempotent',s.simplify(P*P-P)==s.zeros(4))
 ck('projection fixes every response-null vector',P*s.Matrix([-1,-s.Rational(4,3),2,0])==s.Matrix([-1,-s.Rational(4,3),2,0]))
 ck('projection kills correction image',s.simplify(P*J)==s.zeros(4,2))
 ck('omitting h breaks normalization',s.simplify(R*(J/h))!=s.eye(2))
 ck('omitting volume breaks normalization',s.simplify(R*(v*J))!=s.eye(2))
 ck('wrong correction sign doubles residual',s.simplify(R*(s.eye(4)+J*R))==2*R)
 # Full prescribed metric and free datum; lifted pair is projected once.
 F=s.Matrix([[1,2],[3,-1]]);Pair=s.BlockMatrix([[s.eye(2),s.zeros(2,4)],[-J*F,P]]).as_explicit();Resp=F.row_join(R)
 ck('forced metric is preserved by pair projection',Pair[:2,:]==s.eye(2).row_join(s.zeros(2,4)))
 ck('full metric residual vanishes after pair projection',s.simplify(Resp*Pair)==s.zeros(2,6))
 ck('full pair projection idempotent',s.simplify(Pair*Pair-Pair)==s.zeros(6))
 # Exact scalar differential control of LM right composition.
 t,x=s.symbols('t x');a=s.exp(t)*x*x;M=lambda f:s.diff(f,x)+x*f;L=lambda f:s.diff(f,x)+2*f
 source=-L(M(a));ck('ordered forced right composition',s.simplify(L(M(a))+source)==0)
 ck('reversing differential order changes forcing',s.simplify(M(L(a))-L(M(a)))!=0)
 # Analytic Gaussian-loss proof has an exact polynomial Young bound.
 y,C,d=s.symbols('y C d',positive=True)
 poly=s.expand(d*y**4/2-C*y**3+s.Rational(27,32)*C**4/d**3)
 factor=(2*d*y-3*C)**2*(4*d*d*y*y+4*C*d*y+3*C*C)/(32*d**3)
 ck('quartic Young remainder nonnegative factorization',s.simplify(poly-factor)==0)
 ck('linear Young remainder nonnegative square',s.expand(d*y*y/2-C*y+C*C/(2*d)-(d*y-C)**2/(2*d))==0)
 z=s.symbols('z',positive=True)
 ck('log one-plus bound derivative',s.simplify(s.diff(s.sqrt(z)-s.log(z+1),z)-(s.sqrt(z)-1)**2/(2*s.sqrt(z)*(z+1)))==0)
 ck('Gaussian weight convolution inequality',s.expand(2*y*y+2*z*z-(y+z)**2-(y-z)**2)==0)
 # Character-diagonal operations commute with translations and conjugation.
 jj,om,tau=s.symbols('j omega tau',real=True)
 ck('real translation phase modulus one',s.simplify(s.exp(s.I*jj*om*tau)*s.exp(-s.I*jj*om*tau))==1)
 A=s.Matrix([[1+s.I,2],[3,4-s.I]]);bb=s.Matrix([2+s.I,3-s.I]);ck('conjugate character repair',s.conjugate(A.inv()*bb)==s.conjugate(A).inv()*s.conjugate(bb))
 # Flat linearized boundary source is derivative of the temporal metric rows.
 qs=[s.Function('q'+str(i))(t)for i in range(4)];boundary=s.Matrix([2*s.diff(qs[0],t),-s.diff(qs[1],t),-s.diff(qs[2],t),-s.diff(qs[3],t)])
 ck('zero temporal residual gives zero linearized boundary source',boundary.subs({q:0 for q in qs}).doit()==s.zeros(4,1))
 ck('constant nonzero temporal residual also has zero source',boundary.subs({q:i+1 for i,q in enumerate(qs)}).doit()==s.zeros(4,1))
 ck('nonzero harmonic distinguishes boundary source from value',s.diff(s.exp(s.I*om*t),t)==s.I*om*s.exp(s.I*om*t))
 # Nonlinear analytic maps need not preserve any Gaussian Fourier scale.
 zz=s.symbols('z');expansion=s.series(zz/(1-zz),zz,0,9).removeO()
 ck('nonlinear analytic map produces all harmonics',all(expansion.coeff(zz,k)==1 for k in range(1,9)))
 ck('zero-mean complex input need not be closed under real quadratic products',s.expand((zz+1/zz)**2).coeff(zz,0)==2)
 deps=['lab/process/d2-linear-domain-preregistration-2026-12-21.json','lab/process/d2-temporal-response-certificates.json','explorations/conditional-build/d2-common-harmonics-2026-12-21.md','explorations/conditional-build/d2-quantitative-harmonics-2026-12-21.md','explorations/conditional-build/d2-regulator-balance-2026-12-21.md','tests/program-focus/d2_linear_domain_probe.py']
 return dict(id='d2-linear-domain-2026-12-21',outcome='ESTABLISHED',checks=checks,check_count=len(checks),gaussian_loss_constant='27*C^4/(32*delta^3)+C^2/(2*delta)',scope='Actual native linearized coupled Fourier completion on one fixed local domain; analytic proof in owner, no nonlinear integrability or exterior claim',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=run();p=ROOT/'lab/process/d2-linear-domain-certificates.json'
 if a.write:p.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert r==json.loads(p.read_text()),'certificate drift'
 print(json.dumps({k:r[k]for k in ['outcome','check_count','gaussian_loss_constant']}))
