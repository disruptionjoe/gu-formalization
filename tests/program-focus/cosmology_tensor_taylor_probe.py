#!/usr/bin/env python3
"""Fixed-domain tensor Taylor residual; interval bounds, not trajectory samples."""
from pathlib import Path
import argparse,hashlib,json,math,sys
sys.dont_write_bytecode=True
import sympy as s
import mpmath as mp
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/cosmology-tensor-taylor-certificates.json'
def build():
 mp.iv.dps=70;checks=[]
 def ck(n,b):assert bool(b),n;checks.append(n)
 t,d=s.symbols('t d',real=True);q=s.Rational(153,4);h2=-s.exp(t)/16;l2=-(s.exp(t)-1)/16
 H=1+d*h2;l=t+d*l2
 def matrix(H,l):
  M=s.zeros(4)
  for j in range(3):M[j,j+1]=s.exp(-l)
  M[3,1]=2*q*s.exp(2*l)*H;M[3,2]=q*s.exp(l);return M
 S=s.diag(1,s.Rational(1,8),s.Rational(1,64),s.Rational(1,512));M=matrix(H,l);B=S*M*S.inv();B0=B.subs(d,0);B1=s.diff(B,d).subs(d,0)
 def iv(x):
  if x==t:return mp.iv.mpf([0,1])/4
  if x==d:return mp.iv.mpf([0,1])/10**6
  if x.is_Rational:return mp.iv.mpf(int(x.p))/int(x.q)
  if x.is_Add:return sum((iv(a)for a in x.args),mp.iv.mpf(0))
  if x.is_Mul:
   z=mp.iv.mpf(1)
   for a in x.args:z*=iv(a)
   return z
  if x.func==s.exp:return mp.iv.exp(iv(x.args[0]))
  if x.is_Pow and x.args[1].is_Integer:return iv(x.args[0])**int(x.args[1])
  raise ValueError(x)
 def ceil(x):return math.ceil(math.nextafter(float(x.b),math.inf))
 def norm(A):return max(ceil(sum((abs(iv(s.factor(A[i,j])))for j in range(4)),mp.iv.mpf(0))) for i in range(4))
 m=norm(B);b1=norm(B1);b2=norm(s.diff(B,d,2)/2)
 ck("first variation bound at most1",b1<=1);ck("second derivative half bound at most1",b2<=1)
 ck('same propagator cap9',m<=9);ck('exp9quarter cap10',ceil(mp.iv.exp(mp.iv.mpf(9)/4))<=10)
 ck('zero amplitude matrix',M.subs(d,0)==matrix(s.Integer(1),t))
 M1=s.diff(M,d).subs(d,0);expected=s.zeros(4)
 for j in range(3):expected[j,j+1]=-l2*s.exp(-t)
 expected[3,1]=2*q*s.exp(2*t)*(h2+2*l2);expected[3,2]=q*s.exp(t)*l2
 ck('complete second amplitude matrix',all(s.simplify(v)==0 for v in M1-expected))
 y0=s.Matrix([s.exp(-3*t),-3*s.exp(-2*t),6*s.exp(-t),-6]);ck('decaying seed exact deSitter IVP',all(s.simplify(v)==0 for v in s.diff(y0,t)-M.subs(d,0)*y0))
 force=s.simplify(M1*y0);ck('nonzero causal forcing',force!=s.zeros(4,1));ck('initial derivative forcing not dropped',force.subs(t,0)[3]==s.Rational(3,8)*q)
 ck('constant seed exact every amplitude',M*s.Matrix([1,0,0,0])==s.zeros(4,1))
 # Algebraic identity behind residual of w0+d*w2.
 A0,A1,R,w0,w2=s.symbols('A0 A1 R w0 w2',commutative=False)
 ck('residual decomposition',( (A0+d*A1+d*d*R)*(w0+d*w2)-(A0*w0+d*(A0*w2+A1*w0))-d*d*(R*w0+A1*w2+d*R*w2)).expand()==0)
 # All lower/cross terms retained; deliberately dropping Q_eta is detected.
 bad=M1.copy();bad[3,1]=0;ck('Qeta omission detected',(M1-bad)*y0!=s.zeros(4,1))
 T=s.Rational(1,4);D=s.Rational(1,10**6);C4=10*(b2*T+(b1*b1+D*b1*b2)*T*T/2);C3=s.Rational(2275,8)+C4/1000
 prev=json.loads((ROOT/'lab/process/cosmology-tensor-error-certificates.json').read_text());ck('reused background propagation constant',prev['bounds']['tensor_error_C']=='2275/8')
 ck('initial scaled norm1',max(abs(v)for v in S*y0.subs(t,0))==1)
 deps=['tests/program-focus/cosmology_tensor_error_probe.py','lab/process/cosmology-tensor-error-certificates.json','lab/process/cosmology-validity-certificates.json','explorations/conditional-build/bet-cosmology-validity-2026-12-04.md']
 return {'status':'PASS','check_count':len(checks),'checks':checks,'fixed_class':{'g':'1/2','q':'153/4','epsilon_max':'1/1000','time_max':'1/4','initial_data':'identical conformal jets at cosmic t0'},'second_order_matrix':[[str(v)for v in row]for row in M1.tolist()],'decaying_seed_forcing':[str(v)for v in force],'bounds':{'M_scaled_norm':m,'B1_norm':b1,'half_second_delta_derivative_norm':b2,'approx_background_Taylor_error_C4':str(C4),'total_error':'2275/8*abs(epsilon)^3+C4*epsilon^4, times scaled initial norm','uniform_C3':str(C3),'maximum_error_for_unit_initial_norm':str(C3/10**9)},'statement':'w2 solves B0 w2+B1 w0 with zero data; Duhamel gives C4 delta^2. Combined with owned exact-background propagation error yields full leading-model tensor Taylor remainder.','limits':['not the conformal-tau fixed-data coefficient without coordinate/data transfer','no full14D error','no long-time or physical-energy/current claim','initial conformal jets independent of epsilon'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build();enc=json.dumps(d,indent=2)+'\n'
 if a.verify:assert OUT.read_text()==enc
 else:OUT.write_text(enc)
 print(json.dumps({'checks':d['check_count'],'bounds':d['bounds']}))
