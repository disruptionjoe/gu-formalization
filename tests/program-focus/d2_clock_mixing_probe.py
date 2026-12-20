#!/usr/bin/env python3
"""Exact native geometric and leading-action lower terms on the three clock fields."""
from pathlib import Path
from functools import lru_cache
import ast,argparse,json,sys
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul,theta,prod,add,scale
from shiab_bianchi_companion_probe import hodge
ROOT=Path(__file__).resolve().parents[2];eta=(-1,)+(1,)*9+(-1,)*4;n=14;checks=[]
def ck(name,v):assert bool(v),name;checks.append(name)
def simp(x):return s.simplify(x)
def clean(d):return {k:simp(v)for k,v in d.items()if simp(v)!=0}
source=ROOT/'tests/program-focus/d2_normal_prolongation_probe.py';nodes=[x for x in ast.parse(source.read_text()).body if isinstance(x,ast.FunctionDef)and x.name in{'cp','act'}];ns={'s':s,'cmul':cmul,'lru_cache':lru_cache,'n':n,'eta':eta};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(source),'exec'),ns);act=ns['act']
y=s.diag(-1,1,1,1);U=[s.zeros(4)for _ in range(n)];base={0:0,2:1,3:2,4:3}
U[1]=s.eye(4)/s.sqrt(2);U[5]=s.diag(0,1,-1,0)/s.sqrt(2);U[6]=s.diag(0,1,1,-2)/s.sqrt(6)
for a,(i,j)in zip((7,8,9,11,12,13),((1,2),(1,3),(2,3),(0,1),(0,2),(0,3))):U[a][i,j]=U[a][j,i]=1/s.sqrt(2)
U[10]=s.diag(0,1,1,1)*s.sqrt(s.Rational(2,3))
def vg(A,B):return s.trace(y*A*y*B)-s.trace(y*A)*s.trace(y*B)/2
metric=s.Matrix(n,n,lambda a,b:y[base[a],base[b]]if a in base and b in base else vg(U[a],U[b])if a not in base and b not in base else 0)
ck('adapted native metric',metric==s.diag(*eta))
@lru_cache(None)
def dg(a,b,c):
 if a in base:return s.Integer(0)
 if b in base and c in base:return U[a][base[b],base[c]]
 if b in base or c in base:return s.Integer(0)
 A,B,C=U[a],U[b],U[c]
 return simp(-s.trace(y*A*y*B*y*C+y*B*y*A*y*C)+(s.trace(y*A*y*B)*s.trace(y*C)+s.trace(y*B)*s.trace(y*A*y*C))/2)
@lru_cache(None)
def gam(c,a,b):return simp(s.Rational(eta[c],2)*(dg(a,b,c)+dg(b,a,c)-dg(c,a,b)))
Ht=s.Matrix(n,n,lambda a,b:-gam(0,a,b))
def hn(a,b):
 second=0
 if a not in base and b not in base:
  dr=U[a][0,0]*U[b][0,0]
  d2=-(y*U[a]*y*U[b]*y+y*U[b]*y*U[a]*y)[0,0]
  second=s.sqrt(2)*(d2-dr)
 return simp(second-gam(1,a,b))
Hn=s.Matrix(n,n,hn)
ck('clock and normal Hessians symmetric',Ht==Ht.T and Hn==Hn.T)
ck('Koszul metric compatibility',all(simp(dg(a,b,c)-eta[c]*gam(c,a,b)-eta[b]*gam(b,a,c))==0 for a in range(n)for b in range(n)for c in range(n)))
ck('unit normal Hessian normal row zero',Hn[:,1]==s.zeros(n,1))
ck('normal covector from log rho',all(simp(s.sqrt(2)*U[a][0,0])==(1 if a==1 else 0)for a in range(n)))
def blade(i,j,k):
 if len({i,j,k})<3:return 0,0
 co,mask=cmul(1<<i,1<<j,eta);c,mask=cmul(mask,1<<k,eta);return co*c,mask
b0={(0,0):s.Integer(1)};b2={(1,0):s.Integer(1)};b1={(a,(1<<0)|(1<<1)|(1<<a)):s.Integer(1)for a in range(2,n)}
ck('prior principal seed relation',act(1,b0)==scale(b1,-2))
def geo(which):
 out={}
 for a in range(n):
  d={}
  if which in(0,2):
   H=Ht if which==0 else Hn
   d={(b,0):H[a,b]for b in range(n)if H[a,b]}
  else:
   for b in range(n):
    for i in range(n):
     co,mask=blade(i,1,b)
     if co:d[b,mask]=d.get((b,mask),0)-eta[i]*Ht[a,i]*co
     co,mask=blade(0,i,b)
     if co:d[b,mask]=d.get((b,mask),0)+eta[i]*Hn[a,i]*co
  out=add(out,act(a,clean(d)))
 return clean(out)
geom=[geo(j)for j in range(3)]
ck('closed clock scalar derivative zero',geom[0]=={})
ck('closed normal scalar derivative zero',geom[2]=={})
# T1 is the same-owner Einstein tensor: horizontal+trace eigenvalue21/4, shape15/4.
u=s.zeros(n,1);u[1]=-1/s.sqrt(2);u[10]=s.sqrt(s.Rational(3,2));etaM=s.diag(*eta)
Pr=-u*(u.T*etaM);Ph=s.diag(*[1 if a in base else 0 for a in range(n)]);S=s.Rational(15,4)*s.eye(n)+s.Rational(3,2)*(Ph+Pr)
ck('trace unit negative', (u.T*etaM*u)[0]==-1)
ck('leading Einstein projector',Pr**2==Pr and Ph*Pr==s.zeros(n))
ck('leading source norm',-s.trace(S*S)==-s.Rational(2115,8))
T={(1<<a,1<<b):simp(S[b,a])for a in range(n)for b in range(n)if S[b,a]};th=theta(n,eta)
def forms(v):return {(1<<a,M):c for (a,M),c in v.items()}
def vterm(v):
 t=forms(v);mix=add(prod(T,t,eta),prod(t,T,eta))
 raw=add(prod(th,mix,eta),prod(mix,th,eta),scale(prod(prod(t,th,eta),T,eta),-1),scale(prod(prod(T,th,eta),t,eta),-1))
 raised=clean(scale(hodge(raw,eta),-s.Rational(2,3)))
 assert all(f.bit_count()==1 for f,c in raised)
 return {(f.bit_length()-1,M):c for (f,M),c in raised.items()}
V=[vterm(v)for v in(b0,b1,b2)]
def nonlin(t):
 raw=add(prod(th,prod(t,t,eta),eta),prod(prod(t,t,eta),th,eta),scale(prod(prod(t,th,eta),t,eta),-1))
 return clean(scale(hodge(raw,eta),-s.Rational(2,3)))
for j,b in enumerate((b0,b1,b2)):
 # Exact polarization, not numerical finite differences; N is quadratic.
 plus=nonlin(add(T,forms(b)));minus=nonlin(add(T,scale(forms(b),-1)))
 pol=clean(scale(add(plus,scale(minus,-1)),s.Rational(1,2)))
 ck('exact nonlinear polarization '+str(j),pol==forms(V[j]))
ck('central leading interactions vanish',V[0]=={} and V[2]=={})
ck('geometric triple response',geom[1]=={(0,0):-60*s.sqrt(2)})
ck('explicit outside interaction',V[1].get((1,1027))==-11*s.sqrt(3) and (1,1027)not in b1)

ck('hodge inverse on relevant degree',hodge(hodge(forms(b0),eta),eta)==forms(b0))
# Ordered-wedge principal control authenticates compatibility with the sparse producer.
xi={(2,0):1};wedge_t=prod(xi,forms(b0),eta)
raw=add(prod(th,wedge_t,eta),prod(wedge_t,th,eta));raised=scale(hodge(raw,eta),-1)
ck('ordered principal normalization',{(f.bit_length()-1,M):c for (f,M),c in raised.items()}==act(1,b0))
def span(v):
 c0=v.get((0,0),0);c2=v.get((1,0),0);c1=v.get((2,7),0)
 residual=clean(add(v,scale(b0,-c0),scale(b1,-c1),scale(b2,-c2)))
 return [str(c0),str(c1),str(c2)],residual
def ser(v):return [[a,M,str(c)]for (a,M),c in sorted(v.items())]
saved_T=T;T={(1<<a,1<<a):s.Rational(15,4)for a in range(n)};iso=vterm(b1);T=saved_T
ck('isotropic_background_omission_control',span(iso)[1]=={} and span(V[1])[1]!={})
ck('frozen_geometry_omission_control',geom[1]!={})
records=[]
for j in range(3):
 gc,gr=span(geom[j]);vc,vr=span(V[j]);records.append(dict(field='b'+str(j),geometric=ser(geom[j]),geometric_span_coordinates=gc,geometric_outside=ser(gr),V_T1=ser(V[j]),V_span_coordinates=vc,V_outside=ser(vr)))
ck('imaginary lower grades',all(M.bit_count()%4 in(0,3)for v in geom+V for a,M in v))
out=dict(id='d2-clock-mixing-2026-12-20',status='ESTABLISHED',checks=checks,checks_passed=len(checks),records=records,H_clock=[[str(z)for z in row]for row in Ht.tolist()],H_normal=[[str(z)for z in row]for row in Hn.tolist()],T1=ser({(f.bit_length()-1,M):v for (f,M),v in T.items()}),scope='Actual geometric lower actions and leading h V_T1 only. Complete finite-h lower matrix and frequency estimate uncomputed.')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();path=ROOT/'lab/process/d2-clock-mixing-certificates.json'
if a.write:path.write_text(json.dumps(out,indent=2)+'\n')
if a.verify:assert json.loads(path.read_text())==out
print(json.dumps(dict(checks=len(checks),records=[dict(field=x['field'],G_count=len(x['geometric']),G_out=len(x['geometric_outside']),V_count=len(x['V_T1']),V_out=len(x['V_outside']),G_coordinates=x['geometric_span_coordinates'],V_coordinates=x['V_span_coordinates'])for x in records])))
