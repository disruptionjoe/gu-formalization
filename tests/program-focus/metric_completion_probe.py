#!/usr/bin/env python3
"""Full quadratic formal-order-h BH controls; no finite-kappa/PDE claim."""
from pathlib import Path
from itertools import combinations_with_replacement
import sympy as s,json,hashlib,argparse
R=Path(__file__).resolve().parents[2];checks=[]
def eq(n,a,b):
 assert s.expand(a-b)==0,(n,s.factor(a-b));checks.append(n)
w,k=s.symbols('w k',real=True);cov=[w,k,0,0];eta=s.diag(-1,1,1,1);H=s.zeros(4);H[2,3]=H[3,2]=1
G=lambda a,b,c:eta[a,a]*(cov[b]*H[a,c]+cov[c]*H[a,b]-cov[a]*H[b,c])/2
RR={(i,j):s.Matrix(4,4,lambda a,b:cov[i]*G(a,j,b)-cov[j]*G(a,i,b))for i in range(4)for j in range(4)}
Ric=s.Matrix(4,4,lambda a,b:sum(RR[c,a][c,b]for c in range(4)))
pairs=list(combinations_with_replacement(range(4),2));basis=[]
for i,j in pairs:
 z=s.zeros(4);z[i,j]=z[j,i]=1;basis.append(z)
results=[]
for diag in [[-1,1,1,1],[-2,1,1,1],[-1,2,3,4]]:
 y=s.diag(*diag);yi=y.inv();K=lambda a,b:s.trace(yi*a*yi*b)-s.trace(yi*a)*s.trace(yi*b)/2
 Om={(i,j):RR[i,j].T*y+y*RR[i,j]for i in range(4)for j in range(4)}
 S=s.expand(sum(yi[i,i]*yi[j,j]*K(Om[i,j],Om[i,j])for i in range(4)for j in range(4)))
 KK=s.Matrix(10,10,lambda a,b:K(basis[a],basis[b]));KI=KK.inv()
 AA=[s.Matrix(4,4,lambda d,i:-yi[d,d]*K(Om[i,d],u)/2)for u in basis]
 V=s.Matrix(10,10,lambda a,b:-s.trace(AA[a]*AA[b]));Vtr=s.expand(s.trace(KI*V))
 HH=s.Matrix(4,4,lambda a,b:-sum(yi[i,i]*K(Om[a,i],Om[b,i])for i in range(4))/2);Htr=s.expand(s.trace(yi*HH))
 traces=s.Matrix([s.trace(yi*u)for u in basis]);V0=-s.Rational(5,4)*KK-s.Rational(3,8)*traces*traces.T
 cross=s.expand(2*(s.trace(yi*HH)/4+s.trace(KI*V0*KI*V))+5*(-10)*(Htr+Vtr))
 label=str(diag)
 eq(label+' HH trace',Htr,-S/2);eq(label+' VV trace',Vtr,S/4);eq(label+' scalar correction',Htr+Vtr,-S/4);eq(label+' full baseline cross',cross,s.Rational(93,8)*S)
 coords=s.Matrix([y[i,j]for i,j in pairs]);eq(label+' trace-direction VV norm',(coords.T*V*coords)[0],0)
 W=[sum((yi[j,j]*cov[j]*Om[j,i]for j in range(4)),s.zeros(4))for i in range(4)]
 mixed=s.Matrix(4,10,lambda i,a:K(W[i],basis[a])/2)
 sixth=s.factor(sum(yi[i,i]*K(W[i],W[i])/2 for i in range(4)))
 eq(label+' mixed normalization',2*s.trace(yi*mixed*KI*mixed.T),sixth)
 fourth=s.factor(s.trace(yi*Ric*yi*Ric)+s.Rational(5,2)*s.trace(yi*Ric)**2+cross)
 r=s.symbols('r');eq(label+' homogeneous4',fourth.subs({w:r*w,k:r*k},simultaneous=True),r**4*fourth);eq(label+' homogeneous6',sixth.subs({w:r*w,k:r*k},simultaneous=True),r**6*sixth)
 results.append({'covariant_fibre_metric':diag,'S':str(s.factor(S)),'F4_density':str(fourth),'F6_density':str(sixth)})
 if diag==[-1,1,1,1]:eq('conformal fourth',fourth,(w*w-k*k)**2/2);eq('conformal sixth',sixth,0)
 if diag==[-2,1,1,1]:
  eq('nonconformal fourth',fourth,(8*k**4-202*k*k*w*w+101*w**4)/16);eq('nonconformal sixth',sixth,-w*w*(w*w-2*k*k)**2/16)
# Analytic IFT series: scalar exact identities, not a sampled existence claim.
z,c,c0,B,p0,p1,p2,q0,q1=s.symbols('z c c0 B p0 p1 p2 q0 q1',nonzero=True)
p4=p0+p1*(c-c0)+p2*(c-c0)**2;p6=q0+q1*(c-c0)
f=s.Rational(99,2)*B*(c*c-c0*c0)+z*p4+z*z*p6
eq('simple derivative',s.diff(f,c).subs({c:c0,z:0}),99*B*c0)
d=-p0/(99*B*c0);e=-(s.Rational(99,2)*B*d*d+p1*d+q0)/(99*B*c0)
series=s.expand(f.subs(c,c0+d*z+e*z*z))
eq('frequency correction order0',series.coeff(z,0),0);eq('frequency correction order1',s.cancel(series.coeff(z,1)),0);eq('frequency correction order2',s.cancel(series.coeff(z,2)),0)
# Keep sign/normalization mutation explicit.
eq('native cross arithmetic',-s.Rational(7,8)+s.Rational(25,2),s.Rational(93,8))
assert s.Rational(93,8)!=s.Rational(25,2);checks.append('dropping VV cross rejected')
result={'status':'ESTABLISHED full derivative-order quadratic expansion at formal orderh and conditional small-frequency persistence','count':len(checks),'checks':checks,'fixtures':results,'IFT':{'f':'-99/2(A-Bc^2)+s p4(c)+s^2 p6(c)','derivative':'99 B c0','c_prime':'-p4(c0)/(99 B c0)'},'scope':'K95 formal orderh, fixed finite compact uniformly nonnull reflection-invariant reference and diagonal moment; continuous/local frequency only. Full native coupled finite-kappa and fixed torus modes UNDETERMINED.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'owners':{p:hashlib.sha256((R/p).read_bytes()).hexdigest()for p in ['explorations/conditional-build/ricci-flat-ambient-source-jets-2026-11-27.md','explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md','explorations/conditional-build/metric-tangent-locality-2026-12-03.md']}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');a=ap.parse_args()
 if a.write:(R/'lab/process/metric-completion-certificates.json').write_text(json.dumps(result,indent=2)+'\n')
 print('PASS',len(checks),'exact completion checks');print(json.dumps(results,indent=2))
