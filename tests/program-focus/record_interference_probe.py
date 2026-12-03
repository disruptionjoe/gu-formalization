#!/usr/bin/env python3
"""Record information versus branch pairing: finite calibration and owned sparse maps."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/record-interference-certificates.json'

def run():
 checks=[];res={}
 def ck(name,v):assert v,name;checks.append(name)
 e0=s.Matrix([1,0]);e1=s.Matrix([0,1]);plus=(e0+e1)/s.sqrt(2);P0=e0*e0.T;P1=e1*e1.T;Pp=plus*plus.T
 psi=s.kronecker_product(plus,e0);O=s.kronecker_product(plus.T,s.eye(2));J=O.T
 ck('R1 finite record right inverse',O*J==s.eye(2))
 quantum={}
 for label,c,ss in [('unrecorded',s.Integer(1),s.Integer(0)),('partial',s.Rational(1,2),s.sqrt(3)/2),('orthogonal',s.Integer(0),s.Integer(1))]:
  R=s.Matrix([[c,-ss],[ss,c]]);U=s.kronecker_product(P0,s.eye(2))+s.kronecker_product(P1,R)
  ck('R1 unitary premeasurement '+label,s.simplify(U.T*U)==s.eye(4))
  C0=s.kronecker_product(Pp,s.eye(2))*U*s.kronecker_product(P0,s.eye(2));C1=s.kronecker_product(Pp,s.eye(2))*U*s.kronecker_product(P1,s.eye(2))
  b0=C0*psi;b1=C1*psi;D01=s.simplify((b1.T*b0)[0]);ck('R1 branch functional '+label,D01==c/4)
  post=U*psi; rho=post*post.conjugate().T
  reduced=s.Matrix(2,2,lambda i,j:sum(rho[2*i+k,2*j+k] for k in range(2)))
  ck('R1 reduced-system offdiagonal '+label,s.simplify(reduced[0,1])==c/2)
  ck('R1 factorization target O '+label,O*(s.eye(4)-J*O)==s.zeros(2,4))
  quantum[label]={'D01':str(D01),'reduced_system_offdiag':str(c/2),'coefficient_records_equal':O*b0==O*b1}
  if label=='orthogonal':
   Q0=s.kronecker_product(s.eye(2),P0);Q1=s.kronecker_product(s.eye(2),P1)
   ck('R1 orthogonal record projectors',Q0*Q1==s.zeros(4) and Q0*b0==b0 and Q1*b1==b1)
  if label=='partial':ck('R1 distinct coefficient records do not decohere',O*b0!=O*b1 and D01==s.Rational(1,8))
 # Equal linear records can already be orthogonal, while a future task distinguishes them.
 Os=s.Matrix([[1,1]]);A=s.diag(1,-1);ck('R1 equal summaries orthogonal states',Os*e0==Os*e1 and (e1.T*e0)[0]==0)
 ck('R1 fresh-information defect despite orthogonality',(Os*A*(e0-e1))[0]==2)
 res['R1']={'textbook_control':'ESTABLISHED with Hilbert pairing and orthogonal record projectors','criterion_alone_equivalence':'RULED OUT','examples':quantum,'interpretation_gate':'fails for the bare record-kernel criterion; later computations are raw kernel tests only'}
 # Purely finite inverse-CTP mismatch, even with identity quantum pointer separation.
 M=s.Matrix([[1,0]]);Ji=e0;U0=s.eye(2);U1=s.Matrix([[2,0],[0,s.Rational(1,2)]])
 ck('R2 distinct-record finite inverse kernel',(M*U0*Ji)[0]!= (M*U1*Ji)[0] and (M*U0.inv()*U1*Ji)[0]==2)
 ck('R2 inverse kernel need not be Hermitian',(M*U1.inv()*U0*Ji)[0]==s.Rational(1,2))
 # Owned full K95 maps, no dense1920 matrices or spectrum.
 n,ops,Mn,Jn,H,X,N=fixture();I,comp,add,scale,qm,qs=[n[k]for k in ['qI','qcomp','qoadd','qos','qm','qs']]
 IE={(j,j):I for j in range(15)};IV={(j,j):I for j in range(12)}
 ck('native M J identity',comp(Mn,Jn)==IV)
 V,conn_res=john_vertices(n,N)
 ck('owned quadratic source residuals',all(conn_res))
 Arec=comp(comp(Mn,V['first_real']),Jn)
 ck('R2 actual leading John changes graph record',bool(Arec))
 ck('R2 explicit leading John block',Arec[0,1]=={208:s.Rational(3,2)})
 ck('R2 explicit leading block invertible',qm(Arec[0,1],Arec[0,1])=={0:s.Integer(-18)})
 witness=min((r,c,m,str(v))for(r,c),block in Arec.items()for m,v in block.items())
 res['R2']={'native_record_derivative_witness':list(witness),'kernel':'b M U_beta^-1 U_alpha J a','diagonal':'b a; choose1','nearby_distinguished_histories':'kernel remains nonzero by continuity while record derivative differs','interpretation':'R2(i)/(ii) fail as universal raw support/suppression identities; physical D UNDETERMINED'}
 # First actual quadratic John response with the owned rank128 kernel right inverse.
 response=comp(n['Fop'],V['quadratic_0_real']);BH=comp(response,H);a0=s.Rational(23800,1507)
 expected={3:2*a0,6:-a0};ck('R3 owned first response block',BH[0,0]==expected)
 ck('R3 invertible response block square',qm(expected,expected)=={0:3*a0*a0})
 invB={m:v/(3*a0*a0)for m,v in expected.items()};W=comp(H,{(0,0):invB})
 ck('R3 W lies in record kernel',not comp(Mn,W));ck('R3 R W identity',comp(response,W)=={(0,0):I})
 ck('R3 W outside imJ',not comp(comp(Jn,Mn),W) and bool(W))
 # Minimal augmentation transports the same old row rather than imposing orthogonality.
 J0=add(Jn,scale(comp(W,comp(response,Jn)),-1));Maug=dict(Mn);Maug.update({(12,c):b for(_,c),b in response.items()});Jaug=dict(J0);Jaug.update({(r,12):b for(r,_),b in W.items()})
 Iaug={(j,j):I for j in range(13)};pi={(j,j):I for j in range(12)}
 ck('R3 augmented record right inverse',comp(Maug,Jaug)==Iaug)
 ck('R3 old row transports exactly',comp(pi,Maug)==Mn)
 ck('R3 old graph states reconstruct exactly',comp(comp(Jaug,Maug),Jn)==Jn)
 ck('R3 hidden witness reconstructs exactly',comp(comp(Jaug,Maug),W)==W)
 # On states x0=Ja, x1=Ja+Wv: common evolution cancels. The old row gives ba=1 before/after.
 ck('R3 old amplitude identical on witness pair',comp(Mn,Jn)==IV and not comp(Mn,W))
 ck('R3 refined records separate witness',comp(Maug,W)=={(12,0):I})
 res['R3']={'record_ranks_complex':[1536,1664],'minimal_fresh_coordinates':128,'pair':'x0=J a, x1=J a+W v with v!=0; b a=1','raw_common_history_pairing_before_after':['1','1'],'original_graph_caveat':'x1 not in imJ; unrestricted initial-column extension explicitly required','three_task_refinement':'old injectivity theorem reused, no dephasing follows from injectivity','physical_decoherence':'UNDETERMINED; no physical adjoint/class operators/record instrument'}
 res['R4']={'status':'NOT RUN / UNDETERMINED','reason':'Optional and gated by failed criterion-only calibration; no quantum measurement cover supplied.'}
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/joint_record_transfer_probe.py','tests/program-focus/john_view_transfer_probe.py','tests/program-focus/ctp_initial_dual_probe.py','explorations/conditional-build/john-view-transfer-2026-11-30.md','explorations/conditional-build/ctp-initial-dual-current-2026-12-01.md']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'results':res,'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks'],'results':d['results']}))
