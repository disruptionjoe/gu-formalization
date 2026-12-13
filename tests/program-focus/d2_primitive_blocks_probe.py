#!/usr/bin/env python3
"""Exact local D2 differential controls; no global operator/domain certificate."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
import argparse,hashlib,json
import sympy as s
import wedge_shiab_action_recheck_probe as w
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-primitive-blocks-certificates.json'

def run():
 checks=[]
 def ck(n,v):
  assert v,n
  checks.append(n)
 L=w.letter;M=w.mul;A=w.add;S=w.scale;anti=w.anti
 T,H,R,Y=map(L,['T','H','F','Y'])
 t1,t2,b1,b2,b12=map(L,['t1','t2','b1','b2','b12'])
 f1,f2=L('Db1'),L('Db2');f12=A(L('Db12'),anti(b1,b2))
 y1=A(L('Dt1'),anti(b1,T));y2=A(L('Dt2'),anti(b2,T))
 y12=A(anti(b12,T),anti(b1,t2),anti(b2,t1))
 R0=A(anti(R,T),S(F(1,2),anti(Y,T)),S(F(2,3),M(T,T,T)))
 def ri(t,f,y):return A(anti(f,T),anti(R,t),S(F(1,2),A(anti(y,T),anti(Y,t))),S(F(2,3),A(M(t,T,T),M(T,t,T),M(T,T,t))))
 r1,r2=ri(t1,f1,y1),ri(t2,f2,y2)
 from itertools import permutations
 r12=A(anti(f12,T),anti(f1,t2),anti(f2,t1),S(F(1,2),A(anti(y12,T),anti(y1,t2),anti(y2,t1))),S(F(2,3),A(*[M(*x)for x in permutations([T,t1,t2])])))
 expected=A(M(L('H12'),R0),M(L('H1'),r2),M(L('H2'),r1),M(H,r12))
 # Independent sequential free-word differentiation of the original density.
 density=M(H,R0)
 d1=w.vary(density,{'T':t1,'H':L('H1'),'F':f1,'Y':y1})
 d2=w.vary(d1,{'T':t2,'H':L('H2'),'H1':L('H12'),'F':f2,'Db1':f12,'Y':y2,'Dt1':anti(b2,t1),'b1':b12})
 ck('full graded weak Hessian versus sequential density derivative',d2==expected)
 exchange={'t1':'t2','t2':'t1','b1':'b2','b2':'b1','Db1':'Db2','Db2':'Db1','Dt1':'Dt2','Dt2':'Dt1','H1':'H2','H2':'H1'}
 flipped={tuple(exchange.get(x,x)for x in k):v for k,v in expected.items()}
 ck('mixed weak derivative symmetry',flipped==expected)
 ck('second primitive geometry terms nonzero as words',any('H12'in k or 'Db12'in k or 'b12'in k for k in expected))
 # Independent connection Euler differentiation; geometry held fixed.
 et=A(S(-1,anti(H,A(R,Y))),S(F(1,2),anti(L('K'),T)),S(-F(2,3),A(anti(H,M(T,T)),S(-1,M(T,H,T)))))
 et1=w.vary(et,{'T':t1,'Y':L('Dt1')})
 explicit=A(S(-1,anti(H,L('Dt1'))),S(F(1,2),anti(L('K'),t1)),S(-F(2,3),A(anti(H,anti(T,t1)),S(-1,A(M(t1,H,T),M(T,H,t1))))))
 ck('connection Euler linearization all ordered terms',et1==explicit)
 # Mass mixed variation, treating Hodge as a linear map with explicit variation labels.
 u,v=s.symbols('u v');kap=s.symbols('kap');T0,a,b,Z,Z1,Z2,Z12=s.symbols('T0 a b Z Z1 Z2 Z12',commutative=False)
 mass=s.expand((T0+u*a+v*b)*(Z+u*Z1+v*Z2+u*v*Z12)*(T0+u*a+v*b))
 mx=s.expand(a*Z*b+b*Z*a+a*Z2*T0+T0*Z2*a+b*Z1*T0+T0*Z1*b+T0*Z12*T0)
 ck('mass seven-term second variation',s.expand(mass.coeff(u,1).coeff(v,1)-mx)==0)
 # Rational 14D triangular geometry in Q[u,v]/(u^2,v^2).
 def jmat(x):return [s.Matrix(x),s.zeros(*s.Matrix(x).shape),s.zeros(*s.Matrix(x).shape),s.zeros(*s.Matrix(x).shape)]
 def ja(*xs):return [sum((x[k] for x in xs),s.zeros(*xs[0][0].shape))for k in range(4)]
 def jm(x,y):return [sum((x[i]*y[j]for i in range(4)for j in range(4)if not(i&j)and(i|j)==k),s.zeros(x[0].rows,y[0].cols))for k in range(4)]
 def jt(x):return [m.T for m in x]
 def ji(x):
  z=x[0].inv();a=-z*x[1]*z;b=-z*x[2]*z;c=z*x[1]*z*x[2]*z+z*x[2]*z*x[1]*z-z*x[3]*z;return[z,a,b,c]
 def zeq(x,y):return all(a==b for a,b in zip(x,y))
 def tr(x):return [m.trace()for m in x]
 eta=s.diag(-1,1,1,1);P=s.zeros(4);P[0,1]=P[1,0]=1;P[2,2]=2
 Q=s.diag(1,-1,2,0);Q[1,3]=Q[3,1]=1
 g=[eta,P,Q,s.zeros(4)];ig=ji(g)
 ck('base inverse through mixed order',zeq(jm(g,ig),jmat(s.eye(4))))
 direct=(eta+u*P+v*Q).inv()
 ck('base mixed inverse independent rational derivative',direct.diff(u,v).subs({u:0,v:0})==ig[3])
 gp=[]
 for mu in range(4):
  pm=s.zeros(4);qm=s.zeros(4);pm[mu,mu]=mu+1;qm[(mu+1)%4,(mu+1)%4]=2-mu
  gp.append([s.zeros(4),pm,qm,s.zeros(4)])
 # Actual Christoffel first jet (background base derivatives zero).
 Gamma=[s.zeros(4,16)for _ in range(4)]
 for k in range(4):
  for a in range(4):
   for b in range(4):
    for c in range(4):
     Gamma[k][a,4*b+c]=sum(ig[i][a,d]*(gp[b][j][d,c]+gp[c][j][d,b]-gp[d][j][b,c])/2 for d in range(4)for i in range(4)for j in range(4)if not(i&j)and(i|j)==k)
 ck('base mixed Christoffel includes inverse variation',Gamma[3]!=s.zeros(4,16))
 pairs=[(a,b)for a in range(4)for b in range(a,4)]
 U=[]
 for a,b in pairs:
  z=s.zeros(4);z[a,b]=z[b,a]=1;U.append(z)
 K=s.Matrix(10,10,lambda i,j:s.trace(eta*U[i]*eta*U[j])-s.trace(eta*U[i])*s.trace(eta*U[j])/2)
 C=[s.zeros(10,4)for _ in range(4)]
 for k in range(4):
  for mu in range(4):
   gm=s.Matrix(4,4,lambda a,b:Gamma[k][a,4*mu+b]);cy=gm.T*eta+eta*gm
   for z,(a,b)in enumerate(pairs):C[k][z,mu]=cy[a,b]
 E=jmat(s.eye(14));V=jmat(s.eye(14))
 for k in range(4):
  E[k][4:14,0:4]=-C[k];V[k][4:14,0:4]=C[k]
 D=s.diag(eta,K);G=jm(jm(jt(E),jmat(D)),E);Ginv=ji(G)
 ck('native fibre Gram signature',sum(1 for val,mul in K.eigenvals().items() if val>0 for _ in range(mul))==6 and sum(1 for val,mul in K.eigenvals().items() if val<0 for _ in range(mul))==4)
 ck('triangular lift inverse',zeq(jm(E,V),jmat(s.eye(14))))
 ck('ambient inverse response identity',zeq(jm(G,Ginv),jmat(s.eye(14))))
 ck('inverse agrees with explicit triangular inverse',zeq(Ginv,jm(jm(V,jmat(D.inv())),jt(V))))
 ck('mixed metric includes quadratic lift term',G[3]==E[3].T*D+D*E[3]+E[1].T*D*E[2]+E[2].T*D*E[1])
 ck('volume first derivative zero',tr(jm(ji(G),[G[1],s.zeros(14),G[3],s.zeros(14)]))[0]==0)
 ck('volume mixed derivative zero',(D.inv()*G[3]-D.inv()*G[2]*D.inv()*G[1]).trace()==0)
 ph=jmat(s.diag(*([1]*4+[0]*10)));proj=jm(jm(V,ph),E)
 ck('horizontal projector square all jet coefficients',zeq(jm(proj,proj),proj))
 ck('horizontal projector self-adjoint in ambient metric',zeq(jm(jt(proj),G),jm(G,proj)))
 # Hodge response on degree1 is volume times inverse; determinant remains constant.
 ck('degree1 Hodge mixed response keeps inverse cross terms',Ginv[3]==D.inv()*G[1]*D.inv()*G[2]*D.inv()+D.inv()*G[2]*D.inv()*G[1]*D.inv()-D.inv()*G[3]*D.inv())
 # Exact exterior-power inverse response for selected degree2/3 minors, no sqrt volume required.
 for inds in [(0,1),(0,4),(0,1,4),(2,5,8)]:
  def detj(rows,cols):
   import itertools
   vals=[s.S(0)]*4
   for perm in itertools.permutations(range(len(rows))):
    sign=(-1)**sum(perm[i]>perm[j]for i in range(len(perm))for j in range(i+1,len(perm)))
    coeff=[s.Integer(sign),s.S(0),s.S(0),s.S(0)]
    for z,i in enumerate(rows):
     new=[s.S(0)]*4
     for a0 in range(4):
      for b0 in range(4):
       if not(a0&b0):new[a0|b0]+=coeff[a0]*Ginv[b0][i,cols[perm[z]]]
     coeff=new
    vals=[a+b for a,b in zip(vals,coeff)]
   return vals
  poly=Ginv[0]+u*Ginv[1]+v*Ginv[2]+u*v*Ginv[3]
  ck('exterior Hodge minor '+str(inds),s.expand(poly.extract(inds,inds).det()).coeff(u,1).coeff(v,1)==detj(inds,inds)[3])
 # Density response: dmuG fixed, rho0 supplies both derivatives.
 ap=(eta*P).trace()/2;aq=(eta*Q).trace()/2;apq=-(eta*P*eta*Q).trace()/2
 detratio=s.expand(-(eta+u*P+v*Q).det())
 ck('fixed-fibre rho mixed derivative',s.diff(s.sqrt(detratio),u,v).subs({u:0,v:0})==ap*aq+apq)
 ck('mixed density correction nonzero',apq!=0)
 # Coordinate LC differential at a general metric with fixed first metric jet.
 dG=[s.zeros(14)for _ in range(14)]
 for a in range(14):dG[a][a,a]=a+1;dG[a][(a+1)%14,(a+1)%14]=1
 LC=[s.zeros(14,14)for _ in range(14)];Di=D.inv()
 for a in range(14):
  for b in range(14):
   for c in range(14):LC[a][b,c]=sum(Di[b,d]*(dG[a][d,c]+dG[c][d,a]-dG[d][a,c])/2 for d in range(14))
 ck('coordinate LC metric compatibility',all(LC[a].T*D+D*LC[a]==dG[a]for a in range(14)))
 # Independent moving-coframe control: frame and coordinate split including dP.
 # Generic constant block Gram, not a native-background curvature certificate.
 de=jmat(s.zeros(14));de[0][5,1]=1;de[1][7,2]=2;de[2][8,0]=-1
 # A compatible connection from a moving frame with a fixed block-skew omega.
 om=jmat(s.zeros(14));om[0][0,1]=1;om[0][1,0]=1
 coord=ja(jm(jm(V,om),E),jm(V,de))
 # e partial E = -partial e E, so omega=e Lambda E - de E.
 rebuilt=ja(jm(jm(E,coord),V),[-a for a in jm(de,V)])
 ck('moving frame connection reconstruction',zeq(rebuilt,om))
 dp=ja(jm(jm([-a for a in jm(jm(V,de),V)],ph),E),jm(jm(V,ph),de))
 pn=ja(jmat(s.eye(14)),[-a for a in proj]);dn=[-a for a in dp]
 csplit=ja(jm(jm(proj,coord),proj),jm(jm(pn,coord),pn),jm(proj,dp),jm(pn,dn))
 osplit=ja(jm(jm(ph,om),ph),jm(jm(jmat(s.eye(14)-ph[0]),om),jmat(s.eye(14)-ph[0])))
 viaframe=ja(jm(jm(V,osplit),E),jm(V,de))
 ck('coordinate and adapted-frame split equality all coefficients',zeq(csplit,viaframe))
 naive=ja(jm(jm(proj,coord),proj),jm(jm(pn,coord),pn))
 ck('omitted moving projector terms detected',not zeq(naive,viaframe))
 # Omission controls: second primitive-map term, inverse cross term, rho term.
 ck('omitting second geometry response detected',A(expected,S(-1,M(L('H12'),R0)))!=expected)
 ck('omitting inverse cross terms detected',Ginv[3]!=-D.inv()*G[3]*D.inv())
 ck('freezing fermion density detected',ap*aq+apq!=ap*aq)
 # Matter Hessian zero at zero fields, quadratic source survives: exact coefficient control.
 z,zb,amp,c0,c1=s.symbols('z zb amp c0 c1')
 mf=(1+u*ap)*amp*zb*(c0+u*c1)*amp*z
 ck('zero-matter mixed Hessian zero',s.diff(mf,u,amp).subs(amp,0)==0)
 ck('quadratic matter source retains vertex and weight',s.expand(s.diff(mf,u).subs(u,0)).coeff(amp,2)==s.expand(zb*z*(c1+ap*c0)))
 deps=['explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/wedge-shiab-action-recheck-2026-11-27.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','tests/program-focus/wedge_shiab_action_recheck_probe.py','lab/process/d2-order-dispatch-2026-12-12.md','lab/process/d2-primitive-blocks-preregistration-2026-12-12.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'weak_wedge_mixed_words':w.serialize(expected),'connection_linearization_words':w.serialize(explicit),'primitive_upper_orders':{'gg':6,'g_varpi':4,'varpi_g':4,'varpi_varpi':1,'fermion_fixed_bosons':1},'scope':'Exact universal weak identities and finite rational geometry controls; sharp native integrated metric symbol not computed, no PDE domain or physical adjoint.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}

if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d,'certificate or dependency mismatch'
 print(json.dumps({'status':'PASS','checks':d['checks']}))
