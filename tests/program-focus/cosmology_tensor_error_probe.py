#!/usr/bin/env python3
"""Propagate the owned background error to the full leading homogeneous tensor IVP."""
from pathlib import Path
import sys,json,hashlib,argparse,math
sys.dont_write_bytecode=True
import sympy as s
import mpmath as mp
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/cosmology-tensor-error-certificates.json'
def build():
 mp.iv.dps=70;q=s.Rational(153,4);H,l=s.symbols('H l',real=True)
 M=s.zeros(4)
 for j in range(3):M[j,j+1]=s.exp(-l)
 M[3,1]=2*q*s.exp(2*l)*H;M[3,2]=q*s.exp(l)
 S=s.diag(1,s.Rational(1,8),s.Rational(1,64),s.Rational(1,512));B=S*M*S.inv()
 # Chain rule: d/dt=a^-1 d/deta, Q=q a², Q_eta=2q a³ H.
 checks=[]
 def ck(name,x):assert x,name;checks.append(name)
 a,h2,h3=s.symbols('a h2 h3',positive=True)
 ck('cosmic last row from full conformal tensor equation',s.expand((q*a*a*h2+2*q*a**3*H*h3)/a-q*a*h2-2*q*a*a*H*h3)==0)
 def iv(x):
  if x==H:return mp.iv.mpf([9,11])/10
  if x==l:return mp.iv.mpf([-1,26])/100
  if x.is_Rational:return mp.iv.mpf(int(x.p))/int(x.q)
  if x.is_Add:return sum((iv(t)for t in x.args),mp.iv.mpf(0))
  if x.is_Mul:
   z=mp.iv.mpf(1)
   for t in x.args:z*=iv(t)
   return z
  if x.func==s.exp:return mp.iv.exp(iv(x.args[0]))
  if x.is_Pow and x.args[1].is_Integer:return iv(x.args[0])**int(x.args[1])
  raise ValueError(x)
 def ceil(x):return math.ceil(math.nextafter(float(x.b),math.inf))
 bound=max(ceil(sum((abs(iv(B[i,j]))for j in range(4)),mp.iv.mpf(0)))for i in range(4))
 lip=max(ceil(sum((abs(iv(s.diff(B[i,j],H)))+abs(iv(s.diff(B[i,j],l)))for j in range(4)),mp.iv.mpf(0)))for i in range(4))
 ck('declared tensor propagator bound9',bound<=9);ck('declared matrix derivative bound13',lip<=13)
 eb=ceil(mp.iv.exp(mp.iv.mpf(9)/4));ck('exp9over4 below10',eb<=10)
 background=json.loads((ROOT/'lab/process/cosmology-validity-certificates.json').read_text())
 ck('reuse owned35over4 background certificate',background['bounds']['K']=='35/4')
 ck('same tube H',s.Rational(35,4)/10**9<s.Rational(1,1000))
 # ell_app=t-eps²(exp(t)-1)/16; |eps|<=.001. e^.25<2 suffices.
 ck('expquarter below2',float(mp.iv.exp(mp.iv.mpf(1)/4).b)<2)
 err=s.Rational(35,4)/10**9
 ck('tight H tube from existing approximation',1-s.Rational(2,16*10**6)-err>s.Rational(9,10) and 1+err<s.Rational(11,10))
 ck('tight ell tube from existing approximation',-s.Rational(1,16*10**6)-err>-s.Rational(1,100) and s.Rational(1,4)+err<s.Rational(26,100))
 constant=s.Rational(35,4)*13*s.Rational(1,4)*10
 ck('tensor error2275over8',constant==s.Rational(2275,8))
 initial=s.Matrix([1,-3,6,-6]);ck('decaying tensor jet norm1',max(abs(x)for x in S*initial)==1)
 ck('constant tensor protected for every background',M*s.Matrix([1,0,0,0])==s.zeros(4,1))
 # Failure control: omitting Q_eta changes the nonconstant-data IVP.
 wrong=M.copy();wrong[3,1]=0
 ck('missing derivative coefficient detected',(M-wrong)*initial!=s.zeros(4,1))
 deps=['lab/process/cosmology-validity-certificates.json','tests/program-focus/cosmology_validity_probe.py','explorations/conditional-build/bet-cosmology-retarded-transfer-2026-12-04.md']
 return {'status':'PASS','checks':checks,'q':str(q),'matrix':[[str(x)for x in row]for row in M.tolist()],'scaling':['1','1/8','1/64','1/512'],'tube':{'H':['.9','1.1'],'ell':['-.01','.26']},'bounds':{'matrix_norm':bound,'matrix_derivative_norm':lip,'exp_9_over4_integer':eb,'tensor_error_C':str(constant),'epsilon_max':'1/1000','time_max':'1/4','max_error':str(constant/10**9),'initial_norm':'1'},'statement':'Exact and approximate-background tensor propagators, identical initial conformal jets: scaled sup-norm difference <=2275/8 |epsilon|^3 times initial norm on [0,1/4]. Approximate-background tensor IVP is solved exactly in the statement, not Taylor-truncated or numerically sampled.','limits':['same leading reduced model only','no full14D or infinite-time transfer','does not alone certify sign of the order2 tensor response','initial jets held equal; no future cancellation'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--verify',action='store_true');x=a.parse_args();d=build();enc=json.dumps(d,indent=2)+'\n'
 if x.verify:assert OUT.read_text()==enc
 else:OUT.write_text(enc)
 print(json.dumps({'checks':len(d['checks']),'bounds':d['bounds']}))
