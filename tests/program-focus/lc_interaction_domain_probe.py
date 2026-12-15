#!/usr/bin/env python3
"""Fixed quartic comparator: exact Fourier and canonical identities.
Infinite-dimensional local flow is proved in the accompanying owner, not sampled.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import sympy as s
import json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lc-interaction-domain-certificates.json';PRE=ROOT/'lab/process/lc-interaction-domain-preregistration-2026-12-14.json'
def mul(a,b):
 out=defaultdict(F)
 for (k,l),v in a.items():
  for (m,n),w in b.items():out[k+m,l+n]+=v*w
 return {k:v for k,v in out.items() if v}
def admit(a):return a[0]**2>a[1]**2
def run():
 checks=[];plants=[]
 def ck(n,b):assert b,n;checks.append(n)
 def bad(n,b):assert not b,n;plants.append(n)
 q={(2,1):F(1,2),(-2,-1):F(1,2),(3,-2):F(1,2),(-3,2):F(1,2)};q2=mul(q,q);q3=mul(q2,q);q4=mul(q3,q);pq3={m:v for m,v in q3.items() if admit(m)};leak={m:v for m,v in q3.items() if not admit(m)}
 ck('input strict cone',all(admit(m)for m in q));ck('real Fourier data',all(q.get((-k,-l))==v for(k,l),v in q.items()))
 ck('excluded cubic coefficient',q3[1,4]==F(3,8) and not admit((1,4)))
 ck('excluded acceleration coefficient',-q3[1,4]==F(-3,8));ck('cosine acceleration coefficient',-2*q3[1,4]==F(-3,4))
 ck('nonzero projected modification',bool(leak));ck('projected force stays cone',all(admit(m)for m in pq3))
 ck('discarded force orthogonal to admitted velocity',mul(q,leak).get((0,0),F(0))==0)
 ck('normalized quartic integral',q4[0,0]==F(9,4));ck('endpoint primitive rate',q4[0,0]/4==F(9,16))
 alpha=s.symbols('alpha',real=True)
 ck('radial derivative endpoint rate',s.diff(s.Rational(q4[0,0].numerator,q4[0,0].denominator)*alpha**4/4,alpha).subs(alpha,1)==s.Rational(9,4))
 ck('discarded force not pointwise zero',sum(leak.values())!=0)
 bad('unmodified cone preserved',not leak);bad('projected and local same equation',pq3==q3)
 # Independent symbolic Fourier coefficient via Laurent monomials.
 X,Z=s.symbols('X Z',nonzero=True);Q=(X**2*Z+X**-2*Z**-1+X**3*Z**-2+X**-3*Z**2)/2
 ck('independent Laurent convolution',s.expand(Q**3).coeff(X,1).coeff(Z,4)==s.Rational(3,8))
 # Any quadratic K and homogeneous degree4 potential have same canonical identity.
 a,b,p,h=s.symbols('a b p h',real=True);qs=s.Matrix([a,b]);ps=s.Matrix([p,h]);w1,w2=s.symbols('w1 w2',positive=True);V=(a**4+6*a*a*b*b+b**4)/4;H=(p*p+h*h+w1*a*a+w2*b*b)/2+V
 z=s.Matrix([a,b,p,h]);grad=s.Matrix([s.diff(H,v)for v in z]);J=s.zeros(4);J[:2,2:]=s.eye(2);J[2:,:2]=-s.eye(2);flow=J*grad;theta=s.Matrix([p/2,h/2,-a/2,-b/2]);primitive=(theta.T*flow)[0]-H
 ck('Euler quartic identity',s.expand((qs.T*s.Matrix([s.diff(V,v)for v in qs]))[0]-4*V)==0)
 ck('on-shell symmetric action rate',s.expand(primitive-V)==0)
 lie=theta.jacobian(z)*flow+flow.jacobian(z).T*theta
 ck('Lie derivative theta is dV',all(s.expand(v)==0 for v in lie-s.Matrix([s.diff(V,v)for v in z])))
 ck('Hamiltonian conservation',s.expand((grad.T*flow)[0])==0)
 ck('linearized flow symplectic',flow.jacobian(z).T*J+J*flow.jacobian(z)==s.zeros(4))
 bad('nonlinear graph preserves theta',lie==s.zeros(4,1))
 # Degree2 has zero primitive; this is why the old free endpoint law worked.
 H0=H-V;flow0=J*s.Matrix([s.diff(H0,v)for v in z]);ck('free symmetric potential control',s.expand((theta.T*flow0)[0]-H0)==0)
 bad('wrong quartic factor',(q4[0,0]/2)==F(9,16))
 # Smooth projected local-current balance: div j = u_t*(u^3-Pu^3).
 ut,ux,uz,utt,uxx,uzz,utx,utz,u,projected=s.symbols('ut ux uz utt uxx uzz utx utz u projected')
 div=ut*utt+ux*utx-uz*utz+u**3*ut-(utx*ux+ut*uxx)+(utz*uz+ut*uzz)
 ck('local current residual',s.expand(div.subs(utt,uxx-uzz-projected)-ut*(u**3-projected))==0)
 deps=['explorations/conditional-build/lc-field-witness-2026-12-14.md','lab/process/lc-field-witness-certificates.json','tests/program-focus/lc_field_witness_probe.py']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'plants_detected':plants,'excluded_mode':[1,4],'excluded_acceleration_Fourier':'-3/8','excluded_acceleration_cosine':'-3/4','quartic_integral_normalized':'9/4','endpoint_primitive_initial_rate':'9/16','discarded_force_at_origin':str(sum(leak.values())),'excluded_modes':[[*m,str(v)]for m,v in sorted(leak.items())],'scope':'SPECULATIVE quartic scalar comparator; exact initial tangency and canonical identities, not full native state or infinite-dimensional quantum construction','preregistration_sha256':hashlib.sha256(PRE.read_bytes()).hexdigest(),'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d,indent=2))
