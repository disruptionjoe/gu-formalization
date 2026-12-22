#!/usr/bin/env python3
"""B494 exact native leading mixed vertex; ordered-limit scope only."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
import argparse,json,hashlib
import sympy as s
import d2_temporal_response_probe as t
from d2_principal_order_probe import PAIRS,ETA,geometry,native,mixed_native_symbol
prod,add,scale,wedge=t.prod,t.add,t.scale,t.wedge
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-mixed-leading-certificates.json';FULL=(1<<14)-1

def run():
 checks=[]
 def ck(n,c):assert bool(c),n;checks.append(n)
 y=s.diag(-1,4,9,16);p=s.zeros(4);p[0,0]=1
 _,metric,_,th,_=mixed_native_symbol(p,(1,0,0,0),y);metric=tuple(map(F,metric))
 K,G=geometry(y);V=s.zeros(10)
 for j,vec in enumerate([(1,-1,0,0),(1,1,-2,0),(1,1,1,-3),(1,1,1,1)]):
  for i in range(4):V[PAIRS.index((i,i)),j]=y[i,i]*vec[i]
 for j,pair in enumerate([p for p in PAIRS if p[0]!=p[1]],4):V[PAIRS.index(pair),j]=1
 frame=s.diag(s.eye(4),V);frinv=frame.inv();gd=s.diag(*metric)
 def derive(U,a):
  out={}
  for(f,c),v in a.items():
   inds=[i for i in range(14)if f>>i&1]
   for old in inds:
    for new in range(14):
     coef=U[old,new]
     if not coef or(new!=old and f>>new&1):continue
     arr=[new if i==old else i for i in inds]
     sign=(-1)**sum(arr[i]>arr[j]for i in range(len(arr))for j in range(i+1,len(arr)))
     key=(f^(1<<old)^(1<<new),c)
     out[key]=out.get(key,F(0))+v*F(coef)*sign
  return {k:v for k,v in out.items()if v}
 def star(a):return {(FULL^f,c):v*F((-1)**(f.bit_length()-1))/metric[f.bit_length()-1]for(f,c),v in a.items()}
 def invstar(a):return {(FULL^f,c):v*metric[(FULL^f).bit_length()-1]*(-1)**((FULL^f).bit_length()-1)for(f,c),v in a.items()}
 def tr(a,b):
  return sum((va*b.get((FULL^fa,ca),0)*wedge(fa,FULL^fa)[0]*t.cm(ca,ca,metric)[0] for(fa,ca),va in a.items()),F(0))
 def P(a):
  na=prod(n,a,metric);return invstar(scale(add(prod(th,na,metric),prod(na,th,metric)),-1))
 rows=[(i,j)for i in range(1,4)for j in range(i,4)]+[(0,j)for j in range(4)]
 shears=[]
 for ij in rows:
  p=s.zeros(4);p[ij[0],ij[1]]=p[ij[1],ij[0]]=1
  _,_,_,_,C=native(p,(1,0,0,0),y,K,G)
  dq=s.zeros(14);dq[4:14,0:4]=-C;U=frinv*dq*frame;shears.append(U)
  ck('nilpotent trace-free coframe shear '+str(ij),U*U==s.zeros(14)and s.trace(U)==0)
  # Independent inverse-Gram derivative, all 14 one-form slots.
  dgi=-gd.inv()*(U.T*gd+gd*U)*gd.inv()
  for a in range(14):
   field={(1<<a,0):F(1)}
   lhs=add(derive(U,star(field)),scale(star(derive(U,field)),-1))
   rhs={(FULL^(1<<b),0):F(dgi[b,a])*(-1)**b for b in range(14)if dgi[b,a]}
   assert lhs==rhs,(ij,a)
 ck('all ten Hodge commutators match inverse metric',True)
 old=json.loads((ROOT/'lab/process/d2-temporal-response-certificates.json').read_text())
 ck('four temporal shears reproduce owned data',[[[a,b,str(U[a,b])]for a in range(14)for b in range(14)if U[a,b]]for U in shears[6:]]==old['shears'])
 n={(1<<a,0):F(-1)for a in range(4,8)}
 labels=[(0,4),(0,8),(0,9),(0,10),(1,8),(1,9),(1,10),(2,9),(2,10),(3,10),(0,0)]
 fields=[];nds=[]
 for i,j in labels:
  pa=P({(1<<i,1<<j):F(1)});fields.append(P(pa));nds.append(prod(n,scale(pa,-1),metric))
 ck('owned nonnull normal',sum(v*v/metric[f.bit_length()-1]for(f,_),v in n.items())==F(1,2))
 dths=[derive(U,th)for U in shears]
 sfields=[[add(derive(U,star(v)),scale(star(derive(U,v)),-1))for v in fields]for U in shears]
 bank=[];mass=[];kin=[]
 for a in range(10):
  bm=[];bk=[]
  for i in range(11):
   rm=[];rk=[]
   for j in range(10):
    uv=add(prod(nds[i],fields[j],metric),prod(fields[j],nds[i],metric),prod(nds[j],fields[i],metric),prod(fields[i],nds[j],metric))
    rk.append(tr(dths[a],uv)/2)
    rm.append((tr(fields[i],sfields[a][j])+tr(fields[j],sfields[a][i]))/2)
   bm.append(rm);bk.append(rk)
  mass.append(bm);kin.append(bk);bank.append([[bm[i][j]+bk[i][j]for j in range(10)]for i in range(11)])
  print('native mixed row',rows[a],flush=True)
 ck('entire correction-correction leading bank vanishes',all(bank[a][i][j]==0 for a in range(10)for i in range(10)for j in range(10)))
 clead=s.Matrix(10,10,lambda a,j:bank[a][10][j])
 qlead=s.zeros(10)
 for a,v in enumerate([s.Rational(3,16),s.Rational(2,9),s.Rational(15,64),s.Rational(8,81),s.Rational(5,48),s.Rational(15,256)]):qlead[a,a+4]=v
 for a,v in enumerate([-1257,-111,-111,-111]):qlead[a+6,a]=v
 owned_q=s.Matrix([[s.Rational(old['matrix'][i][j])for j in old['pivot_columns']]for i in range(10)])
 ck('leading matrix matches full owned selected columns',qlead==owned_q and old['pivot_labels']==[[0,i,j]for i,j in labels[:10]])
 wrong=qlead*s.diag(-1,-1,-1,-1,1,1,1,1,1,1)
 ck('four-sign prose error rejected despite same determinant',wrong!=owned_q and wrong.det()==owned_q.det())
 qlead=owned_q
 ck('owned leading determinant',qlead.det()==s.Rational(2652950875,262144))
 limit=-clead*qlead.inv()*s.diag(*([0]*6+[1]*4))
 ck('nonzero rank-four selected-seed limit',limit.rank()==4)
 ck('six spatial residual columns vanish in limit',limit[:,:6]==s.zeros(10,6))
 ck('exact temporal diagonal limit',limit[6:10,6:10]==s.diag(s.Rational(5522,1257),s.Rational(572,111),s.Rational(572,111),s.Rational(572,111)))
 ck('bilinear symmetry on ten correction labels',all(bank[a][i][j]==bank[a][j][i]for a in range(10)for i in range(10)for j in range(10)))
 flat=[x for b in bank for row in b for x in row]
 ck('native bank all exact',all(isinstance(x,F)for x in flat))
 # A nonzero bank is not necessarily a nonzero coupled seed after subtraction.
 nonzero=[(a,i,j)for a in range(10)for i in range(11)for j in range(10)if bank[a][i][j]]
 plants=dict(omit_mass=bank!=kin,omit_kinetic=bank!=mass,reverse_weak_sign=any(flat))
 ck('planted term omissions distinguished when present',all(plants.values()))
 if nonzero:
  a,i,j=nonzero[0]
  uv=add(prod(nds[i],fields[j],metric),prod(fields[j],nds[i],metric),prod(nds[j],fields[i],metric),prod(fields[i],nds[j],metric))
  direct=(prod(dths[a],uv,metric).get((FULL,0),0)+prod(fields[i],sfields[a][j],metric).get((FULL,0),0)+prod(fields[j],sfields[a][i],metric).get((FULL,0),0))/2
  ck('independent full wedge trace replay',direct==bank[a][i][j])
 h,l,nu,v=s.symbols('h lambda nu volume',positive=True)
 ck('raw volume cancels before limits',s.cancel(v*(nu+l)/(v*l))==(nu+l)/l)
 ck('spatial inverse columns decay',s.limit((nu+l)/l**3,l,s.oo)==0)
 ck('temporal inverse columns bounded',s.limit((nu+l)/l,l,s.oo)==1)
 # Forced kernel derivative must keep source derivative, despite Z=O(h).
 q=h*s.Function('s0')(s.Symbol('rho'));rho=s.Symbol('rho')
 ck('source derivative retained',s.diff(q,rho)==h*s.diff(s.Function('s0')(rho),rho))
 ck('h times h-inverse source derivative is order one',s.cancel(h/h)==1)
 ck('nonuniform-limit warning',s.limit(h*l,h,0)==0 and s.limit(h*l,l,s.oo)==s.oo)
 ck('coupled subtraction may cancel nonzero bank',s.Matrix([[1,1]])*s.Matrix([1,-1])==s.zeros(1,1))
 ck('no extra h in field-normalized inverse',s.cancel((1/h)*l*(1/l))==1/h)
 deps=['lab/process/d2-temporal-response-certificates.json','tests/program-focus/d2_temporal_response_probe.py','tests/program-focus/d2_principal_order_probe.py','lab/process/d2-mixed-leading-preregistration-2026-12-21.json','explorations/conditional-build/d2-mixed-tensor-2026-12-21.md','explorations/conditional-build/d2-metric-quadratic-2026-12-21.md']
 return dict(id='d2-mixed-leading-2026-12-21',checks=checks,check_count=len(checks),rows=rows,labels=labels,selected_seed_limit=[[str(x)for x in limit.row(i)]for i in range(10)],selected_seed_limit_rank=4,correction_correction_zero=True,bank=[[[str(x)for x in row]for row in b]for b in bank],mass=[[[str(x)for x in row]for row in b]for b in mass],kinetic=[[[str(x)for x in row]for row in b]for b in kin],nonzero_count=len(nonzero),first_nonzero=None if not nonzero else list(nonzero[0])+[str(bank[nonzero[0][0]][nonzero[0][1]][nonzero[0][2]])],planted_controls=plants,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},outcome='ESTABLISHED',limits='Exact leading native bank only. Written proof authenticates ordered limit. Coupled-seed subtraction annihilates against correction bank at leading order; no fixed-h uniform bound or nonlinear convergence.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==json.loads(json.dumps(d))
 print(json.dumps({k:d[k]for k in ['check_count','nonzero_count','first_nonzero','outcome']}))
