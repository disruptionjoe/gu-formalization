#!/usr/bin/env python3
"""Ordered geometric/causal triage. No clock, quotient or physical rate law."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]

def run(stage):
 checks=[];result={}
 def ck(k,v):assert v,k;checks.append(k)
 if stage=='ab':
  c=s.symbols('c',positive=True);eps=s.symbols('eps',real=True)
  for n in [3,4]:
   eta=s.diag(-1,*([1]*(n-1)));hs=s.symbols('h:'+str(n*(n+1)//2));ks=s.symbols('k:'+str(n*(n+1)//2));H=s.zeros(n);K=s.zeros(n);q=0
   for i in range(n):
    for j in range(i,n):H[i,j]=H[j,i]=hs[q];K[i,j]=K[j,i]=ks[q];q+=1
   def dew(g,h,k):return s.trace(g.inv()*h*g.inv()*k)-s.trace(g.inv()*h)*s.trace(g.inv()*k)/2
   ck(f'{n} vertical dilation isometry',s.simplify(dew(c*eta,c*H,c*K)-dew(eta,H,K))==0)
   ck(f'{n} horizontal weight differs',c*eta!=eta)
   ck(f'{n} conformal null',s.simplify((s.Matrix([1,1]+[0]*(n-2)).T*c*eta*s.Matrix([1,1]+[0]*(n-2)))[0])==0)
   constraints=[]
   for i in range(1,n):
    for sg in [-1,1]:
     v=s.zeros(n,1);v[0]=1;v[i]=sg;constraints.append((v.T*H*v)[0])
   for i,j in combinations(range(1,n),2):
    v=s.zeros(n,1);v[0]=s.sqrt(2);v[i]=v[j]=1;constraints.append((v.T*H*v)[0])
   A,_=s.linear_eq_to_matrix(constraints,hs);basis=A.nullspace();ck(f'{n} cone-preserving metric tangent one dimensional',len(basis)==1)
   target=s.Matrix([eta[i,j]for i in range(n)for j in range(i,n)]);ck(f'{n} cone kernel is conformal',A*target==s.zeros(A.rows,1))
   tilt=s.zeros(n);tilt[0,1]=tilt[1,0]=1
   for sg in [-1,1]:
    v=s.zeros(n,1);v[0]=1;v[1]=sg;ck(f'{n} tilt changes null cone {sg}',s.expand((v.T*(eta+eps*tilt)*v)[0])==2*sg*eps)
   B=s.zeros(n);B[0,1]=B[1,0]=1
   ck(f'{n} actual boost metric variation zero',B.T*eta+eta*B==s.zeros(n))
   ck(f'{n} tilt not boost orbit tangent',B.T*eta+eta*B!=tilt)
   result[str(n)]={'metric_cone_kernel_dimension':1,'common_horizontal_vertical_dilation_weight':False,'metric_tilt_preserves_fixed_cone':False,'boost_metric_tangent':'zero, not h01'}
  # Owned full all19 domain, not asserted to be a nine-dimensional spectrum.
  omega,p,normal=map(s.Rational,[2,4,3]);co=s.Rational(5,3);si=s.Rational(4,3);ow=co*omega+si*p;pw=si*omega+co*p
  ck('owned boost Lorentz identity',co**2-si**2==1);ck('owned shell preserved',-ow**2+pw**2-normal**2==-omega**2+p**2-normal**2)
  ck('fixed-time CW admission changes',p**2-normal**2<36 and pw**2-normal**2>36)
  result['CW']={'before_r2':'7','after_r2':str(pw**2-normal**2),'threshold':'36','interpretation':'fixed-time domain changes; simultaneous time/frame transport covariant algebraically, native zoom transfer absent'}
 if stage=='fg':
  from positivity_defect_harness import algebra,shape_lower
  from physical_state_constraints_probe import toy_data
  eta,ds,vs=toy_data();a=algebra(eta+ds);d=a['d'];I={(j,j):a['I']for j in range(d+1)};N={j:a['inv'](a['raw'](j))for j in range(1,d)};comp,add,scale=[a[k]for k in ['comp','opadd','opscale']]
  def dagger(A):
   return {(c,r):{m:v*(-1)**(m.bit_count()*(m.bit_count()-1)//2+sum(1 for j in range(d)if m>>j&1 and a['signs'][j]<0))for m,v in z.items()}for(r,c),z in A.items()}
  G=I
  for j in [1,2]:
   ck('base square '+str(j),comp(N[j],N[j])==I)
   G=scale(add(G,comp(comp(dagger(N[j]),G),N[j])),F(1,2))
  ck('base anticommutator',not add(comp(N[1],N[2]),comp(N[2],N[1])))
  for j in [1,2]:ck('base common symmetrizer '+str(j),comp(dagger(N[j]),G)==comp(G,N[j]))
  C,_=shape_lower(a,eta,vs);L=scale(a['inv'](C),-1);ck('lower local and nonzero',bool(L));ck('auxiliary energy not conserved',bool(add(comp(dagger(L),G),comp(G,L))))
  ck('negative normal square remains',comp(N[6],N[6])==scale(I,F(-1,2)))
  result['F']={'toy_base_speed':'1','G_lower_bound':'1/4','domain':'base-only completed equation, local bounded lower/John multipliers','physical_energy':'not established','full_ambient_CW_fermion_transfer':'unbuilt'}
  k,b,t=s.symbols('k b t',positive=True);omega=s.sqrt(k*k-b*b)
  ck('stable scalar group-speed excess',s.simplify(s.diff(omega,k)**2-1-b*b/(k*k-b*b))==0)
  # Projector complement on interval [-b,b], evaluated at generic x!=0.
  z=s.symbols('z',real=True);xx=s.symbols('xx',positive=True)
  low=s.simplify(s.integrate(s.cos(z*xx),(z,-b,b))/(2*s.pi))
  ck('stable projection nonlocal kernel',s.simplify(low-s.sin(b*xx)/(s.pi*xx))==0)
  result['spectral_control']={'stable_condition':'k²>b²','projector_kernel':'delta(x)-sin(bx)/(pi x)','group_speed_squared_minus_one':'b²/(k²-b²)','ceiling':'nonlocal admission, not superluminal signalling or a native joint state domain'}
  rho=s.symbols('rho',real=True);boost=s.Matrix([[s.cosh(rho),s.sinh(rho)],[s.sinh(rho),s.cosh(rho)]]);eta2=s.diag(-1,1)
  ck('boost preserves Lorentz form',s.simplify(boost.T*eta2*boost-eta2)==s.zeros(2));ck('rapidity speed identity',s.simplify(1-s.tanh(rho)**2-1/s.cosh(rho)**2)==0)
  for npos,ntilt in [(3,2),(6,3)]:
   signs=[1]*npos+[-1]*(ntilt+1);T=set(range(npos,npos+ntilt));counts={'A1_touching_T':{'boost':0,'compact':0},'kernel_without_T':{'boost':0,'compact':0}}
   for i,j in combinations(range(len(signs)),2):
    R=s.zeros(2);R[0,1]=signs[j];R[1,0]=-signs[i];ck(f'normal pair square {npos}:{i},{j}',R*R==-signs[i]*signs[j]*s.eye(2));kind='boost'if signs[i]*signs[j]<0 else'compact';block='A1_touching_T'if i in T or j in T else'kernel_without_T';counts[block][kind]+=1
   result[f'normal_split_{npos+ntilt+1}']=counts
  result['G']={'genuine_boost_speed':'tanh(rho), absolute value <1 for finite real rho','identification_with_metric_tilts':'RULED OUT; different objects','signature_scope':'K95 normal split, algebraic counts; not a gauge classification'}
 if stage=='cd':
  R=s.symbols('R',positive=True);kappa=s.Integer(12);p=s.sqrt(2)*R;trace=R;r2=s.expand(p*p-trace*trace)
  ck('CW unbounded trace-frequency family',r2==R**2);ck('arbitrarily high strict core example',r2.subs(R,100)>kappa**2/4)
  result['C']={'family':'orthonormal p=sqrt(2)R, trace-frequency=R, r²=R², R>6','upper_gradient_bound':False,'metric_trace_equation':'not supplied by connection-only CW','amplitude':'linear admission homogeneous; no fixed derivative norm bound'}
  t,c=s.symbols('t c',positive=True);U=s.Matrix([[1,c*t],[0,1]]);M=s.Matrix([[1,0]]);J=M.T;C=s.Matrix([[0,0],[1,0]])
  val=(M*U.inv()*C*U*J)[0];ck('CTP rate countercontrol',val==-c*t);ck('diagonal normalization not current invariance',(M*U.inv()*U*J)[0]==1)
  a=s.symbols('a',positive=True);S=s.diag(a,1);ck('CTP simultaneous similarity covariance',s.simplify((M*S.inv()*(S*U*S.inv()).inv()*(S*C*S.inv())*(S*U*S.inv())*S*J)[0]-val)==0)
  tau=s.symbols('tau',positive=True);j=-t;jprime=-(tau/a)/a;ck('CTP insertion density reparametrizes',s.simplify(jprime.subs(tau,a*t)*a-j)==0)
  result['D']={'similarity':'covariant with all maps transported','reparametrization':'jprime(tprime)dtprime=j(t)dt; density not a rate invariant','active_trace':'UNDETERMINED: no joint metric-dependent U,M,J,C,domain/boundary map','countercontrol':str(val)}
 deps=['tests/program-focus/positivity_defect_harness.py','tests/program-focus/physical_state_constraints_probe.py','explorations/conditional-build/cw-fullsystem-domain-2026-11-27.md','explorations/conditional-build/fermion-instability-origin-2026-11-29.md','explorations/conditional-build/ctp-initial-dual-current-2026-12-01.md','explorations/conditional-build/source-chimeric-trace-compatibility-2026-11-13.md']
 return {'status':'PASS','stage':stage,'checks':len(checks),'check_names':checks,'results':result,'scope':'Exact triage controls, not physical clock/quotient/EP or signalling claim','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['ab','fg','cd']);p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();r=run(a.stage);out=ROOT/f'lab/process/eve-causal-{a.stage}-certificates.json'
 if a.write:out.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert json.loads(out.read_text())==r
 print(json.dumps(r))
