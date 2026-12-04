#!/usr/bin/env python3
"""Exact principal/readout/interaction tests. No physical domain or pairing adopted."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from positivity_defect_harness import algebra
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/physical-descent-certificates.json'
SIGNS={'toy9':[-1,1,1,2,6,2,-2,-2,F(-3,2)],'K95':[-1,1,1,1,2,2,2,2,6,12,-2,-2,-2,-4]}
def principal():
 checks=[];rows=[]
 def ck(n,v):assert v,n;checks.append(n)
 for label,sg in SIGNS.items():
  a=algebra(sg);d=len(sg);I={(j,j):a['I']for j in range(d+1)};N={j:a['inv'](a['raw'](j))for j in range(d)}
  ck(label+' time inverse',N[0]==I)
  for j in range(1,d):ck(label+f' square {j}',a['comp'](N[j],N[j])==a['opscale'](I,F(1,sg[j])))
  for i,j in combinations(range(1,d),2):ck(label+f' cross {i},{j}',not a['opadd'](a['comp'](N[i],N[j]),a['comp'](N[j],N[i])))
  # Every finite normal-jet highest symbol is killed by an invertible
  # N(zeta) on the open nonnull cone. These inverse tests certify premises,
  # not the analytic polynomial-vanishing theorem.
  base=3 if label=='toy9'else 4
  for j in range(base,d):ck(label+f' normal right inverse {j}',a['comp'](N[j],a['opscale'](N[j],sg[j]))==I)
  rows.append({'class':label,'coefficient_slots':d+1,'spatial_quadratic_form':'sum xi_j^2/s_j, j>0','negative_indices':[j for j in range(1,d)if sg[j]<0]})
  print(label+' principal exact',file=sys.stderr,flush=True)
 from native_graph_preservation_probe import fixture
 n,ops,M,J,H,X,N=fixture();a=algebra(n['signs']);ck('native completed symbols equal harness',all(a['raw'](j)==n['qraw'](j)for j in range(14)))
 for name,R in [('F',n['Fop']),('M',M),('J',J)]:ck('owned '+name+' nonzero',bool(R))
 # J is a right injection, not a readout. Check the record relation without
 # recasting J as a third detector.
 ck('owned MJ identity',n['qcomp'](M,J)=={(j,j):n['qI']for j in range(12)})
 for j in [10,13]:
  for name,R in [('F',n['Fop']),('M',M)]:ck(name+f' first-jet dependence {j}',bool(n['qcomp'](R,N[j])))
 return {'status':'PASS','count':len(checks),'checks':checks,'classes':rows,'scope':'Exact finite algebra premises of written finite-normal-jet and local-descent theorems; not a formal PDE theorem.'}
def descent():
 checks=[]
 def ck(n,v):assert bool(v),n;checks.append(n)
 # Symbolic minimum block with one spacelike and one extra timelike covector.
 x,y=s.symbols('x y',real=True);N=s.Matrix([[0,x+y],[x-y,0]]);q=x*x-y*y
 ck('two-sign block square',s.simplify(N*N-q*s.eye(2))==s.zeros(2))
 G=s.eye(2)+N.T*N/q
 ck('spectral symmetrizer identity',s.simplify(N.T*G-G*N)==s.zeros(2))
 ck('G diagonal positive on q>0',s.simplify(G-s.diag(2*x/(x+y),2*x/(x-y)))==s.zeros(2))
 ck('negative-square coefficient obstruction',N.subs({x:0,y:1})**2==-s.eye(2))
 # No positive-target intertwiner: solve BN=NB in the Sylvester form,
 # target self-adjoint diagonal and source square -I. This is a calibration
 # only; the report proves arbitrary dimensions with the positive form.
 a,b=s.symbols('a b',real=True);r=s.Matrix(2,2,s.symbols('r0:4'));B=s.diag(a,b);Nm=N.subs({x:0,y:1});eq=B*r-r*Nm
 C=s.linear_eq_to_matrix(list(eq),list(r))[0]
 ck('negative cone Sylvester determinant',s.factor(C.det())==(a*a+1)*(b*b+1))
 # Exact degenerating sequence: nonzero nilpotent at nonzero null direction.
 N0=N.subs({x:1,y:1});ck('nonzero null nilpotent',N0!=s.zeros(2)and N0*N0==s.zeros(2))
 t=s.symbols('t',positive=True);Gt=s.simplify(G.subs({x:1,y:1-t}));ck('condition ratio near cone',s.simplify(Gt[1,1]/Gt[0,0]-(2-t)/t)==0)
 # Closed-form normal-jet toy: u_t=-N u_y, highest order derivative gains
 # one; a polynomial record cannot truncate if N invertible.
 z=s.symbols('z');R=s.Matrix([[s.Symbol('a0')+s.Symbol('a1')*z,s.Symbol('b0')+s.Symbol('b1')*z]])
 ck('finite jet leading term',s.Matrix([[s.expand(v).coeff(z,2)for v in R*Nm*z]])==s.Matrix([[-s.Symbol('b1'),s.Symbol('a1')]]))
 return {'status':'PASS','count':len(checks),'checks':checks,'G':'I+N^dagger N/q for q>0; any auxiliary Euclidean adjoint','scope':'Auxiliary principal conservation only, not full lower operator or physical current; written general proof accompanies finite controls.'}
def interaction():
 from native_graph_preservation_probe import fixture,john_vertices
 from printed_equation_jets_symbol_probe import engine
 from cw_fullsystem_domain_probe import D,FACTORS,add,scale
 checks=[]
 def ck(n,v):assert bool(v),n;checks.append(n)
 n,ops,M,J,H,X,N=fixture();vertices,residuals=john_vertices(n,N)
 # Actual first John mode used by native_graph_preservation, not C4(T45).
 e=engine(D);p={0:s.Integer(1),1:s.Integer(1),4:s.Integer(6)};seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
 def P(k,T):return e.Phi(e.wedge({(1<<i,0):s.I*v for i,v in k.items()if v},T))
 v=add(scale(12,seed),scale(-1,P(p,seed)))
 ck('actual full A1 shell including companion rows',not add(scale(12,v),P(p,v)))
 ck('actual primary-minus quadratures',all(e.real_skew({z:fn(c)for z,c in v.items()if fn(c)})for fn in [s.re,s.im]))
 ps={j:w for j,w in p.items()if j};q=lambda k:sum(D[j]*w*w for j,w in k.items())
 ck('connection strict all19 core',q(ps)==37 and all(q(ps)+s.Rational(36,f)>0 for f in FACTORS))
 k={4:s.Integer(-6),10:s.Integer(5)};kp={j:k.get(j,0)+ps.get(j,0)for j in set(k)|set(ps)};km={j:k.get(j,0)-ps.get(j,0)for j in set(k)|set(ps)}
 ck('incoming fermion stable principal support',q(k)==11)
 ck('plus output in open unstable cone',q(kp)==-24)
 ck('minus output different and stable',q(km)==120)
 def os(c,A):return {ab:{m:s.expand(c*w)for m,w in cl.items()if s.expand(c*w)!=0}for ab,cl in A.items()if any(s.expand(c*w)!=0 for w in cl.values())}
 V=n['qoadd'](vertices['first_real'],os(s.I,vertices['first_imag']))
 FV=n['qcomp'](n['Fop'],V);FV={ab:{m:s.simplify(c)for m,c in cl.items()if s.simplify(c)!=0}for ab,cl in FV.items()};FV={ab:cl for ab,cl in FV.items()if cl}
 ck('positive harmonic vertex nonzero',bool(V));ck('unstable output F-visible for some incoming spinor',bool(FV))
 witness=min((i,j,m,str(c))for(i,j),cl in FV.items()for m,c in cl.items());ck('exact F harmonic witness',FV[0,4][193]==-18*s.sqrt(2)*s.I);ck('no cancellation by opposite harmonic',kp!=km)
 # Odd Clifford algebra concerns do not enter full complex even14 carrier:
 # Cl14(C)=End(C128), so a nonzero blade expression acts nontrivially.
 ck('all owned quadratic-control residuals remain zero',all(residuals))
 return {'status':'PASS','count':len(checks),'checks':checks,'connection_frequency_orthonormal':{str(j):str(c)for j,c in p.items()},'fermion_incoming_spatial_orthonormal':{str(j):str(c)for j,c in k.items()},'outgoing_plus':{str(j):str(c)for j,c in kp.items()},'squares':{'incoming':str(q(k)),'plus':str(q(kp)),'minus':str(q(km))},'F_vertex_witness_twice_actual_harmonic':[list(witness[:3]),witness[3]],'scope':'First interaction coefficient on unrestricted product tangents; frozen principal fermion spectral admission, actual on-shell A1 connection. Not a full coupled background, nonlinear existence or physical CW fermion rule.'}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['principal','descent','interaction']);ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=globals()[a.stage]();d['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();deps=['tests/program-focus/positivity_defect_harness.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py'];d['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}
 old=json.loads(OUT.read_text())if OUT.exists()else{}
 if a.write:old[a.stage]=d;OUT.write_text(json.dumps(old,indent=2)+'\n')
 if a.verify:assert old[a.stage]==d
 print(json.dumps(d,indent=2))
if __name__=='__main__':main()
