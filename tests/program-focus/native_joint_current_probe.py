#!/usr/bin/env python3
"""Exact held-normal-frame current/domain discriminator, not full gauge breaking."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse,itertools
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/native-joint-current-certificates.json'
def matrix(cs):
 keys=sorted(set((a,b,m)for z in cs for(a,b),d in z.items()for m in d))
 return s.Matrix([[z.get((a,b),{}).get(m,0)for z in cs]for a,b,m in keys]),keys

def rank_certificate(cs,expected):
 A,keys=matrix(cs);_,piv=A.T.rref();assert len(piv)==expected
 _,col=A.rref();minor=A.extract(piv,col);det=minor.det(method='domain-ge');assert det!=0
 return {'shape':list(A.shape),'rank':expected,'independent_rows':[list(keys[i])for i in piv], 'independent_columns':list(col),'minor_determinant':str(det)}

def run():
 n,ops,M,J,H,X,N=fixture();comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];qm,g,I=n['qm'],n['qg'],n['qI'];S=n['signs'];checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 def comm(a,b):return add(comp(a,b),scale(comp(b,a),-1))
 pairs=list(itertools.combinations(range(4,14),2));lower=[];first=[];spin=[];Rs=[]
 for a,b in pairs:
  q=n['qs'](qm(g[a],g[b]),F(1,2));Q={(j,j):q for j in range(15)}
  R=add(Q,{(a,b):n['qs'](I,S[a]),(b,a):n['qs'](I,-S[b])});Rs.append(R)
  # Covector representation selected by Gamma R=Q Gamma, not sign guessed.
  Gamma={(0,j):n['qs'](g[j],F(1,S[j]))for j in range(4,14)}
  ck('normal gamma contraction equivariance '+str((a,b)),comp(Gamma,R)==comp({(0,0):q},Gamma))
  ck('tensor base principals commute '+str((a,b)),all(not comm(R,N[j])for j in [1,2,3]))
  ck('initial graph invariant '+str((a,b)),not comp(comp(X,R),J))
  spin.append(comm(Q,N[1]));lower.append(comm(R,ops['L']));first.append(comp(comp(X,lower[-1]),J))
 zero=[i for i,c in enumerate(first)if not c];keep=[4,5,6,7,8,9,13]
 ck('first kernel coordinate candidates', [pairs[i]for i in zero]==list(itertools.combinations(keep,2)))
 second=[comp(comp(X,comm(lower[i],ops['L'])),J)for i in zero]
 ranks={}
 for label,cs,expected in [('spin_only_principal',spin,45),('tensor_lower',lower,45),('graph_first',first,24),('graph_second_on_first_kernel',second,21)]:
  ranks[label]=rank_certificate(cs,expected);ck('exact minor rank '+label,True)
 ck('first kernel exhaustive',len(zero)+ranks['graph_first']['rank']==45)
 ck('R410 first full block',first[pairs.index((4,10))][0,0]=={16:F(11,72)})
 expected={4141:F(1,288),2081:F(-5,144),2077:F(1,288),4113:F(5,144)}
 ck('R45 second full block',second[0][0,0]==expected)
 IE={(j,j):I for j in range(15)}
 ck('identity commutes all held coefficients',not comm(IE,ops['L'])and all(not comm(IE,v)for v in N.values()))
 vertices,_=john_vertices(n,N)
 ck('identity commutes actual John coefficients',all(not comm(IE,v)for v in vertices.values()))
 # Bounded finite coefficients: covariance with the data varied is a survivor.
 for i,R in enumerate(Rs):
  ck('simultaneous coefficient conjugation cancels variation '+str(pairs[i]),not add(lower[i],comm(ops['L'],R)))
 # Calibrated exact 2x2 graph and Ward controls.
 t,eps=s.symbols('t eps',real=True);G=s.Matrix([[0,0],[1,0]]);U=s.eye(2)+t*G;Q=s.diag(1,-1);j=s.Matrix([1,0]);x=s.Matrix([[0,1]]);m=s.Matrix([[1,0]])
 l=U*j;du=Q*U-U*Q;dp=m*du*j;dl=du*j-l*dp
 ck('moving graph covariance with transformed coefficients',s.simplify(dl-(Q*l-l*(m*Q*l)))==s.zeros(2,1))
 ck('fixed data graph loses Q',x*U.inv()*Q*U*j==s.Matrix([-2*t]))
 p=s.Matrix([[s.exp(-t),s.exp(t)]]);u=s.Matrix([s.exp(t),s.exp(-t)])
 ck('conserved independent bilinear',s.simplify((p*u)[0])==2)
 ck('growing states coexist with bilinear conservation',s.diff(u[0],t)==u[0])
 a=s.Matrix([[0,1],[2,0]]);b=s.Matrix([[3,4],[5,6]]);row=s.Matrix([[2,3]]);col=s.Matrix([7,11]);
 ck('Ward coefficient product rule',(-row*b*a*col+row*a*b*col)[0]==(row*(a*b-b*a)*col)[0])
 # Section evaluation: a passive coordinated variation cancels, not an active motion theorem.
 xx,yy,eta=s.symbols('x y eta',real=True);phi=xx+yy**2;section=xx**2
 ck('section derivative includes vertical jet',s.diff(phi.subs(yy,section+eps*eta),eps).subs(eps,0)==2*eta*section)
 ck('coordinated scalar pullback variation cancels',s.simplify((s.diff(phi.subs(yy,section+eps*eta),eps)-eta*s.diff(phi,yy).subs(yy,section+eps*eta)).subs(eps,0))==0)
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'pairs':[list(p)for p in pairs],'ranks':ranks,'first_kernel_pairs':[list(pairs[i])for i in zero],'R410_first_00':{'16':'11/72'},'R45_second_00':{str(k):str(v)for k,v in expected.items()},'scope':'K95 held completed zero-interaction lower geometry; constant normal Spin(6,4) tensor-frame actions. Not full moving geometry/gauge symmetry, physical current or source Ward identity.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks'],'ranks':{k:v['rank']for k,v in d['ranks'].items()}}))
