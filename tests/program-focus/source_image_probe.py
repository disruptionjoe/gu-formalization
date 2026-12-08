#!/usr/bin/env python3
"""Exact orbit controls for curvature-image nilpotent feedthrough."""
import sys,json,hashlib,argparse,time
from pathlib import Path
from fractions import Fraction as Q
from math import comb
from itertools import product
sys.dont_write_bytecode=True
from printed_equation_jets_symbol_probe import engine,actual,compact
from source_action_deep_algebra import add,scale
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/source-image-certificates.json'
A=[1,12,22,30,36,40,42]+list(range(-1,-13,-1));D=[-1]+[1]*9+[-1]*4

def representatives():
 # Real K95 metric-preserving permutations only; no complex sign transport needed.
 pos=list(range(1,10));neg=list(range(10,14))
 for pair in [(0,1),(0,10),(1,2),(1,10),(10,11)]:
  special=sorted(set(pair)|{0});rp=[i for i in pos if i not in special];rn=[i for i in neg if i not in special]
  pair_count={(0,1):9,(0,10):4,(1,2):36,(1,10):36,(10,11):6}[pair]
  for bits in range(1<<len(special)):
   for np,nn in product(range(len(rp)+1),range(len(rn)+1)):
    blade=sum(1<<i for j,i in enumerate(special) if bits&(1<<j))+sum(1<<i for i in rp[:np]+rn[:nn])
    yield pair,blade,pair_count*comb(len(rp),np)*comb(len(rn),nn)

def output_orbit(key):
 leg,blade=key;i=leg.bit_length()-1;kind=0 if i==0 else(1 if i<10 else -1)
 return (kind,bool(blade&1),bool(blade&leg) if i else False,
         sum(bool(blade&(1<<j))for j in range(1,10)if j!=i),
         sum(bool(blade&(1<<j))for j in range(10,14)if j!=i))
def orbit_size(o):
 kind,zero,own,np,nn=o
 return (1 if kind==0 else(9 if kind==1 else 4))*comb(9-(kind==1),np)*comb(4-(kind==-1),nn)

def build():
 checks=[];rows=[];e=engine(D);T=lambda x:compact(e,x)
 def ck(n,b):assert b,n;checks.append(n)
 def proj(x):
  for a in A:x=add(x,scale(Q(1,4*a),T(T(x))))
  return x
 ser=lambda x:[[*k,str(v)]for k,v in sorted(x.items())]
 ck('orbit coverage all curvature basis columns',sum(w for a,b,w in representatives())==91*2**14)
 image_orbits=set()
 for pair,blade,multiplicity in representatives():
  W={(sum(1<<i for i in pair),blade):Q(1)};F=e.Phi(W);Z=proj(F);NZ=T(Z)
  ck('nilpotent square '+str((pair,blade)),not T(NZ))
  # Independently nested-star versus compact symbol for input and projected source.
  ck('actual symbol '+str((pair,blade)),actual(e,F)==T(F) and actual(e,Z)==NZ)
  ck('monomial feedthrough '+str((pair,blade)),len(NZ)<=1)
  image_orbits.update(output_orbit(k)for k in NZ)
  if NZ:
   # Every noncentral Clifford blade has an explicit commutator preimage.
   j=next(i for i in range(14) if ((blade.bit_count()-bool(blade&(1<<i)))%2)==1)
   cb,q=e.cmul(1<<j,blade)
   uu={(1<<pair[0],1<<j):Q(1)};vv={(1<<pair[1],cb):q/(2*e.d[j])}
   ck('quadratic preimage '+str((pair,blade)),add(e.wedge(uu,vv),e.wedge(vv,uu))==W)
  rows.append({'pair':list(pair),'blade':blade,'multiplicity':multiplicity,'source':ser(F),'projection':ser(Z),'feedthrough':ser(NZ)})
 top=sum(1<<i for i in range(1,14));w={(2,top):Q(1)}
 ck('nonzero planted feedthrough',bool(T(proj(w))))
 fixed=json.loads((ROOT/'lab/process/mass-gap-corrector-certificates.json').read_text())
 F0={(a,b):Q(c)for a,b,c in fixed['zero_frequency_force']}
 ck('prior source cancellation',not T(proj(F0)))
 # Explicit quadratic preimage of the low-grade witness. Not assumed on shell.
 u={(2,4):Q(1)};v={(4,6):Q(-1,2)}
 W=add(e.wedge(u,v),e.wedge(v,u));F=e.Phi(W)
 ck('quadratic commutator preimage',W=={(6,2):Q(1)})
 ck('quadratic source exact',F=={(2,6):Q(-2)})
 ck('quadratic feedthrough exact',T(proj(F))=={(1,4):Q(-4)})
 ck('quadratic source pure nilpotent',proj(F)==F)
 # Reuse both owned on-shell seed modes with exact Gaussian-rational coefficients.
 import sympy as sp
 P=lambda k,x:e.Phi(e.wedge({(1<<j,0):sp.I*a for j,a in k.items()},x))
 kp={0:Q(27,2),4:Q(21,2),5:Q(6)};kr={0:Q(-9),4:Q(-3),5:Q(-6)}
 sp0={(2,4):Q(1),(4,2):Q(1)}
 sm0={(2,1):Q(-3,2),(2,16):Q(1,2),(2,32):Q(2),(1,2):Q(3,2),(16,2):Q(1,2),(32,2):Q(2)}
 mode_results={}
 for name,k,seed in [('p',kp,sp0),('r',kr,sm0)]:
  mode=add(scale(12,seed),scale(-1,P(k,seed)))
  ck('owned seed on shell '+name,not add(scale(12,mode),P(k,mode)))
  cc={key:sp.conjugate(c)for key,c in mode.items()}
  ff=e.Phi(add(e.wedge(mode,cc),e.wedge(cc,mode)))
  mode_results[name]={'source':ser(ff),'projection':ser(proj(ff)),'feedthrough':ser(T(proj(ff)))}
 # A complete basis-level description gives an independent combinatorial rank.
 expected={(1,c)for c in range(1<<14) if ((c>>1).bit_count() in [1,3,5,7,9,11])}
 expected.update((1<<j,(1<<14)-1)for j in range(1,14))
 ck('image dimension independent binomial sum',len(expected)==2*sum(comb(13,k)for k in [1,3,5,7,9,11])+13==8203)
 ck('image orbit description',image_orbits=={output_orbit(k)for k in expected})
 ck('all orbital output counts',sum(orbit_size(o)for o in image_orbits)==len(expected))
 # Residual identity for arbitrary scalar time modulation in the actual r-source line.
 Fr={(a,b):sp.sympify(c)for a,b,c in mode_results['r']['source']};Zr=proj(Fr);Nr=T(Zr)
 ck('r exact derivative receiver',Nr=={(1,17):sp.Integer(3456),(1,33):sp.Integer(13824)})
 t=sp.symbols('t');alpha=t**3
 response=add(scale(alpha/12,Zr),scale(-sp.diff(alpha,t)/144,Nr))
 derivative={k:sp.diff(v,t)for k,v in response.items() if sp.diff(v,t)!=0}
 ck('r nilpotent forced response exact',not add(scale(12,response),T(derivative),scale(-alpha,Zr)))
 deps=['tests/program-focus/mass_gap_corrector_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','lab/process/printed-equation-jets-symbol-certificates.json','lab/process/mass-gap-corrector-certificates.json','lab/process/forced-descriptor-certificates.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'representative_count':len(rows),'covered_basis_columns':91*2**14,'curvature_kernel_dimension':91*2**14-8203,'feedthrough_image_dimension':sum(orbit_size(o)for o in image_orbits),'image_orbits':[list(o)+[orbit_size(o)]for o in sorted(image_orbits)],'owned_on_shell_zero_sources':mode_results,'nonzero_feedthrough_count':sum(bool(r['feedthrough']) for r in rows),'rows':rows,'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},'scope':'Exact real-signature permutation orbit representatives; orbit-completeness and analytic source consequences require written proof.'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();start=time.monotonic();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert d==json.loads(OUT.read_text())
 print(json.dumps({k:d[k]for k in ['status','checks','representative_count','nonzero_feedthrough_count','feedthrough_image_dimension']}));print('seconds',time.monotonic()-start)
