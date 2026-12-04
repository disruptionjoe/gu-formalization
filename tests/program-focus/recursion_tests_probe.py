#!/usr/bin/env python3
"""Separated fixed recursion controls; stages executed in declared order."""
from pathlib import Path
import json,hashlib,sys,argparse
import sympy as s
from itertools import product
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
def selfrecord():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 states=(0,1);code='fixed-q';q=lambda x:(x,code);decode={code:q}
 ck('state recovery',all(q(x)[0]==x for x in states))
 ck('self code decodes actual map',all(decode[q(x)[1]](y)==q(y) for x in states for y in states))
 ck('self record injective',len({q(x) for x in states})==len(states))
 # Every binary task factors through the complete record; no universal valuation enumeration.
 tasks=list(product(states,repeat=2))
 ck('all binary state tasks factor',all(t[q(x)[0]]==t[x] for t in tasks for x in states))
 tables=list(product(states,repeat=4))
 ck('all 16 Boolean diagonal exclusions',all(all(tuple(1-T[2*x+x] for x in states)!=tuple(T[2*a+x] for x in states) for a in states) for T in tables))
 # General finite criterion on this exhaustive fixture: existence of decoder iff constant on fibres.
 ck('16 record-task factorization tests',all(any(all(d[r[x]]==t[x] for x in states)for d in tasks)==all(r[x]!=r[y]or t[x]==t[y]for x in states for y in states)for r in tasks for t in tasks))
 R=s.Matrix([[1,0],[0,1],[0,0]]);recover=s.Matrix([[1,0,0],[0,1,0]])
 ck('linear metadata control left inverse',recover*R==s.eye(2))
 ck('linear metadata control kernel zero',R.nullspace()==[])
 A=s.Matrix(2,2,s.symbols('a:4'));B=R*A*recover
 ck('arbitrary linear dynamics descends',B*R==R*A)
 lost=s.Matrix([[1,0]]);target=s.Matrix([[0,1]]);z=s.Matrix([0,1])
 ck('task blindspot witness',lost*z==s.zeros(1,1)and target*z==s.ones(1,1))
 ck('refinement removes this blindspot',lost.col_join(target)==s.eye(2))
 return {'status':'PASS','checks':len(checks),'check_names':checks,'representation_only_claim':'RULED OUT','universal_valuation_claim':'Standard diagonal exclusion; does not imply state-record collision.','scope':'Finite exact controls and arbitrary 2x2 linear dynamics; no physical observer, universal valuation closure or capacity restriction.'}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['nested','selfrecord']);ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=globals()[a.stage]();d=json.loads(OUT.read_text())if OUT.exists()else{'status':'PASS','stages':{}};old=d['stages'].get(a.stage);old_hash=d.get('probe_sha256');d['stages'][a.stage]=r;d['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 if a.verify:assert old==r and old_hash==d['probe_sha256']
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(a.stage,'PASS',r['checks'])
if __name__=='__main__':main()
