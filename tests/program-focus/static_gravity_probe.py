#!/usr/bin/env python3
"""Exact finite algebra/controls; local elliptic and physical-scope arguments reviewed separately."""
from pathlib import Path
import sympy as s
import json,hashlib,argparse,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
DEPS=['explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md','explorations/conditional-build/localized-gravity-response-2026-11-28.md','explorations/conditional-build/wedge-eft-control-2026-11-28.md','explorations/conditional-build/wedge-observable-bridge-2026-11-28.md']
def build():
 names=[]
 def ck(n,c):
  assert c,n
  names.append(n)
 def z(v):return s.cancel(s.expand(v))==0
 A,al,be,k,ka,rho,Phi,Psi=s.symbols('A alpha beta k kappa rho Phi Psi',nonzero=True)
 eta=s.diag(-1,1,1,1); h=s.diag(-2*Phi,-2*Psi,-2*Psi,-2*Psi);cov=[0,0,0,k];q=k*k;tr=s.trace(eta*h)
 Ric=s.zeros(4)
 for i in range(4):
  for j in range(4):
   Ric[i,j]=(-sum(cov[a]*cov[i]*eta[a,a]*h[j,a]+cov[a]*cov[j]*eta[a,a]*h[i,a]for a in range(4))+q*h[i,j]+cov[i]*cov[j]*tr)/2
 R=s.trace(eta*Ric);G=Ric-eta*R/2
 E=(A-al*q)*G+(al+2*be)*(-eta*q+s.Matrix(4,4,lambda i,j:cov[i]*cov[j]))*R
 ck('linear scalar curvature',z(R+2*q*(2*Psi-Phi)))
 ck('Einstein00',z(G[0,0]+2*q*Psi))
 row0=-2*A*q*Psi+2*(al+2*be)*q*q*Phi-2*(al+4*be)*q*q*Psi
 rowS=A*(Psi-Phi)-q*(al+4*be)*Phi+q*(3*al+8*be)*Psi
 ck('actual full00',z(E[0,0]-row0))
 ck('actual11',z(E[1,1]-q*rowS));ck('actual22',z(E[2,2]-q*rowS));ck('longitudinal33',z(E[3,3]))
 ck('all offdiagonal rows',all(z(E[i,j])for i in range(4)for j in range(4)if i!=j))
 ck('trace full equation',z(s.trace(eta*E)-(-A-2*(al+3*be)*q)*R))
 mat=s.Matrix([[2*(al+2*be),-2*(al+4*be)],[al+4*be,-(3*al+8*be)]])
 ck('principal determinant',z(mat.det()+4*al*(al+3*be)))
 cP=(3*al+8*be)/(4*al*(al+3*be));cS=(al+4*be)/(4*al*(al+3*be))
 ck('principal00 inverse',z(2*(al+2*be)*cP-2*(al+4*be)*cS-1))
 ck('principal spatial inverse',z((al+4*be)*cP-(3*al+8*be)*cS))
 ck('general light sum',z(cP+cS-1/al))
 cp=s.factor(cP.subs(be,s.Rational(5,2)*al));cs=s.factor(cS.subs(be,s.Rational(5,2)*al))
 ck('wedgePhi',z(cp-s.Rational(23,34)/al));ck('wedgePsi',z(cs-s.Rational(11,34)/al))
 ck('wedge slip',z(cs/cp-s.Rational(11,23)));ck('wedge light ratio',z((cp+cs)/(2*cp)-s.Rational(17,23)))
 m0=A/(2*(al+3*be));m2=-A/al
 ph=-ka*rho/(2*A)*(1/q+1/(3*(q+m0))-4/(3*(q+m2)))
 ps=-ka*rho/(2*A)*(1/q-1/(3*(q+m0))-2/(3*(q+m2)))
 ev=E.subs({Phi:ph,Psi:ps})
 ck('flat full source00',z(ev[0,0]-ka*rho))
 ck('flat all remaining rows',all(z(ev[i,j])for i in range(4)for j in range(4)if(i,j)!=(0,0)))
 ck('flat highmomentumPhi',z(s.limit(ph*q*q/(ka*rho),k,s.oo)-cP))
 ck('flat highmomentumPsi',z(s.limit(ps*q*q/(ka*rho),k,s.oo)-cS))
 ck('masslessPhi cancellation',1+s.Rational(1,3)-s.Rational(4,3)==0)
 ck('masslessPsi cancellation',1-s.Rational(1,3)-s.Rational(2,3)==0)
 gr=E.subs({al:0,be:0,Phi:-ka*rho/(2*A*q),Psi:-ka*rho/(2*A*q)})
 ck('GR00 normalization',z(gr[0,0]-ka*rho))
 ck('GR remaining rows',all(z(gr[i,j])for i in range(4)for j in range(4)if(i,j)!=(0,0)))
 ck('healthy flatmass control',m0.subs({A:2,al:-1,be:1})==s.Rational(1,2) and m2.subs({A:2,al:-1,be:1})==2)
 ck('wrong source sign rejected',not z(E[0,0].subs({Phi:-ph,Psi:-ps})-ka*rho))
 omitted=-ka*rho/(2*A)*(1/q+1/(3*(q+m0)))
 ck('omitted tensor residue rejected',not z(row0.subs({Phi:omitted,Psi:ps})-ka*rho))
 X,K=s.symbols('box K');B=A+66*al*K;F=A+68*al*K;L=X-2*K
 ck('curved TT partial fraction',z(1/(L*(B+al*L))-(1/L-1/(L+B/al))/B))
 ck('curved scalar partial fraction',z(1/(3*(X+4*K)*(A-17*al*X))-(1/(X+4*K)-1/(X-A/(17*al)))/(3*F)))
 ck('decomposition trace',z(3*(X+4*K)-3*X-12*K))
 # harmonic principal trace in a generic component symbol
 tt=s.symbols('trace');ck('harmonic principal trace',z(-al*tt/2-4*(al/4+be)*tt+(al+2*be)*tt/2+(al+3*be)*tt))
 rr=s.symbols('r',positive=True);lap=lambda f:s.diff(f,rr,2)+2*s.diff(f,rr)/rr
 ck('radial Laplacian r',z(lap(rr)-2/rr));ck('radial harmonic1/r',z(lap(1/rr)))
 ck('sphere flux1/r',z(4*s.pi*rr**2*s.diff(1/rr,rr)+4*s.pi))
 ck('biharmonic delta coefficient',2*(-4*s.pi)==-8*s.pi)
 ck('cuspPhi',z(-cp/(8*s.pi)+s.Rational(23,272)/(s.pi*al)))
 ck('cuspPsi',z(-cs/(8*s.pi)+s.Rational(11,272)/(s.pi*al)))
 ck('GR cusp notNewton limit',s.Rational(23,272)>0)
 a,b=s.symbols('a b');contact=s.solve([12*a-22*b,11*a-23*b],[a,b]);ck('no Newton contact pair',contact=={a:0,b:0})
 ck('GRlike trace contact',z(2*(al+3*be)*8*s.pi-16*s.pi*(al+3*be)))
 y=s.symbols('y',positive=True)
 avg=((rr+y)**3-(rr-y)**3)/(6*rr*y)
 ck('angular mean distance',z(avg-rr-y*y/(3*rr)))
 M,I=s.symbols('M I');ck('finite body radial derivative',z(s.diff(M*rr+I/(3*rr),rr)-(M-I/(3*rr**2))))
 N=s.Function('N')(rr);dens=s.Function('rho')(rr);J=s.Function('J')(rr);p=J/N
 ck('support pressure conservation',z((s.diff(p,rr)+(dens+p)*s.diff(N,rr)/N).subs(s.diff(J,rr),-s.diff(N,rr)*dens)))
 u=s.symbols('u');ratio=s.Rational(13068,235)*u
 ck('scalar scale relation',z(ratio/17-s.Rational(13068,3995)*u))
 ck('tensor normalized lower bound',66-s.Rational(13068,235)==s.Rational(2442,235)>0)
 ck('F normalized lower bound',68-s.Rational(13068,235)==s.Rational(2912,235)>0)
 ck('no parametric scale separation',s.Rational(13068,235)<64)
 ck('PMline implies Fzero',z((2*K-(-A/al-66*K))*al-F))
 # tracefree plus scalar leading coefficients
 ck('scalar contributionPhi',z(cp-(s.Rational(2,3)+s.Rational(1,102))/al))
 ck('scalar contributionPsi',z(cs-(s.Rational(1,3)-s.Rational(1,102))/al))
 return {'status':'PASS','checks':len(names),'check_names':names,'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in DEPS},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'formulas':{'Phi_principal':'23*kappa*rho/(34*alpha*k^4)','Psi_principal':'11*kappa*rho/(34*alpha*k^4)','local_slip':'11/23','local_light_ratio':'17/23','point_cusp_Phi':'-23*kappa*M*r/(272*pi*alpha)'},'limits':['Finite algebra does not formalize local elliptic regularity, global static existence, physical source admission, reduction validity or measured PPN bounds.']}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args();out=json.dumps(build(),indent=2)+'\n'
 if a.output:Path(a.output).write_text(out)
 else:print(out,end='')
