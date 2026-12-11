#!/usr/bin/env python3
"""Exact leading4D diagonal Bianchi-I identities, not a native14D error bound."""
import argparse,hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-nonlinear-shear-certificates.json'
def calculate():
 checks=[]
 def ck(name,expr):
  assert bool(expr),name
  checks.append(name)
 def zero(name,expr):ck(name,s.factor(expr)==0)
 F,al=s.symbols('F al',positive=True)
 A=s.symbols('A0:4');P=s.symbols('P0:4');N=s.symbols('N0:4');B=s.symbols('B0:5');C=s.symbols('C0:5');V=s.symbols('V0:3')
 jets=[A,P,N,B,C];pairs=[(x[i],x[i+1]) for x in jets for i in range(len(x)-1)]
 def D(e):return s.expand(sum(s.diff(e,x)*y for x,y in pairs)+s.diff(e,V[0])*V[1]*P[1]+s.diff(e,V[1])*V[2]*P[1])
 gauge={N[0]:1,N[1]:0,N[2]:0,N[3]:0}
 v=[B[1],C[1],-B[1]-C[1]];w=[B[2],C[2],-B[2]-C[2]];z=[B[3],C[3],-B[3]-C[3]]
 S2=sum(x*x for x in v);W2=sum(x*x for x in w);VW=sum(x*y for x,y in zip(v,w))
 # Orthornormal curvature of the conformal-volume-one metric in proper conformal time.
 riem2=4*(sum((y+x*x)**2 for x,y in zip(v,w))+sum(v[i]**2*v[j]**2 for i in range(3) for j in range(i+1,3)))
 ric2=S2**2+W2;R=S2
 weyl=s.expand(riem2-2*ric2+R**2/3)
 electric=[-y/2-x*x+S2/3 for x,y in zip(v,w)]
 zero('Riemann-Ricci versus electric Weyl square',weyl-8*sum(x*x for x in electric))
 zero('trace-free fourth-power identity',sum(x**4 for x in v)-S2**2/2)
 zero('Weyl square endpoint decomposition',weyl-(2*W2+s.Rational(4,3)*S2**2+D(s.Rational(8,3)*sum(x**3 for x in v))))
 raw=al*weyl/2
 shear=al*W2+s.Rational(2,3)*al*S2**2+F*A[0]**2*S2
 # Restore arbitrary lapse before any variation; cubic endpoint is 4alpha/3 sum(beta'/N)^3.
 dn=[y-N[1]*x/N[0] for x,y in zip(v,w)]
 L=-6*F*A[1]**2/N[0]+A[0]**2*P[1]**2/(2*N[0])-N[0]*A[0]**4*V[0]+F*A[0]**2*S2/N[0]+al*sum(x*x for x in dn)/N[0]**3+s.Rational(2,3)*al*S2**2/N[0]**3
 # Check general-lapse curvature expression separately from gauge-fixed primitive.
 vp=[x/N[0] for x in v];wp=[x/N[0]**2 for x in dn];sp=sum(x*x for x in vp)
 fullC=8*sum((-y/2-x*x+sp/3)**2 for x,y in zip(vp,wp))
 primitive=al*sum(x*x for x in dn)/N[0]**3+s.Rational(2,3)*al*S2**2/N[0]**3
 endpoint=s.Rational(4,3)*al*sum(x**3 for x in vp)
 zero('lapse-aware cubic endpoint',al*N[0]*fullC/2-primitive-D(endpoint))
 EN=s.expand((s.diff(L,N[0])-D(s.diff(L,N[1]))).subs(gauge))
 expectedC=6*F*A[1]**2-A[0]**2*P[1]**2/2-A[0]**4*V[0]-F*A[0]**2*S2-al*W2+2*al*sum(x*y for x,y in zip(v,z))-2*al*S2**2
 zero('lapse constraint',EN-expectedC)
 EA=s.expand((s.diff(L,A[0])-D(s.diff(L,A[1]))).subs(gauge))
 EP=s.expand((s.diff(L,P[0])-D(s.diff(L,P[1]))-N[0]*A[0]**4*V[1]).subs(gauge))
 zero('scale equation',EA-(12*F*A[2]+A[0]*P[1]**2-4*A[0]**3*V[0]+2*F*A[0]*S2))
 zero('scalar equation',EP-(-D(A[0]**2*P[1])-A[0]**4*V[1]))
 j=[z[i]-F/al*A[0]**2*v[i]-s.Rational(4,3)*S2*v[i] for i in range(3)]
 zero('traceless shear first integrals',sum(j))
 EB=[]
 for idx,jet in enumerate([B,C]):
  eb=s.expand((-D(s.diff(L,jet[1]))+D(D(s.diff(L,jet[2])))).subs(gauge));EB.append(eb)
  zero('shear Euler component '+str(idx),eb-2*al*D(j[idx]-j[2]))
 zero('constraint propagation Noether identity',D(EN)-EA*A[1]-EP*P[1]-EB[0]*B[1]-EB[1]*C[1])
 # Exact independent energy check in gauge N=1 (higher-derivative Noether energy).
 L1=L.subs(gauge)
 energy=A[1]*s.diff(L1,A[1])+P[1]*s.diff(L1,P[1])-L1
 for jet in [B,C]:energy+=jet[1]*(s.diff(L1,jet[1])-D(s.diff(L1,jet[2])))+jet[2]*s.diff(L1,jet[2])
 zero('lapse constraint is negative Ostrogradsky energy',EN+energy)
 omitted=s.expand(s.diff(L,N[0]).subs(gauge))
 ck('omitting lapse derivative is detected',s.factor(omitted-EN)!=0)
 # Cosmic conversion v_i=A u_i; v_i''=A^3[u_i''+3H u_i'+(2H^2+Hdot)u_i].
 a,H,Hd,u,up,upp,U2,J=s.symbols('a H Hd u up upp U2 J',real=True)
 dtpairs=[(a,a*H),(H,Hd),(u,up),(up,upp)]
 dt=lambda e:s.expand(sum(s.diff(e,x)*y for x,y in dtpairs))
 zcos=a*dt(a*dt(a*u));zero('cosmic third beta derivative',zcos-a**3*(upp+3*H*up+(2*H**2+Hd)*u))
 jcos=zcos-F/al*a**3*u-s.Rational(4,3)*a**3*U2*u
 zero('cosmic nonlinear shear row',jcos/a**3-(upp+3*H*up+(2*H**2+Hd-F/al)*u-s.Rational(4,3)*U2*u))
 eps=s.symbols('eps');zero('linear owner recovered',s.diff((upp+3*H*up+(2*H**2+Hd-F/al)*u)*eps-s.Rational(4,3)*eps**3*U2*u,eps).subs(eps,0)-(upp+3*H*up+(2*H**2+Hd-F/al)*u))
 b,bp=s.symbols('b bp');zero('axial Weyl check',weyl.subs({B[1]:-2*b,C[1]:b,B[2]:-2*bp,C[2]:bp})-12*(bp-2*b*b)**2)
 zero('axial cubic residual',s.Rational(4,3)*(6*u*u)*u-8*u**3)
 Lwrong=L-s.Rational(4,3)*al*S2**2/N[0]**3
 wrongEL=s.expand((-D(s.diff(Lwrong,B[1]))+D(D(s.diff(Lwrong,B[2])))).subs(gauge))
 ck('wrong quartic sign rejected by unchanged shear Euler target',s.factor(wrongEL-EB[0])!=0)
 zero('wrong-sign mutation exact discrepancy',wrongEL-EB[0]-s.Rational(16,3)*al*D(S2*(v[0]-v[2])))
 ck('isotropic Weyl vanishes',weyl.subs({B[1]:0,C[1]:0,B[2]:0,C[2]:0})==0)
 # Exact local auxiliary bound: sum u_i^2 <= r^2 Hi^2 implies eta=4r^2/3.
 radius2=s.Rational(40,63)*s.Rational(3,4)
 ck('old residual budget sufficient radius squared',radius2==s.Rational(10,21))
 # Energy is indefinite in allowed higher jets, so lapse constraint cannot restore old Hdot premise by assertion.
 zero('higher-jet constraint sensitivity',s.diff(EN,B[3])-2*al*(2*B[1]+C[1]))
 owners=['explorations/conditional-build/cosmology-roll-tensor-2026-12-08.md','explorations/conditional-build/lc-shear-remainder-2026-12-10.md']
 return {'id':'lc-nonlinear-shear-2026-12-11','outcome':'ESTABLISHED','scope':'Exact diagonal homogeneous leading4D metric reduction; no14D residual or nonlinear global fate','preregistration_commit':'da5634f69','basis_commit':'51fb46b9934731090c86781581ad1eb4d652828b','input_sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in owners},'residual':'rho_i=(4/3) sum_j(u_j^2) u_i','axial_residual':'8 u^3 for beta=(-2h,h,h)','sufficient_normalized_radius_squared':'10/21','constraint':'6 F A1^2-A0^2 P1^2/2-A0^4 V-F A0^2 S2-alpha W2+2alpha v.z-2alpha S2^2=0','checks':checks,'exact_assertions':len(checks),'native_14D_remainder':'UNDETERMINED','nonlinear_late_time_fate':'UNDETERMINED'}
def main():
 p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');args=p.parse_args();d=calculate()
 if args.verify:assert d==json.loads(OUT.read_text()),'certificate mismatch'
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(json.dumps({'outcome':d['outcome'],'exact_assertions':d['exact_assertions'],'verify':args.verify}))
if __name__=='__main__':main()
