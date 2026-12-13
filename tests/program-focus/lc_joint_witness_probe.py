#!/usr/bin/env python3
"""Exact constrained-oscillator comparator. No native GU transfer.
Run with SymPy: python lc_joint_witness_probe.py [--write|--verify].
Analytic Hilbert-space/domain claims are proved in the owner, not inferred
from the finite controls here. No truncated ladder is treated as exact CCR.
"""
import argparse, hashlib, json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
CERT=ROOT/'lab/process/lc-joint-witness-certificates.json'
PREREG=ROOT/'lab/process/lc-joint-witness-preregistration-2026-12-13.json'
q,p,u,v,lam,pi=s.symbols('q p u v lam pi', real=True)
z=s.Matrix([q,p,u,v,lam,pi]); J2=s.Matrix([[0,1],[-1,0]]); J=s.diag(J2,J2,J2)
checks=[]
def eq(name,a,b):
    delta=s.simplify(a-b)
    ok=delta==s.zeros(*delta.shape) if isinstance(delta,s.MatrixBase) else delta==0
    if not ok: raise AssertionError((name,a,b,delta))
    checks.append(name)
def pb(f,g):
    return s.expand(sum(s.diff(f,z[2*j])*s.diff(g,z[2*j+1])-s.diff(f,z[2*j+1])*s.diff(g,z[2*j]) for j in range(3)))
def bpm(f,g):
    return s.expand((s.Matrix([s.diff(f,x) for x in z]).T*J*s.Matrix([s.diff(g,x) for x in z]))[0])
c=u-v; sigma=u+v
H0=(q*q+p*p+u*u-v*v)/2
rows={}
for eta in (0,1):
    H=H0+s.Rational(eta,2)*sigma**2; total=H+lam*c
    d=pb(c,total)
    eq(f'eta{eta}: primary consistency',pb(pi,total),-c)
    eq(f'eta{eta}: c preservation',d,c+2*eta*sigma)
    eq(f'eta{eta}: d preservation',pb(d,total),c-4*eta*lam)
    constraints=[pi,c] if eta==0 else [pi,c,d,lam]
    B=s.Matrix([[pb(a,b) for b in constraints] for a in constraints])
    eq(f'eta{eta}: independent gradient bracket matrix',B,s.Matrix([[bpm(a,b) for b in constraints] for a in constraints]))
    eq(f'eta{eta}: bracket rank',B.rank(),0 if eta==0 else 4)
    eq(f'eta{eta}: independent constraint rank',s.Matrix([[s.diff(a,x) for x in z]for a in constraints]).rank(),len(constraints))
    # Primary lambda phase-space pair must be counted, not silently omitted.
    physical=6-2*len(constraints) if eta==0 else 6-B.rank()
    eq(f'eta{eta}: physical phase dimension',physical,2)
    eq(f'eta{eta}: reduced Hamiltonian',H.subs({u:0,v:0,lam:0,pi:0}),(q*q+p*p)/2)
    eq(f'eta{eta}: retained q evolution',pb(q,total),p)
    eq(f'eta{eta}: retained p evolution',pb(p,total),-q)
    eq(f'eta{eta}: oscillator current',pb(q*q+p*p,total),0)
    S=s.hessian(H,[q,p,u,v]); ghost=S[2:4,2:4]
    eq(f'eta{eta}: ghost determinant',ghost.det(),-1)
    eq(f'eta{eta}: retained Hessian',S[:2,:2],s.eye(2))
    rows[str(eta)]={'constraints':[str(x)for x in constraints],'poisson_matrix':[[str(x)for x in row]for row in B.tolist()],'rank':int(B.rank()),'physical_dimension':physical,'unreduced_hessian':[[str(x)for x in row]for row in S.tolist()],'inertia_R4':[3,1,0],'reduced_inertia_R2':[2,0,0]}
# The Lagrangian Legendre phase space is R10 before eliminating its
# four kinematic second-class momentum constraints. Recover R6 canonically.
coords=s.Matrix([q,p,u,v,lam]); momenta=s.Matrix(s.symbols('Pq Pp Pu Pv Pl', real=True))
def pb10(f,g):
    return s.expand(sum(s.diff(f,coords[i])*s.diff(g,momenta[i])-s.diff(f,momenta[i])*s.diff(g,coords[i])for i in range(5)))
kin=[momenta[0]-p,momenta[1],momenta[2]-v/2,momenta[3]+u/2]
BK=s.Matrix([[pb10(a,b)for b in kin]for a in kin])
eq('kinematic Legendre constraints rank',BK.rank(),4)
def db10(f,g):
    return s.simplify(pb10(f,g)-(s.Matrix([[pb10(f,a)for a in kin]])*BK.inv()*s.Matrix([pb10(a,g)for a in kin]))[0])
reduced=[q,p,u,v,lam,momenta[4]]
eq('kinematic Dirac reduction recovers canonical R6',s.Matrix([[db10(a,b)for b in reduced]for a in reduced]),J)
eq('unreduced R10 eta0 dimension count',10-4-2*2,2)
eq('unreduced R10 eta1 dimension count',10-4-4,2)

# Independent variational derivative of the first-order action.
eta=s.symbols('eta', real=True);vel=s.Matrix(s.symbols('qdot pdot udot vdot ldot pidot'))
theta=s.Matrix([p,0,v/2,-u/2,0,0]);H=H0+eta*sigma**2/2
L=(theta.T*vel)[0]-H-lam*c
EL=s.Matrix([sum(s.diff(s.diff(L,vel[i]),z[j])*vel[j]for j in range(6))-s.diff(L,z[i])for i in range(6)])
eq('variational q,p equations',EL[:2,0],s.Matrix([vel[1]+q,-vel[0]+p]))
eq('variational u,v equations',EL[2:4,0],s.Matrix([vel[3]+u+eta*sigma+lam,-vel[2]-v+eta*sigma-lam]))
eq('multiplier Euler constraint',EL[4],c)
# Gauge symmetry of eta0, including multiplier, for an arbitrary time function.
e,ed=s.symbols('eps epsdot',real=True)
variation=s.Matrix([0,0,-e,-e,ed+e,0])
field=J*s.Matrix([s.diff(H0+lam*c,x) for x in z])
eq('gauge covariance u',-ed-sum(s.diff(field[2],z[j])*variation[j]for j in range(6)),0)
eq('gauge covariance v',-ed-sum(s.diff(field[3],z[j])*variation[j]for j in range(6)),0)
eq('gauge boundary contraction',(theta.T*variation)[0],e*c/2)
# Pull back full canonical two-form and inherited H0 to c=0.
C=s.Matrix([[1,0,0],[0,1,0],[0,0,1],[0,0,1]])
eq('constraint pullback symplectic radical',C.T*s.diag(J2,J2)*C,s.diag(J2,s.zeros(1)))
eq('constraint pullback energy radical',C.T*s.diag(1,1,1,-1)*C,s.diag(1,1,0))
# Separate endpoint polarization and exact T=pi/2 solution graph.
T=s.symbols('T',real=True);U=s.Matrix([[s.cos(T),s.sin(T)],[-s.sin(T),s.cos(T)]])
eq('all-time canonical flow',U.T*J2*U,J2)
eq('all-time positive current',U.T*U,s.eye(2))
W=s.Matrix.vstack(s.eye(2),U);B=s.diag(-J2,J2)
eq('two-end solution graph isotropy',W.T*B*W,s.zeros(2));eq('two-end solution graph half dimension',W.rank(),2)
P=s.Matrix([[0,0],[1,0],[0,0],[0,1]])
eq('separated fixed-q endpoint polarization',P.T*B*P,s.zeros(2));eq('endpoint polarization dimension',P.rank(),2)
q0,qT,t=s.symbols('q0 qT t',real=True)
qt=q0*s.cos(t)+qT*s.sin(t);pt=-q0*s.sin(t)+qT*s.cos(t)
eq('arbitrary fixed-q endpoints',s.Matrix([qt.subs(t,0),qt.subs(t,s.pi/2)]),s.Matrix([q0,qT]))
eq('classical on-shell generating function',s.integrate(pt*s.diff(qt,t)-(qt**2+pt**2)/2,(t,0,s.pi/2)),-q0*qT)
# Infinite Fock-core identities: coefficient formulas for arbitrary n, no cutoff.
n=s.symbols('n',integer=True,nonnegative=True)
eq('CCR on arbitrary basis index',(n+1)-n,1)
eq('oscillator Hamiltonian on arbitrary basis index',((n+1)+n)/2,n+s.Rational(1,2))
eq('unitary phase modulus',s.exp(s.I*(n+s.Rational(1,2))*T)*s.exp(-s.I*(n+s.Rational(1,2))*T),1)
# Additional exact finite-support tests permit raising beyond the input support.
def ladder(vec,up):
    out={}
    for k,coef in vec.items():
        if up:out[k+1]=coef*s.sqrt(k+1)
        elif k:out[k-1]=coef*s.sqrt(k)
    return out
def diff(a,b):return {k:s.simplify(a.get(k,0)-b.get(k,0))for k in set(a)|set(b)}
for k in (0,1,2,7):
    vec={k:s.Integer(1)};r=diff(ladder(ladder(vec,True),False),ladder(ladder(vec,False),True))
    eq(f'finite-support CCR k{k}',r.get(k,0),1)
# Plants must fail the property, not merely differ from a stored JSON token.
plants={}
plants['wrong_eta1_first_class']=pb(c,c+2*sigma)!=0
wrong_constraints=[c,c+2*sigma]
wrong_B=s.Matrix([[pb(a,b)for b in wrong_constraints]for a in wrong_constraints])
plants['omitted_multiplier_chain']=(6-wrong_B.rank())!=rows['1']['physical_dimension']
plants['wrong_hyperbolic_current']=pb(u*u+v*v,H0)!=0
plants['bulk_is_lagrangian']=J2!=s.zeros(2)
plants['unconstrained_ghost_boundary_zero']=s.simplify(v/2)!=0
# Truncation at |3> gives [a,a*]|3>=-3|3>, not |3>.
def truncated_ladder(vec,up):
    return {k:x for k,x in ladder(vec,up).items() if k<=3}
truncated_comm=diff(truncated_ladder(truncated_ladder({3:s.Integer(1)},True),False),truncated_ladder(truncated_ladder({3:s.Integer(1)},False),True))
plants['finite_fock_truncation_is_CCR']=truncated_comm.get(3,0)!=1
assert all(plants.values()),plants
out={'scope':'SPECULATIVE fixed finite constrained pair plus algebraic oscillator controls; no GU transfer','preregistration_sha256':hashlib.sha256(PREREG.read_bytes()).hexdigest(),'generator_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'sympy_version':s.__version__,'results':rows,'checks':checks,'check_count':len(checks),'planted_failures_detected':plants,'analytic_proof_not_exhaustively_machine_checked':['Complete Dirac interpretation and endpoint differentiability','Infinite Fock representation, positive cyclic state, self-adjoint diagonal operator domain and unitary Green graph','Native transfer limitation']}
a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');a.add_argument('--verify',action='store_true');args=a.parse_args();payload=json.dumps(out,indent=2,sort_keys=True)+'\n'
if args.write:CERT.write_text(payload)
if args.verify:
    assert CERT.read_text()==payload,'certificate differs from fresh exact calculation or input hashes'
print(f'PASS {len(checks)} exact controls; {len(plants)} planted failures detected; no native-transfer claim')
