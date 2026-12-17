#!/usr/bin/env python3
"""Offline arithmetic audit of a literature comparator, not verification of its physics."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import argparse, hashlib, json, subprocess, sys
ROOT=Path(__file__).resolve().parents[2]
def solve_rational(matrix, rhs):
 """Exact elimination independent of the series-response formula."""
 n=len(rhs)
 a=[[F(x) for x in row]+[F(y)] for row,y in zip(matrix,rhs)]
 for j in range(n):
  pivot=next(i for i in range(j,n) if a[i][j])
  a[j],a[pivot]=a[pivot],a[j]
  d=a[j][j];a[j]=[x/d for x in a[j]]
  for i in range(n):
   if i!=j:
    d=a[i][j];a[i]=[x-d*y for x,y in zip(a[i],a[j])]
 return [row[-1] for row in a]

def path_response(resistances):
 """Declared comparator: c_e=1/R_e, endpoint voltages1,0; not source dynamics."""
 assert resistances and all(x>0 for x in resistances)
 n=len(resistances)+1
 lap=[[F(0) for _ in range(n)] for _ in range(n)]
 for i,resistance in enumerate(resistances):
  c=1/F(resistance)
  lap[i][i]+=c;lap[i+1][i+1]+=c
  lap[i][i+1]-=c;lap[i+1][i]-=c
 interior=solve_rational([row[1:-1] for row in lap[1:-1]],[-row[0] for row in lap[1:-1]])
 voltage=[F(1)]+interior+[F(0)]
 source=[sum(a*b for a,b in zip(row,voltage)) for row in lap]
 power=sum((voltage[i]-voltage[i+1])**2/F(x) for i,x in enumerate(resistances))
 unit_current_voltage=[v/source[0] for v in voltage]
 return dict(current=source[0],source=source,voltage=voltage,power=power,unit_current_drop=unit_current_voltage[0]-unit_current_voltage[-1])

def run():
 checks=[]
 def ck(n,x):
  assert x,n
  checks.append(n)
 A,B=3**2-1,2**2-1
 same_even=A*(A+1)//2+B*(B+1)//2
 same_odd=A*(A-1)//2+B*(B-1)//2
 mixed=4*A*B
 counts={1:same_odd+mixed//2,2:mixed//2,3:same_even,6:B}
 ck('sector counts from exchange dimensions',counts=={1:79,2:48,3:42,6:3})
 ck('product and total record counts',A*A+B*B+mixed==169 and sum(counts.values())==172)
 N=(3**2-1)*(2**2-1)*(3*2)**4
 ck('register dimension under declared rule',N==31104)
 scale=10**50
 bounds={k:(F(isqrt(k*scale*scale),scale),F(isqrt(k*scale*scale)+1,scale)) for k in counts}
 for k,(lo,hi) in bounds.items():ck('square-root enclosure '+str(k),lo*lo<=k<hi*hi)
 lower=sum(counts[k]*bounds[k][0] for k in counts)
 upper=sum(counts[k]*bounds[k][1] for k in counts)
 ilo,ihi=N/upper,N/lower
 ck('inverse decimal enclosure',F('137.03599918956615502918374402086679956640868467')<ilo<ihi<F('137.03599918956615502918374402086679956640868468'))
 ck('CODATA within one reported standard uncertainty',F('137.035999177')<ilo and ihi<F('137.035999198'))
 ck('occupation mean differs from nonempty probability',F(1,2**2-1)==F(1,3) and F(1,2**2)==F(1,4))
 ck('finite sum at zero has172 records',sum(counts.values())==172)
 # Alternative squared weighting is an explicit changed definition, not an admissible rival inferred from the axiom.
 born=F(N,sum(k*v for k,v in counts.items()))
 ck('amplitude versus squared-weight changes result',F(97)<born<F(98))
 # Compendium section156 supplied register formula; no continuum or source-to-physics map assumed.
 step=2304
 relative=lambda k: F(N,N+step*(k-1))
 ck('mixed-chain one-link normalization',relative(1)==1)
 ck('mixed-chain source adjacent ratios',[relative(k+1)/relative(k) for k in range(1,4)]==[F(27,29),F(29,31),F(31,33)])
 ck('mixed-chain offset identity',all(relative(k)==F(27,2*k+25) for k in range(1,13)))
 ck('mixed-chain not one-link-normalized inverse separation',relative(2)!=F(1,2))
 ck('tail coefficient differs from one-link value',F(N,step)==F(27,2) and F(N,step)!=1)
 ck('equal-register control restores inverse separation',all(F(step,step+step*(k-1))==F(1,k) for k in range(1,13)))
 # Section132 second displayed reading minus the original, in Q(sqrt2,sqrt3).
 ward_other={1:158,2:96,3:82,6:3}
 ward_difference={k:ward_other[k]-counts[k] for k in counts}
 ck('Ward record-level displayed reading differs positively',ward_difference=={1:79,2:48,3:40,6:0})
 # Standard finite-network comparator, with supplied weights, drive and readout.
 network_cases=[]
 for kind in ['pure','mixed']:
  for k in range(1,13):
   resistances=[2304]*k
   if kind=='mixed':resistances[0]=31104
   z=path_response(resistances);total=sum(resistances)
   ck('exact '+kind+' Dirichlet and current response '+str(k),
      z['source']==[F(1,total)]+[F(0)]*(k-1)+[-F(1,total)]
      and z['power']==z['current'] and z['unit_current_drop']==total
      and z['current']==1/F(total))
   network_cases.append({'kind':kind,'edges':k,'current_at_unit_voltage':str(z['current']),'voltage_at_unit_current':str(z['unit_current_drop'])})
 ck('unweighted mixed-chain control changes normalized response',path_response([1,1])['current']/path_response([1])['current']==F(1,2)!=F(27,29))
 z=path_response([31104,2304,2304]);scaled=path_response([62208,4608,4608])
 ck('weight scaling preserves profile but changes terminal response',scaled['voltage']==z['voltage'] and scaled['current']==z['current']/2 and scaled['unit_current_drop']==2*z['unit_current_drop'])
 ck('series reversal preserves response',path_response([2304,2304,31104])['current']==z['current'])
 # Provenance controls: the supplied weighted path differs from unit-edge L=D-A.
 uniform=path_response([1,1]);weighted=path_response([31104,2304])
 ck('two-edge interior potentials distinguish operator laws',uniform['voltage'][1]==F(1,2) and weighted['voltage'][1]==F(2,29))
 ck('global edge scale cannot change interior potential',path_response([2304,2304])['voltage']==uniform['voltage']!=weighted['voltage'])
 # Identity resolvent trace n/(z-1): normalized residue is1 for any label dimension.
 for n in [1,319,101761]:
  ck('identity pole normalized residue '+str(n),all((z-1)*(F(n)/(z-1))/n==1 for z in [F(3,2),F(5,4),F(17,16)]))
 ck('spectral-to-momentum scaling changes residue',all(q2/(b*q2)==1/b for b in [F(1),F(2),F(3)] for q2 in [F(1,10),F(1,100)]) and F(1)!=F(1,2))
 with localcontext() as ctx:
  ctx.prec=55
  inv=Decimal(N)/sum(Decimal(counts[k])*Decimal(k).sqrt() for k in counts)
  sigma=(inv-Decimal('137.035999177'))/Decimal('.000000021')
  ppb=(inv/Decimal('137.035999177')-1)*10**9
 return {'scope':'Published comparator arithmetic under declared definitions only','checks':checks,'check_count':len(checks),'counts':{str(k):v for k,v in counts.items()},'denominator':N,'inverse_lower':str(ilo),'inverse_upper':str(ihi),'inverse_decimal':str(inv),'sigma_from_CODATA2022':str(sigma),'relative_gap_ppb':str(ppb),'squared_weight_alternative_inverse':str(born),'conductance_cases':network_cases,'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');ap.add_argument('--source-script');a=ap.parse_args();r=run()
 if a.verify:
  e=json.loads((ROOT/'lab/process/chain-alpha-audit-evidence.json').read_text());assert e['arithmetic']==r
 if a.source_script:
  e=json.loads((ROOT/'lab/process/chain-alpha-audit-evidence.json').read_text());p=Path(a.source_script);assert hashlib.sha256(p.read_bytes()).hexdigest()==e['source_files']['enumerate_records.py']['sha256'];out=subprocess.check_output([sys.executable,str(p)],text=True);assert 'products 169, records 172' in out and '(79 + 48 sqrt2 + 42 sqrt3 + 3 sqrt6) / 31104' in out
 print(json.dumps(r,indent=2))
