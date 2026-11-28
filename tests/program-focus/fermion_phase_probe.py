#!/usr/bin/env python3
"""Finite source-support and phase/reality/reduction controls; no physical spectrum.
Run with SymPy. JSON is deterministic and includes source dependency hashes.
"""
from pathlib import Path
import hashlib, json
import sympy as s

root = Path(__file__).resolve().parents[2]
checks = {}
def check(name, value):
    checks[name] = bool(value)
    assert value, name
def zero(m):
    return all(s.simplify(x) == 0 for x in m)

source = 'lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md'
src = (root/source).read_text()
row = [1, 0, 3, 2]  # barred names relative to columns zeta+,zeta-,nu+,nu-
deriv = [(0,1),(0,3),(1,0),(1,2),(2,1),(3,0)]
mix = [(0,0),(0,2),(1,1),(1,3),(2,0),(3,1)]
check('source row order custody', '(bar-zeta-minus, bar-zeta-plus, bar-nu-minus, bar-nu-plus)' in src)
check('source column order custody', '(zeta-plus, zeta-minus, nu-plus, nu-minus)' in src)
check('source derivative locations custody', '(0,1), (0,3), (1,0), (1,2), (2,1), (3,0)' in src)
def incidence(cells, rows=row):
    return s.Matrix([[int(j==c)-int(j==rows[r]) for j in range(4)] for r,c in cells])
D = incidence(deriv)
check('derivative rank two', D.rank()==2)
check('plus component charge', D*s.Matrix([1,0,1,0]) == s.zeros(6,1))
check('minus component charge', D*s.Matrix([0,1,0,1]) == s.zeros(6,1))
check('wrong unreversed rows detected', incidence(deriv, list(range(4))).rank()==3)
ranks = []
for mask in range(64):
    cells=deriv+[v for i,v in enumerate(mix) if mask & (1<<i)]
    ranks.append(incidence(cells).rank())
check('all sixty four cross support strata', ranks==[2]+[3]*63)
check('common charge survives all source cells', incidence(deriv+mix)*s.ones(4,1)==s.zeros(12,1))
se = [(2,2),(2,3),(3,2),(3,3)]
check('balanced southeast never removes common phase', incidence(deriv+mix+se)*s.ones(4,1)==s.zeros(16,1))
def independent_incidence(cells):
    return s.Matrix([[int(j==r)+int(j==4+c) for j in range(8)] for r,c in cells])
check('eight independent field phases derivative rank six', independent_incidence(deriv).rank()==6)
check('eight independent field phases generic rank seven', independent_incidence(deriv+mix).rank()==7)
check('southeast diagonal positions connect opposite names', all(incidence(deriv+[v]).rank()==3 for v in [(2,2),(3,3)]))
check('southeast off diagonal positions preserve components', all(incidence(deriv+[v]).rank()==2 for v in [(2,3),(3,2)]))

# Full first-order calibration, form block then scalar. d*=-iota partial.
x,y,p,q,a,b=s.symbols('x y p q a b', real=True)
xi=s.Matrix([x,y]); phi=s.Matrix([p,q]); wedge=s.Matrix([[-y,x]])
S=(phi*wedge).row_join(xi).col_join(s.Matrix([[x,-y,0]]))
V=s.I*S
check('full central vertex including SW', V[2,0]==s.I*x and V[2,1]==-s.I*y)
wrong=V.copy();wrong[2,0]*=-1;wrong[2,1]*=-1
check('coefficient adjoint mutant fails full vertex', not zero(wrong-V))
psi=s.Matrix(s.symbols('u0:3')); bar=s.Matrix(1,3,s.symbols('v0:3'))
dp=s.Matrix(s.symbols('du0:3')); db=s.Matrix(1,3,s.symbols('dv0:3'))
check('local phase variation full operator', s.expand((-s.I*a*bar*(S*dp))[0]+(bar*(s.I*a*S*dp+s.I*b*S*psi))[0]-(s.I*b*bar*S*psi)[0])==0)
check('density Ward product identity', s.expand((db*S*psi+bar*S*dp)[0]-((db*S)*psi)[0]-(bar*(S*dp))[0])==0)
check('omitting NW changes current', s.expand((bar[:,:2]*(phi*wedge)*psi[:2,:])[0])!=0)

# Noncommuting block Schur control, no PDE inverse claimed.
A=s.Matrix([[2,1],[0,3]]);B=s.Matrix([[1,2],[3,1]]);C=s.Matrix([[0,1],[2,1]]);E=s.Matrix([[1,0],[0,0]])
Q=E+C*A.inv()*B
M=A.row_join(B).col_join((-C).row_join(E))
L=s.eye(2).row_join(s.zeros(2)).col_join((C*A.inv()).row_join(s.eye(2)))
R=s.eye(2).row_join(-A.inv()*B).col_join(s.zeros(2).row_join(s.eye(2)))
check('Schur both sides ordered', L*M*R==s.diag(A,Q))
check('matrix order mutant detected', C*A.inv()*B != B*A.inv()*C)
z=s.Rational(3,5)+s.I*s.Rational(4,5)
u=s.Matrix([1+s.I,2-s.I]);v=s.Matrix([[2+s.I,1-2*s.I]])
check('effective bilinear phase preserved', zero((v/z)*Q*(z*u)-v*Q*u))
check('nonzero southeast same phase', zero((v/z)*E*(z*u)-v*E*u))
check('singular heavy block detected', s.Matrix([[1,1],[1,1]]).det()==0)
t=s.symbols('t', real=True)
At=A+t*s.Matrix([[1,0],[1,2]]); Bt=B+t*s.eye(2); Ct=C+t*s.Matrix([[1,2],[0,1]]); Et=E+t*s.diag(1,-1)
Ai=At.inv(); Qt=Et+Ct*Ai*Bt
dQ=Et.diff(t)+Ct.diff(t)*Ai*Bt-Ct*Ai*At.diff(t)*Ai*Bt+Ct*Ai*Bt.diff(t)
check('full reduced vertex differentiates inverse', zero(Qt.diff(t)-dQ))
check('omitted inverse derivative detected', not zero((Ct*Ai*At.diff(t)*Ai*Bt).subs(t,0)))

# The two already-owned local K77 graph horns; no global graph evolution claim.
u4=s.Matrix([1+s.I,2-s.I,3+2*s.I,-1+s.I])
for name,P in [('symmetric',s.eye(4)),('skew horn line',s.diag(1,-1,-1,1))]:
    rowval=P*s.conjugate(u4)
    check(name+' graph phase covariance', zero(P*s.conjugate(z*u4)-rowval/z))
    check(name+' doubled exchange squares one', zero(P.inv()*s.conjugate(P*s.conjugate(u4))-u4))
check('single real locus not phase invariant', s.conjugate(z)!=z)
J=s.Matrix([[0,1],[-1,0]])
check('quaternionic single fixed vector obstruction core', J*J==-s.eye(2))

# Grassmann coefficient controls: bilinear weight, not commuting psi^2.
M2=s.Matrix([[0,1],[-1,0]])
check('same charge pair coefficient changes', z**2*M2!=M2)
check('charge minus two compensator restores coefficient', zero(z**(-2)*(z**2*M2)-M2))
U=s.diag(z,1/z)
check('opposite charge Grassmann pair survives', s.simplify(U.T*M2*U)==M2)
check('central adjoint coefficient neutral', zero((z*s.eye(2))*A*(s.eye(2)/z)-A))
check('conjugating observation fails same-charge intertwining', s.conjugate(z)!=z)
check('real part observation fails complex linearity', s.re(s.I)!=s.I*s.re(1))
deps=[source,'lab/active-research/joe-directed/majorana-126-neutrino/sn2-neutral-reality-charge-admissibility-2026-08-16.md']
out={'checks':len(checks),'all_pass':all(checks.values()),'controls':checks,'support_strata':64,'derivative_null_basis':[[1,0,1,0],[0,1,0,1]],'generic_null_basis':[[1,1,1,1]],'dependencies':{p:hashlib.sha256((root/p).read_bytes()).hexdigest()for p in deps}}
print(json.dumps(out,indent=2))
