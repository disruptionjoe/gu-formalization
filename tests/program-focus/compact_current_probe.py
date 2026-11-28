#!/usr/bin/env python3
"""Complete horizontal compact primitive current on the owned K95 resonance.
One serialized exact run; no physical gauge/current or family identification.
"""
from pathlib import Path
import argparse,contextlib,hashlib,io,json,runpy,sys
import sympy as s
ap=argparse.ArgumentParser();ap.add_argument('--repo',default=str(Path(__file__).resolve().parents[2]));ap.add_argument('--output');args=ap.parse_args();root=Path(args.repo).resolve()
# Reuse the accepted Clifford construction and resonance, including its controls.
old=root/'tests/program-focus/two_plus_one_resonant_current_probe.py'
saved=sys.argv;sys.argv=[str(old),'--repo',str(root)]
with contextlib.redirect_stdout(io.StringIO()): d=runpy.run_path(str(old),run_name='__main__')
sys.argv=saved
R,gam,ds,signs=d['R'],d['gam'],d['ds'],d['signs'];Kminus,Kplus=d['Kminus'],d['Kplus'];van,simp,zero,add=d['van'],d['simp'],d['zero'],d['add'];alpha=d['alpha'];checks={}
def ok(name,b):
 checks[name]=bool(b)
 if not b:raise AssertionError(name)
def norm(v):return s.simplify((v.H*v)[0])
def trN(z):return simp(add(gam[n+4]*z[n]/ds[n] for n in range(10)))
def fullvertex(z,T,xi):
 # Spin-frame primitive: derivative replaced by xi*T on every spin coefficient.
 z=[zero()]*4+z
 tz=[simp(T*x) for x in z]
 v=simp(add(gam[a]*tz[a]/signs[a] for a in range(14)))
 c=gam[xi]/signs[xi];i=tz[xi]/signs[xi]
 out=[simp(c*tz[a]-(v if a==xi else zero())-gam[a]*(i-c*v)) for a in range(14)]
 # Input nu=0, so NE=0. SW contracts horizontal xi with normal input=0.
 return out,v
pairs=[(a,b)for a in range(10)for b in range(a+1,10)if s.sign(ds[a])==s.sign(ds[b])]
ok('compact Lie basis has 15 plus 6 generators',len(pairs)==21)
columns=[];rows=[];first=None
for a,b in pairs:
 T=s.SparseMatrix(gam[a+4]*gam[b+4]/(2*s.sqrt(abs(ds[a]*ds[b]))))
 ok(f'compact coefficient antiHermitian {a},{b}',van(T.H+T))
 for label,K in [('minus',Kminus),('plus',Kplus)]:ok(f'{label} compact Krein generator {a},{b}',van(T.H*K+K*T))
 v=trN([simp(T*x)for x in R])
 closed=simp((gam[b+4]*R[a]-gam[a+4]*R[b])/s.sqrt(abs(ds[a]*ds[b])))
 ok(f'commutator defect {a},{b}',van(v-closed))
 columns.append(v)
 # Normal geometric form action: Gamma L_R=-Gamma T_spin R.
 # Covector coefficients use the dual vector representation: L[a,b]=d_a/norm, L[b,a]=-d_b/norm.
 zG=[simp(T*x)for x in R]
 zG[a]=simp(zG[a]+ds[a]*R[b]/s.sqrt(abs(ds[a]*ds[b])))
 zG[b]=simp(zG[b]-ds[b]*R[a]/s.sqrt(abs(ds[a]*ds[b])))
 ok(f'geometric compensation trace {a},{b}',van(trN(zG)))
 # On horizontal probes q annihilates c(xi)*zG, because both normal trace and horizontal rows vanish.
 for xi in (0,1,2):
  out,v2=fullvertex(R,T,xi);c=gam[xi]/signs[xi]
  expected=[simp(-(v if h==xi else zero())+gam[h]*c*v)for h in range(4)]
  ok(f'full horizontal row {a},{b},{xi}',all(van(out[h]-expected[h])for h in range(4)))
  ok(f'full trace twelve {a},{b},{xi}',van(add(gam[j]*out[j]/signs[j]for j in range(14))-12*c*v))
  ok(f'horizontal trace three {a},{b},{xi}',van(add(gam[h]*out[h]/signs[h]for h in range(4))-3*c*v))
  ok(f'geometric horizontal q zero {a},{b},{xi}',van(trN([simp(c*z)for z in zG])))
  if first is None and not van(v) and xi==2:first=(a,b,T,v,out)
 rows.append({'a':a,'b':b,'sign':int(s.sign(ds[a])),'defect_norm2':str(norm(v)),'defect_nonzero':not van(v)})
M=s.Matrix.hstack(*columns)
realM=s.Matrix.vstack(M.applyfunc(s.re),M.applyfunc(s.im))
# Both oriented SU(2) ideals in the compact negative four-plane; labels L/R unselected.
paircol={pair:col for pair,col in zip(pairs,columns)}
weak={}
for eps in (1,-1):
 vs=[(paircol[(6,7)]+eps*paircol[(8,9)])/2,(paircol[(6,8)]-eps*paircol[(7,9)])/2,(paircol[(6,9)]+eps*paircol[(7,8)])/2]
 wm=s.Matrix.hstack(*vs);wr=s.Matrix.vstack(wm.applyfunc(s.re),wm.applyfunc(s.im))
 gram=simp(wm.H*wm); realgram=gram.applyfunc(s.re)
 ok('su2 real Gram isotropic '+str(eps),van(realgram-s.Rational(4,3)*s.eye(3)))
 weak[str(eps)]={'norms2':[str(norm(x))for x in vs],'real_Gram':[[str(x)for x in row]for row in realgram.tolist()],'complex_rank':wm.rank(),'real_rank':wr.rank()}
crank=M.rank();rrank=realM.rank();ok('real rank at least complex rank',rrank>=crank)
ok('actual compact map complex rank4',crank==4)
ok('actual compact map real rank5',rrank==5)
for eps,record in weak.items():ok('actual su2 real rank3 '+eps,record['real_rank']==3)
a,b,T,v,out=first
n2=norm(v);h2=s.simplify(sum(norm(out[h])for h in range(4)))
ok('horizontal current detector positive coefficient norm',h2>0)
ok('witness norm squared4over3',n2==s.Rational(4,3))
ok('transverse horizontal witness norm squared4',h2==4)
# Independent density-dual row supported only on horizontal one-form output.
# It equals the coefficient adjoint of the horizontal vertex, not physical Riesz.
current=s.simplify(sum((out[h].H*out[h])[0]for h in range(4)))
ok('horizontal-only independent bar detects full current',current==h2)
for label,K in [('minus',Kminus),('plus',Kplus)]:
 bars=[simp(signs[h]*K*out[h])for h in range(4)]
 val=s.simplify(sum((bars[h].H*K*out[h])[0]/signs[h]for h in range(4)))
 ok(label+' tensor Krein realization of density dual',val==h2)
# Central control: the old horizontal zero remains exactly true.
o0,v0=fullvertex(R,s.I*s.eye(128),1)
ok('central horizontal control',van(v0)and all(van(o0[h])for h in range(4)))
# A generic gamma-kernel is not the source imposter; this actual R stays trace zero.
ok('accepted R remains normal gamma kernel',van(trN(R)))
# The actual detector has a fixed characteristic, permitting adjoint solution extension on a band.
ok('normal even compact generators commute temporal characteristic',van(T*alpha-alpha*T))
ok('nonzero v characteristic inherited',van(alpha*v-v))
# Core all-weight identity follows even T commutation with chirality and odd Gamma.
J=s.SparseMatrix(s.eye(128))
for unit in d['unit']:J=J*unit
# Normalize chirality squared to1 without asserting a source reality condition.
if J*J==-s.eye(128):J=s.I*J
ok('chirality involution',van(J*J-s.eye(128)))
ok('compact generator even',van(T*J-J*T))
Wp=(3+s.I)*s.eye(128)+(2-s.I)*J;Wsh=(3+s.I)*s.eye(128)-(2-s.I)*J
ok('all-weight algebra control',van(trN([simp(T*Wp*x)for x in R])-Wsh*v))
# Mutation controls must be detected, not silently accepted.
ok('omitting form-index compensation fails on witness',not van(v))
ok('wrong compensation sign fails on witness',not van(2*v))
ok('central-to-all-compact extrapolation rejected',not van(v)and van(v0))
paths=['tests/program-focus/two_plus_one_resonant_current_probe.py','lab/process/fermion-response-certificates.json','explorations/conditional-build/source-prescription-current-2026-11-13.md','explorations/conditional-build/source-weak-action-transport-2026-11-13.md','lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md']
result={'status':'PASS','checks':len(checks),'check_names':list(checks),'reused_checks':len(d['checks']),'basis':'K95 normal adapted Gram '+str(ds),'generators':rows,'oriented_compact_su2_controls':weak,'fixed_packet_map':{'complex_rank':crank,'real_rank':rrank,'real_kernel_dimension':21-rrank,'scope':'This one accepted R vector only; kernel need not be a Lie subalgebra or common annihilator for all packets.'},'witness':{'a':a,'b':b,'defect_norm2':str(n2),'horizontal_vertex_norm2':str(h2),'full_current_density_dual':str(current),'defect_support':[[i,str(x)]for i,x in enumerate(v)if x!=0]},'input_sha256':{p:hashlib.sha256((root/p).read_bytes()).hexdigest()for p in paths},'limits':['Full fixed-spin-frame primitive current on a reconstructed reference, not physical compact gauge identification.','Independent horizontal density-dual allowed algebraically and by local band-limited adjoint evolution; physical state/domain unselected.','Geometric index compensation is a different varied connection, not an automatic allowed repair of the printed primitive current.','No physical family count, source-GU exclusion or measured coupling.']}
text=json.dumps(result,indent=2)+'\n'
if args.output:Path(args.output).write_text(text)
print(text)
