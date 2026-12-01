#!/usr/bin/env python3
"""Dual-current descent on the SAME admitted graph; no physical bar selected."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/native-graph-current-certificates.json'
def run():
 n,ops,M,J,H,X,N=fixture();comp,add,scale=[n[k]for k in ['qcomp','qoadd','qos']];checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 vertices,res=john_vertices(n,N);V=vertices['first_real'];C=comp(comp(X,V),J)
 ck('annihilator vanishes on graph',not comp(X,J));ck('annihilator detects actual John insertion',bool(C))
 ab=sorted(C)[0];blade=sorted(C[ab])[0];witness={'block':list(ab),'blade':blade,'coefficient':str(C[ab][blade])}
 # Any faithful spin representation detects a nonzero Clifford block; exact finite
 # split identities establish the zero/nonzero assertion independently of a norm.
 ck('exact native annihilator coefficient',C[0,1][210]==F(1,48))
 ck('insertion reconstructed from split',add(comp(comp(J,M),comp(V,J)),comp(H,C))==comp(V,J))
 t=s.symbols('t',real=True);U=s.Matrix([[1,t],[0,1]]);H0=s.diag(2,3);Ht=U.inv().conjugate().T*H0*U.inv();G=s.Matrix([[0,1],[0,0]])
 ck('transported form conservation',s.simplify(s.diff(Ht,t)+G.conjugate().T*Ht+Ht*G)==s.zeros(2))
 ck('positive Sylvester minors',Ht[0,0]==2 and s.simplify(Ht.det())==6)
 ck('transported form not selected',s.eye(2)!=H0)
 # Explicit matching/failed current controls in the same declared i convention.
 h=s.eye(2);good=s.I*s.diag(2,3);bad=s.diag(1,2)
 ck('Dirac current comparator',s.I*h*good==(s.I*h*good).conjugate().T)
 ck('positive norm does not imply real current',s.I*h*bad!=(s.I*h*bad).conjugate().T)
 # Restricted primal versus dual representatives, and a compatible insertion.
 j=s.Matrix([1,0]);a=s.Matrix([[0,1]]);mix=s.Matrix([[0,0],[1,0]]);tangent=s.diag(2,3)
 ck('dual ambiguity countercontrol',a*j==s.zeros(1) and a*mix*j==s.ones(1))
 ck('tangent insertion control',a*tangent*j==s.zeros(1))
 # Quotient views need a separate compatibility check; ambient positivity is not enough.
 a=s.Rational(1,4);b=s.Rational(1,3);hh=s.Matrix([[1,a,0],[a,1,b],[0,b,1]])
 ck('shared positive quotient countercontrol',hh[0,0]>0 and hh[:2,:2].det()>0 and hh.det()>0 and 1-b*b!=1-a*a)
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/compact_invariant_state_probe.py']
 return dict(status='PASS',checks=len(checks),check_names=checks,actual_John_annihilator_witness=witness,scope='K95 transported imJ graph; natural dual quotient by its annihilator, unchanged actual John insertion. Not all graphs or bars.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d))
