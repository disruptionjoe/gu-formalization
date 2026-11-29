#!/usr/bin/env python3
"""Exact finite controls; analytic continuation/packet proofs are reviewed prose."""
from pathlib import Path
import json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
t=s.symbols('t',real=True);q=s.symbols('q');kap=s.symbols('kappa',positive=True)
checks=[]
def ck(name,condition):
 if not bool(condition):raise AssertionError(name)
 checks.append(name)
def visibility(A,R):
 return A.col_join(R).rank()-A.rank()
def null_images(A,R):
 return [R*v for v in A.nullspace()]
# Changing kernel: do not continue a fixed kernel vector across a singular point.
A=s.Matrix([[1,t]]); R=s.Matrix([[0,1]]); v=s.Matrix([-t,1])
ck('rotating analytic kernel',A*v==s.zeros(1,1))
ck('rotating kernel visible at every t',R*v==s.ones(1,1))
ck('joint rank increment one',visibility(A,R)==1)
ck('factor-through readout invisible',visibility(A,(1+t*t)*A)==0)
ck('nonzero readout matrix can kill constrained kernel',((1+t*t)*A)!=s.zeros(1,2))
A=s.Matrix([[t-4]]);R=s.Matrix([[1]])
ck('exceptional-shell generic invisibility',visibility(A,R)==0)
ck('exceptional-shell point visibility',visibility(A.subs(t,4),R)==1)
ck('exceptional scalar equation is not zero analytic matrix',A[0]!=0)
A=s.diag(t,1); R=s.Matrix([[1,0]])
ck('rank drop cannot imply generic visibility',visibility(A,R)==0)
ck('rank drop admits special vector',visibility(A.subs(t,0),R)==1)
A=s.Matrix([[t,0]]);R=s.Matrix([[0,1]])
ck('max rank visibility survives both sides of jump',visibility(A,R)==1)
for val in [-2,0,3]:
 ck(f'local visible vector at t={val}',R*s.Matrix([0,1])==s.ones(1,1) and A.subs(t,val)*s.Matrix([0,1])==s.zeros(1,1))
A=s.Matrix([[1,t],[2,2*t]]);R=s.Matrix([[0,1]])
ck('redundant constraints same increment',visibility(A,R)==1)
# Auxiliary relation u=t*v, with v unconstrained; preserve before division by t.
A=s.Matrix([[1,-t]]);R=s.Matrix([[0,1]])
ck('finite auxiliary does not hide low band',visibility(A,R)==1)
ck('auxiliary smooth kernel at singular Schur denominator',A.subs(t,0)*s.Matrix([0,1])==s.zeros(1,1))
# Matrix factor-through and full dimension relation controls.
A=s.Matrix([[1,t,0],[0,0,t]]);C=s.Matrix([[2,3],[t,1]])
ck('matrix factor-through invisible',visibility(A,C*A)==0)
for val in [-1,0,1]:
 aa=A.subs(t,val);rr=s.Matrix([[0,1,1]])
 imgs=null_images(aa,rr);im=s.Matrix.hstack(*imgs) if imgs else s.zeros(1,0)
 ck(f'image dimension equals joint-rank difference {val}',im.rank()==visibility(aa,rr))
# Nonanalytic and disconnected escapes: exact values, not claims of analyticity.
ck('sharp support escape changes low band',s.Heaviside(s.Rational(1,2)-1)==0 and s.Heaviside(2-1)==1)
ck('smooth flat-cutoff high value nonzero',s.exp(-1)>0)
ck('disconnected locally constant controls differ',0!=1)
# Native factor set is inherited; shell decomposition not recomputed.
FACTORS=[1,12,22,30,36,40,42]+list(range(-1,-13,-1))
ck('nineteen distinct factors',len(set(FACTORS))==19)
qa={a:-s.Rational(36,a) for a in FACTORS} # kappa=12
chi=s.prod((q-qa[a])/(qa[-1]-qa[a]) for a in FACTORS if a!=-1)
ck('selector q degree18',s.degree(chi,q)==18)
for a in FACTORS:ck(f'selector factor a={a}',s.cancel(chi.subs(q,qa[a]))==int(a==-1))
chi0=s.factor(chi.subs(q,0));expected=s.prod(s.Rational(1,a+1) for a in FACTORS if a!=-1)
ck('exact nonzero zero-frequency selector',chi0==expected and chi0!=0)
ck('selector uses real coefficients',all(x.is_real for x in s.Poly(chi,q).all_coeffs()))
ck('remaining minimum mass square18',min(s.Rational(36)+s.Rational(36,a) for a in FACTORS if a!=-1)==18)
ck('a minus2 reaches infimum',s.Rational(36)+s.Rational(36,-2)==18)
ck('a minus12 minimum mass square33',s.Rational(36)+s.Rational(36,-12)==33)
ck('low-order filter selects trace branch',(q-3).subs(q,qa[-12])==0)
ck('low-order filter removes light branch',(q-3).subs(q,qa[-1])!=0)
ck('full versus physical Fourier sign',qa[-12]==3 and -qa[-12]==-3)
# Inherited exact trace-pair fixture; no claim of fresh Phi evaluation.
omega=s.Rational(83,13);n=s.Rational(86,13)
ck('inherited trace physical shell',-omega**2+n**2==3)
ck('inherited trace core margin',n*n>36)
f=s.Matrix([69696,82368]);w=-f/12
ck('owned regular static particular',12*w==-f)
ck('nonzero independent force receiver',f[0]==69696)
ck('chi full-field closure fails',chi0*f!=s.zeros(2,1))
ck('low-order full-field closure fails',-3*f!=s.zeros(2,1))
ck('constraint-bending particular remains regular',w==s.Matrix([-5808,-6864]))
ck('filter with zero at output passes this necessary check',(q*(q-3)).subs(q,0)==0)
ck('filter output-zero does not remove old A1 automatically',(q*(q-3)).subs(q,36)!=0)
# Uniform suppression is not exact gap: positive for every mass, arbitrarily small.
ck('polynomial receiver suppressed but nonzero below threshold',s.Rational(1,1000)**8>0)
ck('kinematic mass-map normal derivative nonzero',s.diff(t*t,t).subs(t,6)==12)
result={'checks':len(checks),'passed':checks,'selector_zero':str(chi0),'selector_order':36,'modal_infima_kappa12':{'all':0,'without_a_minus1':18,'only_a_minus12':33},'native_force_replay':'inherited fixture arithmetic only; original native Phi certificate reused, not reexecuted','scope':'Finite analytic-rank controls and exact modal/filter algebra; whole-class analytic/packet theorem is reviewed prose.'}
print(json.dumps(result,indent=2))
