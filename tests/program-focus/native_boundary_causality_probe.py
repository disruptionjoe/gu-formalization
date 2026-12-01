#!/usr/bin/env python3
"""Native future-tail witness at fixed current records; external probe class only."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
from native_graph_variation_probe import real_john_admission
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/native-boundary-causality-certificates.json'
def run():
 n,ops,M,J,H,X,N=fixture();comp=n['qcomp'];checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 admission,_=real_john_admission()
 for name,v in admission.items():ck(name,v)
 vs,_=john_vertices(n,N);C=vs['first_real'];B=comp(comp(M,C),H);D=comp(comp(X,C),J);tail=comp(B,D)
 ck('native future-tail whole witness block',tail[11,1]=={17:F(-3)})
 ck('native full fixed-terminal response block',comp(comp(M,comp(C,C)),J)[0,1]=={17:F(114)})
 m=s.Matrix([[1,0]]);j=m.T;now=s.Matrix([[0,0],[1,0]]);future=s.Matrix([[0,1],[0,0]]);f,alpha,beta=s.symbols('f alpha beta',real=True)
 uf=s.eye(2)+f*future;pf=m*uf*j;et=pf.inv()*m*uf
 ck('history control same current state',j==s.Matrix([1,0]))
 ck('history control same current bar restriction',et*j==s.eye(1))
 ck('history control future-dependent insertion',s.simplify((et*now*j)[0])==f)
 ck('history control corrected full response nonzero',s.diff((m*uf*now*j)[0],f)==1)
 ck('compatible insertion control',s.diff((et*s.eye(2)*j)[0],f)==0)
 # Scalar generating function with nonzero mixed derivative cannot be retarded both ways.
 x,y=s.symbols('x y',real=True);z=-(m*(s.eye(2)+y*future)*(s.eye(2)+x*now)*j)[0]
 ck('mixed Hessian symmetry',s.diff(z,x,y)==s.diff(z,y,x)==-1)
 # Canonical temporal ordering is not a physical state-selection rule.
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/native_graph_variation_probe.py']
 return dict(status='PASS',checks=len(checks),check_names=checks,native_tail_witness={'block':[11,1],'blade17':'-3'},fixed_terminal_witness={'block':[0,1],'blade17':'114'},scope='K95 actual John event insertion directions, arbitrary bounded off-shell external control variations. Does not assert two full on-shell connection histories agree in the past.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d))
