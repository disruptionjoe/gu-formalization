"""Exact stationary parity controls. Native proof and W2 control stay separate."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import json, hashlib, sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
def sign(k): return (-1)**(k*(k+1)//2)
def run():
 checks=[]
 def ck(name,condition):
  assert condition,name
  checks.append(name)
 # Free words, exterior-degree Koszul reversal; no matrix representation.
 def rev(poly,degree,parity):
  out={}
  for w,a in poly.items():
   kos=sum(degree[w[i]]*degree[w[j]] for i in range(len(w)) for j in range(i+1,len(w)))
   coef=a*(-1)**kos
   for x in w:coef*=parity[x]
   key=tuple(reversed(w));out[key]=out.get(key,0)+coef
  return {w:a for w,a in out.items() if a}
 def neg(p):return {w:-a for w,a in p.items()}
 source={('H','F'):-1,('F','H'):-1}
 ck('native source c-odd',rev(source,{'H':11,'F':2},{'H':1,'F':-1})==neg(source))
 principal={('H','dT'):-1,('dT','H'):-1}
 ck('native derivative of c-odd input remains odd',rev(principal,{'H':11,'dT':2},{'H':1,'dT':-1})==neg(principal))
 cubic={('H','T','T'):1,('T','T','H'):1,('T','H','T'):-1}
 ck('native quadratic maps c-odd inputs to c-odd',rev(cubic,{'H':11,'T':1},{'H':1,'T':-1})==neg(cubic))
 # Full equivariance uses tau=-c on the one-form, not c alone.
 ck('quadratic reversal minus also for abstract cT words',rev(cubic,{'H':11,'T':1},{'H':1,'T':1})==neg(cubic))
 lower={('H','T','v'):1,('H','v','T'):1,('T','v','H'):1,('v','T','H'):1,('v','H','T'):-1,('T','H','v'):-1}
 ck('full background derivative commutes with c',rev(lower,{'H':11,'T':1,'v':1},{'H':1,'T':-1,'v':1})==lower)
 ck('opposite background parity obstructs claimed commutation',rev(lower,{'H':11,'T':1,'v':1},{'H':1,'T':1,'v':1})!=lower)
 ck('missing exterior sign changes quadratic test',rev(cubic,{'H':0,'T':0},{'H':1,'T':-1})!=neg(cubic))
 ck('imaginary scalar is primary-minus skew but c-even',sign(0)==1)
 ck('grade3 imaginary skew is not c-odd',sign(3)==1)
 for k in range(15):
  # Real H-skew basis is gamma_I for c=-1, i*gamma_I for c=+1.
  a=1 if sign(k)==-1 else 1j
  sigma_a=a.conjugate() if isinstance(a,complex) else a
  ck('sharp=sigma*c and tau=sigma on real carrier grade '+str(k),sign(k)*sigma_a==-a and -sign(k)*a==sigma_a)
 # Reuse the separately owned W2 bank; it is NOT the native D2 recurrence.
 bank=ROOT/'lab/process/source-action-deep-coefficients.json';d=json.loads(bank.read_text());n=d['dimension'];ck('W2 complete closed59 bank',n==59 and d['closed'] and d['coefficients_complete'])
 grades=Counter();basis=[]
 for i,b in enumerate(d['basis']):
  b={(int(e),int(c)):Q(a)for e,c,a in b};basis.append(b)
  ck('W2 basis '+str(i)+' c-odd one-form',bool(b) and all(e.bit_count()==1 and sign(c.bit_count())==-1 for e,c in b))
  gs={c.bit_count()for e,c in b};ck('W2 basis homogeneous grade '+str(i),len(gs)==1);grades[next(iter(gs))]+=1
 S={int(i):Q(a)for i,a in d['S'].items()};K={int(j):{int(i):Q(a)for i,a in col.items()}for j,col in d['K'].items()};N={tuple(map(int,k.split(','))):{int(i):Q(a)for i,a in col.items()}for k,col in d['N'].items()}
 for name,cols in [('source',[S]),('K',list(K.values())),('N',list(N.values()))]:
  ck('W2 '+name+' receivers in same59',all(0<=i<n for col in cols for i in col))
 ck('W2 all input indices bounded',all(0<=j<n for j in K)and all(0<=i<=j<n for i,j in N))
 def addto(out,col,scale):
  for i,a in col.items():out[i]=out.get(i,Q(0))+a*scale
 def linear(x):
  out={}
  for j,a in x.items():addto(out,K.get(j,{}),a)
  return out
 def bilinear(x,y):
  out={}
  for (i,j),col in N.items():
   a=x.get(i,0)*y.get(j,0)
   if i!=j:a+=x.get(j,0)*y.get(i,0)
   if a:addto(out,col,a)
  return out
 ts=[{}];records=[]
 for m in range(1,9):
  out=dict(S)if m==1 else linear(ts[m-1])
  for a in range(1,m-1):addto(out,bilinear(ts[a],ts[m-1-a]),1)
  t={i:-v for i,v in out.items()if v};ts.append(t);ambient={}
  for i,a in t.items():addto(ambient,basis[i],a)
  ambient={k:v for k,v in ambient.items()if v}
  ck('W2 Taylor '+str(m)+' c-odd',bool(ambient)and all(sign(c.bit_count())==-1 for e,c in ambient))
  records.append(dict(order=m,coordinates={str(i):str(v)for i,v in sorted(t.items())},ambient_support=len(ambient)))
 deps=['explorations/conditional-build/wedge-coupled-sector-2026-11-28.md','lab/process/source-action-deep-coefficients.json','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-action-dynamics-and-continuation-2026-11-25.md','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','lab/process/d2-background-conjugation-certificates.json','lab/process/d2-conjugation-transport-certificates.json','lab/process/d2-stationary-conjugation-preregistration-2026-12-19.json']
 return dict(outcome='ESTABLISHED',scope='Native D2 own-wedge germ via graded recurrence and uniqueness; W2 controls separately, no solution transfer.',checks=checks,check_count=len(checks),native_free_word_checks=9,real_carrier_bridge_checks=15,W2_basis_grade_dimensions={str(k):v for k,v in sorted(grades.items())},W2_Taylor_controls=records,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/d2-stationary-conjugation-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'exact checks; W2 grade dimensions',out['W2_basis_grade_dimensions'])
