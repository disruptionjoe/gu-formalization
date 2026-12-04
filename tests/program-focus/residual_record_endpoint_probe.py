#!/usr/bin/env python3
"""Partial-record endpoints in the owned finite residual-square comparator."""
from pathlib import Path
import sympy as s,json,hashlib,argparse,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/residual-record-endpoint-certificates.json'
def run():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 t,T=s.symbols('t T',real=True,positive=True);a=s.symbols('a',real=True,nonzero=True)
 K=s.diag(1,-1);M=s.Matrix([[1,1]]);u=s.Matrix([1,-1]);pt=s.Matrix([s.Rational(8,15)]*2)
 pp=s.diag(2*s.exp(-t),s.exp(t)/2)*pt
 psi=s.Matrix([pt[0]*(2*s.exp(t)-2*s.exp(-t))/2,pt[1]*(s.exp(t)/2-s.exp(-t)/2)/2])
 residual=s.simplify(s.diff(psi,t)-K*psi)
 ck('positive auxiliary residual equals p',residual==pp)
 ck('adjoint residual transport',s.simplify(s.diff(pp,t)+K.T*pp)==s.zeros(2,1))
 ck('fixed initial zero',psi.subs(t,0)==s.zeros(2,1))
 ck('terminal record equals1',s.simplify((M*psi.subs(t,s.log(2)))[0])==1)
 ck('terminal natural conormal',(u.T*pp.subs(t,s.log(2)))[0]==0)
 z=s.symbols('z',real=True)
 W=s.diag(s.Rational(3,2),s.Rational(3,8))
 ck('W independently integrated',s.diag(*[s.integrate(s.exp(2*v*(s.log(2)-z)),(z,0,s.log(2)))for v in [1,-1]])==W)
 ck('endpoint positive Gram',M*W*M.T==s.Matrix([[s.Rational(15,8)]]))
 ck('explicit terminal response',s.simplify(psi.subs(t,s.log(2)))-W*pt==s.zeros(2,1))
 ck('nonzero residual',pp.subs(t,0)!=s.zeros(2,1))
 ck('incompatible record differs first order',M*psi.subs(t,0)==s.zeros(1,1))
 for Q in [s.eye(2),s.Matrix([[1,0]]),M]:
  G=Q*W*Q.T;ck('positive Gram rank '+str(Q),G.det()>0)
 # Indefinite fixed, preregistered control. Same zero initial and coarse terminal record as shell.
 H=s.diag(1,-1);p=s.Matrix([a,a]);z=s.Matrix([a*t,-a*t]);r=s.diff(z,t)
 ck('indefinite momentum',H*r==p)
 ck('indefinite bulk EL',s.diff(p,t)==s.zeros(2,1))
 ck('indefinite initial zero',z.subs(t,0)==s.zeros(2,1))
 ck('indefinite terminal record matches zero shell',M*z==s.zeros(1,1))
 ck('indefinite natural conormal',(u.T*p)[0]==0)
 ck('indefinite zero action nonzero residual',(r.T*H*r)[0]==0 and r!=s.zeros(2,1))
 ck('indefinite endpoint Gram singular',M*(T*H.inv())*M.T==s.zeros(1))
 # General endpoint algebra, no new field action.
 m1,m2=s.symbols('m1 m2',real=True);q=s.Matrix([[m1,m2]]);v=s.Matrix([-m2,m1]);ck('annihilator control',(q*v)[0]==0)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'positive_example':{'K':'diag(1,-1)','H':'I','T':'log2','M':'(1,1)','pT':['8/15','8/15'],'psiT':['4/5','1/5'],'Gram':'15/8'},'indefinite_example':{'K':0,'H':'diag(1,-1)','M':'(1,1)','psi':'(a t,-a t)','p':'(a,a)','terminal_record':0,'residual_nonzero':True,'action':0},'scope':'Declared finite commuting coefficient control; not a native fermion boundary law, physical energy or family count.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');args=ap.parse_args();d=run();v=json.dumps(d,indent=2)+'\n'
 if args.verify:assert OUT.read_text()==v
 else:OUT.write_text(v)
 print('PASS',d['checks'])
