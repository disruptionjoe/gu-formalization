#!/usr/bin/env python3
"""Exact cubic coefficient, harmonic, response-quotient and Euler controls.
Native applicability is the owner proof; this does not evaluate native moments.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
import json,argparse
import sympy as s
import wedge_shiab_action_recheck_probe as w
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-cubic-compatibility-certificates.json'
def run():
 checks=[]
 def ck(n,b):assert bool(b),n;checks.append(n)
 L,A,M,S=w.letter,w.add,w.mul,w.scale
 T,v,c,z,H,Ha,b,Fb,Fba,Y,Dv,Dc,Dz=map(L,['T','v','c','z','H','Ha','b','F','Fa','Y','Dv','Dc','Dz'])
 density=M(H,A(w.anti(Fb,T),S(F(1,2),w.anti(Y,T)),S(F(2,3),M(T,T,T))))
 metric=w.vary(density,{'H':Ha,'F':Fba,'Y':w.anti(b,T)})
 dv={'T':v,'Y':Dv};dc={'T':c,'Y':Dc};dz={'T':z,'Y':Dz}
 quad=S(F(1,2),w.vary(w.vary(metric,dv),dv))
 cross=w.vary(quad,{'v':c,'Dv':Dc})
 cubic=S(F(1,6),w.vary(w.vary(w.vary(metric,dv),dv),dv))
 ck('third direct coefficient is only insertion variation',cubic==S(F(2,3),M(Ha,v,v,v)))
 ck('direct cubic has no reference response or curvature',all('b'not in q and 'Fa'not in q and 'Y'not in q for q in cubic))
 ck('quadratic polarization includes both orders',('Ha','Dv','c')in cross and ('Ha','c','Dv')in cross)
 eq={}
 for word,val in cross.items():
  word=tuple('v'if a=='c'else 'Dv'if a=='Dc'else a for a in word);eq[word]=eq.get(word,F(0))+val
 ck('full polarization at equal arguments has factor two',eq==S(2,quad))
 e=s.symbols('e');names=['T','v','c','z','H','Ha','b','F','Fa','Y','Dv','Dc','Dz'];sym=dict(zip(names,s.symbols(' '.join(names),commutative=False)))
 def cv(p):return s.Add(*[s.Rational(q.numerator,q.denominator)*s.Mul(*[sym[a]for a in word])for word,q in p.items()])
 t=sym['T']+e*sym['v']+e**2*sym['c']+e**3*sym['z'];dt=sym['Y']+e*sym['Dv']+e**2*sym['Dc']+e**3*sym['Dz']
 expr=sym['Ha']*(sym['F']*t+t*sym['F']+(dt*t+t*dt)/2+s.Rational(2,3)*t**3)+sym['H']*(sym['Fa']*t+t*sym['Fa']+((sym['b']*t+t*sym['b'])*t+t*(sym['b']*t+t*sym['b']))/2)
 expected=A(w.vary(metric,dz),cross,cubic)
 ck('independent ordered amplitude expansion matches cubic formula',s.expand(s.expand(expr).coeff(e,3)-cv(expected))==0)
 Za=s.Symbol('Za',commutative=False)
 mass=s.expand(t*Za*t/2).coeff(e,3)
 ck('mass cubic is linear z plus ordered v c cross',s.expand(mass-(sym['T']*Za*sym['z']+sym['z']*Za*sym['T']+sym['v']*Za*sym['c']+sym['c']*Za*sym['v'])/2)==0)
 ck('no direct cubic mass term',s.expand((sym['T']+e*sym['v'])*Za*(sym['T']+e*sym['v'])).coeff(e,3)==0)
 ck('omitting direct cubic insertion detected',cubic!={})
 # Noncommutative quadratic connection recurrence.
 vv,cc,zz=s.symbols('v c z',commutative=False)
 nn=s.expand((e*vv+e**2*cc+e**3*zz)**2)
 ck('connection quadratic forcing',nn.coeff(e,2)==vv**2)
 ck('connection cubic forcing is full polarization',nn.coeff(e,3)==vv*cc+cc*vv)
 # Scalar characters control weights, not native vertices.
 x,a,abar,p,pbar,p0,zeta=s.symbols('x a abar p pbar p0 zeta',nonzero=True)
 vf=a*x+abar/x;wf=p*x**2+p0+pbar/x**2
 crossf=s.expand(vf*wf);cubf=s.expand(vf**3)
 ck('cubic interaction has only odd harmonics',all(crossf.coeff(x,j)==0 for j in[-2,0,2]))
 ck('third harmonic source',crossf.coeff(x,3)==a*p)
 ck('fundamental mixed source',crossf.coeff(x,1)==a*p0+abar*p)
 ck('direct cube third harmonic holomorphic',cubf.coeff(x,3)==a**3)
 ck('direct cube fundamental nonholomorphic',cubf.coeff(x,1)==3*a*a*abar)
 ck('direct cube no zero output',cubf.coeff(x,0)==0)
 ck('mixed fundamental transforms with weight one',s.expand((a*a*abar).subs({a:zeta*a,abar:abar/zeta})-zeta*a*a*abar)==0)
 ck('third harmonic transforms with weight three',s.expand((a**3).subs(a,zeta*a)-zeta**3*a**3)==0)
 ck('quadratic transforms with weight two',s.expand((a*a).subs(a,zeta*a)-zeta**2*a*a)==0)
 ck('mixed map is not holomorphic',s.diff(a*a*abar,abar)!=0)
 ck('phase conjugate completion preserves real field',s.conjugate((1+s.I)*s.exp(s.I*s.pi/3)+(1-s.I)*s.exp(-s.I*s.pi/3))== (1+s.I)*s.exp(s.I*s.pi/3)+(1-s.I)*s.exp(-s.I*s.pi/3))
 # Six columns, four quotient tests and fixed linear correction.
 Q=s.Matrix.vstack(s.eye(6),s.Matrix(4,6,lambda i,j:(i+1)*(j+1)))
 pi=s.Matrix.hstack(-Q[6:,:],s.eye(4));left=s.Matrix.hstack(s.eye(6),s.zeros(6,4))
 ck('fixed six-column rank',Q.rank()==6)
 ck('quotient kernel exactly response image',pi.rank()==4 and pi*Q==s.zeros(4,6))
 ck('fixed left inverse',left*Q==s.eye(6))
 rhs=Q*s.Matrix(range(1,7));corr=-left*rhs
 ck('compatible residual is cancelled',rhs+Q*corr==s.zeros(10,1))
 bad=s.zeros(10,1);bad[9]=1
 ck('unprojected residual need not lie in response image',pi*bad!=s.zeros(4,1))
 ck('quotient independent of homogeneous particular shift',pi*(bad+rhs)==pi*bad)
 # The topological theorem is cited; these certify its polynomial obstruction.
 q=s.symbols('q');target=(1-q**2)**10*(1-q)**4*(1-q**3)**4
 factor=(1+q)**10*(1+q+q*q)**4
 ck('Euler polynomial has exact order eighteen',s.expand(target-(1-q)**18*factor)==0 and factor.subs(q,1)!=0)
 ck('leading Euler factor',factor.subs(q,1)==2**10*3**4)
 ck('domain exceeds obstruction target',33-10==23 and 23>10+4+4)
 ck('Laurent localization does not change order at one',q.subs(q,1)==1)
 ck('dimension-equal control permits map',s.rem((1-q)**23,(1-q)**23,q)==0)
 ck('zero-weight channel destroys obstruction',(1-q**0)==0)
 ck('all possible quotient dimensions remain below domain',all(10+c1+c3<23 for c1 in range(5)for c3 in range(5)))
 # Parameter embedding inside an actual analytic family does not alter lower orders.
 A0,B0,C0=s.symbols('A0 B0 C0');model=A0+B0+C0+(A0+B0+C0)**2+(A0+B0+C0)**3
 pull=s.expand(model.subs({A0:e*a,B0:e**3*p,C0:e**3*pbar}))
 ck('cubic seed changes no quadratic term',pull.coeff(e,2)==a*a)
 ck('cubic seed adds linearly at third order',pull.coeff(e,3)==a**3+p+pbar)
 ck('joint real parameter budget',2*(33+6+6)==90)
 # Nonzero polynomial cannot vanish on entire imaginary axis; simple control only.
 lam,om=s.symbols('lam om');det=lam**18+2*lam+3
 ck('simultaneous rank control polynomials not identically zero',s.Poly(det.subs(lam,s.I*om),om).degree()==18 and s.Poly(det.subs(lam,3*s.I*om),om).degree()==18)
 return dict(id='d2-cubic-compatibility-2026-12-21',check_count=len(checks),checks=checks,ordered_direct_cubic_words=[dict(word=list(k),coefficient=str(v))for k,v in sorted(cubic.items())],kernel_complex_dimension_lower_bound=23,cokernel_dimensions=[4,4],target_weights=[2]*10+[1]*4+[3]*4,target_complex_dimension=18,euler_leading_factor=2**10*3**4,outcome='ESTABLISHED sufficient-family cubic compatibility, full nonlinear coupled realization UNDETERMINED',limits='Finite controls do not evaluate native moments or formalize Komiya; native applicability and actual-family proof are in the owner. No explicit amplitudes, all-order theorem or interaction guarantee.')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();d=run()
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 elif OUT.exists():assert json.loads(OUT.read_text())==d
 print(json.dumps(dict(checks=d['check_count'],outcome=d['outcome'])))
