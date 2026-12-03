#!/usr/bin/env python3
"""T3 principal/deletion/cone/bending controls. No physical quotient selected."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
from positivity_defect_harness import algebra,shape_lower
from physical_state_constraints_probe import toy_data,maps
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/observer-agreement-triage-certificates.json'

def witness(op):
 if not op:return None
 r,c,m= min((r,c,m)for(r,c),v in op.items()for m in v)
 return [r,c,m,str(op[r,c][m])]

def run(full=False):
 checks=[];res={}
 def ck(k,v):
  assert v,k
  checks.append(k)
 data=[('toy9',*toy_data())]
 if full:
  import importlib.util
  path=ROOT/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py'
  spec=importlib.util.spec_from_file_location('shape',path);sh=importlib.util.module_from_spec(spec);spec.loader.exec_module(sh);sh.MUT=''
  tr,_=sh.adapted_congruence(sh.dewitt(F(1,2)));vs=[sh.vec_to_sym([tr[j][i]for j in range(10)])for i in range(10)]
  data.append(('K95',[-1,1,1,1],[2,2,2,2,6,12,-2,-2,-2,-4],vs))
 for label,eta,ds,vs in data:
  a=algebra(eta+ds);h=len(eta);d=a['d'];m=d-h
  comp,add,scale=[a[k]for k in ['comp','opadd','opscale']];I={(j,j):a['I']for j in range(d+1)}
  ff,M,J,H,X,N=maps(a,h)
  pos=[j for j in range(1,d)if a['signs'][j]>0];neg=[j for j in range(1,d)if a['signs'][j]<0];trace=d-1;tilt=[j for j in neg if j!=trace]
  for j in range(1,d):ck(label+' square '+str(j),comp(N[j],N[j])==scale(I,F(1,a['signs'][j])))
  for i,j in combinations(pos,2):ck(label+f' retained Clifford {i},{j}',not add(comp(N[i],N[j]),comp(N[j],N[i])))
  # Ordinary positive *-representation: gamma_j^dagger=sign(s_j) gamma_j.
  # This is a computational auxiliary dagger, not the native primary-minus bar.
  def dagger(op):
   out={}
   for(r,c),v in op.items():
    out[c,r]={}
    for mask,z in v.items():
     grade=mask.bit_count();sg=(-1)**(grade*(grade-1)//2)
     for j in range(d):
      if mask>>j&1 and a['signs'][j]<0:sg=-sg
     out[c,r][mask]=z*sg
   return out
  G=I
  # Finite Clifford-group average over normalized involutions sqrt(s_j)*N_j.
  # Each update keeps G positive and >= half its old lower bound.
  for j in pos:G=scale(add(G,scale(comp(comp(dagger(N[j]),G),N[j]),a['signs'][j])),F(1,2))
  ck(label+' auxiliary G Hermitian',dagger(G)==G)
  for j in pos:ck(label+' common symmetrizer '+str(j),comp(dagger(N[j]),G)==comp(G,N[j]))
  C,S=shape_lower(a,eta,vs);L=scale(a['inv'](C),-1)
  lower=add(comp(dagger(L),G),comp(G,L));ck(label+' principal G not lower conserved',bool(lower))
  reductions={}
  for name,deleted in [('tilt',tilt),('trace',[trace]),('tilt_trace',neg)]:
   rem=[j for j in neg if j not in deleted]
   # A coordinate-slot kernel K must be invariant for a genuine coefficient quotient.
   K={(j,j):a['I']for j in deleted};keep=add(I,scale(K,-1))
   out_of_K=comp(comp(keep,N[1]),K);out_of_keep=comp(comp(K,N[1]),keep)
   ck(label+' slot kernel not invariant '+name,bool(out_of_K))
   ck(label+' retained slots not invariant '+name,bool(out_of_keep))
   # Normal derivative directions are not vectors in E. This checks only the literal slot interpretation.
   seen=comp(M,K);ck(label+' M sees deleted slots '+name,bool(seen))
   reductions[name]={'deleted_coordinate_indices':deleted,'negative_squares_left':rem,'principal_symmetrizer_exists':not rem,'slot_quotient_witness':witness(out_of_K),'slot_restriction_witness':witness(out_of_keep),'readout_witness':witness(seen)}
  # Q2 exact owner split, not a new observability census.
  ck(label+' M H zero',not comp(M,H));ck(label+' M J identity',comp(M,J)=={(j,j):a['I']for j in range(m+2)})
  ck(label+' M lower H nonzero',bool(comp(comp(M,L),H)))
  for j in neg:ck(label+' F discards normal slot '+str(j),not comp(ff,{(j,0):a['I']}))
  # Q4 entire lower/defect ray scales, not merely the separator or a chosen entry.
  delta=add(a['sharp'](C),scale(C,-1));ck(label+' defect nonzero',bool(delta))
  retained_defect={(r,c):{mask:z for mask,z in v.items()if not any(mask>>j&1 for j in neg)}for(r,c),v in delta.items()if r not in neg and c not in neg}
  retained_defect={rc:v for rc,v in retained_defect.items()if v}
  ck(label+' defect outside negative slots and blades',bool(retained_defect))
  for t in [F(-2),F(0),F(1,3),F(2)]:
   scaled=[[[t*v for v in row]for row in mat]for mat in vs];Ct,St=shape_lower(a,eta,scaled)
   ck(label+' C shape linear '+str(t),Ct==scale(C,t))
   ck(label+' delta shape linear '+str(t),add(a['sharp'](Ct),scale(Ct,-1))==scale(delta,t))
  # Trace-free bending countercontrol: mean curvature zero does not imply defect zero.
  vtf=[v if r!=m-1 else [[0]*h for _ in range(h)]for r,v in enumerate(vs)]
  Ctf,Stf=shape_lower(a,eta,vtf);dtf=add(a['sharp'](Ctf),scale(Ctf,-1))
  ck(label+' trace-free shape mean zero',all(sum(Sr[j][j]for j in range(h))==0 for Sr in Stf))
  ck(label+' trace-free shape defect nonzero',bool(dtf))
  res[label]={'positive_derivative_indices':pos,'negative_derivative_indices':neg,'reductions':reductions,'G_lower_bound_relative_to_auxiliary_I':'1/'+str(2**len(pos)),'G_blocks':len(G),'G_lower_nonconservation_witness':witness(lower),'defect_ray_witness':witness(delta),'defect_retained_witness':witness(retained_defect),'mean_zero_defect_witness':witness(dtf),'joint_unobservable':'zero by reused all-base-momentum theorem, not by MLH nonzero alone','physical_cone':'UNDETERMINED: no derived first-class quotient; positive G superlevel is whole E, both time directions tautologically invariant'}
 # Domain preservation control: an already-owned on-shell John partner has k_10=1.
 # Coefficients are ambient histories; their restriction to X is a different domain.
 if full:
  import sympy as s
  from printed_equation_jets_symbol_probe import engine
  from cw_fullsystem_domain_probe import D,add as fa,scale as fs
  e=engine(D);seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
  f={0:1,1:-1,2:1,10:1,4:6}
  def PP(T):return e.Phi(e.wedge({(1<<j,0):s.I*v for j,v in f.items()},T))
  T=fa(fs(12,seed),fs(-1,PP(seed)))
  ck('owned John partner on shell',not fa(fs(12,T),PP(T)))
  roots=[s.sqrt(abs(z))for z in a['signs']];V={}
  for(form,blade),v in T.items():
   j=form.bit_length()-1
   rho={blade:s.simplify(v*roots[j]/s.prod(roots[b]for b in range(d)if blade>>b&1))}
   V=add(V,scale(comp(N[j],{(k,k):rho for k in range(d+1)}),-1))
  ck('John partner nonzero vertex',bool(V))
  # For constant u, d_10(V exp(i f.z) u)=i V exp(i f.z) u, nonzero for some u.
  ck('John partner exits deleted-coordinate domain',f[10]!=0 and bool(V))
  res['native_domain']={'owned_partner_frequency':{str(k):v for k,v in f.items()},'vertex_nonzero':True,'consequence':'no-dependence-on-tilts domain not preserved for arbitrary states by this actual John coefficient; no physical cone tested'}
 # S-lemma diagnostic calibration: q=x²-y², A=diag(1,-1) => qdot=2(x²+y²).
 # Forward invariant proper cone, backward fails at x=y=1. Rotation fails both.
 import sympy as s
 P=s.diag(1,-1);A=s.diag(1,-1);R=s.Matrix([[0,-1],[1,0]]);v=s.Matrix([1,1]);w=s.Matrix([1,-1])
 D=A.T*P+P*A;DR=R.T*P+P*R
 ck('cone calibration forward LMI',D==2*s.eye(2));ck('cone calibration backward boundary fails',(v.T*(-D)*v)[0]<0)
 ck('rotation forward boundary fails',(v.T*DR*v)[0]<0);ck('rotation backward boundary fails',(w.T*(-DR)*w)[0]<0)
 ck('zero generator two-sided cone',s.zeros(2).T*P+P*s.zeros(2)==s.zeros(2))
 res['cone_calibration']={'forward_only':'P=diag(1,-1), A=diag(1,-1), derivative=2I','both_fail':'rotation, null-boundary witnesses (1,1),(1,-1)','not_native':True}
 deps=['tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','tests/program-focus/positivity_defect_harness.py','tests/program-focus/physical_state_constraints_probe.py','tests/program-focus/native_graph_preservation_probe.py','lab/process/physical-state-constraints.json','explorations/conditional-build/structural-wave-2026-11-30.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md']
 return {'status':'PASS','tier':'T3','checks':len(checks),'check_names':checks,'results':res,'full_principal_confirmation':full,'scope':'Frozen principal restriction and algebraic shape controls, not native state quotient or physical energy.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--full',action='store_true');p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();r=run(a.full)
 if a.write:OUT.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==r
 print(json.dumps(r))
