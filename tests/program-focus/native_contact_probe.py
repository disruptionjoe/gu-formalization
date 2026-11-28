#!/usr/bin/env python3
"""Exact finite native-contact controls; domain/source transfer is reviewed prose."""
import argparse, hashlib, json
from pathlib import Path
import sympy as s
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--output',type=Path);a=p.parse_args();checks=[]
def zero(name,x):
    vals=list(x) if isinstance(x,s.MatrixBase) else [x]
    assert all(s.simplify(v)==0 for v in vals),name
    checks.append(name)
def truth(name,x):
    assert bool(x),name
    checks.append(name)
c,d,t=s.symbols('c d t')
zero('trace map composition',d*t+c*(t+4*d*t)-(c+d+4*c*d)*t)
zero('trace inverse',s.Rational(5,2)-s.Rational(5,22)+4*s.Rational(5,2)*(-s.Rational(5,22)))
zero('trace reversal involution',-1+4*s.Rational(1,4))
zero('target lift coefficient',s.Rational(5,2)-s.Rational(1,2)+4*s.Rational(5,2)*(-s.Rational(1,2))+3)
zero('pure trace eigenvalue',1+4*s.Rational(5,2)-11)
g=s.diag(-1,1,1,1)
P=s.Matrix([[2,1,3,0],[1,5,-2,1],[3,-2,7,4],[0,1,4,-3]])
Q=s.Matrix([[3,2,-1,4],[2,-2,1,0],[-1,1,6,3],[4,0,3,5]])
tr=lambda x:s.trace(g*x)
pair=lambda x,y:s.trace(g*x*g*y)
tp,tq=tr(P),tr(Q)
for signs in [[1]*6+[-1]*4,[1]*10]:
    k=s.diag(*signs)
    cp=P-g*tp/2;cq=Q-g*tq/2;vp=-k*tp/2;vq=-k*tq/2
    zero('ambient Gram '+str(signs),pair(cp,cq)+s.trace(k*vp*k*vq)-pair(P,Q)-s.Rational(5,2)*tp*tq)
    seed=P-g*tp/2;seedtrace=tr(seed)
    zero('trace reversed horizontal lift '+str(signs),seed-g*seedtrace/2-P)
    zero('trace reversed vertical lift '+str(signs),-k*seedtrace/2-k*tp/2)
    zero('lifted curvature pairing '+str(signs),pair(Q-g*tq/2,P)+s.trace(k*(-k*tq/2)*k*(k*tp/2))-pair(Q,P)+3*tq*tp)
# Flat conserved-symbol controls in timelike, spacelike and mixed non-null directions.
for n,pv in enumerate([s.Matrix([0,0,0,1]),s.Matrix([1,0,0,0]),s.Matrix([2,1,1,1])]):
    z=(pv.T*g*pv)[0];proj=s.eye(4)-pv*(pv.T*g)/z
    T=proj*P*proj.T;t0=tr(T);D=g*z-pv*pv.T
    def ric(h):
        hp=h*g*pv
        return (pv*hp.T+hp*pv.T-z*h-pv*pv.T*tr(h))/2
    def ein(h):return ric(h)-g*tr(ric(h))/2
    zero('seed conservation '+str(n),pv.T*g*T)
    zero('Einstein conserved symbol '+str(n),ein(T)+z*T/2-D*t0/2)
    zero('conformal symbol '+str(n),ein(g*t0)-D*t0)
    zero('gauge symbol '+str(n),ein(pv*pv.T))
    R=T+s.Rational(5,2)*g*t0
    zero('target full symbol '+str(n),-2*ein(R)-(z*T-6*D*t0))
    truth('horizontal-only mutation '+str(n),ein(R)!=ein(T))
# Exact dS coefficient algebra after covariant S[T], S[g f], and S[Hess f] identities.
A,al,be,K,z=s.symbols('A al be K z');B=A+(6*al+24*be)*K
zero('general scalar channel',B-2*al*(z+3*K)-2*be*(3*z+12*K)-(A-2*(al+3*be)*z))
zero('wedge scalar channel',(A-2*(al+3*be)*z).subs(be,5*al/2)-(A-17*al*z))
u,v,w=s.symbols('u v w')
zero('native contact balance',-(u/2+v+w/2)+3*u+(v+w/2-s.Rational(5,2)*u))
zero('isotropic normal target',-(s.Rational(1,2)+5/s.Integer(2))+3)
truth('horizontal only wrong ratio',-s.Rational(1,2)!=-3)
weights=[s.Rational(5,8),s.Rational(3,8)];radii=[s.Rational(1,2),s.Rational(3,2)]
U=sum(q*r for q,r in zip(weights,radii));V=-3*U
zero('shared weighted balance',V+3*U)
zero('weighted atom normalization',U-s.Rational(7,8))
truth('ratio alone not amplitude',U!=sum(weights))
# Noncommuting symmetric controls of the full paired exchange, not just a scalar toy.
for n,S in enumerate([s.Matrix([[2,1,0],[1,3,1],[0,1,4]]),s.Matrix([[-2,1,0],[1,3,1],[0,1,4]])]):
    R=s.Matrix([[2,0,1],[0,3,0],[1,0,4]]);bb=s.Rational(7);aa=s.Rational(1,3)
    L=bb*s.eye(3)-2*aa*S*R;E=L*S
    truth('noncommutation control '+str(n),S*R!=R*S)
    zero('symmetric full operator '+str(n),E-E.T)
    zero('right inverse compatibility '+str(n),E.inv()*L-S.inv())
    zero('paired exchange '+str(n),L.T*E.inv()*L-bb*S.inv()+2*aa*R)
    truth('wrong detector mutation '+str(n),E.inv()*L!=L.T*E.inv()*L)
    truth('wrong commuting mutation '+str(n),L!=L.T)
# General off-shell bilinear span is an annihilator proof, not a numerical census.
# Calibration: Pauli Clifford vectors are faithful; a degenerate projection loses span.
gam=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
gram=s.Matrix([[s.trace(x*y)/2 for y in gam] for x in gam])
zero('faithful Clifford Gram control',gram-s.eye(3))
truth('Clifford span rank',s.Matrix.hstack(*[s.Matrix(list(x)) for x in gam]).rank()==3)
truth('projected span mutation',s.Matrix.hstack(*[s.Matrix([x[0,0]]) for x in gam]).rank()<3)
deps=['explorations/conditional-build/wedge-material-matching-2026-11-28.md','explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md','explorations/conditional-build/source-prescription-current-2026-11-13.md','lab/active-research/joe-directed/prediction-kickoff/matter-light-reciprocity-2026-10-27.md']
res={'status':'PASS','checks':len(checks),'check_names':checks,'dependencies':[{'ref':x,'sha256':hashlib.sha256((a.repo/x).read_bytes()).hexdigest()}for x in deps],'ceiling':'Finite exact controls. Covariant identities, faithful full-Dirac span proof, domains and physical source/detector transfer are reviewed prose; no numerical controls promoted to full-class proof.'}
if a.output:a.output.write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({'status':res['status'],'checks':len(checks)}))
