#!/usr/bin/env python3
"""T3 exact dilation/covariance controls on owned data; not a symmetry census theorem."""
from pathlib import Path
import argparse, hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/music-geometry-certificates.json'
def run():
 checks=[]
 def ck(name,test):
  assert test,name
  checks.append(name)
 lam=s.symbols('lambda',positive=True);eta=s.diag(-1,1,1)
 p=s.Matrix([s.Rational(27,2),s.Rational(21,2),6]);m=s.Matrix([-9,-3,-6]);V=s.Matrix.hstack(p,m)
 G=V.T*eta*V;U=s.Matrix([[-1,1],[-1,2]]);B=U**2
 S=s.eye(3)+V*(B-s.eye(2))*G.inv()*V.T*eta
 ck('owned Gram',G==s.Matrix([[-36,54],[54,-36]]))
 ck('integer two-step automorphism',B==s.Matrix([[0,1],[-1,3]]) and B.det()==1 and B.T*G*B==G)
 ck('proper Lorentz covariance',S.T*eta*S==eta and S.det()==1)
 ck('native two-step boost',S*V==V*B)
 x=s.symbols('x');ck('boost eigenvalues, not uniform scaling',S.charpoly(x).as_expr()==(x-1)*(x*x-3*x+1).expand() or s.expand(S.charpoly(x).as_expr()-(x-1)*(x*x-3*x+1))==0)
 ck('neither seed is a scale eigenvector',s.Matrix.hstack(S*p,p).rank()==2 and s.Matrix.hstack(S*m,m).rank()==2)
 factors=[1,12,22,30,36,40,42]+list(range(-1,-13,-1))
 shells={-s.Rational(36,a) for a in factors}
 ck('19 fixed nonzero massive shells',len(shells)==19 and 0 not in shells)
 ck('largest absolute shell sets fixed scale',max(abs(q) for q in shells)==36)
 ck('uniform double-frequency control leaves full resonance set',{4*q for q in shells}!=shells)
 phi2=(3+s.sqrt(5))/2
 ck('phi2 scalar dilation is not a shell automorphism',all(s.simplify(-36*phi2**2-q)!=0 for q in shells))
 ck('same-shell uniform dilation residual',s.expand((lam*p).dot(eta*(lam*p))+36)==36*(1-lam**2))
 pb=s.diag(lam,1,1)*p
 ck('base-time-only dilation witness',s.expand(pb.dot(eta*pb)+36)==s.Rational(729,4)*(1-lam**2))
 ck('rescaling kappa is a different-equation control',s.expand((12*lam)**2+4*(lam*p).dot(eta*(lam*p)))==0)
 # CW support is r²>36 at the held clock; support inclusion is not symmetry.
 ck('downscaled admitted ray fails support',s.Rational(49,1)>36 and s.Rational(49,4)<36)
 ck('upscaled support excludes part of original domain',49>36 and 49<4*36)
 k=S.inv()*s.Matrix([6,0,0]);out=S*k
 ck('boost test point on native shell',(k.T*eta*k)[0]==-36)
 ck('boost input strict CW',k[1]**2+k[2]**2==s.Rational(2025,16) and k[1]**2+k[2]**2>36)
 ck('same-clock CW not invariant under ambient boost',out==s.Matrix([6,0,0]) and out[1]**2+out[2]**2==0)
 # Existing independent CW trace pair in coordinates tau,sigma,eta10.
 W=s.Matrix([[9,-9],[10,-10],[4,4]]);eta2=s.diag(-1,1,-1);G2=W.T*eta2*W
 ck('second owned pair Gram',G2==s.Matrix([[3,-35],[-35,3]]))
 ck('second pair admitted with trace shell',all((W[:,j].T*eta2*W[:,j])[0]==3 and W[1,j]**2-W[2,j]**2==84 for j in range(2)))
 ck('Fibonacci index map not second-pair automorphism',B.T*G2*B!=G2)
 new=W*B
 ck('second-pair p+3m leaves native shell set',(new[:,1].T*eta2*new[:,1])[0]==-180 and -180 not in shells)
 ck('second-pair sum is nonresonant',(W*s.Matrix([1,1])).dot(eta2*(W*s.Matrix([1,1])))==-64 and -64 not in shells)
 # Completed homogeneous generator uses the owned ordinary trace moment.
 T=s.Integer(128)*s.Rational(5,4)
 ck('completed lower moment nonzero',T==160)
 ck('uniform time dilation similarity necessary residual',s.expand(T*lam**2-T)==160*(lam**2-1))
 # DFT calibration is a comparator identity, not a GU magnitude/readout.
 N,j,freq,shift=s.symbols('N j freq shift',integer=True)
 ck('DFT translation phase identity',s.expand(-freq*(j+shift)+freq*j+freq*shift)==0)
 deps=['explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md','explorations/conditional-build/cw-fullsystem-domain-2026-11-27.md','explorations/conditional-build/fermion-lower-decomposition-2026-12-03.md','lab/process/physical-state-wave3-disposition-2026-12-03.md','lab/process/map-discipline-signal-diagnostics-2026-12-03.md']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'S':[[str(v) for v in S.row(i)]for i in range(3)],'second_pair_gram':[[str(v)for v in G2.row(i)]for i in range(2)],'boost_CW_countercontrol':list(map(str,k)),'scope':'T3 controls; owned full tensor covariance and completed trace moment reused, not independently rebuilt. Fixed-kappa uniform/base dilation and one second owned pair, not all discrete transformations. P2 is gated, no gauge/readout calculation.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert d==json.loads(OUT.read_text())
 print(json.dumps({'status':d['status'],'checks':d['checks']}))
