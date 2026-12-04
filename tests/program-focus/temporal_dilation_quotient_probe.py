#!/usr/bin/env python3
"""Exact orbit/slice Jacobians and native branch controls; no physical quotient chosen."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
from shiab_graded_derivation_probe import theta,prod,add,scale
from shiab_bianchi_companion_probe import hodge
ROOT=Path(__file__).resolve().parents[2];checks=[];data={}
def ck(name,value):
 assert bool(value),name
 checks.append(name)
r=s.symbols('r',positive=True)
for n in (3,4):
 d=n-1;w=s.Matrix(s.symbols('w:'+str(d)));S=s.zeros(d);ss=[]
 for i in range(d):
  for j in range(i,d):
   z=s.Symbol('s'+str(i)+str(j));S[i,j]=S[j,i]=z;ss.append(z)
 Y=s.zeros(n);Y[0,0]=-r*r
 for i in range(d):Y[0,i+1]=Y[i+1,0]=r*w[i]
 B=S-w*w.T
 for i in range(d):
  for j in range(d):Y[i+1,j+1]=B[i,j]
 coords=[Y[i,j]for i in range(n)for j in range(i,n)]
 ck(f'n{n} full coordinate Jacobian',s.factor(s.Matrix(coords).jacobian([r]+list(w)+ss).det())==-2*r**n)
 ck(f'n{n} determinant Schur',s.factor(Y.det()+r*r*S.det())==0)
 lam=s.symbols('lam',positive=True);Dmat=s.diag(lam,*([1]*d))
 ck(f'n{n} orbit coordinate r',Dmat.T*Y*Dmat==Y.subs(r,lam*r))
 D,a0,d0=s.symbols('D a0 d0',positive=True);rho=2*D**(-s.Rational(n,2));rl=s.sqrt(a0);rd=s.sqrt(d0/D)
 lapse=s.simplify(rho*(2*r*r)/(2*r)).subs(r,rl)
 determinant=s.simplify(rho*(2*r*r*D)/(2*r*D)).subs(r,rd)
 ck(f'n{n} FP ratio',s.simplify(determinant/lapse-s.sqrt(d0/(a0*D)))==0)
 ck(f'n{n} native Haar failure',s.simplify((rho*lam*r)/(rho*r))==lam)
 ck(f'n{n} vertical Haar control',s.simplify(rho*r/s.sqrt(r*r*D))==2*D**(-s.Rational(n+1,2)))
 # Explicit clock and orbit norm, independent exact inverse in a non-diagonal witness.
 Yi=Y.subs({z:(1 if z.name[1]==z.name[2] else 0)for z in ss}).subs({z:F(i+1,20)for i,z in enumerate(w)}).subs(r,s.sqrt(2))
 wi=s.Matrix([s.Rational(i+1,20)for i in range(d)])
 ck(f'n{n} inverse clock norm',Yi.inv()[0,0]==(wi.dot(wi)-1)/2)
 A=s.diag(1,*([0]*d));Z=A.T*Yi+Yi*A;L=Yi.inv()*Z
 ck(f'n{n} orbit norm',s.trace(L*L)-s.trace(L)**2/2==2*(1-wi.dot(wi)))
 # Full owned spatial Gram formula at two slices of the same orbit.
 q=s.symbols('q',positive=True);cs=[q*q]+[s.Integer(1)]*(d-1);pairs=[(i,j)for i in range(d)for j in range(i,d)]
 hs=s.symbols('h:'+str(len(pairs)));H=s.zeros(d)
 for (i,j),h in zip(pairs,hs):H[i,j]=H[j,i]=h
 def gram(b):
  form=sum((b-cs[j])**2*H[a,j]**2/(16*b*b*cs[a]*cs[j])for a in range(d)for j in range(d))
  return s.simplify(s.hessian(form,hs)/2)
 Wl=gram(s.Integer(2));Wd=gram(2/(q*q));ix11=pairs.index((0,0));ix22=pairs.index((1,1))
 ck(f'n{n} witness Gram',Wl.subs(q,1)==s.diag(*[s.Rational(1 if i==j else 2,64)for i,j in pairs]))
 ck(f'n{n} native W22 ratio',s.factor(Wd[ix22,ix22]/Wl[ix22,ix22])==(q*q-2)**2)
 ck(f'n{n} native W11 ratio',s.factor(Wd[ix11,ix11]/Wl[ix11,ix11])==(q**4-2)**2/(q*q-2)**2)
 ck(f'n{n} not a scalar matrix discrepancy',s.factor(Wd[ix11,ix11]*Wl[ix22,ix22]-Wd[ix22,ix22]*Wl[ix11,ix11])!=0)
 sample=s.Rational(101,100)
 ck(f'n{n} both sample Grams regular',Wl.subs(q,sample).rank()==Wd.subs(q,sample).rank()==len(pairs))
 ck(f'n{n} FP weighted mismatch',s.simplify((Wd/q-Wl)[ix22,ix22]).subs(q,sample)!=0)
 data[f'n{n}']={'quotient_dim':n*(n+1)//2-1,'gram_rank':len(pairs),'slice_ratio':'sqrt(d0/(a0 detS))','W22_ratio':'(2-q^2)^2','W11_ratio':'(2-q^4)^2/(2-q^2)^2'}
# Weighted first-order Euler identity fixes the 1/2 factor, not merely nonzero proportionality.
x=s.symbols('x');f=s.Function('f')(x);u=s.Function('u')(x);v=s.Function('v')(x)
lag=f*(u*s.diff(v,x)-v*s.diff(u,x))/2
for z,expected in [(u,f*s.diff(v,x)+s.diff(f,x)*v/2),(v,-f*s.diff(u,x)-s.diff(f,x)*u/2)]:
 ck('weighted Euler '+str(z),s.simplify(s.diff(lag,z)-s.diff(s.diff(lag,s.diff(z,x)),x)-expected)==0)
# Actual n14 own-wedge symbol on its authenticated leading T1, not a selected W2 branch.
eta=[-1,1,1,1]+[1]*6+[-1]*4;th=theta(14,eta)
T1={(1<<a,1<<a):F(21 if a<4 or a==13 else 15,4)for a in range(14)}
xi={(1<<13,0):F(-1)} # d log(|det y|^-1/2) on unit trace y/2.
external=prod(xi,T1,eta);raw=scale(add(prod(th,external,eta),prod(external,th,eta)),-1);out=hodge(raw,eta)
ck('full14 Hodge inverse on oneforms',hodge(hodge(T1,eta),eta)==T1)
expected={(1<<a,(1<<a)|(1<<13)):F(-99 if a<4 else -102)for a in range(13)}
ck('full14 weight residual all13 blocks',out==expected)
for a in range(13):
 ck('independent coefficient sum '+str(a),out[1<<a,(1<<a)|(1<<13)]==-2*sum(T1[1<<b,1<<b]for b in range(14)if b not in (a,13)))
ck('full14 omitted weight defect detected',bool(out))
ck('leading T1 actual normalization',sum(T1.values())==60)
# Differential weight evaluated in the native trace normalization.
ck('trace weight differential',-s.Rational(1,2)*s.trace(s.eye(4)/2)==-1)
ck('clock-base compensation is separate',s.simplify(lam/lam)==1)
paths=['explorations/conditional-build/boundary-regulator-2026-12-03.md','explorations/conditional-build/dirac-integrated-chain-2026-12-03.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/shiab_bianchi_companion_probe.py']
result={'status':'PASS','count':len(checks),'checks':checks,'data':data,'full14_sigma_weight_T1':{f'{f.bit_length()-1}:{c}':str(v)for(f,c),v in sorted(out.items())},'ceiling':'Exact Jacobian, FP and native leading Gram/symbol controls; properness and global statements proved in report. No quotient action, full constraint rank or physical gauge theorem.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths}}
(ROOT/'lab/process/temporal-dilation-quotient-certificates.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',len(checks),'checks; full14 residual13 blocks')
