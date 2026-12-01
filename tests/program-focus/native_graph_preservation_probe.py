#!/usr/bin/env python3
"""Native graph blocks and uniform principal chart. No physical rule selected."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse,itertools
sys.dont_write_bytecode=True
import sympy as s
from dirac_dressed_quotient_probe import native
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D,add as fa,scale as fs
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/native-graph-preservation-certificates.json'
def fixture():
 n,_,_,_,ops=native(ROOT);I,g,qs,comp,add,scale,qm=[n[k]for k in ['qI','qg','qs','qcomp','qoadd','qos','qm']]
 M=dict(n['Fop']);J={(0,0):qs(g[0],F(1,3))}
 for col,b in enumerate(range(4,14),1):
  M.update({(col,j):v for(_,j),v in n['FN'][b].items()})
  for a in range(4,14):
   v=qs(qm(g[a],qm(g[b],g[0])),F(1,48))
   if a==b:v=n['qa'](v,qs(g[0],F(-n['signs'][a],6)))
   if v:J[a,col]=v
 W={(0,0):qs(g[0],F(5,3)),(14,0):I,**{(a,0):qs(g[a],F(-1,12))for a in range(4,14)}}
 M[11,14]=I;J.update({(a,11):v for(a,_),v in W.items()})
 H={(j,j-1):I for j in [1,2,3]};H.update({(0,j-1):qs(qm(g[0],g[j]),-1)for j in [1,2,3]});X={(j-1,j):I for j in [1,2,3]}
 N={a:n['qinv'](n['qraw'](a))for a in range(14)}
 return n,ops,M,J,H,X,N

def john_vertices(n,N):
 e=engine(D);seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
 def P(f,T):return e.Phi(e.wedge({(1<<i,0):s.I*v for i,v in f.items()if v},T))
 def mode(f):return fa(fs(12,seed),fs(-1,P(f,seed)))
 def cs(c,A):return {m:s.expand(c*v)for m,v in A.items()if s.expand(c*v)!=0}
 def os(c,A):return {ab:cs(c,v)for ab,v in A.items()if cs(c,v)}
 roots=[s.sqrt(abs(d))for d in n['signs']]
 def vertex(T):
  rho={}
  for(form,blade),v in T.items():
   assert form.bit_count()==1;a=form.bit_length()-1
   rho.setdefault(a,{})[blade]=s.simplify(v*roots[a]/s.prod(roots[b]for b in range(14)if blade>>b&1))
  out={}
  for a,v in rho.items():out=n['qoadd'](out,os(-1,n['qcomp'](N[a],{(j,j):v for j in range(15)})))
  return os(1,out)
 f={0:1,1:1,4:6};T=mode(f)
 partners=[{0:1,1:-1,2:1,10:1,4:6},{0:-1,1:1,2:1,10:1,4:6},{0:1,1:-1,2:-1,10:-1,4:6}]
 out={'first_real':vertex({z:s.re(v)for z,v in T.items()if s.re(v)}),'first_imag':vertex({z:s.im(v)for z,v in T.items()if s.im(v)})};residuals=[]
 x=s.Symbol('x')
 for i,gf in enumerate(partners):
  U=mode(gf);v={j:f.get(j,0)+gf.get(j,0)for j in set(f)|set(gf)};q=sum(D[j]*v[j]**2 for j in v)
  force=fa(e.Phi(e.wedge(T,U)),e.Phi(e.wedge(U,T)));m=x*(x*x-48*q)*(x*x+4*q);hh=s.div(m-m.subs(x,-12),x+12,x)[0];vs=[force]
  for _ in range(4):vs.append(P(v,vs[-1]))
  correction={}
  for j in range(5):correction=fa(correction,fs(hh.expand().coeff(x,j)/m.subs(x,-12),vs[j]))
  residuals.append(not fa(fa(fs(12,correction),P(v,correction)),force))
  for name,part in [('real',s.re),('imag',s.im)]:out[f'quadratic_{i}_{name}']=vertex({z:part(t)for z,t in correction.items()if part(t)})
 return out,residuals

def run():
 n,ops,M,J,H,X,N=fixture();I,comp,add,scale=[n[k]for k in ['qI','qcomp','qoadd','qos']];checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 IE={(j,j):I for j in range(15)};IV={(j,j):I for j in range(12)};IZ={(j,j):I for j in range(3)}
 ck('record right inverse',comp(M,J)==IV);ck('kernel split',add(IE,scale(comp(J,M),-1))==comp(H,X));ck('XJ0',not comp(X,J));ck('XH1',comp(X,H)==IZ)
 A={j:comp(comp(M,N[j]),J)for j in [1,2,3]}
 for i in [1,2,3]:
  for j in [1,2,3]:ck('native spatial Clifford '+str((i,j)),add(comp(N[i],N[j]),comp(N[j],N[i]))==scale(IE,2 if i==j else 0))
 # Certify all homogeneous polynomial coefficients, not point samples.
 pol={}
 def accum(word,op,c=F(1)):
  key=tuple(word.count(j)for j in [1,2,3]);pol[key]=add(pol.get(key,{}),scale(op,c))
 for word in itertools.product([1,2,3],repeat=4):
  op=IV
  for j in word:op=comp(op,A[j])
  accum(list(word),op)
 for i in [1,2,3]:
  for j in [1,2,3]:
   for l in [1,2,3]:accum([i,i,j,l],comp(A[j],A[l]),F(-61,36))
 for i in [1,2,3]:
  for j in [1,2,3]:accum([i,i,j,j],IV,F(25,36))
 for key,op in sorted(pol.items()):ck('compressed principal polynomial '+str(key),not op)
 CL=comp(comp(X,ops['L']),J);ck('zero graph fails actual lower',bool(CL));ck('lower witness coefficient',CL[0,0][1024]==F(-11,144))
 CN=comp(comp(X,N[1]),J);ck('zero graph fails principal',CN[0,0]=={1:F(-1,3)})
 vertices,residuals=john_vertices(n,N)
 for i,v in enumerate(residuals):ck('owned actual quadratic residual '+str(i),v)
 records={}
 for name,V in vertices.items():
  C=comp(comp(X,V),J);A0=comp(comp(M,V),J);D0=comp(comp(X,V),H);B=comp(comp(M,V),H)
  # Strong consistency checks reconstruct the full generator in split coordinates.
  recon=add(add(comp(comp(J,A0),M),comp(comp(J,B),X)),add(comp(comp(H,C),M),comp(comp(H,D0),X)))
  ck('complete native vertex reconstruction '+name,recon==V)
  records[name]={'C_nonzero':bool(C),'B_nonzero':bool(B),'A_blocks':len(A0),'C_blocks':len(C),'D_blocks':len(D0)}
 ck('actual leading interaction moves graph',records['first_real']['C_nonzero'])
 # Exact finite-dimensional chart controls: invertible evolution can cross a chart pole.
 t=s.symbols('t',real=True);rot=s.Matrix([[s.cos(t),-s.sin(t)],[s.sin(t),s.cos(t)]]);ck('unitary evolution but chart pole',s.simplify(rot.det())==1 and rot[0,0].subs(t,s.pi/2)==0)
 lam=s.symbols('lam',real=True);ck('complex principal chart modulus',s.expand_complex((s.cos(t)-s.I*lam*s.sin(t))*s.conjugate(s.cos(t)-s.I*lam*s.sin(t))).expand()==s.cos(t)**2+lam**2*s.sin(t)**2)
 ck('principal minimum weight',F(25,36)>0)
 deps=['tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_admission_defects_probe.py','tests/program-focus/john_view_transfer_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py']
 return dict(status='PASS',checks=len(checks),check_names=checks,principal_polynomial='(A(k)^2-|k|^2 I)(A(k)^2-25|k|^2 I/36)=0',lower_C00={str(m):str(v)for m,v in CL[0,0].items()},vertex_blocks=records,scope='K95 completed base-space fermion equation with prescribed finite John histories through quadratic connection order; no ambient normal-jet/domain or physical state claim.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks'],'vertices':d['vertex_blocks']}))
