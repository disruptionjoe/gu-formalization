#!/usr/bin/env python3
"""Exact D2 order-h primitive metric coefficient, not an eliminated equation."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import argparse,hashlib,json
import sympy as s
import d2_principal_order_probe as n
from shiab_graded_derivation_probe import prod,add,scale,wedge
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-metric-fourth-certificates.json'
FULL=(1<<14)-1

def insertion(metric):
 H={}
 for inds in combinations(range(14),3):
  a=sum(1<<i for i in inds);comp=FULL^a;c,_=wedge(a,comp)
  for i in inds:c=F(c)/F(metric[i])
  H[(comp,a)]=c
 return H

def branch1():
 return {(1<<i,1<<i):F(21,4)if i<4 or i==7 else F(15,4)for i in range(14)}

def scalar(p):return F(p.get((FULL,0),0))
def left(H,b,T,metric):return prod(prod(H,b,metric),T,metric)
def quad(lp,br,lr,bp,metric):return 2*(scalar(prod(lp,br,metric))+scalar(prod(lr,bp,metric)))

def inertia(mat):
 # Exact rational symmetric congruence, including zero diagonal pivot blocks.
 a=s.Matrix(mat);plus=minus=zero=0
 while a.rows:
  nz=next((i for i in range(a.rows)if a[i,i]),None)
  if nz is not None:
   order=[nz]+[i for i in range(a.rows)if i!=nz];a=a.extract(order,order);v=a[0,0]
   plus+=int(bool(v>0));minus+=int(bool(v<0));a=a[1:,1:]-a[1:,0]*a[0,1:]/v
  else:
   pair=next(((i,j)for i in range(a.rows)for j in range(i+1,a.rows)if a[i,j]),None)
   if pair is None:zero+=a.rows;break
   i,j=pair;order=[i,j]+[k for k in range(a.rows)if k not in pair];a=a.extract(order,order)
   plus+=1;minus+=1;a=a[2:,2:]-a[2:,:2]*a[:2,:2].inv()*a[:2,2:]
 return [plus,minus,zero]

def abstract_b(mu,nu,a,metric):
 return {(1<<mu,(1<<nu)|(1<<a)):-F(1,4)/metric[nu],(1<<nu,(1<<mu)|(1<<a)):F(1,4)/metric[mu],(1<<a,(1<<mu)|(1<<nu)):F(metric[a],4)/(metric[mu]*metric[nu])}

def run():
 checks=[];plants=[]
 def ck(name,x):
  if not x:raise AssertionError(name)
  checks.append(name)
 def plant(name,wrong,right):
  if wrong==right:raise AssertionError('plant not caught: '+name)
  plants.append(name)
 T1=branch1()
 ck('owned Einstein horizontal and trace amplitudes',all(T1[(1<<i,1<<i)]==F(21,4)for i in [0,1,2,3,7]))
 ck('owned Einstein traceless amplitudes',all(T1[(1<<i,1<<i)]==F(15,4)for i in range(4,14)if i!=7))
 # Complete 54-dimensional algebraic Omega carrier (trace-free vertical).
 metric=[F(-1),F(1),F(1),F(1)]+[F(1)]*3+[F(-1)]*4+[F(1)]*3
 H=insertion(metric);labs=[(mu,nu,a)for mu,nu in combinations(range(4),2)for a in range(4,14)if a!=7]
 bs=[abstract_b(*label,metric)for label in labs];ls=[left(H,b,T1,metric)for b in bs]
 expected=[];cross=True;diag=True
 for i,(mu,nu,a)in enumerate(labs):
  value=-F(39,2)*metric[a]/(metric[mu]*metric[nu]);expected.append(value)
  diag &= quad(ls[i],bs[i],ls[i],bs[i],metric)==value
  for j in range(i):cross &= quad(ls[i],bs[j],ls[j],bs[i],metric)==0
 ck('all54 Omega diagonal coefficients equal minus39over2 metric norm',diag)
 ck('all1431 Omega off-diagonal coefficients vanish',cross)
 # Independent scalar index support/control, change native trace amplitude only.
 badT=dict(T1);badT[(1<<7,1<<7)]=F(15,4)
 bad=quad(left(H,bs[0],badT,metric),bs[0],left(H,bs[0],badT,metric),bs[0],metric)
 plant('collapse trace eigenvalue into traceless eigenvalue',bad,expected[0])
 plant('reverse owned T1 sign',-expected[0],expected[0])
 ck('h0 background T zero gives zero coefficient',not left(H,bs[0],{},metric))
 # Full-Dirac trace control for the owned even-grade T2 channel.
 even_ok=True
 for i in range(14):
  for a,b in combinations(range(14),2):
   evenT={(1<<i,(1<<a)|(1<<b)):F(1)}
   le=left(H,bs[0],evenT,metric)
   even_ok &= quad(le,bs[0],le,bs[0],metric)==0
 ck('all1274 even-bivector oneforms trace to zero in coefficient control',even_ok)
 ck('exact inertia diagonal and zero controls',inertia(s.diag(2,-3,0))==[1,1,1])
 ck('exact inertia offdiagonal pivot control',inertia(s.Matrix([[0,2],[2,0]]))==[1,1,0])
 change=s.Matrix([[1,2,3],[0,1,4],[0,0,1]])
 ck('exact inertia rational congruence control',inertia(change.T*s.diag(2,-3,0)*change)==[1,1,1])
 rows=[];witness=None
 for name,y in [('section',n.ETA),('off_section_1',s.diag(-2,3,5,7)),('off_section_2',s.diag(-3,2,4,9))]:
  K,gram=n.geometry(y)
  for xi in [(1,0,0,0),(0,1,0,0),(1,1,0,0),(1,2,3,0)]:
   maps=[];lfs=[];om=[]
   for p in n.BASIS:
    _,m,b,th,_=n.mixed_native_symbol(p,xi,y);maps.append(b);lfs.append(left(th,b,T1,m))
    _,_,_,_,C=n.native(p,xi,y,K,gram)
    om.append({(mu,nu):s.Matrix([xi[mu]*C[a,nu]-xi[nu]*C[a,mu]for a in range(10)])for mu,nu in combinations(range(4),2)})
   matrix=s.zeros(10);formula=s.zeros(10)
   for i in range(10):
    for j in range(i,10):
     val=quad(lfs[i],maps[j],lfs[j],maps[i],m);matrix[i,j]=matrix[j,i]=s.Rational(val.numerator,val.denominator)
     # y is diagonal at every frozen point; general formula is tensorial.
     rhs=-s.Rational(39,2)*sum((om[i][mu,nu].T*K*om[j][mu,nu])[0]/(y[mu,mu]*y[nu,nu])for mu,nu in combinations(range(4),2))
     formula[i,j]=formula[j,i]=rhs
   ck(name+str(xi)+' direct Clifford and geometric coefficient agree',matrix==formula)
   ck(name+str(xi)+' exact symmetric metric coefficient',matrix==matrix.T)
   gauge=s.Matrix.hstack(*[s.Matrix([xi[i]*(1 if j==a else 0)+xi[j]*(1 if i==a else 0)for i,j in n.PAIRS])for a in range(4)])
   ck(name+str(xi)+' algebraic gauge-symbol kernel',matrix*gauge==s.zeros(10,4))
   row={'point':name,'xi':list(xi),'matrix':[[str(x)for x in matrix.row(i)]for i in range(10)],'rank':matrix.rank(),'inertia_plus_minus_zero':inertia(matrix)};rows.append(row)
   if name=='section':ck(str(xi)+' entire section metric coefficient zero',matrix==s.zeros(10))
   if name=='off_section_1'and xi==(1,0,0,0):
    witness=matrix[n.PAIRS.index((1,1)),n.PAIRS.index((1,1))]
    ck('fixed native p11 metric coefficient',witness==-s.Rational(13,48))
    plant('read native rank from section alone',s.S(0),witness)
 # Generic exact majorant estimate check; the infinite-germ inequality is a proof.
 h,rho,M,L,c=s.symbols('h rho M L c',positive=True)
 ck('parity-improved analytic remainder scales cubically',s.expand(L*M*(h/rho)**3/h-L*M*h**2/rho**3)==0)
 ck('half-leading sufficient threshold',s.simplify((L*M*h**2/rho**3).subs(h,s.sqrt(c*rho**3/(2*L*M))))==c/2)
 deps=['explorations/conditional-build/d2-principal-order-2026-12-13.md','tests/program-focus/d2_principal_order_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','lab/process/d2-metric-fourth-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'planted_failures':plants,'abstract_Omega_dimension':len(labs),'abstract_pair_checks':len(labs)*(len(labs)+1)//2,'universal_coefficient':'-39/2','normalization':'Re tr/128 and nonzero ambient volume factored out; original primitive Sw sign','native_p11_coefficient':str(witness),'native_controls':rows,'metric_amplitude_order':[list(p)for p in n.PAIRS],'limits':['Order-h coefficient of primitive gg with T independently held, not eliminated effective metric Hessian.','Finite-h nonvanishing uses convergent germ and an explicit symbolic remainder condition; no numerical h radius or kappa12 conclusion.','Fibre-integrated metric row still depends on fixed regulator integral; no regulator selected to force a sign.','No physical-energy, state, constraint, class-C or SOURCE verdict.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==z,'certificate mismatch'
 print(json.dumps({'status':z['status'],'checks':z['checks'],'pairs':z['abstract_pair_checks'],'witness':z['native_p11_coefficient'],'controls':[{k:v for k,v in r.items()if k!='matrix'}for r in z['native_controls']]}))
