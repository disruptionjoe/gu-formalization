#!/usr/bin/env python3
"""Separated fixed recursion controls; stages executed in declared order."""
from pathlib import Path
import json,hashlib,sys,argparse
import sympy as s
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/recursion-certificates.json'
def nested():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 # On the owned onto joint record O=(F,FN4,FN5), abstract one spinor coordinate.
 qp=s.Matrix([[1,0,0],[0,1,1]]);qm=s.Matrix([[1,0,0],[0,1,-1]]);x=s.Matrix(s.symbols('f a b'));pi=s.Matrix([[1,0]])
 ck('same F overlap all records',pi*qp==pi*qm)
 Q=qp.col_join(qm);ck('joint pair retains all three record coordinates',Q.rank()==3)
 recover=s.Matrix([[1,0,0,0],[0,s.Rational(1,2),0,s.Rational(1,2)],[0,s.Rational(1,2),0,-s.Rational(1,2)]])
 ck('common state provides lift',recover*Q==s.eye(3))
 z=s.symbols('z',nonzero=True);ck('growth scalar still glues',pi*qp*(z*x)==pi*qm*(z*x))
 # Copying an already formed record into outer memory is tautological equality.
 inner=qp*x;outer=qm*x;copied=inner.copy();ck('stored inner transfer equality',copied==inner)
 # Same-event nonconflicting merge permutations, no native causal event law asserted.
 a={'F':x[0],'plus':inner[1]};b={'F':x[0],'minus':outer[1]}
 ck('copy merge order does not select state',{**a,**b}=={**b,**a})
 return {'status':'PASS','checks':len(checks),'check_names':checks,'native_OA2_N':'UNDETERMINED: no owned causal access event tstar, independent-write instruments or causal overlap merge supplied.','control_scope':'Common-state record and delayed-copy identities only; no independently formed causal records or LF experiment.'}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['nested']);ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=nested();d=json.loads(OUT.read_text())if OUT.exists()else{'status':'PASS','stages':{}};old=d['stages'].get(a.stage);d['stages'][a.stage]=r;d['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 if a.verify:assert old==r
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(a.stage,'PASS',r['checks'])
if __name__=='__main__':main()
