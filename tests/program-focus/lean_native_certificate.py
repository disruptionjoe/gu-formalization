#!/usr/bin/env python3
"""Exact native extraction plus pinned Lean certificates; no full John norm claim."""
import os
for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[k]='1'
import sys,json,hashlib,re,subprocess,time,tempfile,argparse
from pathlib import Path
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
from full_john_packet_probe import spin_entries
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lean-native-certificate.json'
FILES=['Lean/GUFormalization/RectangularSylvester.lean','Lean/GUFormalization/NativeDiracCertificate.lean']
ALLOWED={'propext','Classical.choice','Quot.sound'}
def check_adapter(entries):
 assert entries=={(j,j):s.I if j<64 else -s.I for j in range(128)}, 'native Pauli adapter mismatch'
def native():
 n,ops,M,J,H,X,N=fixture();comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];F=n['Fop'];g=n['qg'];I=n['qI']
 D={(0,0):{m:-s.I*v for m,v in n['qm'](g[0],g[1]).items()}}
 A=add(ops['L'],{ab:{m:-s.I*v for m,v in row.items()}for ab,row in N[1].items()})
 assert not comp(F,ops['L'])
 assert comp(F,A)==comp(D,F)
 assert comp(D,D)=={(0,0):{0:-1}}
 entries=spin_entries(D,n['signs'])
 check_adapter(entries)  # all128 rows/columns, not just the selected minor
 corrupted=dict(entries);corrupted[0,0]=-s.I
 try:check_adapter(corrupted)
 except AssertionError:pass
 else:raise AssertionError('adapter comparison failed to reject a sign error')
 pair=[0,64];block=[[str(entries.get((i,j),0))for j in pair]for i in pair]
 assert block==[['I','0'],['0','-I']]
 lean_text=(ROOT/FILES[1]).read_text()
 assert re.search(r'def nativeBlock : V →L\[ℂ\] V := diag Complex\.I \(-Complex\.I\)',lean_text), 'extracted block does not match Lean definition'
 V,_=john_vertices(n,N);J0={(a,0):v for(a,b),v in J.items()if b==0}
 assert comp(F,J0)=={(0,0):I}
 kernel=add({(a,a):I for a in range(15)},scale(comp(J0,F),-1))
 leak=comp(comp(F,V['first_real']),kernel);assert leak
 ab=sorted(leak)[0];mask=sorted(leak[ab])[0]
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/full_john_packet_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/john_view_transfer_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py']
 return {'F_L_zero':True,'F_full_generator_equals_D_F':True,'D_square_minus_identity':True,
   'all_128_entries_checked':True,'selected_spin_coordinates':pair,'native_block':block,
   'adapter_value_mismatch_rejected':True,'first_actual_John_interaction_kernel_leak':{'block':list(ab),'blade':mask,'coefficient':str(leak[ab][mask])},
   'provenance':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
def lean(p):
 t=time.perf_counter();r=subprocess.run(['lake','env','lean','-j1',str(p)],cwd=ROOT,capture_output=True,text=True,timeout=180,env={**os.environ,'LEAN_NUM_THREADS':'1'})
 return r,time.perf_counter()-t

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');ap.add_argument('--native-only',action='store_true');args=ap.parse_args();ex=native()
 if args.native_only:print(json.dumps(ex,indent=2));return
 deps={};times={}
 build=subprocess.run(['lake','build','GUFormalization.NativeDiracCertificate'],cwd=ROOT,capture_output=True,text=True,timeout=180,env={**os.environ,'LEAN_NUM_THREADS':'1'})
 assert build.returncode==0,build.stdout+build.stderr
 for f in FILES:
  p=ROOT/f;assert not re.search(r'\b(sorry|admit|native_decide)\b',p.read_text())
  r,t=lean(p);assert r.returncode==0 and 'warning:'not in r.stdout+r.stderr,r.stdout+r.stderr
  pairs=re.findall(r"'([^']+)' depends on axioms:\s*\[([^]]*)\]",r.stdout)
  expected=set(re.findall(r'^#print axioms (.*)$',p.read_text(),re.M));actual={name:sorted(x.strip()for x in ax.split(',')if x.strip())for name,ax in pairs};assert set(actual)==expected and expected
  assert all(set(v)<=ALLOWED for v in actual.values());deps.update(actual);times[f]=t
 with tempfile.TemporaryDirectory(prefix='gu-native-lean-negative-')as tmp:
  p=Path(tmp)/'Negative.lean';p.write_text('import Mathlib.Tactic\nexample : (2:ℂ)*2=5 := by norm_num\n');r,_=lean(p);assert r.returncode!=0 and 'error:'in r.stdout+r.stderr
 data={'status':'ESTABLISHED abstract rectangular proof and exact native free quotient certificate; full interacting transfer UNDETERMINED',
   'classification':'T3 verification hardening; no scientific credit','basis':'21b7332825d1f732b2b83ef069afff05161fe8c4',
   'mathlib':next(x['rev'] for x in json.loads((ROOT/'lake-manifest.json').read_text())['packages'] if x['name']=='mathlib'),'toolchain':(ROOT/'lean-toolchain').read_text().strip(),'native_extraction':ex,'axioms':deps,
   'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'source_hashes':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in FILES},'false_theorem_rejected':True,
   'seconds':times,'timing_scope':'single-thread source elaboration, warm dependency cache',
   'trust_boundary':'Native E1920 extraction/intertwining checked exactly in Python; Lean proves the stated extracted block and abstract operators, not the Python fixture.',
   'limits':['k=1, zero insertion, coefficient F quotient; no physical detector or positivity assertion',
    'z=2 is a computational resolvent test point, not a selected physical parameter',
    'Pointwise resolvent bound does not prove evolution stability or eigenvalue counts',
    'Full interacting John matrix power/enclosure certificate and native remainder remain open']}
 if args.verify:
  old=json.loads(OUT.read_text());assert {k:v for k,v in old.items()if k!='seconds'}=={k:v for k,v in data.items()if k!='seconds'}
 else:OUT.write_text(json.dumps(data,indent=2)+'\n')
 print(json.dumps({'status':'PASS','audited_theorems':len(deps),'seconds':times,'native_block':ex['native_block'],'John_leak':ex['first_actual_John_interaction_kernel_leak']}))
if __name__=='__main__':main()
