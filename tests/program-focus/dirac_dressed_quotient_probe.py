"""Exact native record closure plus bounded-error eigenpair certification.

Numerical eigenpairs merely initialize a contraction certificate. The inverse
residual includes a conservative complex binary64 dot-product error bound.
High precision residuals and native coefficients carry explicit rounding bounds.
No physical norm or continuum bath is asserted.
"""
from pathlib import Path
from fractions import Fraction as Rat
from functools import lru_cache
import ast,importlib.util,json,hashlib,math,argparse,platform
import sympy as s
from sympy import QQ_I
import numpy as np
import mpmath as mp
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
ROOT=Path(__file__).resolve().parents[2]

def native(root):
 p=root/'tests/program-focus/joint_view_cover_probe.py';tree=ast.parse(p.read_text());ns={'Fraction':Rat,'Path':Path,'ast':ast,'REPO':root}
 exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in ['native_fixture','checks']],type_ignores=[]),str(p),'exec'),ns);n=ns['checks'](root)
 p=root/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py';sp=importlib.util.spec_from_file_location('shape',p);sh=importlib.util.module_from_spec(sp);sp.loader.exec_module(sh);sh.MUT='';tr,_=sh.adapted_congruence(sh.dewitt(Rat(1,2)));normals=[sh.vec_to_sym([tr[j][i]for j in range(10)])for i in range(10)]
 ns2={**n,'eta':[-1,1,1,1],'ds':n['signs'][4:],'normals':normals,'F':Rat};p=root/'tests/program-focus/compact_invariant_state_probe.py';txt=p.read_text();exec(compile(txt[txt.index('qA={};qG={};qC={};qBH={}'):txt.index('qF={(0,h)')],str(p),'exec'),ns2)
 comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];g,I,qs,qm=n['qg'],n['qI'],n['qs'],n['qm']
 O={(a,a):I for a in range(4)};O[4,14]=I;O.update({(5,a):qs(g[a],Rat(1,n['signs'][a]))for a in range(4,14)});O[6,4]=I;O[7,5]=I
 J={(a,a):I for a in range(4)};J[14,4]=I;J[4,6]=I;J[5,7]=I;J[6,5]=g[6];J[6,6]=qs(qm(g[6],g[4]),Rat(-1,2));J[6,7]=qs(qm(g[6],g[5]),Rat(-1,2))
 assert comp(O,J)=={(a,a):I for a in range(8)}
 ops={'L':ns2['qL'],'V':scale(n['C45'],-1),**{'N'+str(j):n['qinv'](n['qraw'](j))for j in [1,2]}}
 red={}
 for name,op in ops.items():
  red[name]=comp(comp(O,op),J);assert comp(O,op)==comp(red[name],O),name
 FF=n['Fop'];F8=comp(FF,J);assert comp(F8,O)==FF
 K={(5,0):I,(6,0):qs(qm(g[6],g[5]),Rat(-1,2))}
 assert not comp({(0,a):qs(g[a],Rat(1,n['signs'][a]))for a in range(4,14)},K)
 assert comp(comp(FF,ops['V']),K)=={(0,0):qs(g[0],Rat(-3,2))}
 return n,red,F8,O,ops

def exact_entries(op,signs,ncols=1024):
 """Entry = sum_{d in 1,2,3,6} c_d sqrt(d), c_d exact QQ(i)."""
 out={}
 @lru_cache(None)
 def blade(mask,col):
  row=col;phase=QQ_I.one;rad=1
  for a in reversed(range(14)):
   if mask>>a&1:
    rr=a//2;sg=(-1)**((row>>(7-rr)).bit_count());sg*=(-1)**((row>>(6-rr))&1) if a%2 else 1
    phase*=sg
    if a%2:phase*=QQ_I.imag_unit
    if signs[a]<0:phase*=QQ_I.imag_unit
    rad*=abs(signs[a]);row^=1<<(6-rr)
  square=1
  for d in [1,2,3,6]:
   q=math.isqrt(rad//d)
   if q*q*d==rad:square=q;break
  else:raise AssertionError(rad)
  return row,phase*square,d
 for (a,b),cl in op.items():
  for mask,c in cl.items():
   c=QQ_I.convert(c)
   for col in range(128):
    row,sg,d=blade(mask,col);key=(a*128+row,b*128+col);v=out.setdefault(key,{});v[d]=v.get(d,QQ_I.zero)+c*sg
 return {key:{d:c for d,c in v.items()if c}for key,v in out.items()if any(v.values())}

def mpr(q):return mp.mpf(int(q.numerator))/int(q.denominator)
def mpc(q):return mp.mpc(mpr(q.x),mpr(q.y))
def val(v):return sum((mpc(c)*mp.sqrt(d)for d,c in v.items()),mp.mpc(0))
def uppernorm(A):
 # Conservative factor covers sums, square roots in abs, and the final conversion.
 return math.nextafter(float(np.linalg.norm(A,np.inf))*(1+64*A.shape[1]*2**-53),math.inf)
def gamma(n):return (n*2**-53)/(1-n*2**-53)
def mulmp(A,x):return [sum((v*x[j]for j,v in row),mp.mpc(0))for row in A]

def ivreal(x):
 # Exact binary mpf value enclosed by interval arithmetic.
 sign,man,exponent,_=mp.mpf(x)._mpf_
 return (-1 if sign else 1)*mp.iv.mpf(man)*mp.iv.mpf(2)**exponent
def ivcomplex(x):
 z=mp.mpc(x);return mp.iv.mpc(ivreal(z.real),ivreal(z.imag))
def ivval(v):
 return sum((mp.iv.mpc(mp.iv.mpf(int(c.x.numerator))/int(c.x.denominator),mp.iv.mpf(int(c.y.numerator))/int(c.y.denominator))*mp.iv.sqrt(d) for d,c in v.items()),mp.iv.mpc(0))
def hi(x):return math.nextafter(float(x.b),math.inf)
def lo(x):return math.nextafter(float(x.a),-math.inf)

def certify(entries,fentries,wentries,shape,side):
 mp.mp.dps=80;mp.iv.dps=80
 dense=np.zeros((shape,shape),complex)
 for (i,j),v in entries.items():dense[i,j]=complex(val(v))
 _,labels=connected_components(csr_matrix(dense),directed=False)
 # First auxiliary parity block; exact zero pattern, no omitted coupling.
 ids=np.flatnonzero(labels==0);lookup={int(v):i for i,v in enumerate(ids)};A=dense[np.ix_(ids,ids)];N=len(ids)
 assert all((i in lookup)==(j in lookup)for i,j in entries)
 assert len(set(labels))==2 and N==512
 # Exact nonzero entry supports separate the two blocks after the F readout.
 output0={i for i,j in fentries if j in lookup};output1={i for i,j in fentries if j not in lookup}
 assert output0.isdisjoint(output1), 'parity outputs could cancel'
 exact=[[]for _ in ids]
 for (i,j),v in entries.items():
  if i in lookup:exact[lookup[i]].append((lookup[j],val(v)))
 ev,X=np.linalg.eig(A);j=int(np.argmax(side*ev.real));lam0=ev[j];x0=X[:,j]
 B=np.block([[A-lam0*np.eye(N),-x0[:,None]],[x0.conj()[None,:],np.zeros((1,1))]])
 Y=np.linalg.inv(B);yn=uppernorm(Y);bn=uppernorm(B)
 # Exact float x0 conjugate row is a fixed normalization functional.
 normrow=[mp.mpc(complex(v.conjugate()))for v in x0];x=[mp.mpc(complex(v))for v in x0];lam=mp.mpc(complex(lam0))
 Ym=[[mp.mpc(complex(v))for v in row]for row in Y]
 def residual(x,lam):
  return [v-lam*x[i]for i,v in enumerate(mulmp(exact,x))]+[sum((a*b for a,b in zip(normrow,x)),mp.mpc(0))-1]
 # Approximate inverse iteration only supplies the center; bounds below certify it.
 for _ in range(3):
  f=residual(x,lam);cor=[sum((v*z for v,z in zip(row,f)),mp.mpc(0))for row in Ym];x=[a-b for a,b in zip(x,cor[:-1])];lam-=cor[-1]
  assert max(float(max(map(abs,x))),float(abs(lam)))<1e8
 f=residual(x,lam)
 # Directed intervals enclose exact rational/radical A and the dyadic center.
 xi=[ivcomplex(z) for z in x];li=ivcomplex(lam)
 ai=[{} for _ in ids]
 for(i,j),v in entries.items():
  if i in lookup:ai[lookup[i]][lookup[j]]=ivval(v)
 fi=[sum((v*xi[j] for j,v in row.items()),mp.iv.mpc(0))-li*xi[i] for i,row in enumerate(ai)]
 fi.append(sum((ivcomplex(a)*b for a,b in zip(normrow,xi)),mp.iv.mpc(0))-1)
 residual_upper=max(hi(abs(z)) for z in fi)
 # Exact Jacobian at center versus the floating B whose inverse was computed.
 deltaB=0.
 for i,row in enumerate(ai):
  cols=set(row)|{i};tot=mp.iv.mpf(0)
  for j in cols:
   z=row.get(j,mp.iv.mpc(0))-(li if i==j else 0)-ivcomplex(complex(B[i,j]));tot+=abs(z)
  tot+=abs(-xi[i]-ivcomplex(complex(B[i,N])));deltaB=max(deltaB,hi(tot))
 # Last row is the exact floating normalization functional; its difference is 0.
 invres=uppernorm(np.eye(N+1)-Y@B)
 eta=(invres+gamma(16*(N+1)+64)*(1+yn*bn)+yn*deltaB)*(1+1e-12)
 beta=yn*residual_upper*(1+1e-12)
 rho=1e-12
 contraction=(eta+2*yn*rho)*(1+1e-12)
 assert beta+contraction*rho<rho and contraction<1, (eta,beta,yn)
 # F on this invariant record block; exact coefficients, no physical norm.
 Fe=[[]for _ in range(128)]
 for(i,j),v in fentries.items():
  if j in lookup:Fe[i].append((lookup[j],val(v)))
 fxi=[mp.iv.mpc(0) for _ in range(128)];fnrows=[mp.iv.mpf(0) for _ in range(128)]
 for(i,j),v in fentries.items():
  if j in lookup:
   vv=ivval(v);fxi[i]+=vv*xi[lookup[j]];fnrows[i]+=abs(vv)
 fn=max(hi(z) for z in fnrows);visible=lo(mp.iv.mpf(max(lo(abs(z)) for z in fxi))-mp.iv.mpf(fn)*mp.iv.mpf(rho))
 assert visible>0 and lo(side*ivreal(lam.real))>rho
 # True bordered inverse differs from Y by <=yn*q/(1-q).
 # Last row is minus the normalized left eigenrow (left*x=1).
 wi=[mp.iv.mpc(0)]*N
 for j,v in wentries.items():
  if j in lookup:wi[lookup[j]]=ivval(v)
 amp=-sum((ivcomplex(complex(Y[-1,j]))*wi[j] for j in range(N)),mp.iv.mpc(0))
 inverse_delta=yn*contraction/(1-contraction)*(1+1e-12)
 amp_margin=lo(mp.iv.mpf(lo(abs(amp)))-mp.iv.mpf(inverse_delta)*mp.iv.mpf(max(hi(abs(z)) for z in wi))) if wentries else None
 return {'side':side,'block_dimension':N,'exact_output_supports_disjoint':True,'eigenvalue_real':str(lam.real),'eigenvalue_imag':str(lam.imag),'certified_radius':rho,'inverse_norm_upper':yn,'inverse_defect_upper':eta,'newton_residual_upper':beta,'contraction_upper':contraction,'readout_coordinate_lower':float(visible),'original_resonant_w_projection_lower':amp_margin,'original_resonant_w_projection_status':('not_tested' if amp_margin is None else 'certified_nonzero' if amp_margin>0 else 'inconclusive_bound'),'jacobian_error_upper':deltaB,'interval_residual_upper':residual_upper}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path);ap.add_argument('--cases',default='1:1:1');a=ap.parse_args();n,red,FF,O,ops=native(ROOT)
 # Certified inherited w(1) from exact coefficient certificate; general k rescales w1.
 cert=json.loads((ROOT/'lab/process/dirac-quotient-deformation-certificates.json').read_text())
 print('PASS exact O8 closure and literal hidden->observed insertion',flush=True)
 # Remaining original witness adapter added after inspecting its owned serialization.
 fentries=exact_entries(FF,n['signs']);results=[]
 for case in a.cases.split(','):
  axis,k,ep=case.split(':');axis=int(axis);k=Rat(k);ep=Rat(ep)
  M={}
  for name,c in [('N'+str(axis),-QQ_I.imag_unit*QQ_I.convert(k)),('L',QQ_I.one),('V',QQ_I.convert(ep))]:
   for key,cl in red[name].items():
    out=M.setdefault(key,{})
    for mask,v in cl.items():out[mask]=out.get(mask,QQ_I.zero)+QQ_I.convert(v)*c
  en=exact_entries(M,n['signs']);ww={}
  if axis==1:
   w0={int(j):s.sympify(v)for j,v in cert['native']['w0_support']};w1={int(j):s.sympify(v)for j,v in cert['native']['w1_support']};w={j:s.expand(w0.get(j,0)+w1.get(j,0)/s.Rational(k.numerator,k.denominator))for j in set(w0)|set(w1)}
   oe=exact_entries(O,n['signs'],1920);wv={}
   for(i,j),v in oe.items():
    if j in w:wv[i]=s.expand(wv.get(i,0)+sum(QQ_I.to_sympy(c)*s.sqrt(d)for d,c in v.items())*w[j])
   for j,z in wv.items():
    cs={d:QQ_I.from_sympy(z.coeff(s.sqrt(d)))for d in [2,3,6]};cs[1]=QQ_I.from_sympy(s.expand(z-sum(QQ_I.to_sympy(c)*s.sqrt(d)for d,c in cs.items())));ww[j]={d:c for d,c in cs.items()if c}
  for side in [-1,1]:
   z=certify(en,fentries,ww,1024,side);z['case']=case;results.append(z);print(z,flush=True)
 out={'status':'PASS','exact_record_checks':8,'cases':results,'scope':'Fixed parameter points and open neighborhoods; auxiliary coefficient readout, no continuum or physical state claim.'}
 deps=['tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','lab/process/dirac-quotient-deformation-certificates.json']
 out['provenance']={'sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'python':platform.python_version(),'platform':platform.platform(),'numpy':np.__version__,'sympy':s.__version__,'mpmath':mp.__version__,'interval_digits':80,'binary_arithmetic':'IEEE binary64 round-to-nearest, no overflow/underflow; conservative complex dot-product error bound'}
 if a.output:a.output.write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
