#!/usr/bin/env python3
"""E2 exact action/dual/real-graph controls. No physical star or domain selected."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/'lab/process/e2-action-adjoint-certificates.json'
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 def zero(M):return all(s.simplify(x)==0 for x in M)
 # Entire general two-complex-coordinate Hermitian graph, not selected P.
 x,y,z,v,a,b,c,d,q=s.symbols('x y z v a b c d q',real=True)
 u=s.Matrix([x+s.I*y,z+s.I*v]); P=s.Matrix([[a,c+s.I*d],[c-s.I*d,b]])
 p=u.conjugate().T*P; coords=[x,y,z,v]
 theta=s.Matrix([s.re((p*u.diff(w))[0]).expand() for w in coords]); potential=s.re((u.conjugate().T*P*u)[0])/2
 ck('general Hermitian graph potential',zero(theta-s.Matrix([s.diff(potential,w)for w in coords])))
 ck('general graph real symplectic pullback zero',zero(theta.jacobian(coords)-theta.jacobian(coords).T))
 graph=s.Matrix([x,y,z,v,s.re(p[0]).expand(),s.im(p[0]).expand(),s.re(p[1]).expand(),s.im(p[1]).expand()]); ck('graph real rank4',graph.jacobian(coords).rank()==4)
 ck('positive graph current inherited form',s.expand(s.re((p*u)[0])-(u.conjugate().T*P*u)[0])==0)
 ck('Hermitian positive criteria determinant',s.expand(P.det())==a*b-c*c-d*d)
 # General canonical symplectic form nondegenerate, matching real complex-dual convention.
 O=s.zeros(8)
 for j,sign in [(0,1),(1,-1),(2,1),(3,-1)]:O[j+4,j]=sign;O[j,j+4]=-sign
 ck('real canonical symplectic nondegenerate',O.det()==1)
 ck('direct canonical pullback',zero(graph.jacobian(coords).T*O*graph.jacobian(coords)))
 bad=s.Matrix([[s.I,0],[0,0]]);pb=u.conjugate().T*bad;tb=s.Matrix([s.re((pb*u.diff(w))[0]).expand()for w in coords]);ck('antiHermitian graph detected',not zero(tb.jacobian(coords)-tb.jacobian(coords).T))
 # Boson-dependent P: same graph alone is not joint isotropy.
 Pq=s.diag(1+q,2);pq=u.conjugate().T*Pq; allc=coords+[q]
 tq=s.Matrix([s.re((pq*u.diff(w))[0]).expand()for w in allc]);curl=tq.jacobian(allc)-tq.jacobian(allc).T
 ck('metric dependent graph has mixed curl',not zero(curl));ck('mixed q x coefficient',curl[0,4]==x)
 shift=s.expand((u.conjugate().T*Pq.diff(q)*u)[0]/2);tq[4]=shift
 ck('required boson momentum shift cancels control curl',zero(tq.jacobian(allc)-tq.jacobian(allc).T))
 ck('bosonic shift quadratic in fermions',s.Poly(shift,x,y,z,v).total_degree()==2)
 # Reciprocal symmetry, all generators of the polynomial invariant ring.
 p1,p2=s.symbols('p1 p2');row=s.Matrix([[p1,p2]]);M=u*row;zz=2+3*s.I
 ck('all reciprocal matrix generators invariant',zero((zz*u)*(row/zz)-M))
 ck('rank one relation',s.expand(M.det())==0)
 ck('both one-sided axes map to same zero record',M.subs({p1:0,p2:0})==s.zeros(2)and M.subs({x:0,y:0,z:0,v:0})==s.zeros(2))
 ck('rescaling graph parameter',zero(((zz*u).conjugate().T*(P/(zz*s.conjugate(zz))))-p/zz))
 ell=s.Matrix(2,2,lambda i,j:s.Symbol('l'+str(i)+str(j)))
 dm=(ell*u)*row+u*(-row*ell)
 ck('rank one moment transport commutator',zero(dm-(ell*M-M*ell)))
 ck('bilinear current trace conserved',s.expand(s.trace(dm))==0)
 # Local Noether coefficient, not an assumed global boundary current.
 t=s.symbols('t',real=True);uu=s.Function('u')(t);pp=s.Function('p')(t);aa=s.Function('alpha')(t);AA=s.Function('A')(t);CC=s.Function('C')(t)
 D=lambda f:AA*s.diff(f,t)+CC*f
 ck('localized reciprocal variation is current times gradient',s.simplify(pp/s.exp(aa)*D(s.exp(aa)*uu)-pp*D(uu)-pp*AA*uu*s.diff(aa,t))==0)
 # Independent fixed-background propagation, including nonnormal time variation.
 U=s.Matrix([[1,t],[0,1]])*s.diag(s.exp(t),s.exp(-t));Lt=s.simplify(U.diff(t)*U.inv());Pt=s.simplify(U.inv().conjugate().T*P*U.inv())
 ck('transported positive graph Lyapunov identity',zero(Pt.diff(t)+Lt.conjugate().T*Pt+Pt*Lt))
 ck('transported initial graph',Pt.subs(t,0)==P)
 ck('transport congruence conserved pairing',zero(U.conjugate().T*Pt*U-P))
 ck('dual inverse graph preserved',zero(U.inv().conjugate().T*P-Pt*U))
 ck('growing coordinate retains positive transported norm',s.simplify((U*s.Matrix([1,0])).conjugate().T.dot((Pt.subs({a:1,b:1,c:0,d:0})*U*s.Matrix([1,0])))-1)==0)
 # Neutral Hermitian polarization uses E + conjugate(E*), not holomorphic cotangent E+E*.
 I=s.eye(2);Z=s.zeros(2);H=Z.row_join(I).col_join(I.row_join(Z))/2;Q=I.row_join(I).col_join(I.row_join(-I))
 ck('neutral form congruence signs',Q.conjugate().T*H*Q==s.diag(1,1,-1,-1))
 ck('zero fermion graph contains branch',graph.subs(dict.fromkeys(coords,0))==s.zeros(8,1))
 # Full native E1920 coefficient operators, no dense matrices or spectral truncation.
 n,ops,_,_,_,_,N=fixture();comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];identity={(j,j):n['qI']for j in range(15)}
 ck('full A0 invertible left',comp(n['qinv'](identity),n['qraw'](0))==identity)
 ck('full A0 invertible right',comp(n['qraw'](0),n['qinv'](identity))==identity)
 def simp(A):return {ij:{m:s.simplify(c)for m,c in cl.items()if s.simplify(c)!=0}for ij,cl in A.items()if any(s.simplify(c)!=0 for c in cl.values())}
 def dag(A):
  out={}
  for(i,j),cl in A.items():
   out[j,i]={m:s.conjugate(c)*(-1)**(m.bit_count()*(m.bit_count()-1)//2+sum(1 for k in range(14)if m>>k&1 and n['signs'][k]<0))for m,c in cl.items()}
  return simp(out)
 def block(A,r,c):return {(i+15*r,j+15*c):v for(i,j),v in A.items()}
 Hfull={**block(identity,0,1),**block(identity,1,0)}
 verts,res=john_vertices(n,N);generators={'full_lower':ops['L'],**verts}
 for name,L in generators.items():
  dual=scale(dag(L),-1);K={**block(L,0,0),**block(dual,1,1)}
  ck('native doubled current '+name,not simp(add(comp(dag(K),Hfull),comp(Hfull,K))))
  ck('native dagger involution '+name,dag(dag(L))==simp(L))
 ck('actual quadratic John residual controls reused',all(res))
 # The Noether/dual identity is polynomial in arbitrary L, so higher products and moving
 # bases obey the same identity when their dual is transported, not independently frozen.
 ck('native full lower nontrivial',bool(ops['L']))
 b=s.Matrix([[1,0],[t,1]]);Lb=s.simplify(b*Lt*b.inv()+b.diff(t)*b.inv());Pb=s.simplify(b.inv().conjugate().T*Pt*b.inv())
 ck('moving frame includes derivative term',zero(Pb.diff(t)+Lb.conjugate().T*Pb+Pb*Lb))
 ck('moving frame omission detected',not zero(Pb.diff(t)+(b*Lt*b.inv()).conjugate().T*Pb+Pb*(b*Lt*b.inv())))
 native_hashes={name:hashlib.sha256(json.dumps([[i,j,[[m,str(s.simplify(c))]for m,c in sorted(cl.items())]]for(i,j),cl in sorted(L.items())],separators=(',',':')).encode()).hexdigest()for name,L in generators.items()}
 deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/source_action_deep_geometry.py','lab/process/e2-action-adjoint-preregistration.json','lab/process/d2-common-functional-certificates.json','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/positivity_defect_harness.py','docs/packet-c-common-representation.md','explorations/conditional-build/d2-common-functional-2026-12-08.md']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'native_vertices':list(generators),'native_operator_sha256':native_hashes,'native_carrier_complex':1920,'fermion_real_phase_dimension':7680,'fermion_graph_real_dimension':3840,'neutral_complex_signature':[1920,1920],'unselected_Hermitian_P0_dimension':1920**2,'dimension_ceiling':'finite coefficient family only, not minimal joint datum or full PDE functional count','outcome':'UNDETERMINED','limits':['No P0, physical algebra/state, GNS realization or bosonic boundary law selected.','P(q) control is not a native metric-dependent physical form or adopted repair.','Full native checks are local/frozen coefficient identities, not well-posed PDE or coupled spectral transfer.','Current conservation is signed, conditional on equations and global flux; no positive energy claim.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();r=run()
 if args.write:OUT.write_text(json.dumps(r,indent=2)+'\n')
 if args.verify:assert r==json.loads(OUT.read_text())
 print(json.dumps({k:r[k]for k in ['status','checks','outcome','native_vertices']}))
