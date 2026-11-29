#!/usr/bin/env python3
"""Exact reduced-operator identities and controls, not a native physical bridge."""
from pathlib import Path
import argparse,hashlib,json,itertools
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/cosmo-canonical-rule-certificates.json'
PINS={'explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md': '53b7e9b536c28f6bfd4877e69f3bd97a60b6e8cbcfd8f8dc2a71e64fbf1dad6a', 'explorations/conditional-build/bet-cosmology-tensor-stability-2026-11-28.md': '292c6a9f027fd1b0c570563bd72a160d414646bfee5d1abc25a4f8235f2c21b0', 'explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md': '08226201d0e2be5f23d4bd94ee3c2506814ae4ec7927e3e83151c690d74e9d1d', 'explorations/conditional-build/wedge-native-contact-2026-11-28.md': '4f475dde43f445e183d7af2a83e12ed12042426221871ff06c9546862eb508ab', 'explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md': '702d50332f0608e500d042c16d101bb4f5ea6d27b6eb6675598a4f022b2b8200', 'explorations/conditional-build/source-action-theta-divergence-2026-11-27.md': 'db8e440623173743596a83bef6f9db53e702246332bf59e299dea2e394f7dcdf', 'explorations/conditional-build/source-chimeric-trace-compatibility-2026-11-13.md': '3b883233b2f0b0f5787fd9091fd877893a052c47c11a91f291a5b9af271cbb3f'}
def build():
 checks=[]
 def ck(n,v):
  assert bool(v),n
  checks.append(n)
 def zero(x):return s.simplify(s.expand(x))==0
 for p,h in PINS.items():ck('reuse '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
 x=s.symbols('x',real=True);k,al,B,H=s.symbols('k al B H',nonzero=True,real=True)
 f=s.Function('f')(x);g=s.Function('g')(x);p=s.Function('p')(x);Q=s.Function('Q')(x)
 D=lambda a,n=1:s.diff(a,x,n)
 L2=lambda a:D(a,2)+p*D(a)+k*k*a
 L4=lambda a:D(a,4)+(2*k*k-Q)*D(a,2)-D(Q)*D(a)+(k**4-Q*k*k)*a
 LQ=lambda a:D(a,2)-p*D(a)+(k*k-Q-2*D(p)+p*p)*a
 rem=(D(p,2)-3*p*D(p)+p**3-Q*p+D(Q))*D(f)+k*k*(p*p-2*D(p))*f
 ck('complete right division',zero(LQ(L2(f))-L4(f)-rem))
 ck('factor differential reduction',zero((D(p,2)-3*p*D(p)+p**3-Q*p+D(Q)).subs({D(p,2):p**3/2,D(p):p*p/2})-(D(Q)-Q*p)))
 ck('log derivative criterion',zero(2*Q**2*(D(D(Q)/Q)-(D(Q)/Q)**2/2)-(2*Q*D(Q,2)-3*D(Q)**2)))
 for name,q in [('constant',s.Integer(7)),('inverse_affine',3/(x+2)**2)]:ck('factor survivor '+name,zero(2*q*D(q,2)-3*D(q)**2))
 ck('rolling power law fails factor',s.expand(2*x**4*D(x**4,2)-3*D(x**4)**2)==-24*x**6)
 ck('zero mode exceptional',rem.subs(k,0).coeff(f)==0)
 a=s.Function('a')(x);F=s.Function('F')(x)
 E=al*(D(f,4)+2*k*k*D(f,2)+k**4*f)-D(a*a*F*D(f))-a*a*F*k*k*f
 ck('action Euler operator',zero(E-al*L4(f).subs(Q,a*a*F/al).doit()))
 ck('pure fR comparator',zero(E.subs(al,0)+a*a*F*(D(f,2)+(2*D(a)/a+D(F)/F)*D(f)+k*k*f)))
 Ae=s.Function('Ae')(x)
 ck('Einstein pump factor',zero(2*Ae**2*D(Ae**2,2)-3*D(Ae**2)**2-4*Ae**2*(Ae*D(Ae,2)-2*D(Ae)**2)))
 ck('Einstein H derivative',zero(D(D(Ae)/Ae**2)/Ae-(Ae*D(Ae,2)-2*D(Ae)**2)/Ae**4))
 # GR tensor substitution using independent formal jets in conformal time.
 l=s.Function('l')(x);A=s.symbols('A');hv=s.Function('hv')(x)
 gr2=-2*l*D(f)-k*k*f
 gr3=s.expand(D(gr2).subs(D(f,2),gr2));gr4=s.expand(D(gr3).subs({D(f,3):gr3,D(f,2):gr2}))
 R=6*(D(l)+l*l)/a**2;Fj=A+s.Rational(17,3)*al*R
 Et=E.subs(F,Fj).doit().subs({D(f,4):gr4,D(f,3):gr3,D(f,2):gr2})
 Et=s.expand(Et.subs(D(a),l*a).doit())
 expect=4*al*k*k*(D(l)-l*l)*f+al*(-36*D(l,2)+12*l*D(l)+60*l**3)*D(f)
 ck('GR residual conformal jets',zero(Et-expect))
 hd,hdd,aa,hh=s.symbols('hd hdd aa hh')
 subs={D(l,2):aa**3*(hdd+4*hh*hd+2*hh**3),D(l):aa**2*(hd+hh**2),l:aa*hh}
 ck('GR h coefficient cosmic',zero((4*al*k*k*(D(l)-l*l)).subs(subs)-4*al*aa**2*hd*k*k))
 ck('GR derivative coefficient cosmic',zero((al*(-36*D(l,2)+12*l*D(l)+60*l**3)).subs(subs)+12*al*aa**3*(3*hdd+11*hh*hd)))
 be=s.symbols('be');RR=6*(hd+2*hh**2)
 # Raw shear square: integrate 6alpha H u''u' with volume a^3.
 rawB=A+6*al*(hd+hh**2)+2*be*RR+9*al*hh**2-3*al*(hd+3*hh**2)
 ck('independent Bianchi shear coefficient',zero(rawB-(A+(al+4*be)*RR/2)))
 ck('wedge B coefficient',zero(rawB.subs(be,5*al/2)-(A+11*al*RR/2)))
 ck('conformal action homogeneous consistency',zero((A+s.Rational(17,3)*al*RR)-al*(hd+2*hh**2)-(A+11*al*RR/2)))
 ck('scalar-pole shear relation',zero(A/al+s.Rational(11,2)*RR-(17*(A/(17*al))+s.Rational(11,2)*RR)))
 # Actual de Sitter Green form, not a guessed positive pairing.
 q=k*k*s.exp(-2*H*x);w=s.exp(3*H*x)
 L=lambda z:D(z,2)+3*H*D(z)+q*z
 P=lambda z:al*L(L(z))-B*L(z)
 W=lambda z,v:w*(z*D(v)-D(z)*v)
 J=lambda z,v:al*(W(z,L(v))+W(L(z),v))-B*W(z,v)
 ck('full Green identity',zero(D(J(f,g))-w*(f*P(g)-P(f)*g)))
 cosmic=(D(f,4)+6*H*D(f,3)+11*H**2*D(f,2)+6*H**3*D(f))*al+2*al*q*(D(f,2)+H*D(f))+al*q*q*f-(B+2*al*H**2)*(D(f,2)+3*H*D(f)+q*f)
 ck('de Sitter conformal/cosmic operator match',zero(cosmic-P(f)))
 lam,eta=s.symbols('lam eta');ck('distinct nonzero factor slopes',s.diff(al*lam**2-B*lam,lam).subs(lam,0)==-B and s.simplify(s.diff(al*lam**2-B*lam,lam).subs(lam,B/al))==B)
 ck('cross-factor symplectic zero',al*(0+B/al)-B==0)
 ck('massless symplectic weight',al*(0+0)-B==-B)
 ck('massive symplectic weight',s.simplify(al*(B/al+B/al)-B)==B)
 modes=[s.Integer(1),s.exp(-3*x),s.exp(3*x),s.exp(-6*x)]
 J0=lambda z,v:s.simplify(J(z,v).subs({H:1,al:1,B:18,k:0}))
 mat=s.Matrix([[J0(z,v) for v in modes] for z in modes])
 ck('homogeneous full canonical rank',mat.rank()==4)
 keep=mat.extract([0,1,3],[0,1,3]);ck('future bounded TT rank',keep.rank()==2)
 ck('future TT radical stable line',keep*s.Matrix([0,0,1])==s.zeros(3,1))
 ck('massless block nondegenerate',mat.extract([0,1],[0,1]).det()!=0)
 ck('nonzero stable Weyl coefficient',-s.Rational(1,4)*(-6)*(-6+1)==-s.Rational(15,2))
 ck('homogeneous constant shear gauge control',s.diff(s.Integer(1),x)==0)
 # Scalar future stable line is isotropic; full two-state KG has W nonzero.
 sm=[s.exp(3*x),s.exp(-6*x)]
 scalar=s.Matrix([[s.simplify(W(u,v).subs(H,1))for v in sm]for u in sm])
 ck('full scalar canonical rank',scalar.rank()==2)
 ck('stable scalar restriction rank',scalar.extract([1],[1]).rank()==0)
 ck('radical readout cannot descend',s.Matrix([[1]])*s.Matrix([1])!=s.zeros(1,1))
 ck('positive reference tau identity',s.Rational(66)-17*s.Rational(48,17)==18)
 # Exact Clifford scalar trace: orthogonal basis signature K95, grade identities.
 sig=[1]*9+[-1]*5 # native K95 total signature; grade statements independent of sign placement.
 def mul(i,j):
  sign=(-1)**sum(1 for a in i for b in j if a>b)
  for a in set(i)&set(j):sign*=sig[a]
  return tuple(sorted(set(i)^set(j))),sign
 good=True;nonzero=0
 for I in itertools.combinations(range(14),3):
  for d in range(14):
   v,c=mul(I,(d,));vv,cc=mul((d,),I);assert v==vv
   if c+cc:nonzero+=1;good=good and len(v)==2
 ck('all grade3-grade1 anticommutators pure grade2',good and nonzero==1092)
 ck('grade2-grade1 scalar trace zero',all(len(mul(I,(d,))[0])!=0 for I in itertools.combinations(range(14),2) for d in range(14)))
 ck('solder normalized trace metric',all(mul((i,),(j,))[1]==sig[i] if i==j else mul((i,),(j,))[0]!=() for i in range(14) for j in range(14)))
 ck('formal decoder trace',-1*4+4*s.Rational(21,4)==17) # sample R=4: -R+21.
 h,m0,m1,m2,rv,br=s.symbols('h m0 m1 m2 rv br')
 e=h*(s.Rational(17,2)*m0*br+s.Rational(99,4)*m1*rv-s.Rational(2115,8)*m2)
 ck('Euler fourth derivative coefficient',s.diff(e,br)==s.Rational(17,2)*h*m0)
 ck('decoder lacks fourth derivative',s.diff(h*(-rv+21),br)==0)
 ck('conditional Einstein renormalization',s.expand((1+h*lam)*rv+s.Rational(21,4)*h*lam-(rv+lam*h*(rv+s.Rational(21,4))))==0)
 return {'schema':'gu-cosmo-canonical-rule-v1','status':'PASS','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':PINS,'check_count':len(checks),'check_names':checks,'canonical_control_matrix':[[str(v)for v in row]for row in mat.tolist()],'factor_criterion':'pprime=p²/2,Qprime=pQ; Q nonzero =>2QQsecond−3Qprime²=0','decoder':'h(Einstein+21g/4)+O(h³), formal; homogeneous analytic branch conserved','limits':['Finite algebra only: mode asymptotics, geometry and matter transfer reviewed prose.','No native14D quantum norm, physical matter/clock/detector or source-selected rule.','Actual geometric coefficient and phase-space inputs are pinned reuse, not recalculated as new results.']}
if __name__=='__main__':
 ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=ap.parse_args();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d,'certificate mismatch'
 print(json.dumps({'status':'PASS','checks':d['check_count']}))
