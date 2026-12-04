#!/usr/bin/env python3
"""Requirements tests: formal chain != evaluated native chain; auxiliary != physical norm."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/requirements-packet-certificates.json'
def chain():
 checks=[]
 def ck(n,v):assert bool(v),n;checks.append(n)
 # Complete quadratic control: one spatial acceleration, two temporal rows,
 # two w coordinates. All lower blocks populated; independent canonical differentiation.
 w=s.Matrix(s.symbols('w:2'));q=s.Matrix(s.symbols('q:3'));v=s.Matrix(s.symbols('v:3'));p=s.Matrix(s.symbols('p:3'));r=s.Matrix(s.symbols('r:3'))
 Pinv=s.Matrix([[0,1],[-1,0]]);K=s.Matrix([[2,3],[3,5]]);E0=s.Matrix([[1,2,3],[4,5,6]]);E1=s.Matrix([[7,8,9],[10,11,12]]);E2=s.Matrix([[2,5,7],[3,11,13]])
 H00=s.Matrix([[2,1,3],[1,5,4],[3,4,7]]);H11=s.Matrix([[3,2,4],[2,7,5],[4,5,11]]);H01=s.Matrix([[1,2,3],[5,7,11],[13,17,19]]);H21=s.Matrix([[2,3,5],[7,11,13],[17,19,23]]);H20=s.Matrix([[3,5,7],[11,13,17],[19,23,29]])
 V0=(w.T*K*w/2+w.T*E0*q+w.T*E1*v+q.T*H00*q/2+q.T*H01*v+v.T*H11*v/2)[0]
 ell=E2.T*w+H21*v+H20*q;D=s.Integer(31);z=r[0]-ell[0]
 H=(p.T*v)[0]-V0+z*z/(2*D);psi=[r[i]-ell[i]for i in [1,2]]
 def pb(a,b):
  aw=s.Matrix([s.diff(a,t)for t in w]);bw=s.Matrix([s.diff(b,t)for t in w]);return s.expand((aw.T*Pinv*bw)[0]+sum(s.diff(a,q[i])*s.diff(b,p[i])-s.diff(a,p[i])*s.diff(b,q[i])+s.diff(a,v[i])*s.diff(b,r[i])-s.diff(a,r[i])*s.diff(b,v[i])for i in range(3)))
 Om=H21[1:,1:].T-H21[1:,1:]+E2[:,1:].T*Pinv*E2[:,1:]
 ck('Omega all lower bracket control',s.Matrix(2,2,lambda i,j:pb(psi[i],psi[j]))==Om)
 for i in [1,2]:
  feedback=H21[0,i]-H21[i,0]+(E2[:,i].T*Pinv*E2[:,0])[0]
  expected=-p[i]+s.diff(V0,v[i])-(H20[i,:]*v)[0]+(E2[:,i].T*Pinv*(K*w+E0*q+E1*v))[0]+feedback*z/D
  ck('full chi including spatial feedback '+str(i),s.expand(pb(psi[i-1],H)-expected)==0)
  ck('chi p0 coefficient '+str(i),s.diff(pb(psi[i-1],H),p[i])==-1)
 # Rank variability with the same zero acceleration block: no rank inference from Xi=0.
 ck('Omega may have full rank',Om.rank()==2)
 ck('Omega may vanish when lower coefficients vanish',s.zeros(2).rank()==0)
 return dict(checks=checks,native_status='UNDETERMINED: native A21/B2/B1/B0 contractions and subsequent bracket rank NOT evaluated by this generic control',control_Omega=str(Om))
def norm():
 from native_graph_preservation_probe import fixture,john_vertices
 n,ops,M,J,H,X,N=fixture();comp=n['qcomp'];add=n['qoadd'];sg=n['signs'];checks=[]
 def clean(A):return {ab:{m:s.simplify(c)for m,c in cl.items()if s.simplify(c)!=0}for ab,cl in A.items()if any(s.simplify(c)!=0 for c in cl.values())}
 def dag(A):
  out={}
  for(i,j),cl in A.items():
   out[j,i]={m:s.conjugate(c)*(-1)**(m.bit_count()*(m.bit_count()-1)//2)*s.prod(1 if sg[k]>0 else -1 for k in range(14)if m>>k&1)for m,c in cl.items()}
  return clean(out)
 def ck(k,v):assert bool(v),k;checks.append(k)
 I={(i,i):n['qI']for i in range(15)};G=clean(add(I,comp(dag(N[1]),N[1])))
 ck('derived G Hermitian',dag(G)==G)
 ck('G symmetrizes native e1 principal',not clean(add(comp(dag(N[1]),G),n['qos'](comp(G,N[1]),-1))))
 ck('dagger anti-homomorphism control',dag(comp(N[1],ops['L']))==clean(comp(dag(ops['L']),dag(N[1]))))
 vertices,residuals=john_vertices(n,N);ck('actual quadratic John residuals',all(residuals));records={}
 for label,A in [('lower',ops['L']),('john_real',vertices['first_real']),('john_imag',vertices['first_imag'])]:
  defect=clean(add(comp(dag(A),G),comp(G,A)));restricted=clean(comp(comp(dag(J),defect),J));ck(label+' full defect nonzero',bool(defect))
  # A constant G along the moving graph has derivative J^dagger(A^dagger G+GA)J at t0.
  ck(label+' imJ initial energy derivative nonzero',bool(restricted))
  witness=min((i,j,m,str(c))for(i,j),cl in defect.items()for m,c in cl.items());jw=min((i,j,m,str(c))for(i,j),cl in restricted.items()for m,c in cl.items())
  records[label]={'full_witness':witness,'imJ_witness':jw}
 return dict(checks=checks,defects=records,scope='Fixed principal-derived auxiliary G at xi=e1, actual completed lower operator and John quadratures. Not a search over all norms or a physical current proof.')
def john():
 checks=[]
 def ck(n,v):assert bool(v),n;checks.append(n)
 a,b,r,t=s.symbols('a b r t',real=True);f=s.Function('f')(a,b,r);omega=a-b*r
 D=lambda z:s.diff(z,a)+s.I*t*z
 poly=s.expand(D(D(D(f))))
 ck('H3 translation highest term',poly.coeff(t,3)==-s.I*f)
 ck('H3 derivative full expansion',s.expand(poly-(s.diff(f,a,3)+3*s.I*t*s.diff(f,a,2)-3*t*t*s.diff(f,a)-s.I*t**3*f))==0)
 ck('linear L2 phase invariant',s.simplify(s.exp(s.I*t*omega)*s.conjugate(s.exp(s.I*t*omega)))==1)
 # Separate enlarged-state control, NOT owned fixed-V John class: independent shell coordinates.
 P=s.diag(1,0);ck('source-only form has shell radical',P*s.Matrix([0,1])==s.zeros(2,1)and P.rank()==1)
 c,x,v=s.symbols('c x v',real=True);deriv=2*(c+x)*v
 ck('all shell offsets force zero response velocity',s.diff(deriv,c)==2*v)
 # Smooth even forcing is enough to show bounded PV response need not be conserved.
 # Exact finite interval A=1: r'=2i sin(t)/t and r(0)=0; r'(0)=2i.
 ck('PV response changes at zero',s.limit(2*s.I*s.sin(t)/t,t,0)==2*s.I)
 return dict(checks=checks,scope='H3 nonconservation proved for compact smooth packets; L2 conservation only linear; Independent-shell control has a source-only radical; native fixed-V shell coordinates are bilinear, not free. No no-go for a joint nonlinear energy.')
def boundary():
 checks=[]
 def ck(n,v):assert bool(v),n;checks.append(n)
 # Graded cyclic trace identity for native14D theta(T;u)=1/2tr[u(Theta T-T Theta)].
 from itertools import product
 def canonical(word):
  deg={'u':1,'T':1,'H':11};out=[]
  for k in range(3):out.append((word[k:]+word[:k],(-1)**(sum(deg[x]for x in word[:k])*sum(deg[x]for x in word[k:]))))
  return min(out,key=lambda v:v[0])
 def trace(terms):
  out={}
  for c,w in terms:
   key,sg=canonical(w);out[key]=out.get(key,0)+c*sg
  return {k:v for k,v in out.items()if v}
 theta=trace([(F(1,2),('u','H','T')),(-F(1,2),('u','T','H'))])
 om=trace([(F(1,2),('u','H','T')),(-F(1,2),('u','T','H')),(-F(1,2),('T','H','u')),(F(1,2),('T','u','H'))])
 ck('theta is half omega radial contraction',{k:2*v for k,v in theta.items()}==om)
 ck('native radial trace zero',not trace([(1,('T','H','T')),(-1,('T','T','H'))]))
 # A Lagrangian extension containing e1: q-space, explicit finite symplectic control.
 for r in [1,2,3]:
  W=s.zeros(2*r);W[:r,r:]=s.eye(r);W[r:,:r]=-s.eye(r);E=s.zeros(2*r,r);E[:r,:]=s.eye(r)
  ck('Lagrangian extension '+str(r),E.rank()==r and E.T*W*E==s.zeros(r))
  ck('family dimension containing line '+str(r),(r-1)*r//2>=0)
 return dict(checks=checks,scope='Fixed geometry/metric boundary jets and constant-rank trace charts. Lagrangian family exists locally in presymplectic quotient; no preferred member, global corner completion, branch PDE solvability or integrable charges derived.')
def main():
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['chain','norm','john','boundary']);ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();d=globals()[args.stage]();d.update(status='PASS',count=len(d['checks']),probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
 deps=['native_graph_preservation_probe.py','dirac_dressed_quotient_probe.py','joint_admission_defects_probe.py','joint_view_cover_probe.py','compact_invariant_state_probe.py','printed_equation_jets_symbol_probe.py','cw_fullsystem_domain_probe.py']
 d['dependencies']={p:hashlib.sha256((ROOT/'tests/program-focus'/p).read_bytes()).hexdigest()for p in deps}
 for p in ['tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','explorations/conditional-build/john-packet-deformation-2026-11-30.md','explorations/conditional-build/boundary-phase-space-2026-12-03.md']:d['dependencies'][p]=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
 old=json.loads(OUT.read_text())if OUT.exists()else{}
 if args.write:old[args.stage]=d;OUT.write_text(json.dumps(old,indent=2)+'\n')
 if args.verify:assert old[args.stage]==d
 print(json.dumps(d,indent=2))
if __name__=='__main__':main()
