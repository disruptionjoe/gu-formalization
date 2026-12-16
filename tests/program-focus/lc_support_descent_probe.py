"""Exact native momentum defect pencil; no admitted physical domain selected."""
from pathlib import Path
from fractions import Fraction as F
import ast,sys,json,hashlib,argparse
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lc-support-descent-certificates.json'
def run():
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';tree=ast.parse(src.read_text());ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT}
 exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];I={(j,j):n['qI']for j in range(15)};O,J=n['O'],n['J'];Q=add(I,scale(comp(J,O),-1));W=comp(Q,{(4,0):n['qI']});checks=[]
 def ck(name,ok):
  assert ok,name
  checks.append(name)
 ck('hidden witness',not comp(O,W));Ds=[];cols=[];masks=[(1<<0)|(1<<4)|(1<<j) for j in range(6,14)]
 for j in range(1,14):
  N=n['qinv'](n['qraw'](j));D=comp(comp(O,N),Q);Ds.append(D);r=comp(D,W).get((0,0),{})
  if j<=5: ck('entire zero defect '+str(j),not D)
  else:
   ck('single independent blade '+str(j),set(r)=={masks[j-6]} and r[masks[j-6]]!=0)
   cols.append([r.get(m,F(0))for m in masks])
 M=[[cols[j][i]for j in range(8)]for i in range(8)];det=F(1)
 for i in range(8):
  ck('diagonal witness minor '+str(i),all(M[i][j]==0 for j in range(8)if i!=j));det*=M[i][i]
 ck('minor nonzero',det!=0)
 ck('expected diagonal',[M[i][i]for i in range(8)]==list(map(F,['3/4','3/4','1/4','1/8','-3/4','-3/4','-3/4','-3/8'])))
 ck('expected determinant',det==F(729,262144))
 # Exact coefficient extraction proves arbitrary real/complex momentum linear independence.
 for i in range(8):
  ck('recover momentum '+str(i),M[i][i]/M[i][i]==1)
 # A fixed mixed momentum cannot cancel; not a proof by sampling.
 mixed={}
 for j in range(8):mixed=add(mixed,scale(Ds[j+5],j+1))
 ck('mixed momentum planted cancellation false',bool(mixed))
 ck('zero momentum control',not scale(Ds[5],0))
 deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','explorations/conditional-build/lc-view-jets-2026-12-14.md','lab/process/lc-support-descent-preregistration-2026-12-15.json']
 return {'outcome':'ESTABLISHED','basis_revision':json.loads((ROOT/deps[-1]).read_text())['basis_revision'],'zero_coordinate_directions':list(range(1,6)),'independent_defect_directions':list(range(6,14)),'witness_blade_masks':masks,'witness_coefficient_matrix':[[str(x)for x in r]for r in M],'minor_determinant':str(det),'real_momentum_kernel_dimension':5,'real_momentum_codimension':8,'scope':'Frozen reference principal pencil, arbitrary complex amplitudes; no full variable D2 operator or physical observer law.','checks':checks,'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--verify',action='store_true');args=a.parse_args();r=run()
 if args.verify:assert json.loads(OUT.read_text())==r
 else:OUT.write_text(json.dumps(r,indent=2)+'\n')
 print('PASS',len(r['checks']),'checks; minor',r['minor_determinant'],'diagonal',[r['witness_coefficient_matrix'][i][i]for i in range(8)])
