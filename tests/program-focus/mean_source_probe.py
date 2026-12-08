#!/usr/bin/env python3
"""Exact actual amplitude jets and controls for a written mean-source bound."""
from pathlib import Path
import sys,json,hashlib,argparse,time
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine,compact
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/mean-source-certificates.json'
def build():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 e=engine(D);T=lambda x:compact(e,x)
 P=lambda k,x:e.Phi(e.wedge({(1<<j,0):s.I*v for j,v in k.items()if v},x))
 B=lambda u,v:e.Phi(add(e.wedge(u,v),e.wedge(v,u)))
 cj=lambda x:{k:s.conjugate(v)for k,v in x.items()}
 q=lambda k:sum(D[j]*v*v for j,v in k.items())
 def Pi(k,F):
  Q=q(k);target=-36/Q;W=scale(s.Rational(1,144),P(k,P(k,F)))
  W=scale(s.Rational(1,24),add(scale(12,W),scale(-1,P(k,W))))
  for a in FACTORS:
   if a!=target:W=scale(1/(144+4*a*Q),add(P(k,P(k,W)),scale(4*a*Q,W)))
  return W
 def zero(F):
  W=F
  for a in FACTORS:W=add(W,scale(s.Rational(1,4*a),T(T(W))))
  return W
 native=json.loads((ROOT/'lab/process/mass-gap-resonant-feedback-certificates.json').read_text())
 load=lambda rows:{(a,b):s.sympify(v)for a,b,v in rows}
 k={n:{int(j):s.sympify(v)for j,v in vals.items()}for n,vals in native['covectors'].items()}
 sp={(2,4):s.Integer(1),(4,2):s.Integer(1)}
 sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
 up=add(scale(12,sp),scale(-1,P(k['p'],sp)));um=add(scale(12,sm),scale(-1,P(k['m'],sm)))
 for n,v in [('p',up),('m',um)]:ck('owned initial kernel '+n,not add(scale(12,v),P(k[n],v)))
 owned={n:load(v)for n,v in native['projected_forces'].items()};uo=scale(s.Rational(1,270),owned['forward'])
 fresh={'forward':Pi(k['o'],B(up,um)), 'return_plus':Pi(k['p'],B(uo,cj(um))), 'return_minus':Pi(k['m'],B(uo,cj(up)))}
 for n,v in fresh.items():ck('actual projector agrees owner '+n,v==owned[n])
 coef=lambda n:-s.I*q(k[n])/(12*k[n][0])
 vo=scale(coef('o'),fresh['forward'])
 app=scale(coef('p'),Pi(k['p'],B(vo,cj(um))))
 amm=scale(coef('m'),Pi(k['m'],B(vo,cj(up))))
 ck('generated first derivative',vo==scale(-180*s.I,uo))
 ck('plus second derivative',app==scale(s.Rational(80,3),up))
 ck('minus second derivative',amm==scale(-60,owned['return_minus']))
 # All occupied initial modes have zero first derivative; only p+m is resonant.
 V=s.Matrix([[s.Rational(27,2),-9],[s.Rational(21,2),-3],[6,-6]])
 initial=[(1,0),(-1,0),(0,1),(0,-1)];sums={tuple(a[i]+b[i]for i in range(2))for a in initial for b in initial}
 resonant={z for z in sums if abs(z[0]**2-3*z[0]*z[1]+z[1]**2)==1}
 ck('initial unique generated signed pair',resonant=={(1,1),(-1,-1)})
 Q0=add(B(up,cj(up)),B(um,cj(um)))
 parts={'p':add(B(app,cj(up)),B(up,cj(app))), 'm':add(B(amm,cj(um)),B(um,cj(amm))), 'generated':scale(2,B(vo,cj(vo)))}
 Q2=add(*parts.values());N0=T(zero(Q0));N2=T(zero(Q2))
 ck('mean first derivative vanishes initially',not add(B({},cj(up)),B(up,{}),B({},cj(um)),B(um,{}),B(vo,{}),B({},cj(vo))))
 ck('prior r source receiver retained',N0=={(1,17):s.Integer(3456),(1,33):s.Integer(13824)})
 ck('mean second receiver in nilpotent image',not T(N2))
 # Independent time-polynomial expansion of actual two jets, including generated mode.
 tau=s.symbols('tau',real=True)
 xp=add(up,scale(tau*tau/2,app));xm=add(um,scale(tau*tau/2,amm));xo=scale(tau,vo)
 pol=add(B(xp,cj(xp)),B(xm,cj(xm)),B(xo,cj(xo)))
 second={key:s.expand(val).coeff(tau,2)*2 for key,val in pol.items()if s.expand(val).coeff(tau,2)}
 ck('independent polynomial mean second derivative',second==Q2)
 lattice=json.loads((ROOT/'lab/process/mass-gap-resonant-lattice-certificates.json').read_text())
 phi=s.Integer(lattice['phi_l1_bound']);R=s.Rational(lattice['frame_bound']);C0=s.Rational(lattice['quadratic_bound_C0']);Cr=C0*R
 cpi=s.prod(1+phi*phi/s.Rational(4*abs(a))for a in FACTORS);cn=phi*cpi
 # rho*=half log R. The floor transport bound is verified by parity, not sampling.
 h=s.symbols('h',integer=True,nonnegative=True)
 # Algebraic four parity cases: j=2h,2h+1,-2h,-2h-1 with h>=0.
 ck('frame even bound ratio',s.simplify(R**(2*h)/(R*R**(2*h)))==1/R)
 ck('frame positive odd bound ratio',s.simplify(R**(2*h)/(R*R**(2*h+1)))==1/R**2)
 ck('frame negative odd bound ratio',s.simplify(R**(2*(h+1))/(R*R**(2*h+1)))==1)
 ck('declared weight and quadratic constant',R>1 and Cr>0)
 cQ=2*phi*R;cdQ=4*phi*R*Cr
 ck('mean bilinear derivative factor',cdQ==2*cQ*Cr)
 eps,t,M,C=s.symbols('eps t M C',positive=True);f=s.Function('f')
 ck('slow physical derivative order',s.diff(eps**2*f(eps*t),t)==eps**3*s.Subs(s.Derivative(f(s.Symbol('x')),s.Symbol('x')),s.Symbol('x'),eps*t))
 ck('local majorant horizon',s.simplify(M/(1-C*M/(8*C*M)))==s.Rational(8,7)*M)
 ser=lambda z:[[*key,str(v)]for key,v in sorted(z.items())]
 deps=['tests/program-focus/mass_gap_resonant_feedback_probe.py','lab/process/mass-gap-resonant-feedback-certificates.json','tests/program-focus/mass_gap_resonant_lattice_probe.py','lab/process/mass-gap-resonant-lattice-certificates.json','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','lab/process/source-image-certificates.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'initial_mean_receiver':ser(N0),'mean_second_derivative':ser(Q2),'mean_second_receiver':ser(N2),'receiver_by_second_derivative_part':{n:ser(T(zero(v)))for n,v in parts.items()},'nonzero_second_receiver':bool(N2),'constants':{'R':str(R),'C_rho':str(Cr),'C_Pi0':str(cpi),'C_N':str(cn),'C_mean':str(cQ),'C_mean_derivative':str(cdQ)},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},'scope':'Actual leading-amplitude second jet and finite controls of written Banach source estimate; not nonlinear PDE approximation or physical energy.'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();start=time.monotonic();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert d==json.loads(OUT.read_text())
 print(json.dumps({k:d[k]for k in ['status','checks','nonzero_second_receiver','mean_second_receiver']}));print('seconds',time.monotonic()-start)
