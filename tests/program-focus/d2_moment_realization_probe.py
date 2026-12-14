#!/usr/bin/env python3
"""Exact inherited certificate checks and finite moment countercontrols.
The smooth-domain existence theorem remains reviewed prose, not a finite test.
Run with the repository CAS environment: --write or --verify.
"""
from pathlib import Path
import argparse, hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-moment-realization-certificates.json'
def run():
 checks=[]
 def ck(name,value):
  assert value,name
  checks.append(name)
 source='lab/process/d2-matrix-cone-certificates.json'
 c=json.loads((ROOT/source).read_text())
 ck('inherited probe hash',hashlib.sha256((ROOT/'tests/program-focus/d2_matrix_cone_probe.py').read_bytes()).hexdigest()==c['probe_sha256'])
 for p,h in c['dependencies'].items():ck('inherited dependency '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
 mats=[s.Matrix(x)for x in c['B_matrices']];gens=[s.Matrix(x)for x in c['Lie_generators']]
 columns=[]
 for path in c['Lie_span_paths']:
  M=mats[path[0]]
  for j in path[1:]:M=gens[j].T*M+M*gens[j]
  columns.append(s.Matrix([M[i,j]for i in range(6)for j in range(i,6)]))
 determinant=s.Matrix.hstack(*columns).det()
 ck('inherited full orbit span determinant',determinant==s.Rational(c['Lie_span_determinant']) and determinant!=0)
 weights=list(map(s.Rational,c['positive_balance_weights']))
 ck('positive orbit weights',all(v>0 for v in weights))
 avs=s.Matrix(c['rotation_average_alpha_beta'])
 ck('exact two-channel orbit balance',(s.Matrix([weights])*avs)==s.zeros(1,2))
 ck('finite rotation sample is not full span',c['span_rank']==13 and len(columns)==21)
 # Exact nonlinear two-component control on U=R: f(x)=(x,x^2-1).
 # Every nonzero functional changes sign: a quadratic with positive/negative
 # leading term has the opposite sign at zero; a nonzero linear term changes sign.
 x,b,e=s.symbols('x b e',real=True)
 centers=[-2,0,2];a=[s.Integer(1),b,s.Integer(1)]
 moments=[s.expand(sum(s.integrate(fun,(x,y-e*w,y+e*w))for y,w in zip(centers,a)))for fun in [x,x*x-1]]
 F=s.expand(moments[1]/(2*e))
 ck('odd moment exact zero',moments[0]==0)
 ck('scaled even moment',s.expand(F-(6-b+e**2*(2+b**3)/3))==0)
 ck('positive point balance',F.subs({e:0,b:6})==0)
 ck('independent point columns',s.Matrix([[-2,0],[3,-1]]).det()!=0)
 ck('IFT weight derivative',s.diff(F,b).subs({e:0,b:6})==-1)
 ck('point balance is not domain balance',s.expand(F.subs(b,6))==s.Rational(218,3)*e**2)
 p=F.subs(e,s.Rational(1,100));lo=s.Integer(6);hi=s.Rational(601,100)
 ck('finite radius opposite endpoint signs',p.subs(b,lo)>0 and p.subs(b,hi)<0)
 ck('finite radius unique root in rational interval',s.Poly(p,b).count_roots(lo,hi)==1)
 ck('finite intervals disjoint',hi/100+s.Rational(1,100)<2)
 ck('finite derivative nonzero on interval',hi**2/s.Integer(10000)<1)
 ck('scalar cancellation need not cancel vector',s.integrate(x,(x,-1,1))==0 and s.integrate(1,(x,-1,1))==2)
 ck('one-sided component blocks vector cancellation',s.integrate(x*x+1,(x,-1,1))>0)
 ck('leading zero does not imply finite parameter zero',s.Poly(e**3,e).coeff_monomial(e)==0 and (e**3).subs(e,s.Rational(1,12))!=0)
 deps=[source,'explorations/conditional-build/d2-matrix-cone-2026-12-13.md','explorations/conditional-build/d2-fibre-moment-2026-12-13.md','lab/process/d2-moment-realization-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'basis_commit':'3983f62006d460c9dde7e162b2598402e7180361','native_span_determinant':str(determinant),'control':{'map':['x','x^2-1'],'centers':centers,'radii':'epsilon*(1,b,1)','normalized_moment':str(F),'epsilon':'1/100','unique_b_interval':['6','601/100']},'limits':['Finite controls and inherited exact certificate authentication only.','Convex separation, smooth integration and IFT theorem are reviewed prose.','No native centers or radii computed or adopted; fixed-clock leading coefficient only.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==z,'certificate mismatch'
 print(json.dumps({k:z[k]for k in ['status','checks','control']}))
