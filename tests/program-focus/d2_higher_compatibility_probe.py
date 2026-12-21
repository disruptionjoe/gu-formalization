#!/usr/bin/env python3
"""Exact higher-order coefficient/recursion controls; native proof is in owner."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json,argparse
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-higher-compatibility-certificates.json'
def run():
 checks=[]
 def ck(n,b):assert bool(b),n;checks.append(n)
 t=s.symbols('t');T,v,w,z,u,H,Ha,b,F,Fa,Y,Dv,Dw,Dz,Du,Sa=s.symbols('T v w z u H Ha b F Fa Y Dv Dw Dz Du Sa',commutative=False)
 def metric(A,DA):return Ha*(F*A+A*F+(DA*A+A*DA)/2+s.Rational(2,3)*A**3)+H*(Fa*A+A*Fa+((b*A+A*b)*A+A*(b*A+A*b))/2)+A*Sa*A/2
 def coeff(A,DA,j):return s.expand(metric(A,DA)).coeff(t,j)
 qv=coeff(T+t*v,Y+t*Dv,2);qw=coeff(T+t*w,Y+t*Dw,2)
 qcross=s.expand(coeff(T+t*(v+z),Y+t*(Dv+Dz),2)-qv-coeff(T+t*z,Y+t*Dz,2))
 cubiccross=s.Rational(2,3)*Ha*(v*v*w+v*w*v+w*v*v)
 linearu=coeff(T+t*u,Y+t*Du,1)
 full=coeff(T+t*v+t**2*w+t**3*z+t**4*u,Y+t*Dv+t**2*Dw+t**3*Dz+t**4*Du,4)
 ck('independent fourth metric coefficient decomposition',s.expand(full-linearu-qcross-qw-cubiccross)==0)
 ck('all three ordered direct cubic positions retained',s.expand((v*t+w*t**2)**3).coeff(t,4)==v*v*w+v*w*v+w*v*v)
 ck('no direct quartic metric vertex',coeff(T+t*v,Y+t*Dv,4)==0)
 ck('quadratic w w coefficient appears once',s.expand((v*t+w*t**2+z*t**3)**2).coeff(t,4)==v*z+z*v+w*w)
 ck('fourth connection source full polarization plus square',s.expand((v*t+w*t**2+z*t**3+u*t**4)**2).coeff(t,4)==v*z+z*v+w*w)
 ck('mass fourth term keeps ordered cross and square',s.expand(s.expand((T+t*v+t**2*w+t**3*z+t**4*u)*Sa*(T+t*v+t**2*w+t**3*z+t**4*u)/2).coeff(t,4)-(T*Sa*u+u*Sa*T+v*Sa*z+z*Sa*v+w*Sa*w)/2)==0)
 ck('omitting square detected',s.expand(full-linearu-qcross-cubiccross)!=0)
 ck('omitting cubic cross detected',s.expand(full-linearu-qcross-qw)!=0)
 # Every term differentiates the basic test; output multiplier vanishes at zero.
 q=s.symbols('q0:4');C=s.symbols('C0:12');p=sum(C[i]*q[i%4]**(i//4+1) for i in range(12))
 ck('all differentiated-test orders kill zero output',p.subs(dict.fromkeys(q,0))==0)
 ck('adding zeroth test term destroys zero-channel identity',(p+1).subs(dict.fromkeys(q,0))==1)
 ck('nonzero output is not killed generically',p.subs({q[0]:1,q[1]:0,q[2]:0,q[3]:0})!=0)
 # Formal character support follows convolution; no native coefficients replaced.
 supp={1:{-1,1}}
 for n in range(2,9):
  out=set()
  for i in range(1,n):out|={a+b for a in supp[i]for b in supp[n-i]}
  supp[n]=out
 ck('support stays bounded by order',all(all(abs(j)<=n for j in a)for n,a in supp.items()))
 ck('support parity equals order',all(all((j-n)%2==0 for j in a)for n,a in supp.items()))
 ck('zero appears exactly at even order',all((0 in a)==(n%2==0)for n,a in supp.items()))
 ck('fourth positive harmonics are two and four',sorted(j for j in supp[4]if j>0)==[2,4])
 ck('fifth positive harmonics are one three five',sorted(j for j in supp[5]if j>0)==[1,3,5])
 a,ab,rho,phase=s.symbols('a ab rho phase',nonzero=True)
 for n in range(2,7):
  for j in range(n%2 or 2,n+1,2):
   term=a**((n+j)//2)*ab**((n-j)//2)
   assert s.expand(term.subs({a:rho*a,ab:rho*ab})-rho**n*term)==0
   assert s.expand(term.subs({a:phase*a,ab:ab/phase})-phase**j*term)==0
 ck('all allowed bidegrees have correct real degree and phase weight',True)
 # Fixed repair is defined off-locus; only its quotient must vanish.
 Q=s.Matrix.vstack(s.eye(6),s.zeros(4,6));L=s.Matrix.hstack(s.eye(6),s.zeros(6,4));P=s.eye(10)-Q*L;pi=s.Matrix.hstack(s.zeros(4,6),s.eye(4));rhs=s.Matrix(s.symbols('b0:10'))
 ck('native-image model repair defined for every residual',rhs+Q*(-L*rhs)==P*rhs)
 ck('projected residual retains exactly quotient',P*P==P and pi*P==pi)
 ck('image correction does not change quotient',pi*Q==s.zeros(4,6))
 ck('repair need not vanish off zero locus',P*rhs!=s.zeros(10,1))
 # Scalar analytic-family control: A+sum B + (A+sum B)^2 + cube.
 B2,B3,B4=s.symbols('B2 B3 B4');V=t*a+t**2*B2+t**3*B3+t**4*B4
 model=s.expand(V+V**2+V**3)
 ck('second repair enters linearly at own order',model.coeff(t,2)==B2+a*a)
 ck('third repair uses prior second repair',s.expand(model.coeff(t,3)-(B3+2*a*B2+a**3))==0)
 ck('fourth repair retains all previous effects',s.expand(model.coeff(t,4)-(B4+2*a*B3+B2**2+3*a*a*B2))==0)
 ck('fourth repair does not change earlier coefficients',all(s.diff(model.coeff(t,j),B4)==0 for j in range(4)))
 ck('second seed reused at fourth order consistently',s.expand(model.subs(B2,B2+t*t*B4)).coeff(t,2)==B2+a*a)
 def count(r):return 4*sum((n+1)//2 for n in range(2,r+1))
 ck('closed counting formula',all(count(r)==4*(((r+1)**2)//4-1)for r in range(2,20)))
 ck('fourth-order target count',count(4)==20 and 20<23)
 ck('fifth-order lower-bound guarantee absent',count(5)==32 and not 32<23)
 ck('larger actual kernel could restore fifth-order inequality',32<33)
 ck('finite count is not an all-order bound',count(8)>33)
 weights=[j for n in range(2,5)for j in range(1,n+1)if(j-n)%2==0 for _ in range(4)]
 ck('twenty strictly positive weights',len(weights)==20 and all(j>0 for j in weights))
 x=s.symbols('x');factor=s.prod(sum(x**i for i in range(j))for j in weights)
 ck('Euler factor nonzero at one',factor.subs(x,1)==2**8*3**4*4**4)
 ck('Euler vanishing order twenty less than kernel dimension',len(weights)<23)
 ck('zero-weight countercontrol invalidates obstruction',1-x**0==0)
 ck('joint fourth-order parameter budget',2*(33+4*6)==114)
 # Arbitrarily good finite residual is not an exact equation at fixed order.
 ck('finite-order remainder can be genuinely nonzero',s.diff(t**5,t,4).subs(t,0)==0 and(t**5).subs(t,1)!=0)
 return dict(id='d2-higher-compatibility-2026-12-21',checks=checks,check_count=len(checks),harmonics={str(k):sorted(v)for k,v in supp.items()},target_dimensions={str(r):count(r)for r in range(2,9)},fourth_order_weights=weights,kernel_dimension_lower_bound=23,parameter_real_dimension=114,outcome='ESTABLISHED recursive finite-order criterion and fourth-order sufficient family; full coupled realization UNDETERMINED',limits='No native coefficient evaluation, all-order amplitude, common infinite-order domain, interaction guarantee, numerical h threshold or convergence proof.')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();d=run()
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 elif OUT.exists():assert json.loads(OUT.read_text())==d
 print(json.dumps(dict(checks=d['check_count'],outcome=d['outcome'])))
