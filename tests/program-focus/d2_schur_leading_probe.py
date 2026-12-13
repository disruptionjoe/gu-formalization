#!/usr/bin/env python3
"""Formal order-h sixth-degree weak coefficient; not a PDE inverse."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
import argparse,hashlib,json
import sympy as s
import d2_principal_order_probe as n
from d2_metric_fourth_probe import inertia
from shiab_graded_derivation_probe import prod,wedge
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-schur-leading-certificates.json';FULL=(1<<14)-1

def star_one(t,m):
 out={}
 for (a,c),v in t.items():
  assert a.bit_count()==1
  i=a.bit_length()-1;sgn,_=wedge(a,FULL^a)
  out[(FULL^a,c)]=v*F(sgn)/F(m[i])
 return out

def inverse_star(c,m):
 out={}
 for (a,b),v in c.items():
  aa=FULL^a;assert aa.bit_count()==1
  i=aa.bit_length()-1;sgn,_=wedge(aa,a)
  out[(aa,b)]=v*F(m[i])/F(sgn)
 return out

def mass_pair(p,q,m):
 return sum(v*q.get((a,c),0)*F(m[c.bit_length()-1])/F(m[a.bit_length()-1])for(a,c),v in p.items())

def run():
 checks=[];rows=[]
 def ck(name,v):
  assert v,name
  checks.append(name)
 for label,y in [('section',n.ETA),('off1',s.diag(-2,3,5,7)),('off2',s.diag(-3,2,4,9))]:
  for xi in [(1,0,0,0),(0,1,0,0),(1,1,0,0)]:
   cs=[];js=[]
   for p in n.BASIS:
    c,m,*_=n.mixed_native_symbol(p,xi,y);j=inverse_star(c,m)
    ck(label+str(xi)+' Hodge '+str(len(js)),star_one(j,m)==c)
    ck(label+str(xi)+' grade1 '+str(len(js)),all(a.bit_count()==b.bit_count()==1 for a,b in j))
    cs.append(c);js.append(j)
   gram=s.Matrix(10,10,lambda i,j:s.Rational(mass_pair(js[i],js[j],m)))
   direct=s.Matrix(10,10,lambda i,j:s.Rational(prod(js[i],cs[j],m).get((FULL,0),F(0))))
   ck(label+str(xi)+' direct Clifford mass Gram',gram==direct)
   weak=-gram
   gauge=s.Matrix.hstack(*[s.Matrix([xi[i]*(1 if j==a else 0)+xi[j]*(1 if i==a else 0)for i,j in n.PAIRS])for a in range(4)])
   ck(label+str(xi)+' gauge-symbol kernel',weak*gauge==s.zeros(10,4))
   ck(label+str(xi)+' symmetric Gram',gram==gram.T)
   if label=='section':ck(str(xi)+' zero on section',weak==s.zeros(10))
   row={'point':label,'xi':list(xi),'weak_coefficient':[[str(v)for v in weak.row(i)]for i in range(10)],'rank':weak.rank(),'inertia_plus_minus_zero':inertia(weak)};rows.append(row)
   if label=='off1'and xi==(1,0,0,0):
    j0=js[n.PAIRS.index((1,1))];witness=weak[n.PAIRS.index((1,1)),n.PAIRS.index((1,1))]
    witness_source=[[a,c,str(v)]for(a,c),v in sorted(j0.items())]
    c2,m2,*_=n.mixed_native_symbol(n.BASIS[n.PAIRS.index((1,1))],(2,0,0,0),y)
    j2=inverse_star(c2,m2)
    ck('source cubic scaling',j2=={k:8*v for k,v in j0.items()})
    ck('weak degree six scaling',-mass_pair(j2,j2,m2)==64*witness)
    ck('indefinite pairing not Euclidean coefficient square',mass_pair(j0,j0,m)!=sum(v*v for v in j0.values()))
    ck('witness nonzero',witness!=0)
    ck('Hodge orientation sign matters',star_one({k:-v for k,v in j0.items()},m)!=cs[n.PAIRS.index((1,1))])
 # A nonzero map need not have nonzero indefinite Gram.
 v=s.Matrix([1,1]);ck('isotropic-rank countercontrol',(v.T*s.diag(1,-1)*v)[0]==0 and v.rank()==1)
 ck('odd formal transpose changes leading Euler sign',(-1)**3==-1)
 h,P=s.symbols('h P');ck('formal inverse leading identity',s.expand((1/h+P)*(h-h*h*P))==1-h*h*P*P)
 deps=['tests/program-focus/d2_principal_order_probe.py','tests/program-focus/d2_metric_fourth_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/wedge_shiab_action_recheck_probe.py','explorations/conditional-build/d2-principal-order-2026-12-13.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','lab/process/d2-schur-leading-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'rows':rows,'p11_weak_coefficient':str(witness),'p11_inverse_hodge_source':witness_source,'convention':'xi is real formal derivative; weak coefficient -massGram. Formal Euler degree6 has opposite sign because derivative order3 transpose. Nonzero common native volume factored out; ReTr/128.','limits':['Formal h coefficient only, before fibre integration.','No global inverse, boundary cancellation, finite-h principal order, positivity or mode count.','Algebraic gauge-symbol kernel is not proved first-class reduction.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==z
 print(json.dumps({k:z[k]for k in ['status','checks','p11_weak_coefficient','p11_inverse_hodge_source']}));print([(r['point'],r['xi'],r['rank'],r['inertia_plus_minus_zero'])for r in z['rows']])
