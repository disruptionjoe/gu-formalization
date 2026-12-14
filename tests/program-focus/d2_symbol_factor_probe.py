#!/usr/bin/env python3
"""Mixed-block Gram identity and formal D2 consequence; no finite-h inverse."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import argparse,hashlib,json
import sympy as s
from d2_principal_order_probe import geometry,BASIS,PAIRS,ETA
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-symbol-factor-certificates.json'
def simp(x):return x.applyfunc(s.factor) if isinstance(x,s.MatrixBase) else s.factor(x)
def terms(H,K,C,xi):
 n,m=H.rows,K.rows;hi=H.inv();G=s.diag(H,K);gi=G.inv();X=s.Matrix(list(xi)+[0]*m);U=gi*X;q=(X.T*U)[0]
 D=s.zeros(n+m);D[:n,n:]=-C.T*K;D[n:,:n]=-K*C
 R=(X*(D*U).T+(D*U)*X.T-q*D-X*X.T*s.trace(gi*D))/2
 E=simp(R-G*s.trace(gi*R)/2)
 return q,gi,E

def Bform(H,K,C,D,xi):
 hi=H.inv();u=hi*s.Matrix(xi);q=(s.Matrix(xi).T*u)[0]
 return simp(q*s.trace(hi*C.T*K*D)-(C*u).dot(K*D*u))
def native_C(p,xi,y):
 gam=[s.Matrix(4,4,lambda a,b:sum(ETA[a,z]*(xi[mu]*p[z,b]+xi[b]*p[z,mu]-xi[z]*p[mu,b])/2 for z in range(4)))for mu in range(4)]
 return s.Matrix(10,4,lambda a,mu:(gam[mu].T*y+y*gam[mu])[PAIRS[a][0],PAIRS[a][1]])
def run():
 checks=[];plants=[]
 def ck(name,x):assert bool(x),name;checks.append(name)
 def eq(a,b):return simp(a-b)==0
 a,b,c,d=s.symbols('a b c d',nonzero=True);x,z=s.symbols('x z');H=s.diag(a,b);K=s.diag(c,d);C=s.Matrix(2,2,s.symbols('c0:4'));D=s.Matrix(2,2,s.symbols('d0:4'));xi=[x,z]
 q,gi,E=terms(H,K,C,xi);_,_,F=terms(H,K,D,xi);BB=Bform(H,K,C,D,xi)
 ck('symbolic two-by-two bilinear Einstein Gram',eq(s.trace(gi*E*gi*F),q*BB/2))
 om=x*C[:,1]-z*C[:,0];om2=x*D[:,1]-z*D[:,0]
 ck('symbolic wedge contraction equals B',eq(om.dot(K*om2)/(a*b),BB))
 ck('mixed scalar curvature zero',eq(s.trace(gi*E),0))
 old=json.loads((ROOT/'lab/process/d2-schur-leading-certificates.json').read_text());rows=[]
 for row in old['rows']:
  y={'section':ETA,'off1':s.diag(-2,3,5,7),'off2':s.diag(-3,2,4,9)}[row['point']];xi=row['xi'];K,G=geometry(y);cs=[native_C(p,xi,y)for p in BASIS];es=[terms(y,K,C,xi)[2]for C in cs];gi=G.inv();q=(s.Matrix(xi).T*y.inv()*s.Matrix(xi))[0]
  B=s.Matrix(10,10,lambda i,j:Bform(y,K,cs[i],cs[j],xi));weak=s.Matrix(10,10,lambda i,j:-s.trace(gi*es[i]*gi*es[j]));prior=s.Matrix([[s.Rational(v)for v in r]for r in row['weak_coefficient']])
  for i in range(10):
   for j in range(i,10):ck(row['point']+str(xi)+' factor '+str((i,j)),eq(weak[i,j],-q*B[i,j]/2))
  ck(row['point']+str(xi)+' prior full matrix',weak==prior)
  ck(row['point']+str(xi)+' fourth/sixth factor',weak==q/s.Integer(39)*(-s.Rational(39,2)*B))
  rows.append({'point':row['point'],'xi':xi,'q':str(q),'rank':weak.rank()})
 y=s.Matrix([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]]);xi=[1,0,0,0];K,G=geometry(y);cs=[native_C(p,xi,y)for p in BASIS];q,gi,E=terms(y,K,cs[PAIRS.index((1,1))],xi)
 ck('owned off-diagonal clock is null',q==0);ck('null source nonzero',E!=s.zeros(14));ck('null nonzero source zero Gram',eq(s.trace(gi*E*gi*E),0))
 nullB=s.Matrix(10,10,lambda i,j:Bform(y,K,cs[i],cs[j],xi));es=[terms(y,K,C,xi)[2]for C in cs]
 ck('null full Gram zero',s.Matrix(10,10,lambda i,j:s.trace(gi*es[i]*gi*es[j]))==s.zeros(10))
 ck('null B not zero',nullB!=s.zeros(10))
 nullE=es[PAIRS.index((1,1))];nullgi=G.inv()
 w=s.symbols('w',real=True);y=s.Matrix([[-2,w,0,0],[w,3,0,0],[0,0,5,0],[0,0,0,7]]);K,G=geometry(y);C=native_C(BASIS[PAIRS.index((1,1))],xi,y);q,gi,E=terms(y,K,C,xi);B=Bform(y,K,C,C,xi);weak=simp(-s.trace(gi*E*gi*E))
 ck('tilted identity',eq(weak,-q*B/2));ck('tilted formula',eq(weak,3*(1-4*w*w)/(4*(6+w*w)**3)));ck('tilt zero witness',weak.subs(w,0)==s.Rational(1,288));ck('tilt one witness',weak.subs(w,1)==-s.Rational(9,1372))
 r=s.symbols('r',positive=True);K2,G2=geometry(r*y);C2=native_C(BASIS[PAIRS.index((1,1))],xi,r*y)
 ck('native mixed C degree one',simp(C2-r*C)==s.zeros(10,4));ck('native B degree minus two',eq(Bform(r*y,K2,C2,C2,xi),B/r**2));ck('q degree minus one',eq((s.Matrix(xi).T*(r*y).inv()*s.Matrix(xi))[0],q/r));ck('sixth ray degree minus three',eq(-(q/r)*Bform(r*y,K2,C2,C2,xi)/2,weak/r**3))
 ck('native radial exponent',9-8-3==-2);ck('native prefactor',8*(-s.Rational(1,2))==-4)
 lo,hi,k=s.symbols('lo hi k',positive=True);moment=1/lo-1/hi
 ck('radial antiderivative',eq(s.diff(-1/r,r),r**-2));ck('common dilation inverse scale',eq(1/(k*lo)-1/(k*hi),moment/k))
 for name,ok in [('omit q factor',not eq(weak,-B/2)),('zero null Gram does not imply zero source',nullE!=s.zeros(14) and s.trace(nullgi*nullE*nullgi*nullE)==0),('reuse metric4 log moment',not eq(moment, s.log(hi/lo))),('positive norm substitute at null',sum(v*v for v in es[PAIRS.index((1,1))])!=0)]:assert ok,name;plants.append(name)
 deps=['tests/program-focus/d2_principal_order_probe.py','lab/process/d2-schur-leading-certificates.json','explorations/conditional-build/d2-schur-leading-2026-12-13.md','lab/process/hostile-reviews/2026-12-13-d2-schur-leading-review.md','explorations/conditional-build/d2-metric-fourth-2026-12-13.md','explorations/conditional-build/shiab-bianchi-companion-class-2026-11-27.md','explorations/conditional-build/d2-fibre-moment-2026-12-13.md','lab/process/d2-symbol-factor-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'countercontrols':plants,'rows':rows,'null_B_rank':nullB.rank(),'null_p11_source_entries':[[i,j,str(E0)]for i in range(14)for j in range(14)if (E0:=es[PAIRS.index((1,1))][i,j])!=0],'tilt_weak':str(weak),'factorization':'S6_weak=-(q/2)B=(q/39)*(Q4/h leading)','radial_moment':'-4 integral_Sigma (integral_radial dr/r^2) q_s B_s d_sigma','limits':['Formal local coefficient, not finite-h characteristic or inverse.','No regulator adopted; metric4 cone/genericity not transferred.','Null Gram is not zero source or physical gauge.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==z,'certificate mismatch'
 print(json.dumps({k:z[k]for k in ['status','checks','countercontrols','null_B_rank','null_p11_source_entries','tilt_weak']}))
