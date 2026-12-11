#!/usr/bin/env python3
"""Exact seed-pair arithmetic; no physical energy or new admission rule."""
import json, math, argparse, hashlib
from pathlib import Path
from fractions import Fraction as F
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/resonance-arithmetic-certificates.json'
D=s.diag(*([-1]+[1]*9+[-1]*4))
def vec(d):return s.Matrix([s.Rational(d.get(i,0)) for i in range(14)])
def sign(a,b,d):
 if not b:return (a>0)-(a<0)
 if not a:return (b>0)-(b<0)
 if a*b>0:return (a>0)-(a<0)
 z=a*a-b*b*d
 return ((a>0)-(a<0))*((z>0)-(z<0))
def pell(d):
 # sqrt(d) convergents; first norm+1 solution is fundamental for Z[sqrt(d)].
 a0=math.isqrt(d);m=0;q=1;a=a0;p0,p1=0,1;r0,r1=1,0;trace=[]
 while True:
  p=a*p1+p0;r=a*r1+r0;trace.append([a,p,r,p*p-d*r*r])
  if p*p-d*r*r==1:return p,r,trace
  p0,p1=p1,p;r0,r1=r1,r;m=q*a-m;q=(d-m*m)//q;a=(a0+m)//q
  assert len(trace)<1000

def fundamental(d):
 # Small direct proof, or conductor congruence in Z[sqrt(d0)] when d divisible4.
 if d==5:return 3,1,{'method':'u<1 empty; 3^2-5=4'}
 if d%4:
  for u in range(1,10000):
   t=math.isqrt(4+d*u*u)
   if t*t-d*u*u==4:return t,u,{'method':'all smaller positive u checked','u_bound':u}
  raise ValueError('unowned large nonsquare conductor case')
 k=math.isqrt(d//4);d0=d//4
 # extract square factor exactly
 k=1
 for j in range(1,math.isqrt(d0)+1):
  if d0%(j*j)==0:k=j
 d0//=k*k
 x,y,tr=pell(d0);xx,yy=1,0;mods=[]
 for power in range(1,10000):
  xx,yy=xx*x+d0*yy*y,xx*y+yy*x;mods.append(yy%k)
  if yy%k==0:return 2*xx,yy//k,dict(method='fundamental Z[sqrt(d0)] unit, first conductor multiple',d0=d0,conductor=k,base_unit=[x,y],continued_fraction=tr,power=power,residues=mods)
 raise ValueError('conductor cap')
def reps(a,b,c,m,t,u):
 d=b*b-4*a*c;K=4*a*m
 if not K:return [[0,0]]
 if d<0:
  if K<0:return []
  bound=math.isqrt(K//(-d));out=[]
 else:
  bound=math.isqrt(abs(K)*t//d)+1;out=[]
 for y in range(-bound,bound+1):
  z=d*y*y+K
  if z<0:continue
  x0=math.isqrt(z)
  if x0*x0!=z:continue
  for x in sorted(set([x0,-x0])):
   if (x-b*y)%(2*a):continue
   n=(x-b*y)//(2*a)
   if d<0:
    if (n,y)<(-n,-y):continue
   else:
    if sign(x,y,d)<=0:continue
    # 2z^2 - |K|(t-u sqrtD) >=0; 2z^2-|K|(t+u sqrtD)<0
    A=2*(x*x+d*y*y)-abs(K)*t
    if sign(A,4*x*y+abs(K)*u,d)<0 or sign(A,4*x*y-abs(K)*u,d)>=0:continue
   assert a*n*n+b*n*y+c*y*y==m
   out.append([n,y])
 return sorted(out)
def run():
 p={0:1,1:1,4:6}
 pairs=[('fibonacci',{0:F(27,2),4:F(21,2),5:6},{0:-9,4:-3,5:-6}),('trace3',{0:2,1:4,10:3},{0:-2,1:-4,10:3}),('trace3_boost',{0:F(26,3),1:F(28,3),10:3},{0:F(-26,3),1:F(-28,3),10:3}),('trace4',{0:9,1:10,10:4},{0:-9,1:-10,10:4}),('john1',p,{0:1,1:-1,2:1,10:1,4:6}),('john2',p,{0:-1,1:1,2:1,10:1,4:6}),('john3',p,{0:1,1:-1,2:-1,10:-1,4:6}),('john_rank1',p,{k:-v for k,v in p.items()})]
 shells=sorted(set(F(-36,a) for a in [1,12,22,30,36,40,42]+list(range(-1,-13,-1))))
 results={}
 for name,p,q in pairs:
  V=vec(p).row_join(vec(q));G=V.T*D*V
  item={'vectors':[[str(v)for v in V[:,i]]for i in range(2)],'gram':[[str(v)for v in row]for row in G.tolist()],'rank':G.rank(),'clock':[str(V[0,i])for i in range(2)]}
  if G.rank()==1:
   assert G==s.Matrix([[36,-36],[-36,36]])
   item.update(classification='rank one; q=36(n-l)^2; resonant n-l=+-1',automorph='not Pell; label kernel span(1,1)',CW='omega=n-l, r2=37(n-l)^2; resonant labels admitted')
   results[name]=item;continue
  coeff=[F(G[0,0]),2*F(G[0,1]),F(G[1,1])];den=math.lcm(*(x.denominator for x in coeff));ints=[int(x*den)for x in coeff];g=math.gcd(*ints);a,b,c=[x//g for x in ints];scale=F(g,den)
  # positive a convention, native signed scale retained
  if a<0:a,b,c,scale=-a,-b,-c,-scale
  disc=b*b-4*a*c
  if disc>0:t,u,proof=fundamental(disc);T=s.Matrix([[(t-b*u)//2,-c*u],[a*u,(t+b*u)//2]])
  else:t,u,proof=2,0,{'method':'D<-4 implies proper group +-I'};T=-s.eye(2)
  assert T.det()==1 and T.T*G*T==G
  S=s.eye(14)+V*(T-s.eye(2))*G.inv()*V.T*D
  assert S.T*D*S==D and S*V==V*T and S.det()==1
  ms=sorted({v/scale for v in shells if (v/scale).denominator==1});orbits={str(m):reps(a,b,c,int(m),t,u)for m in ms}
  item.update(form=[a,b,c],native_scale=str(scale),discriminant=disc,automorph=[list(map(int,row))for row in T.tolist()],unit=[t,u],fundamental_proof=proof,eigenvalue=float((t+u*s.sqrt(disc))/2)if disc>0 else -1,orbits_mod_pm_T=orbits,orbit_count=sum(map(len,orbits.values())),ambient_isometry=True,CW='For v=+-T^j representative: (clock dot v)^2+native_scale*shell>36; apply pointwise, not boost-invariant.')
  results[name]=item
 assert results['trace4']['unit'][1]==191603685
 assert results['trace3']['gram']==results['trace3_boost']['gram']
 assert results['trace3']['orbits_mod_pm_T']==results['trace3_boost']['orbits_mod_pm_T']
 assert results['john1']['discriminant']<0 and results['john2']['discriminant']==37
 B=s.Matrix([[0,1],[-1,3]]);G=s.Matrix([[3,-35],[-35,3]]);assert B.T*G*B!=G
 # Independent finite-box orbit membership: reduce numerically only to scout j, then exact integer membership.
 for name,it in results.items():
  if it['rank']!=2:continue
  a,b,c=it['form'];T=s.Matrix(it['automorph']);rr=it['orbits_mod_pm_T'];powers=[T**j for j in range(-12,13)]
  for n in range(-12,13):
   for l in range(-12,13):
    m=str(a*n*n+b*n*l+c*l*l)
    if m not in rr:continue
    v=s.Matrix([n,l]);assert any(v==sgn*P*s.Matrix(w)for w in rr[m]for P in powers for sgn in [-1,1]),(name,n,l)
 # Surd comparator controls include near-cancellation and exact zero.
 assert sign(170,-39,19)==1 and sign(-170,39,19)==-1 and sign(0,0,19)==0
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md','explorations/conditional-build/music-geometry-probes-2026-12-03.md','explorations/conditional-build/music-geometry-reassessment-2026-12-04.md']
 return dict(status='PASS',pairs=results,native_shells=list(map(str,shells)),controls='exact Gram/determinant/ambient extension; minimal-unit proof; surd signs; finite-box membership cross-check; Fibonacci-on-trace rejection',dependencies={x:hashlib.sha256((ROOT/x).read_bytes()).hexdigest()for x in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({k:{x:v.get(x)for x in ['form','discriminant','unit','orbit_count','eigenvalue']}for k,v in d['pairs'].items()},indent=2))
