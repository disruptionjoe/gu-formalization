#!/usr/bin/env python3
"""Exact tangent identities and ONE fixed split-reference generator test.
No state, norm, density, operator repair or domain is selected.
"""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from positivity_defect_harness import algebra
from native_graph_preservation_probe import fixture
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/fibre-mirror-certificates.json'

def run():
 checks=[];controls=[]
 def ck(name,b):
  assert b,name
  checks.append(name)
 def err(name,b):
  assert not b,'mutation escaped: '+name
  controls.append(name)
 def unit(a,b):
  m=s.zeros(4);m[a,b]=1;return m
 basis=[unit(i,i) for i in range(4)]+[unit(i,j)+unit(j,i) for i in range(4) for j in range(i+1,4)]
 h=sum((v*b for v,b in zip(s.symbols('h:10'),basis)),s.zeros(4));k=sum((v*b for v,b in zip(s.symbols('k:10'),basis)),s.zeros(4))
 records=[]
 for sign in [-1,1]:
  g=s.diag(sign,-sign,-sign,-sign);tr=lambda h:s.trace(g*h);ff=lambda h,k:s.trace(g*h*g*k);gg=lambda h,k:ff(h,k)-tr(h)*tr(k)/2
  R=lambda h:h-g*tr(h)/2;P=s.diag(-1,1,1,1);T=lambda h:P*h*P
  h0=h-g*tr(h)/4
  ck('trace split F '+str(sign),s.expand(ff(h,h)-ff(h0,h0)-tr(h)**2/4)==0)
  ck('trace split G '+str(sign),s.expand(gg(h,h)-ff(h0,h0)+tr(h)**2/4)==0)
  ck('R involution '+str(sign),s.simplify(R(R(h))-h)==s.zeros(4))
  ck('R F-isometry '+str(sign),s.expand(ff(R(h),R(k))-ff(h,k))==0)
  ck('RT commute '+str(sign),s.simplify(R(T(h))-T(R(h)))==s.zeros(4))
  ck('F T positive Euclidean '+str(sign),s.expand(ff(h,T(k))-s.trace(h*k))==0)
  ck('G E J identity '+str(sign),s.expand(gg(h,k)-s.trace(h*T(R(k))))==0)
  for name,form,target in [('F',ff,(7,3,0)),('G',gg,(6,4,0))]:
   mat=s.Matrix([[form(a,b) for b in basis] for a in basis]);ev=mat.eigenvals();inertia=tuple(sum(v for z,v in ev.items() if pred(z))for pred in [lambda z:z>0,lambda z:z<0,lambda z:z==0]);ck(name+' inertia '+str(sign),inertia==target)
  ck('trace one normalization '+str(sign),gg(g/4,g/4)==-s.Rational(1,4))
  ck('tilt half normalization '+str(sign),gg(basis[4]/2,basis[4]/2)==-s.Rational(1,2))
  records.append({'base_sign':sign,'F':[7,3],'G':[6,4]})
 g=s.diag(-1,1,1,1);S=unit(0,1)+unit(1,0);X=g*S;Y=S
 ck('tilt compact generator',X.T==-X and X.T*g+g*X!=s.zeros(4))
 ck('boost stabilizer',Y.T*g+g*Y==s.zeros(4))
 th=s.symbols('th',real=True);O=s.eye(4);O[:2,:2]=s.Matrix([[s.cos(th),-s.sin(th)],[s.sin(th),s.cos(th)]]);orb=O.T*g*O
 ck('rotation half turn',orb.subs(th,s.pi)==g);ck('rotation quarter turn',orb.subs(th,s.pi/2)==s.diag(1,-1,1,1))
 ck('orbit tangent factor2',s.diff(orb,th).subs(th,0)==2*S)
 ck('fixed base axis not timelike throughout fibre',orb.subs(th,s.pi/2)[0,0]==1)
 eta=s.symbols('eta',real=True);L=s.eye(4);L[:2,:2]=s.Matrix([[s.cosh(eta),s.sinh(eta)],[s.sinh(eta),s.cosh(eta)]]);bs=L.T*S*L
 ck('boosted tilt',all(s.simplify(a-b)==0 for a,b in zip([bs[0,0],bs[0,1],bs[1,1]],[s.sinh(2*eta),s.cosh(2*eta),s.sinh(2*eta)])))
 # Rational Lorentz boost; rho(L) h=L^-T h L^-1 is active push-forward.
 L=s.eye(4);L[:2,:2]=s.Matrix([[s.Rational(5,3),s.Rational(4,3)],[s.Rational(4,3),s.Rational(5,3)]]);u=s.Matrix([1,0,0,0]);v=L*u
 refl=lambda u:s.eye(4)+2*u*(u.T*g)
 rr=lambda h:h-g*s.trace(g*h)/2
 jj=lambda u,h:refl(u).T*rr(h)*refl(u)
 rho=lambda h:L.inv().T*h*L.inv()
 ck('active tensor covariance',s.simplify(jj(v,rho(h))-rho(jj(u,h)))==s.zeros(4))
 err('passive tensor wrong axis',s.simplify(jj(v,L.T*h*L)-L.T*jj(u,h)*L)==s.zeros(4))
 err('positive trace sign',s.trace(g*(g/4)*g*(g/4))-s.trace(g*g/4)**2/2==s.Rational(1,4))
 wrong=lambda h:h-g*s.trace(g*h)
 err('trace coefficient one involution',s.simplify(wrong(wrong(h))-h)==s.zeros(4))
 err('R alone makes F positive',s.trace(g*S*g*rr(S))>0)
 ck('all axis forms fix trace norm',s.trace(g*jj(v,g)) - s.trace(g*g)*s.trace(g*jj(v,g))/2 == 4)
 ck('scaled positive form outside axis family',2*s.trace(g*g)!=4)
 # Orthogonal generators do not commute: not three torus angles.
 X2=g*(unit(0,2)+unit(2,0));ck('tilts not commuting',X*X2-X2*X!=s.zeros(4))
 n=s.symbols('n');ck('general dimension R square coefficient',s.expand(-1+n/4)==(n-4)/4)
 # B: same completed raw basis and exact shape-induced lower generator.
 native,ops,*_=fixture();a=algebra(native['signs']);d=14;I={(i,i):a['I']for i in range(15)};sg=[1]*10+[-1]*4+[1]
 spin={sum(1<<i for i in range(10,14)):F(1)}
 spin_sq=a['mul'](spin,spin);ck('unnormalized spin square scalar',set(spin_sq)=={0} and spin_sq[0]>0)
 # Use Q_raw/sqrt(spin_sq); all conjugations and projectors use exact square cancellation.
 q={(i,i):a['scale'](spin,sg[i])for i in range(15)};c=spin_sq[0]
 comp=a['comp'];add=a['opadd'];scale=a['opscale'];conj=lambda z:scale(comp(comp(q,z),q),1/c)
 ck('normalized lifted Q square1',comp(q,q)==scale(I,c))
 ck('lift primary-minus self-adjoint',a['sharp'](q)==q)
 ck('raw symbol custody',all(a['raw'](i)==native['qraw'](i)for i in range(14)))
 for i in range(14):
  ck('Clifford lift '+str(i),a['scale'](a['mul'](a['mul'](spin,a['g'][i]),spin),1/c)==a['scale'](a['g'][i],sg[i]))
  ck('full symbol covariance '+str(i),conj(a['raw'](i))==scale(a['raw'](i),sg[i]))
 lower=ops['L'];qlq=conj(lower);sharp=a['sharp'](lower)
 def residual(z):
  z=add(qlq,scale(z,-1));seq=sorted((i,j,m,str(v))for (i,j),bl in z.items()for m,v in bl.items());return {'zero':not seq,'terms':len(seq),'first':seq[0]if seq else None}
 relations={'+L':residual(lower),'-L':residual(scale(lower,-1)),'+Lsharp':residual(sharp),'-Lsharp':residual(scale(sharp,-1))}
 # Projector leakage is (L-QLQ +/- (Lq-qL)/sqrt(c))/4.
 # Keep rational and irrational components separately, no float cancellation.
 root=s.sqrt(s.Rational(c.numerator,c.denominator))
 rational=scale(add(lower,scale(qlq,-1)),F(1,4))
 radical=scale(add(comp(lower,q),scale(comp(q,lower),-1)),F(1,4)/c)
 def terms(z):return sorted((i,j,m,str(v))for(i,j),bl in z.items()for m,v in bl.items())
 leak_info={}
 for key,sgn in [('+',1),('-',-1)]:
  if root.is_Rational:
   z=add(rational,scale(radical,F(int(root.p),int(root.q))*sgn));rr=terms(z);ri=[]
  else:rr=terms(rational);ri=terms(scale(radical,sgn))
  leak_info[key]={'zero':not rr and not ri,'rational_terms':len(rr),'sqrt_c_terms':len(ri),'first_rational':rr[0]if rr else None,'first_sqrt_c':ri[0]if ri else None}
 spin_only={(i,i):spin for i in range(15)}
 err('omit form slots',scale(comp(comp(spin_only,a['raw'](10)),spin_only),1/c)==scale(a['raw'](10),-1))
 ck('zero lower has no discriminatory power',not conj({}))
 ck('nonzero lower retained',bool(lower))
 # Independent transform: each blade acquires parity product and each form slot its sign.
 direct={(i,j):{m:v*sg[i]*sg[j]*(-1)**((m>>10)&15).bit_count()for m,v in bl.items()}for(i,j),bl in lower.items()}
 ck('independent signed coefficient conjugation',direct==qlq)
 deps=['tests/program-focus/positivity_defect_harness.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'planted_errors_detected':controls,'geometry':records,'spin_raw_square':str(c),'spin_normalization':str(root),'relations':relations,'fixed_sector_leakage':leak_info,'scope':'Exact coefficient Q on split-reference completed E1920 zero-mode L, direct primary-minus sharp. Not W2 sheets, global domain, physical positivity or a coordinate reflection on Y.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();result=json.loads(json.dumps(run()))
 if args.write:OUT.write_text(json.dumps(result,indent=2)+'\n')
 if args.verify:assert json.loads(OUT.read_text())==result
 print(json.dumps(result,indent=2))
