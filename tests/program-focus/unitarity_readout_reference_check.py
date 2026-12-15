#!/usr/bin/env python3
"""Reference finite algebra only; native science is reused, not re-certified."""
from pathlib import Path
import json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
t=s.symbols('t', real=True)
g=s.Function('g')(t)
checks=0

def eq(a,b):
    global checks
    if isinstance(a,s.MatrixBase):
        assert all(s.simplify(x)==0 for x in a-b), (a,b)
    else:
        assert s.simplify(a-b)==0, (a,b)
    checks+=1

def different(a,b):
    global checks
    assert a!=b
    checks+=1

A=s.Matrix([[0,1],[-1,0]])
O=s.Matrix([[1,0]]);J=O.T;Q=s.eye(2)-J*O;w=s.Matrix([0,1])
U=s.Matrix([[s.cos(t),s.sin(t)],[-s.sin(t),s.cos(t)]])
eq(A.H,-A);eq(U.H*U,s.eye(2));eq(U.diff(t),A*U)
eq(O*J,s.eye(1));eq(O*w,s.zeros(1,1));eq(O*A*w,s.ones(1,1))
eq(O*U*w,s.Matrix([s.sin(t)]))
H=O.H*s.Matrix([[g]])*O
C=H.diff(t)+A.H*H+H*A
eq(C*w,O.H*s.Matrix([[g]])*O*A*w)
eq(C*w,s.Matrix([g,0])) # no g(t)>0 can annihilate this vector
moving_basis=s.exp(t)*O
eq((moving_basis.diff(t)+moving_basis*A)*Q,s.exp(t)*O*A*Q)
Ot=O*U.H
eq(Ot*U,O);eq(Ot.diff(t)+Ot*A,s.zeros(1,2))
Ht=Ot.H*Ot
eq(Ht.diff(t)+A.H*Ht+Ht*A,s.zeros(2))
leak=((O*U*w).H*(O*U*w))[0]
eq(leak.diff(t,2).subs(t,0)/2,1)
# Closed but growing quotient: moving norm succeeds, fixed positive norm fails.
B=s.diag(1,-1)
G=s.diag(s.exp(-2*t),s.exp(2*t))
eq(G.diff(t)+B.H*G+G*B,s.zeros(2))
v=s.Matrix([1,0]);eq((v.H*(B.H+B)*v)[0],2)
# An indefinite zero-norm vector need not be in the radical.
Oi=s.eye(2);Gi=s.diag(1,-1);vi=s.Matrix([1,1])
eq(vi.H*Oi.H*Gi*Oi*vi,s.zeros(1))
different(Oi.H*Gi*Oi*vi,s.zeros(2,1))
# General fixed-O conservation reduces to quotient equation when OA=BO.
a,b,c,d,e,f,h,i=s.symbols('a b c d e f h i',real=True)
Oc=s.Matrix([[1,0,0],[0,1,0]]);Jc=Oc.T;Qc=s.eye(3)-Jc*Oc
Ac=s.Matrix([[a,b,0],[c,d,0],[e,f,h]])
Bc=Ac[:2,:2];G1=s.diag(s.exp(t),s.exp(-t));H1=Oc.H*G1*Oc
eq(Oc*Ac*Qc,s.zeros(2,3))
eq(H1.diff(t)+Ac.H*H1+H1*Ac,Oc.H*(G1.diff(t)+Bc.H*G1+G1*Bc)*Oc)
# Invertible output basis leaves kernel and defect covariance intact.
M=s.Matrix([[1,t],[0,1]]);O2=M*Oc;J2=Jc*M.inv()
eq(s.eye(3)-J2*O2,Qc)
Ag=s.Matrix([[a,b,c],[d,e,f],[h,i,1]])
eq((O2.diff(t)+O2*Ag)*Qc,M*Oc*Ag*Qc)
# Interval endpoint Green form: matched phase cancels, zero endpoints are not maximal.
theta=s.symbols('theta',real=True)
f0,h0=s.symbols('f0 h0',complex=True)
f1=s.exp(s.I*theta)*f0;h1=s.exp(s.I*theta)*h0
eq(s.conjugate(f1)*h1-s.conjugate(f0)*h0,0)
x=s.symbols('x',real=True)
# Two adjoint deficiency solutions are square-integrable on this finite interval.
eq(-s.I*s.diff(s.exp(x),x),-s.I*s.exp(x))
eq(-s.I*s.diff(s.exp(-x),x),s.I*s.exp(-x))
# Source evidence consumption only, not a replacement for lc_view_jets_probe --verify.
n=json.loads((ROOT/'lab/process/lc-view-jets-certificates.json').read_text())
assert [r['direction']for r in n['directions']if r['defect_zero']]==list(range(1,6))
assert [r['direction']for r in n['directions']if not r['defect_zero']]==list(range(6,14))
assert n['witness']['square_scalar']=='9/4'
assert n['witness']['complex_response_rank_lower_bound']==128
checks+=4
# Planted false inferences: each must be rejected by the exact controls.
false_claims=[O*A*Q==s.zeros(1,2), C.subs(g,1)==s.zeros(2),
              (B.H+B)==s.zeros(2), Oi.H*Gi*Oi*vi==s.zeros(2,1),
              s.simplify(leak)==0]
assert not any(false_claims)
print(f'PASS {checks} exact reference/evidence checks; 5 false-inference controls rejected')
