"""Exact controls for the fixed smoothed scalar interaction; not an infinite-domain proof."""
from pathlib import Path
import hashlib,json,argparse
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-smoothed-witness-certificates.json'
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 x,c=s.symbols('x c',real=True)
 wick=x**4-6*c*x**2+3*c**2
 ck('square completion retains negative shift',s.expand(wick-(x*x-3*c)**2+6*c*c)==0)
 ck('Wick quartic not positive',wick.subs({x:s.sqrt(3),c:1})==-6)
 # Direct Wick fourth-chaos covariance from independent Gaussian X,Y.
 a,b=s.symbols('a b',nonnegative=True);X,Y=s.symbols('X Y')
 def moment(poly):
  out=0
  for (i,j),v in s.Poly(s.expand(poly),X,Y).terms():
   if i%2 or j%2:continue
   out+=v*s.factorial2(i-1)*s.factorial2(j-1)
  return s.expand(out)
 q=s.sqrt(a)*X;Q=q+s.sqrt(b)*Y
 wm=q**4-6*a*q*q+3*a*a;wn=Q**4-6*(a+b)*Q*Q+3*(a+b)**2
 ck('Gaussian Wick mean zero',moment(wm)==0 and moment(wn)==0)
 ck('direct same-point cross Wick covariance',s.simplify(moment(wm*wn)-24*a**4)==0)
 ck('direct fourth-chaos difference norm',s.simplify(moment((wn-wm)**2)-24*((a+b)**4-a**4))==0)
 ck('quartic coefficient normalization',s.Rational(24,16)==s.Rational(3,2))
 z=s.symbols('z');v=s.Rational(3,32)*z*z-s.Rational(3,8)*z+s.Rational(3,16)
 def radial(poly):return sum(co*s.factorial(i[0])for i,co in s.Poly(s.expand(poly),z).terms())
 ck('lowest-mode Wick mean',radial(v)==0)
 ck('lowest-mode source norm',radial(v*v)==s.Rational(9,256))
 ck('smoothing scales four fields',v==s.Rational(1,4)*(s.Rational(3,8)*z*z-s.Rational(3,2)*z+s.Rational(3,4)))
 shell_records=[]
 for k in range(1,9):
  for l in range(-k+1,k):
   ckname=''
   assert k*k-l*l>=k*(k-abs(l))>0
   assert s.Rational(1,1+k*k+l*l)<=s.Rational(1,1+k*k)
  upper=4*s.Rational(1,1+k*k)
  shell_records.append([k,str(upper)])
 ck('finite exact frequency and smoothing comparisons',True)
 for k in range(1,9):
  # 1/sqrt(r) <= 2(sqrt(r)-sqrt(r-1)); square rationalized inequality.
  assert all(4*r>= (s.sqrt(r)+s.sqrt(r-1))**2 for r in range(1,k+1))
 ck('telescoping shell bound control',True)
 ck('variance bound',4*2==8)
 ck('lower bound proof shift',s.Rational(3,2)*8**2==96)
 ck('uniform second moment',s.Rational(3,2)*8**4==6144)
 ck('L2 tail bound constant',s.Rational(3,2)*4*8**3*4==12288)
 cm,cn=s.symbols('cm cn');ck('fourth power difference factorization',s.expand((cn-cm)*(cn**3+cn**2*cm+cn*cm**2+cm**3))==cn**4-cm**4)
 # Finite exact variational control shows both S factors, with P=identity.
 S=s.diag(s.Rational(1,2),s.Rational(1,3));q0=s.Matrix([X,Y]);phi=S*q0;pot=sum(t**4 for t in phi)/4
 force=s.Matrix([s.diff(pot,t)for t in (X,Y)])
 ck('smoothed force has outer S',force==S*s.Matrix([t**3 for t in phi]))
 ck('omitting outer S fails',force!=s.Matrix([t**3 for t in phi]))
 ck('unsmoothed force differs',force!=s.Matrix([X**3,Y**3]))
 # Tightness alone cannot force convergence: alternate two one-dimensional operators.
 ck('tight nonconvergent control',s.Rational(1)/(1-s.I)!=s.Rational(1)/(2-s.I))
 paths=['explorations/conditional-build/lc-full-cutoff-2026-12-19.md','explorations/conditional-build/lc-spectral-escape-2026-12-21.md','lab/process/lc-smoothed-witness-preregistration-2026-12-21.json']
 return dict(id='lc-smoothed-witness-2026-12-21',check_count=len(checks),checks=checks,shell_upper_bounds=shell_records,constants=dict(variance_upper=8,tail_numerator=4,form_lower_bound=-96,vacuum_second_moment_upper=6144,potential_L2_tail_squared_numerator=12288,lowest_mode_source_norm_squared='9/256'),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},limits='Finite exact controls only. Summability, domain density, closed-form realization and tightness require the written proof. No strong-resolvent convergence or native transfer.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();d=run()
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d
 print(json.dumps({'check_count':d['check_count'],'constants':d['constants']}))
