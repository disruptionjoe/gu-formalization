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
def coarse():
 from fractions import Fraction as Q
 from physical_state_constraints_probe import toy_data,maps
 from positivity_defect_harness import algebra,shape_lower
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 eta,ds,vs=toy_data();a=algebra(eta+ds);h=len(eta);d=a['d'];I=a['I'];g=a['g'];cp=a['comp']
 F,M,J,H,X,N=maps(a,h);C,_=shape_lower(a,eta,vs);L=a['opscale'](a['inv'](C),-1)
 P={(0,0):I};ck('fixed first-block coarse map PM=F',cp(P,M)==F)
 ck('fine map onto',cp(M,J)=={(j,j):I for j in range(d-h+2)})
 ck('fine kernel H',not cp(M,H))
 ck('coarse free lower autonomous',not cp(F,L))
 for j in range(1,h):ck('coarse base principal autonomous '+str(j),cp(F,N[j])==cp({(0,0):a['mul'](g[0],g[j])},F))
 ck('fine free lower not autonomous',bool(cp(cp(M,L),H)))
 # Pure normal-slot perturbation has zero coarse record, but its first normal jet does not.
 witnesses={}
 for j in range(h,d):
  Z={(j,0):I};ck('normal witness Fzero '+str(j),not cp(F,Z));v=cp(cp(F,N[j]),Z)
  ck('normal witness response '+str(j),v=={(0,0):a['scale'](g[0],Q(h-1,a['signs'][j]))})
  witnesses[str(j)]={'FZ':0,'FNZ_gamma0':str(Q(h-1,a['signs'][j]))}
 ck('trace response nonzero',witnesses[str(d-1)]['FNZ_gamma0']=='-4/3')
 ck('gamma0 invertible',a['mul'](g[0],g[0])==a['scale'](I,-1))
 ck('fine normal trace not autonomous',bool(cp(cp(M,N[d-1]),H)))
 deps=['tests/program-focus/physical_state_constraints_probe.py','tests/program-focus/positivity_defect_harness.py']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'signs':[str(v)for v in a['signs']],'coarse_map':'first block P of M, PM=F','base_only':'ESTABLISHED F autonomous for free lower and base spatial principal operators','all_principal':'RULED OUT F autonomous on unrestricted owned toy carrier','fine_M':'Already not autonomous under free lower: MLH nonzero','witnesses':witnesses,'admitted_physical_domain':'UNDETERMINED: no common coupled admission or physical scale map','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['nested','selfrecord','coarse']);ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=globals()[a.stage]();d=json.loads(OUT.read_text())if OUT.exists()else{'status':'PASS','stages':{}};old=d['stages'].get(a.stage);old_hash=d.get('probe_sha256');d['stages'][a.stage]=r;d['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 if a.verify:assert old==r and old_hash==d['probe_sha256']
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(a.stage,'PASS',r['checks'])
if __name__=='__main__':main()
