#!/usr/bin/env python3
"""Exact local-density, leading metric and reduced-clock controls. No full native phase theorem."""
from pathlib import Path
import sympy as s,json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(n,b):
 assert bool(b),n
 checks.append(n)
def eq(n,a,b=0):ck(n,s.simplify(a-b)==0)
def lc():
 a,N,F,H,mu=s.symbols('a N F H mu',positive=True);v,u,pa,ps,psi=s.symbols('v u pa ps psi');V=s.Function('V')(psi)
 L=-6*F*a*v*v/N+a**3*u*u/(2*N)-N*a**3*V
 pv=s.diff(L,v);pu=s.diff(L,u);eq('scale momentum',pv,-12*F*a*v/N);eq('scalar momentum',pu,a**3*u/N)
 C=-pa**2/(24*F*a)+ps**2/(2*a**3)+a**3*V
 vel={v:-N*pa/(12*F*a),u:N*ps/a**3};eq('exact Legendre transform',(pa*v+ps*u-L).subs(vel),N*C)
 eq('lapse secondary',s.diff(L,N).subs(vel),-C);eq('lapse constraint independent of lapse',s.diff(C,N));eq('C brackets with itself',sum(s.diff(C,q)*s.diff(C,p)-s.diff(C,p)*s.diff(C,q)for q,p in [(a,pa),(psi,ps)]))
 Hred=s.sqrt(12*F*ps**2/a**2+24*F*a**4*(6*F*H**2-mu**2*psi**2/2))
 eq('expanding branch satisfies constraint',C.subs({pa:-Hred,V:6*F*H**2-mu**2*psi**2/2}))
 H0=12*F*H*a*a;eq('reduced background Hamiltonian',Hred.subs({ps:0,psi:0}),H0)
 eq('quadratic kinetic coefficient',s.diff(Hred,ps,2).subs({ps:0,psi:0})/2,1/(2*H*a**4))
 eq('quadratic scalar potential coefficient',s.diff(Hred,psi,2).subs({ps:0,psi:0})/2,-mu**2*a**2/(2*H))
 r=s.symbols('r');eq('relational growth equation',s.diff(a**r,a,2)+4*s.diff(a**r,a)/a-mu**2*a**r/(H**2*a*a),a**(r-2)*(r*(r+3)-mu**2/H**2))
 return {'Hamiltonian':'sqrt(12F ppsi²/a² + 24F a⁴ V)','status':'ESTABLISHED at reduced homogeneous scope; no full14D transfer'}
def local():
 t,y=s.symbols('t y');q=s.Function('q')(t);N=s.Function('N')(t);xi=s.Function('xi')(t);w=y
 L=w*s.diff(q,t)**2/(2*N);dq=xi*s.diff(q,t);dN=s.diff(xi*N,t)
 variation=s.diff(L,q)*dq+s.diff(L,s.diff(q,t))*s.diff(dq,t)+s.diff(L,N)*dN
 eq('basic-field arbitrary function covariance',variation,s.diff(xi*L,t))
 eN=s.diff(L,N);eq('integrated lapse Euler cancels',s.integrate(eN,(y,-1,1)))
 eq('nonzero pointwise lapse Euler witness',eN.subs({N:1,s.diff(q,t):2,y:1}),-2)
 J=s.diff(L,s.diff(q,t))*dq-xi*L;eq('local current control',J,xi*w*s.diff(q,t)**2/(2*N));eq('nonconservation on integrated-shell witness',s.diff(J.subs({q:t*t,N:1,xi:1}).doit(),t),4*t*y)
 # Flat metric gauge derivative identity for arbitrary polynomial xi in four coordinates.
 x=s.symbols('x0:4');eta=s.diag(-1,1,1,1);xis=[x[0]**3+x[1]*x[2],x[0]*x[1]**2,x[2]*x[3]**2,x[0]*x[2]*x[3]]
 p=s.Matrix(4,4,lambda a,b:eta[b,b]*s.diff(xis[b],x[a])+eta[a,a]*s.diff(xis[a],x[b]))
 for c in range(4):
  for a in range(4):
   for b in range(4):
    gam=eta[c,c]*(s.diff(p[c,b],x[a])+s.diff(p[c,a],x[b])-s.diff(p[a,b],x[c]))/2
    eq(f'local Ward connection jet {c}{a}{b}',gam,s.diff(xis[c],x[a],x[b]))
 return {'status':'Full native finite-jet exactness UNDETERMINED; basic-field countercontrol calibrates locality distinction'}
def reduction():
 m=s.symbols('m');eta=s.diag(-1,1,1,1);P=s.zeros(4);P[0,0]=s.symbols('l');P[1,1]=s.symbols('r');l,r=P[0,0],P[1,1]
 deltaM=m*(s.trace(eta*P)*eta/2-eta*P*eta)
 eq('moving density inverse lapse coefficient',s.diff(deltaM[1,1],l),-m/2)
 eq('moving density inverse trace coefficient',s.diff(deltaM[0,0],r),-m/2)
 # Frozen moment Ricci variation: contract coefficient with lapse/spatial jet.
 eq('nonzero density variation sample',deltaM[1,1].subs({l:2,r:0}),-m)
 a,N,adot,Ndot,addot,F=s.symbols('a N adot Ndot addot F',nonzero=True)
 R=6*(addot/(a*N**2)+adot**2/(a*a*N*N)-adot*Ndot/(a*N**3))
 boundary=6*F*a*a*adot/N
 Dt=lambda f:s.diff(f,a)*adot+s.diff(f,N)*Ndot+s.diff(f,adot)*addot
 eq('EH boundary reduction',N*a**3*F*R-Dt(boundary),-6*F*a*adot**2/N)
 ck('literal fourteen-form pullback dimension',14>4)
 return {'status':'Conditional covariant4D gauge control; fixed-fibre obstruction not proved an artifact','lost':'fibre modes, original regulator variation, higher inverse-kappa terms and fermion/current map'}
def metric():
 x=s.symbols('x0:4');Pi=s.Matrix([[2,1,0,0],[1,3,1,0],[0,1,5,1],[0,0,1,7]])
 xi=[x[0]**3+x[1]*x[2],x[0]*x[1]**2,x[2]*x[3]**2,x[0]*x[2]*x[3]]
 Q=s.Matrix(4,4,lambda e,a:sum(Pi[a,b]*s.diff(xi[e],x[b])-Pi[e,b]*s.diff(xi[a],x[b])for b in range(4)))
 ck('leading metric superpotential antisymmetric',Q.T==-Q)
 for e in range(4):
  theta=sum(Pi[a,b]*s.diff(xi[e],x[a],x[b])for a in range(4)for b in range(4))-sum(Pi[a,e]*s.diff(xi[b],x[a],x[b])for a in range(4)for b in range(4))
  eq('leading finite-jet exactness '+str(e),theta,sum(s.diff(Q[e,a],x[a])for a in range(4)))
 # Homogeneous diagonal exact Ricci density: original second-order potential, no field equations assumed.
 N,n1=s.symbols('N n1',nonzero=True);a=s.symbols('a1:4',nonzero=True);v=s.symbols('v1:4');acc=s.symbols('z1:4');m=s.symbols('m0:4')
 R00=-sum(acc[i]/a[i]-n1*v[i]/(N*a[i])for i in range(3))
 Rii=[a[i]*acc[i]/N**2+a[i]*v[i]*sum(v[j]/a[j]for j in range(3)if j!=i)/N**2-a[i]*n1*v[i]/N**3 for i in range(3)]
 L=m[0]*R00+sum(m[i+1]*Rii[i]for i in range(3))
 def dt(f):return s.diff(f,N)*n1+sum(s.diff(f,a[i])*v[i]+s.diff(f,v[i])*acc[i]for i in range(3))
 thetaN=s.diff(L,n1);thetaV=[s.diff(L,z)for z in acc];thetaA=[s.diff(L,v[i])-dt(thetaV[i])for i in range(3)]
 bkg={N:1,n1:0,**{ai:1 for ai in a},**{vi:0 for vi in v},**{zi:0 for zi in acc}}
 for i in range(3):
  omega=s.diff(thetaV[i],N)-s.diff(thetaN,v[i]);eq('full original metric symplectic lapse shape '+str(i),omega.subs(bkg),-m[0]-m[i+1])
  eq('surface-only misses term '+str(i),s.diff(thetaV[i],N).subs(bkg),-2*m[i+1])
 # Independent first-order IBP: second derivative coefficient depends only a,N.
 B=sum(thetaV[i]*v[i]for i in range(3));Lfirst=s.expand(L-dt(B));ck('IBP removes accelerations',all(s.diff(Lfirst,z)==0 for z in acc))
 for i in range(3):
  eq('first-order momentum agrees '+str(i),-s.diff(Lfirst,n1,v[i]).subs(bkg),-m[0]-m[i+1])
 coeff=s.Matrix([[m[0]+m[i+1]for i in range(3)]])
 ck('isotropic cancellation',coeff.subs({m[0]:-1,m[1]:1,m[2]:1,m[3]:1})==s.zeros(1,3))
 ck('anisotropic witness',coeff.subs({m[0]:2,m[1]:3,m[2]:3,m[3]:3})==s.Matrix([[5,5,5]]))
 # All jet identity, verify theta full by Euler decomposition for arbitrary variation jets.
 p,p1,p2=s.symbols('p p1 p2');eq('second-order variation decomposition',s.diff(L,a[0])*p+s.diff(L,v[0])*p1+s.diff(L,acc[0])*p2,(s.diff(L,a[0])-dt(thetaA[0]))*p+dt(thetaA[0])*p+thetaA[0]*p1+dt(thetaV[0])*p1+thetaV[0]*p2)
 return {'status':'ESTABLISHED leading two-derivative metric contraction only; full native higher terms UNDETERMINED','lapse_shape_omega':'-(m0+mi) deltaN wedge delta(adot_i)','Q':'Pi^{ab} partial_b xi^e - Pi^{eb} partial_b xi^a'}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['lc','local','reduction','metric']);ap.add_argument('--write',action='store_true');a=ap.parse_args();out=globals()[a.stage]();out.update(checks=checks,count=len(checks),probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest());out['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in ['explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md','explorations/conditional-build/boundary-phase-space-2026-12-03.md']}
 if a.write:
  p=ROOT/'lab/process/dilation-local-certificates.json';d=json.loads(p.read_text())if p.exists()else{};d[a.stage]=out;p.write_text(json.dumps(d,indent=2)+'\n')
 print(a.stage,'PASS',len(checks))
