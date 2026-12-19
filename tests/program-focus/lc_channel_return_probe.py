"""Exact omitted-channel return on the previously owned M1 compression only."""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
import lc_four_particle_probe as old
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(n,v):
  assert v,n
  checks.append(n)
 states=[(j,j)for j in range(5)]
 V=s.Matrix([[old.matrix_element(a,b)for b in states]for a in states])
 inherited=json.loads((ROOT/'lab/process/lc-four-particle-certificates.json').read_text())
 ck('owned whole matrix replay',[[str(x)for x in row]for row in V.tolist()]==inherited['V'])
 H=V+s.diag(*[2*j for j in range(5)])
 E=H.extract([1,2,3,4],[1,2,3,4]);g=H.extract([1,2,3,4],[0]);z=s.I
 ck('only vacuum-to-four source',g==s.Matrix([0,s.Rational(3,4),0,0]))
 ck('Hermitian excitation compression',E==E.T)
 # Inside excitation space, the kept four-particle slot is index1.
 rest=[0,2,3];D=E.extract(rest,rest);b=E.extract(rest,[1]);d=E[1,1];R=(D-z*s.eye(3)).inv()
 sigma=s.simplify((b.T*R*b)[0]);gamma=s.simplify((R*b).conjugate().dot(R*b))
 ck('omitted-return imaginary identity',s.simplify(s.im(sigma)-gamma)==0)
 ck('strict positive omitted return',gamma>0)
 ck('all owned omitted channels present',all(x!=0 for x in b))
 w=(E-z*s.eye(4)).inv()*g
 sigvac=s.simplify((g.T*w)[0]);weight=s.simplify(w.conjugate().dot(w))
 d_eff=d-z-sigma;g4=g[1]
 ck('Schur kept amplitude',s.simplify(w[1]-g4/d_eff)==0)
 ck('reconstruct omitted amplitudes',all(s.simplify(w[j]+(R*b)[i]*w[1])==0 for i,j in enumerate(rest)))
 ck('full weight imaginary identity',s.simplify(s.im(sigvac)-weight)==0)
 reconstructed=s.simplify(g4*g4*(1+gamma)/(d_eff*s.conjugate(d_eff)))
 ck('full weight includes channel norm',s.simplify(weight-reconstructed)==0)
 four_only=s.Rational(9,2132)
 ck('four-only reference authenticated',g4*g4/(d*d+1)==four_only)
 ck('restoring channels changes weight',weight!=four_only)
 ck('drop return rejected',s.simplify(w[1]-g4/(d-z))!=0)
 ck('drop hidden norm rejected',s.simplify(weight-w[1]*s.conjugate(w[1]))>0)
 fullR=(H-z*s.eye(5)).inv()
 ck('outer vacuum Schur',s.simplify(fullR[0,0]-1/(-z-sigvac))==0)
 # Both signs of imaginary parameter must obey adjoint symmetry.
 ck('lower half-plane adjoint',((E+s.I*s.eye(4)).inv()-(E-s.I*s.eye(4)).inv().conjugate().T)==s.zeros(4))
 ck('finite resolvent norm bound for source',weight<=(g.T*g)[0])
 deps=['tests/program-focus/lc_four_particle_probe.py','lab/process/lc-four-particle-certificates.json','lab/process/lc-channel-return-preregistration-2026-12-19.json']
 return dict(outcome='ESTABLISHED',scope='Unchanged M1 j0..4 finite compression; no full-Fock or cutoff-uniform limit.',checks=checks,check_count=len(checks),excitation_matrix=[[str(x)for x in row]for row in E.tolist()],return_couplings=list(map(str,b)),sigma_i=str(sigma),imag_sigma_i=str(gamma),vacuum_self_energy_i=str(sigvac),full_source_weight=str(weight),four_only_weight=str(four_only),weight_ratio=str(s.cancel(weight/four_only)),retained_amplitude=str(s.simplify(w[1])),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/lc-channel-return-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'checks',out['full_source_weight'],'ratio',out['weight_ratio'],'sigma',out['sigma_i'])
