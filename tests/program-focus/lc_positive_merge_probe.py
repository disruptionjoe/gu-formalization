#!/usr/bin/env python3
"""Exact finite positive-merge controls, not a GU state or dynamical adapter."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import argparse,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lc-positive-merge-certificates.json'
def run():
 checks=[];plants=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 def plant(name,a,b):
  assert a!=b,name
  plants.append(name)
 def gram(a,b,x):return s.Matrix([[1,a,x],[a,1,b],[x,b,1]])
 # Complete real chain formula, singular endpoints and strict positive interior.
 a,b,x=s.symbols('a b x',real=True);G=gram(a,b,x)
 ck('complete chain determinant',(s.expand(G.det()-((1-a*a)*(1-b*b)-(x-a*b)**2)))==0)
 P=s.Matrix([[1,0,0],[-a,1,-b],[0,0,1]])
 ck('chain eliminate common coordinate',P.T*G*P==s.Matrix([[1-a*a,0,x-a*b],[0,1,0],[x-a*b,0,1-b*b]]))
 aa=bb=-s.Rational(3,4);lo=s.Rational(1,8);hi=s.S.One
 for val,rank in [(lo,2),(hi,2),(s.Rational(9,16),3)]:
  M=gram(aa,bb,val);ck('fixed chain rank '+str(val),M.rank()==rank)
  ck('fixed chain PSD '+str(val),all(z>=0 for z in M.eigenvals()))
 ck('interval endpoints exactly determinant roots',s.solve(G.det().subs({a:aa,b:bb}),x)==[lo,hi])
 old=gram(aa,bb,aa)
 ck('inherited triangle eigenvalues',old.eigenvals()=={s.Rational(7,4):2,-s.Rational(1,2):1})
 ck('inherited triangle determinant',old.det()==-s.Rational(49,32))
 # Normalized arbitrary cross block: exact Schur congruence, including rectangular example.
 u,v=s.symbols('u v',real=True);K=s.Matrix([u,v]);M=s.BlockMatrix([[s.eye(2),K],[K.T,s.eye(1)]]).as_explicit();T=s.eye(3);T[:2,2]=-K
 ck('rectangular contraction Schur identity',T.T*M*T==s.diag(1,1,1-u*u-v*v))
 for uu,vv,rank in [(s.Rational(1,2),s.Rational(1,2),3),(s.Rational(3,5),s.Rational(4,5),2)]:
  N=M.subs({u:uu,v:vv});ck('rectangular exact rank '+str(uu),N.rank()==rank);ck('rectangular PSD '+str(uu),all(z>=0 for z in N.eigenvals()))
 ck('outside contraction negative determinant',M.subs({u:1,v:1}).det()==-1)
 # Prior spectator/three lines. Free pushout has dimension4; ambient has dimension3.
 F=s.diag(1,2,4,6);R=s.Matrix([[1,0,0,0],[0,1,2,3],[0,-s.I,-s.I,-s.I]])
 n=s.Matrix([0,1,-2,1]);H=s.Matrix([[1,0,0],[0,0,s.I],[0,-s.I,0]]);ambient=R.conjugate().T*H*R
 ck('ambient relation exact',R*n==s.zeros(3,1))
 ck('ambient kernel one dimensional',R.rank()==3 and len(R.nullspace())==1)
 ck('free positive form does not descend',(n.conjugate().T*F*n)[0]==24)
 ck('indefinite inherited form descends',ambient*n==s.zeros(4,1))
 ck('inherited restrictions fixed',list(ambient.diagonal())==[1,2,4,6])
 ck('forced ambient cross13 violates CS',s.det(s.Matrix([[2,4],[4,6]]))==-4)
 # A positive quotient realization makes null equality versus inclusion explicit.
 Q=s.Matrix([[1,0,1],[0,1,0]]);P=Q.T*Q;z=s.Matrix([1,0,-1])
 ck('positive quotient relation radical',P*z==s.zeros(3,1))
 ck('positive quotient kernel equality',P.rank()==Q.rank()==2)
 right=s.Matrix([[1,0],[0,1],[0,0]])
 ck('positive quotient form well defined',right.T*P*right==s.eye(2))
 deg=s.diag(1,0);Pdeg=Q.T*deg*Q
 ck('PSD quotient can retain extra null directions',Pdeg*z==s.zeros(3,1) and Pdeg.rank()==1)
 # Staged versus direct: keep cross variable or freeze it too early.
 good=gram(0,0,s.Rational(1,2));early=gram(0,0,0)
 ck('direct final completion positive',good.eigenvals()=={s.Rational(1,2):1,s.Rational(3,2):1,s.S.One:1})
 ck('both early local forms identical',good[:2,:2]==early[:2,:2] and good[1:,1:]==early[1:,1:])
 ck('early fixed completion cannot preserve later13',early[0,2]!=good[0,2])
 ck('retaining variable satisfies later constraint',gram(0,0,x).subs(x,s.Rational(1,2))==good)
 # Quotient staged/direct relation span, independent of order.
 r1=s.Matrix([1,-1,0,0]);r2=s.Matrix([0,1,-1,0]);r3=s.Matrix([0,0,1,-1]);D=s.Matrix.hstack(r1,r2,r3)
 ck('relation order has same annihilator',D.T.rref()[0]==s.Matrix.hstack(r3,r1,r2).T.rref()[0])
 plant('pairwise positive implies full positive',old.det(),s.Abs(old.det()))
 plant('all quotient relations may have positive length',(n.T*F*n)[0],s.S.Zero)
 plant('early cross-term fixing preserves all futures',early[0,2],good[0,2])
 plant('PSD descent automatically strictly positive',Pdeg.rank(),Q.rank())
 deps=['explorations/conditional-build/joint-view-cover-2026-11-29.md','lab/process/interpretive-ideas-triage-2026-12-11.md','lab/process/lc-positive-merge-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'planted_failures':plants,'chain_interval':['1/8','1'],'chain_orthogonal_completion':'9/16','ambient_relation':[0,1,-2,1],'free_relation_length_squared':24,'limits':['Finite comparator only; no native state/current/dynamics.','Inherited negative controls are reused, not new scientific kills.','Set-valued staged feasibility retains every free cross term and relation.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==z,'certificate mismatch'
 print(json.dumps({k:z[k]for k in ['status','checks','planted_failures','chain_interval']}))
