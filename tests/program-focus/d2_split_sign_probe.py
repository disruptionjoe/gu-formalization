#!/usr/bin/env python3
"""Exact general split-preserving residual reduction; no positivity verdict from coefficient signs."""
import sys,json,time,hashlib,argparse
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(Path(__file__).resolve().parent));import d2_spectral_form_probe as own
start=time.time();a,b,c,d,v,w,z=s.symbols('a b c d v w z');vs=(a,b,c,d,v,w,z)
y=s.Matrix([[-a,v,w,z],[v,b,0,0],[w,0,c,0],[z,0,0,d]]);eta=s.diag(-1,1,1,1);Delta=a*b*c*d+c*d*v*v+b*d*w*w+b*c*z*z
Xn=-y.adjugate()*eta
l=s.symbols('l');pol=s.Poly((l*y-eta).det(method='domain-ge'),l);es=[s.cancel(pol.nth(4-j)*(-1)**j/(-1)) for j in range(1,5)]
# det(l*y-eta)=-Delta*(l^4-e1*l^3+e2*l^2-e3*l+e4)
ms=[-1];power=s.eye(4)
for j in range(1,4):
 power=power*Xn;ms.append(s.expand(-power[0,0]))
e=s.symbols('e1:5');m=s.symbols('m0:4');formal=s.Poly(own.N0_of(e)-12*own.N2_of(e,m),*e,*m)
nums=es+ms;weights=[1,1,1,1,0,1,2,3];dp=s.Poly(Delta,*vs);np=[s.Poly(x,*vs) for x in nums];total=s.Poly(0,*vs)
for powers,coef in formal.terms():
 weight=sum(x*y for x,y in zip(powers,weights));term=s.Poly(coef,*vs)*dp**(6-weight)
 for pp,nn in zip(powers,np):
  if pp:term*=nn**pp
 total+=term
print('numerator terms',len(total.terms()),'seconds',time.time()-start,flush=True)
removed=0
while True:
 q,r=total.div(dp)
 if not r.is_zero:break
 total=q;removed+=1
print('removed Delta',removed,'terms',len(total.terms()),flush=True)
assert all(all(p%2==0 for p in mon[4:]) for mon,coef in total.terms())
V,W,Z,p,q=s.symbols('V W Z p q');vars2=(a,b,c,d,V,W,Z)
expr=s.Add(*[coef*a**mon[0]*b**mon[1]*c**mon[2]*d**mon[3]*V**(mon[4]//2)*W**(mon[5]//2)*Z**(mon[6]//2) for mon,coef in total.terms()]);P=s.Poly(expr,*vars2)
print('positive negative',sum(1 for mo,co in P.terms() if co>0),sum(1 for mo,co in P.terms() if co<0),flush=True)
ordered=s.Poly(expr.subs({c:b+p,d:b+p+q},simultaneous=True).expand(),a,b,p,q,V,W,Z)
print('ORDERED',len(ordered.terms()),sum(1 for mo,co in ordered.terms() if co>0),sum(1 for mo,co in ordered.terms() if co<0),'seconds',time.time()-start,flush=True)

checks=[]
def ck(name,ok):
 assert ok,name
 checks.append(name)
ck('positive determinant denominator Delta',s.expand(y.det()+Delta)==0)
ck('X numerator inverse identity',s.expand(y*Xn-Delta*eta)==s.zeros(4))
ck('three exact Delta factors removed',removed==3)
ck('even in every shift',all(all(n%2==0 for n in mon[4:]) for mon,co in total.terms()))
ck('quadratic in squared shifts',s.Poly(expr,V,W,Z).total_degree()==2)
ck('ordered numerator identity',s.expand(ordered.as_expr()-expr.subs({c:b+p,d:b+p+q},simultaneous=True))==0)
ck('ordered expansion has mixed coefficients',any(co<0 for mo,co in ordered.terms()) and any(co>0 for mo,co in ordered.terms()))
# All diagonal spatial permutations, with their corresponding shift coordinates.
import itertools
for perm in itertools.permutations(range(3)):
 hv=[b,c,d];sv=[V,W,Z];sub={hv[j]:hv[perm[j]] for j in range(3)};sub.update({sv[j]:sv[perm[j]] for j in range(3)})
 ck('spatial permutation '+str(perm),s.expand(expr.subs(sub,simultaneous=True)-expr)==0)
import d2_regulator_class_probe as reg
samples=[(2,3,5,7,1,2,3),(1,1,1,1,0,0,0),(1,2,3,4,2,-1,3),(3,2,5,7,1,0,0),(2,7,3,5,-2,3,1)]
for vals in samples:
 aa,bb,cc,dd,vv,ww,zz=vals;yy=[[-aa,vv,ww,zz],[vv,bb,0,0],[ww,0,cc,0],[zz,0,0,dd]]
 subs=dict(zip(vs,vals));num=total.as_expr().subs(subs);den=Delta.subs(subs);value=s.Rational(2,5)*num/den**2
 native=reg.dot(reg.ELL,reg.base.q_of(yy));closed=own.ell_closed(yy)
 ck('native and invariant equality '+str(vals),value==native and value==closed and reg.in_A(yy))
 if vv*ww*zz:
  # Rational SO3 rotation creates an off-diagonal spatial block while preserving A and the clock.
  L=[[1,0,0,0],[0,reg.F(3,5),reg.F(-4,5),0],[0,reg.F(4,5),reg.F(3,5),0],[0,0,0,1]]
  rotated=reg.congr_full(L,yy)
  ck('native rotated control '+str(vals),reg.in_A(rotated) and reg.dot(reg.ELL,reg.base.q_of(rotated))==native)
ck('wrong normalization rejected',native!=s.Rational(1,5)*num/den**2)
# Homogeneous four-variable representation x=(1,V,W,Z), x^T K x=P.
K=s.zeros(4);poly=s.Poly(expr,V,W,Z)
K[0,0]=poly.coeff_monomial(1)
sv=[V,W,Z]
for i in range(3):
 K[0,i+1]=K[i+1,0]=poly.coeff_monomial(sv[i])/2
 K[i+1,i+1]=poly.coeff_monomial(sv[i]**2)
 for j in range(i+1,3):K[i+1,j+1]=K[j+1,i+1]=poly.coeff_monomial(sv[i]*sv[j])/2
xx=s.Matrix([1,V,W,Z]);ck('four by four quadratic reconstruction',s.expand((xx.T*K*xx)[0]-expr)==0)
deps=['lab/process/d2-split-sign-preregistration-2026-12-16.json','tests/program-focus/d2_spectral_form_probe.py','tests/program-focus/d2_regulator_class_probe.py','tests/program-focus/d2_split_sign_probe.py']
result={'outcome':'UNDETERMINED','scope':'Leading residual on A; exact quadratic reduction, no sign proof or negative value','checks':checks,'check_count':len(checks),'formula':'ell=(2/5)*P(a,b,c,d,v1^2,v2^2,v3^2)/Delta^2','Delta':'a*b*c*d+c*d*v1^2+b*d*v2^2+b*c*v3^2','variables':['a','b','c','d','V','W','Z'],'polynomial':[[list(mo),int(co)] for mo,co in P.terms()],'ordered_variables':['a','b','p','q','V','W','Z'],'ordered_polynomial':[[list(mo),int(co)] for mo,co in ordered.terms()],'ordered_positive_terms':sum(1 for mo,co in ordered.terms() if co>0),'ordered_negative_terms':sum(1 for mo,co in ordered.terms() if co<0),'K':[[str(s.factor(K[i,j]))for j in range(4)]for i in range(4)],'sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in deps}}
ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();out=ROOT/'lab/process/d2-split-sign-certificates.json'
if args.write:out.write_text(json.dumps(result,indent=2)+'\n')
if args.verify:assert json.loads(out.read_text())==result,'certificate drift'
print(json.dumps({k:result[k]for k in ['outcome','check_count','ordered_positive_terms','ordered_negative_terms']}))
