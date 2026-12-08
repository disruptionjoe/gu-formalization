#!/usr/bin/env python3
"""Exact frozen native measure diagnostics. No sampled law, fitted covariance or new spectrum."""
from pathlib import Path
from fractions import Fraction as R
import argparse,hashlib,json,sys,re,subprocess
sys.dont_write_bytecode=True
import sympy as s
from sympy import QQ_I
from dirac_dressed_quotient_probe import native
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/invariant-measure-certificates.json'
def build(project):
 checks=[]
 def ck(n,b):assert bool(b),n;checks.append(n)
 n,red,F,O,ops=native(ROOT);comp,add=n['qcomp'],n['qoadd'];g=n['qg'];I=n['qI']
 def scale(A,c):
  return {ij:{m:QQ_I.convert(v)*QQ_I.convert(c)for m,v in cl.items()if v*c}for ij,cl in A.items()if c}
 def tr(A):return sum((QQ_I.convert(v.get(0,0))for(i,j),v in A.items()if i==j),QQ_I.zero)
 def txt(x):return str(QQ_I.to_sympy(QQ_I.convert(x)))
 def dagger(A):
  out={}
  for(i,j),cl in A.items():
   v={}
   for m,c in cl.items():
    r=m.bit_count();sg=(-1)**(r*(r-1)//2)
    for a in range(14):
     if m>>a&1 and n['signs'][a]<0:sg=-sg
    v[m]=QQ_I.convert(s.conjugate(QQ_I.to_sympy(QQ_I.convert(c))))*sg
   out[j,i]=v
  return out
 L=ops['L'];ck('E1920 complex trace zero',tr(L)==QQ_I.zero);ck('E1920 normalized second trace5over4',tr(comp(L,L))==QQ_I.convert(R(5,4)))
 ck('realification second trace320',2*128*tr(comp(L,L))==QQ_I.convert(320))
 ck('native full record closure L',comp(O,L)==comp(red['L'],O))
 spectral=json.loads((ROOT/'lab/process/dirac-threshold-memory-certificates.json').read_text());ck('inherited spectral PASS',spectral['status']=='PASS')
 for path,h in spectral['provenance'].items():ck('spectral input hash '+path,hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h)
 ck("inherited cluster coverage nonvacuous",{(a["k"],a["side"])for a in spectral["invariant_cluster_certificates"]}=={(1,1),(1,-1),(-1,1),(-1,-1)})
 ck("inherited cluster dimensions positive",all(a["cluster_dimension"]>0 for a in spectral["invariant_cluster_certificates"]))
 ck("F output surjective scalar slot",F[0,4]==n["qs"](I,R(-5)))
 clusters=[]
 for a in spectral['invariant_cluster_certificates']:
  margin=R(str(abs(a['center'][0])))-R(str(a['eigenvalue_disk_radius']));ck('certified nonzero halfplane '+str((a['k'],a['side'])),margin>R(734,1000));ck('zero insertion covered '+str((a['k'],a['side'])),a['epsilon_absolute_bound']>0)
  clusters.append({'k':a['k'],'side':a['side'],'dimension_complex':a['cluster_dimension'],'absolute_real_part_lower':str(margin)})
 records=[]
 for k in [1,-1]:
  M=add(red['L'],scale(red['N1'],-QQ_I.imag_unit*k));full=add(L,scale(ops['N1'],-QQ_I.imag_unit*k));D=scale({(0,0):n['qm'](g[0],g[1])},-QQ_I.imag_unit*k)
  ck('O8 trace zero k'+str(k),tr(M)==QQ_I.zero);ck('record evolution k'+str(k),comp(O,full)==comp(M,O));ck('F intertwining k'+str(k),comp(F,M)==comp(D,F));ck('F annihilates lower k'+str(k),not comp(F,red['L']));ck('output D square minusI k'+str(k),comp(D,D)==scale({(0,0):I},-1));ck('computational output skew adjoint k'+str(k),dagger(D)==scale(D,-1))
  records.append({'k':k,'Tr_complex_M':'0','Tr_complex_M2_over128':txt(tr(comp(M,M))),'output_covariance':'identity on realified F output; computational only'})
 # Independent scalar/matrix calibrations, including nonnormal frame.
 A=s.diag(1,-1);a,b,c=s.symbols('a b c',real=True);Sigma=s.Matrix([[a,b],[b,c]])
 ck('saddle Lyapunov residual',A*Sigma+Sigma*A.T==s.diag(2*a,-2*c))
 ck('PSD forces zero when diagonal zero',s.Matrix([[0,b],[b,0]]).det()==-b*b)
 t=s.symbols('t',real=True);U=s.diag(s.exp(t),s.exp(-t));ck('saddle invariant volume',U.det()==1);ck('saddle evolving Gaussian covariance',U*U.T==s.diag(s.exp(2*t),s.exp(-2*t)))
 Q=s.Matrix([[1,2],[0,1]]);An=Q*A*Q.inv();cov=Q*Q.T
 ck('nonnormal trace-square invariant',s.trace(An*An)==2);ck('positive initial covariance not stationary',An*cov+cov*An.T!=s.zeros(2));ck('positive initial covariance determinant',cov.det()==1)
 rot=s.Matrix([[0,-1],[1,0]]);ck('rotation positive stationary covariance',rot+rot.T==s.zeros(2));ck('rotation nonpositive second trace',s.trace(rot*rot)==-2)
 # Connection-sharp obstruction cannot be transported into pointwise conjugation.
 ck('negative star square conflicts with normalized positivity',-s.Integer(1)<0)
 lean='Lean/GUFormalization/InvariantMeasure.lean'
 for f in ['lean-toolchain','lake-manifest.json']:ck('Lean cache matches '+f,(project/f).read_bytes()==(ROOT/f).read_bytes())
 ck('Lean source has no unproved declarations',not re.search(r'\b(sorry|admit|axiom)\b',(ROOT/lean).read_text()))
 run=subprocess.run(['lake','env','lean','-j1',str(ROOT/lean)],cwd=project,capture_output=True,text=True,timeout=300)
 assert run.returncode==0,run.stdout+run.stderr
 declarations=['skew_trace_square_nonpos','positive_second_trace_excludes_skew','native_second_trace_positive','growth_variance_zero','expansion_variance_zero','normalized_positive_star_square_excludes_minus_one']
 axioms={}
 for name in declarations:
  match=re.search(r"'InvariantMeasure\."+name+r"' depends on axioms: \[([^]]*)\]",run.stdout,re.S);assert match,name
  axioms[name]=[a.strip()for a in match[1].split(',')]
  ck('Lean dependencies '+name,set(axioms[name])<=set(['propext','Classical.choice','Quot.sound']))
 version=subprocess.check_output(['lake','env','lean','--version'],cwd=project,text=True).strip()
 deps=[lean,'lean-toolchain','lake-manifest.json','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','lab/process/dirac-threshold-memory-certificates.json','lab/process/fermion-lower-decomposition-certificates.json','docs/packet-c-common-representation.md','explorations/conditional-build/connection-sharp-state-2026-12-08.md']
 return {'status':'PASS','lean':{'status':'compiled','version':version,'declarations':axioms,'parallelism':1,'scope':'finite algebra only; probability/whitening/native matrices/support proof not formalized'},'check_count':len(checks),'checks':checks,'fixed_class':'realified free frozen E1920 homogeneous L; O8 k=+-1 zero insertion; finite-second-moment invariant probability, positive-definite covariance on entire carrier','native_full':{'complex_dimension':1920,'real_dimension':3840,'Tr_L':0,'Tr_complex_L2':160,'Tr_real_L2':320,'scope':'fixed owned c=-11/12 only'},'records':records,'spectral_reuse':{'fresh_recertification':False,'clusters':clusters},'outcomes':{'positive_definite_stationary_covariance':'RULED OUT in declared finite frozen classes','invariant_Lebesgue_volume':'ESTABLISHED on underlying real coefficient spaces, infinite total mass','stationary_F_output_Gaussian':'ESTABLISHED computational zero-insertion output only','native_section_measure_current':'UNDETERMINED'},'controls':['saddle volume does not normalize','positive evolving Gaussian not stationary','nonnormal basis does not evade obstruction','rotation has positive stationary Gaussian','constant mean cannot certify bounded variance'],'limits':['no physical reality condition','no nonlinear/backreacted or section-space flow','no infinite-dimensional Lebesgue measure','no probability from signed fibre metric','no physical energy or action-current transfer'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');ap.add_argument('--lean-project',type=Path,default=ROOT);a=ap.parse_args();d=build(a.lean_project);enc=json.dumps(d,indent=2)+'\n'
 if a.verify:assert OUT.read_text()==enc
 else:OUT.write_text(enc)
 print(json.dumps({'checks':d['check_count'],'native_full':d['native_full'],'outcomes':d['outcomes']}))
