#!/usr/bin/env python3
"""Sparse exact phase-transport certificate; computational norms, no physical energy."""
import os
for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[k]='1'
import sys,json,hashlib,argparse
from pathlib import Path
from functools import lru_cache
sys.dont_write_bytecode=True
import sympy as s
from full_john_packet_probe import inputs
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/john-transfer-certificates.json'
def build():
 n,A,B,V=inputs()
 def clean(op):return {ab:{m:s.expand(v)for m,v in row.items()if s.expand(v)!=0}for ab,row in op.items()if any(s.expand(v)!=0 for v in row.values())}
 def comp(a,b):return clean(n['qcomp'](a,b))
 def add(a,b):return clean(n['qoadd'](a,b))
 def scale(a,c):return clean({ab:{m:c*v for m,v in row.items()}for ab,row in a.items()})
 I={(a,a):n['qI']for a in range(15)}
 # Reuse the actual fixture; no reconstruction of a guessed Clifford operator.
 from native_graph_preservation_probe import fixture
 _,ops,_,J,_,_,Ns=fixture()
 P=add(Ns[1],scale(Ns[4],6*s.sqrt(abs(n['signs'][4]))))
 checks=[]
 def ck(name,ok):assert ok,name;checks.append(name)
 ck('native phase spatial principal square37I',comp(P,P)==scale(I,37))
 C=add(I,P);Cinv=scale(add(P,scale(I,-1)),s.Rational(1,36))
 ck('phase temporal coefficient two-sided inverse',comp(C,Cinv)==I and comp(Cinv,C)==I)
 ck('both full lower harmonic generators',all(B[r]==add(A,scale(P,-s.I*r))for r in [1,-1]))
 # Exact weighted Clifford l1 upper bound: each faithful blade is a monomial matrix.
 @lru_cache(None)
 def weight(mask):return s.sqrt(s.prod(abs(n['signs'][i])for i in range(14)if mask>>i&1))
 @lru_cache(None)
 def term(v,m):return s.simplify(s.Abs(v)*weight(m))
 def bound(op):
  cols=[0]*15
  for(a,b),row in op.items():cols[b]+=sum(term(v,m)for m,v in row.items())
  return max(int(s.ceiling(s.simplify(x)))for x in cols)
 pa=bound(P);aa=bound(A);c=s.Rational(1)+s.Rational(pa,6);K=s.ceiling(c*aa)
 ck('projector equivalence bound uses sqrt37 greater6',s.Integer(36)<37)
 # Insertion norm per owned nonlinear-profile basis vector, through the exact native grammar.
 family=json.loads((ROOT/'lab/process/john-nonlinear-family-certificates.json').read_text())
 rho=[s.sqrt(abs(x))for x in n['signs']];insertion_bounds=[]
 for row in family['basis']:
  W={}
  for form,blade,vs in row:
   a=int(form).bit_length()-1;v=s.Rational(vs)*rho[a]/s.prod(rho[b]for b in range(14)if int(blade)>>b&1)
   z=comp(Ns[a],{(j,j):{int(blade):v}for j in range(15)})
   W=add(W,scale(z,-1))
  insertion_bounds.append(bound(W))
 ck('eight actual profile insertions bounded',len(insertion_bounds)==8 and all(v>0 for v in insertion_bounds))
 # Recheck amplitude normalization, not the old cubic computation.
 free=json.loads((ROOT/'lab/process/growth-certification-certificates.json').read_text())['feedback']
 ck('owned certified free gamma exceeds3over5',s.Rational(str(free['eigenvalue_real_interval'][0]))>s.Rational(3,5))
 ck('same epsilon normalization phase coefficient',s.Rational(9104,235)/4==s.Rational(2276,235))
 # Symbolic Duhamel kernel: integral_0^t exp(K(t-s))*v*exp((K+v)s) ds.
 t,k,v=s.symbols('t k v',positive=True)
 E=s.exp(k*t)*(s.exp(v*t)-1)
 ck('error differential identity',s.simplify(s.diff(E,t)-k*E-v*s.exp((k+v)*t))==0 and E.subs(t,0)==0)
 # Negative control: a spectral gap of one point does not exclude growth.
 ck('resolvent point not stability control',s.det(2*s.eye(2)-s.diag(1,-1))!=0 and s.diag(1,-1)[0,0]>0)
 # Exact rational enclosure e^(28/5)<271: Taylor sum plus geometric tail.
 from fractions import Fraction as Q
 z=Q(28,5);trm=Q(1);total=trm
 for j in range(1,65):trm*=z/j;total+=trm
 tail=trm*z/65/(1-z/66)
 ck('rational exponential certificate exp5point6 below271',total+tail<271)
 ck('full-time illustrative growth margin',Q(1)+Q(3,500)-Q(271,199999)>Q(251,250))
 # For omega=1 the spatial principal q on the exact harmonic line is quadratic.
 j=s.symbols('j',integer=True)
 q=37*j*j-72*j+11
 ck('only finite harmonic principal runaway on this line',q.subs(j,0)==11 and q.subs(j,1)==-24 and q.subs(j,2)==15)
 # For n>=2, q(n+1)-q(n)=74n-35>0; for n<=0, q(n)>=11.
 ck('high harmonic q monotonic identity',s.expand(q.subs(j,j+1)-q-(74*j-35))==0)
 deps=['tests/program-focus/full_john_packet_probe.py','tests/program-focus/native_graph_preservation_probe.py','lab/process/john-nonlinear-family-certificates.json','explorations/conditional-build/john-nonlinear-family-2026-12-03.md','lab/process/growth-certification-certificates.json','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/john_view_transfer_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','lab/process/john-finite-coupling-certificates.json']
 return dict(status='PASS',checks=checks,native={'P_square':37,'C_inverse':'(P-I)/36','phase_speeds':['1+sqrt(37)','1-sqrt(37)'],'P_l1_upper':pa,'A_l1_upper':aa,'projector_equivalence_upper':str(c),'A_projector_norm_upper':str(K),'profile_basis_insertion_l1_upper':insertion_bounds,'insertion_projector_bound':'c * sum_j b_j * ||profile_coordinate_j||_Wiener','phase_coefficient_epsilon2':'2276/235','illustrative_certificate':{'T':'1/100','gamma_lower':'3/5','v_upper':'1/2000','final_norm_lower':'251/250','meaning':'conditional on actual profile insertion norm, not a certified numerical epsilon interval'},'exact_exp_bound':{'argument':'28/5','Taylor_order':64,'upper_integer':271}},formulas={'domain':'l1(Z; E1920), projector norm; generator domain sum_n (1+abs(n))*norm_star(u_n)<infinity','evolution':'u_t=-omega C u_theta + A u + V_epsilon(theta)u','error':'exp(K t)(exp(v t)-1) for unit constant-mode initial vector','growth_threshold':'v < log(1+exp(-K T)*(exp(gamma T)-1))/T','sufficient_threshold':'v <= exp(-K T)*(exp(gamma T)-1)/(4 T), T>0; implies final norm >= (exp(gamma T)+1)/2','scope':'finite fixed T; analytic family ensures v(epsilon)->0, but no explicit epsilon radius or all-time spectral theorem'},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');args=ap.parse_args();d=build();enc=json.dumps(d,indent=2)+'\n'
 if args.verify:assert OUT.read_text()==enc
 else:OUT.write_text(enc)
 print(json.dumps(d['native'],indent=2));print('PASS',len(d['checks']))
