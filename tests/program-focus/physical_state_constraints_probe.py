#!/usr/bin/env python3
"""Exact coefficient observability and signature controls; no gauge rule chosen."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from positivity_defect_harness import algebra,shape_lower
from native_graph_preservation_probe import fixture,john_vertices
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/physical-state-constraints-certificates.json'

def toy_data():
 eta=[-1,1,1]
 vs=[[[1,0,0],[0,1,0],[0,0,0]],[[1,0,0],[0,-1,0],[0,0,2]],[[0,0,0],[0,0,1],[0,1,0]],[[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[-1,0,0],[0,1,0],[0,0,1]]]
 return eta,[2,6,2,-2,-2,F(-3,2)],vs

def maps(a,h):
 d=a['d'];m=d-h;alpha=h-1;beta=-F(alpha*(d+m-4),d-2)
 I,g,mul,scale,add,comp=[a[k]for k in ['I','g','mul','scale','add','comp']]
 ff={(0,j):scale(g[j],F(alpha,a['signs'][j]))for j in range(h)};ff[0,d]=scale(I,beta)
 nn={j:a['inv'](a['raw'](j))for j in range(d)}
 M=dict(ff)
 for col,b in enumerate(range(h,d),1):M.update({(col,j):v for(_,j),v in comp(ff,nn[b]).items()})
 M[m+1,d]=I
 J={(0,0):scale(g[0],F(1,alpha)),(0,m+1):scale(g[0],-beta/alpha),(d,m+1):I}
 for col,b in enumerate(range(h,d),1):
  for r in range(h,d):
   v=scale(mul(g[r],mul(g[b],g[0])),F(1,2*alpha*(m-2)))
   if r==b:v=add(v,scale(g[0],-F(a['signs'][r],2*alpha)))
   if v:J[r,col]=v
 for r in range(h,d):J[r,m+1]=scale(g[r],-F(1,d-2))
 H={(i,i-1):I for i in range(1,h)};H.update({(0,i-1):scale(mul(g[0],g[i]),-1)for i in range(1,h)})
 X={(i-1,i):I for i in range(1,h)}
 return ff,M,J,H,X,nn

def run():
 checks=[];results={}
 def ck(k,v):assert v,k;checks.append(k)
 n,ops,MF,JF,HF,XF,NF=fixture()
 import importlib.util
 p=ROOT/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py';sp=importlib.util.spec_from_file_location('shape',p);sh=importlib.util.module_from_spec(sp);sp.loader.exec_module(sh);sh.MUT='';tr,_=sh.adapted_congruence(sh.dewitt(F(1,2)));fullnorm=[sh.vec_to_sym([tr[j][i]for j in range(10)])for i in range(10)]
 for label,eta,ds,vs in [('toy9',*toy_data()),('K95',[-1,1,1,1],n['signs'][4:],fullnorm)]:
  a=algebra(eta+ds);d=a['d'];h=len(eta);m=d-h;ff,M,J,H,X,N=maps(a,h);C,S=shape_lower(a,eta,vs);L=a['opscale'](a['inv'](C),-1)
  comp,add,scale,mul=[a[k]for k in ['comp','opadd','opscale','mul']];I=a['I'];g=a['g'];IE={(j,j):I for j in range(d+1)};IV={(j,j):I for j in range(m+2)};IZ={(j,j):I for j in range(h-1)}
  ck(label+' MJ=I',comp(M,J)==IV);ck(label+' kernel split',add(IE,scale(comp(J,M),-1))==comp(H,X));ck(label+' XH=I',comp(X,H)==IZ);ck(label+' MH=0',not comp(M,H))
  ck(label+' F L=0',not comp(ff,L))
  for j in range(1,h):ck(label+' F base intertwiner '+str(j),comp(ff,N[j])==comp({(0,0):mul(g[0],g[j])},ff))
  ck(label+' C scalar row zero',not any(r==d for r,c in C))
  # Descriptor identities on kerM, valid for arbitrary base Fourier momentum.
  for j in range(h):
   AH=comp(a['raw'](j),H)
   for c in range(h-1):
    hc=H.get((j,c),{});ck(label+f' scalar row {j},{c}',AH.get((d,c),{})==a['scale'](hc,eta[j]))
    for r in range(h,d):ck(label+f' normal row {j},{r},{c}',AH.get((r,c),{})==a['scale'](mul(g[r],hc),-eta[j]))
  # C_r=Q_r-gamma_r G. Completeness of symmetric normals forces all horizontal zeta=0 once C_N=0.
  Q={};GG={}
  for r in range(m):
   for j in range(h):
    q={}
    for k in range(h):q=a['add'](q,a['scale'](g[k],S[r][j][k]*eta[k]))
    if q:Q[h+r,j]=q
    GG[0,j]=a['add'](GG.get((0,j),{}),a['scale'](mul(g[h+r],q),F(1,ds[r])))
  cn={(r,j):v for(r,j),v in C.items()if r>=h}
  recon=add(Q,scale(comp({(r,0):g[r]for r in range(h,d)},GG),-1));ck(label+' full normal C formula',cn==recon)
  contracted=comp({(0,r):a['scale'](g[r],F(1,ds[r-h]))for r in range(h,d)},cn)
  ck(label+' normal contraction factor',contracted==scale(GG,1-m))
  mat=s.Matrix([[vs[r][j][k]for r in range(m)]for j in range(h)for k in range(j,h)])
  ck(label+' normals complete',mat.det()!=0)
  ck(label+' MLH nonzero',bool(comp(comp(M,L),H)))
  for r in range(h,d):ck(label+' normal slot seen by M '+str(r),bool(comp(M,{(r,0):I})))
  for j in range(1,d):ck(label+' principal square '+str(j),comp(N[j],N[j])==scale(IE,F(1,a['signs'][j])))
  # Zero shape loses the time detection. F is a coarser output than M.
  ck(label+' zero shape loses detection',not comp(comp(M,{}),H))
  if label=='K95':
   ck('full maps reproduce owners',ff==n['Fop'] and M==MF and J==JF and H==HF and X==XF and N==NF)
   ck('full shape reproduces held L',L==ops['L'])
   verts,res=john_vertices(n,NF)
   vertex={k:bool(comp(comp(M,V),H))for k,V in verts.items()}
   ck('actual John reaches joint record',vertex['first_real'])
   ck('John connection residual controls',all(res))
   results['John']={'M V H_nonzero':vertex,'scope':'Visibility controls only; no all-strength observability or quotient stability claimed.'}
  results[label]={'dimension':d,'F_kernel_spinor_copies':d,'M_instantaneous_kernel_spinor_copies':h-1,'two_jet_joint_unobservable_spinor_copies':0,'domain':'held free base-time generator at every real base spatial covector; arbitrary spinor module','normal_basis_determinant':str(mat.det()),'F_scalar_coefficient':str(ff[0,d][0]),'negative_normal_squares':{str(h+j):str(F(1,v))for j,v in enumerate(ds)if v<0},'not_a_gauge_classification':True}
 # K77 changes only the normal metric sign; no lower/action/interacting transfer.
 a=algebra(n['signs'][:4]+[-z for z in n['signs'][4:]]);IE={(j,j):a['I']for j in range(15)}
 for j in range(1,14):
  N=a['inv'](a['raw'](j));ck('K77 square '+str(j),a['comp'](N,N)==a['opscale'](IE,F(1,a['signs'][j])))
 results['K77']={'normal_squares':{str(j):str(F(1,a['signs'][j]))for j in range(4,14)},'negative_normal_indices':[j for j in range(4,14)if a['signs'][j]<0],'scope':'principal algebra only, no K77 completion adopted'}
 # Calibration: mixed velocity Hessian can be regular despite zero pure hh block.
 vh,vt,c=s.symbols('vh vt c',real=True);lag=vh*vt+c*vt**2/2;W=s.hessian(lag,(vh,vt));ck('mixed Hessian calibration',W[0,0]==0 and W.det()==-1)
 # Actual highest mixed temporal source from BH3 at g=eta,y=diag(-2,1,...),xi=dt.
 # D_a,0j=H_aj/4; its source Gram is ||H||_F^2/32 in the owned minus trace normalization.
 temporal={}
 for h in [3,4]:
  hs=s.symbols('h0:'+str(h*(h-1)//2));HH=s.zeros(h-1);z=0
  for i in range(h-1):
   for j in range(i,h-1):HH[i,j]=HH[j,i]=hs[z];z+=1
  DD=HH/4;MM=s.Matrix(list(DD)).jacobian(hs);GG=s.hessian(sum(v*v for v in HH)/32,hs)/2
  ck('temporal BH3 source rank '+str(h),MM.rank()==len(hs))
  ck('temporal BH3 source Gram '+str(h),GG.det()!=0)
  ck('temporal trace source nonzero '+str(h),DD.subs({hs[z]:int(i==j) for z,(i,j)in enumerate(( (i,j)for i in range(h-1)for j in range(i,h-1)) )})!=s.zeros(h-1))
  temporal[str(h)]={'rank':MM.rank(),'Gram_diagonal':[str(v)for v in GG.diagonal()],'scope':'highest mixed temporal source only; zero tilt/lapse columns'}
 q,w,kap=s.symbols('q w kap',nonzero=True,real=True)
 # One nonzero curvature-source channel; action coefficient block, not a full native invariant sector.
 P=s.Matrix([[0,2*q],[2,0]]);G=s.diag(w,-q*w);MM=s.Matrix([1,0])
 ck('source temporal skew',P.T*G+G*P==s.zeros(2))
 ck('source isotropic inverse', (MM.T*G*P.inv()*MM)[0]==0)
 PP=s.zeros(3);PP[0,1:3]=-MM.T*G;PP[1:3,0]=G*MM;PP[1:3,1:3]=G*P
 ck('mixed primary Poisson rank',PP.rank()==2)
 ck('mixed primary null',PP*s.Matrix([1,0,-1/(2*q)])==s.zeros(3,1))
 z0,z1,z2,x,y,p0,p1,p2,px,py=s.symbols('z0 z1 z2 x y p0 p1 p2 px py')
 coords=[z0,z1,z2,x,y];mom=[p0,p1,p2,px,py]
 def pb(a,b):return s.expand(sum(s.diff(a,z)*s.diff(b,p)-s.diff(a,p)*s.diff(b,z)for z,p in zip(coords,mom)))
 ph=[p2-w*x,px+q*w*y,py-q*w*x];Hc=p0*z1+p1*z2-kap*w*(x*x-q*y*y)/2
 vd2,vdx,vdy=s.symbols('vd2 vdx vdy')
 LL=w*x*vd2+q*w*(x*vdy-y*vdx)+kap*w*(x*x-q*y*y)/2
 for name,vel,momval in [('metric',vd2,w*x),('x',vdx,-q*w*y),('y',vdy,q*w*x)]:
  ck('direct Legendre momentum '+name,s.diff(LL,vel)==momval)
 ck('direct canonical Hamiltonian',s.simplify(sum(v*s.diff(LL,v)for v in [vd2,vdx,vdy])-LL+p0*z1+p1*z2-Hc)==0)
 ck('direct primary brackets',s.Matrix(3,3,lambda i,j:pb(ph[i],ph[j]))==PP)
 null=ph[0]-ph[2]/(2*q);psi=pb(null,Hc)
 ck('mass-block secondary',s.simplify(psi-(-p1+kap*w*y/2))==0)
 ck('mass-block secondary pairing',s.simplify(pb(null,psi)-kap*w/(4*q))==0)
 allphi=ph+[psi];cc=s.Matrix(4,4,lambda i,j:pb(allphi[i],allphi[j]))
 ck('mass-block Dirac matrix nondegenerate',s.factor(cc.det())==kap**2*w**4/4)
 temporal['one_channel']={'primary_rank':2,'primary_count':3,'secondary':str(psi),'primary_null_secondary_bracket':str(pb(null,psi)),'Dirac_determinant':str(s.factor(cc.det())),'scope':'mass plus highest-mixed coefficient control; omitted B2,Agg and lower couplings prohibit full-system gauge/physical classification'}
 results['temporal_Legendre']=temporal
 deps=['tests/program-focus/positivity_defect_harness.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','explorations/conditional-build/printed-shiab-endpoint-audit-2026-11-27.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/wedge-retained-symbol-2026-11-28.md','explorations/conditional-build/wedge-mixed-symbol-2026-11-28.md','explorations/conditional-build/source-action-coupled-ghost-2026-11-25.md']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'results':results,'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks'],'results':d['results']}))
