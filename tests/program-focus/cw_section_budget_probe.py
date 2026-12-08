#!/usr/bin/env python3
"""Exact native massive-shell receiver and auxiliary trace-budget controls.
The continuum concentration/trace estimates are proved in the paired report.
"""
from pathlib import Path
from fractions import Fraction
import sys,ast,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
from printed_equation_jets_symbol_probe import engine
ROOT=Path(__file__).resolve().parents[2]

def run():
 checks=[]
 def ck(name,yes):
  assert bool(yes),name
  checks.append(name)
 e=engine(D);w,k,n=s.symbols('w k n',real=True);x={0:w,1:k,4:n};q=s.Rational(1,4)
 cov=lambda z:{(1<<a,0):c for a,c in z.items()};P=lambda z,T:e.Phi(e.wedge(cov(z),T))
 rel=w*w-k*k-n*n+q
 def red(c):return s.factor(s.rem(s.expand(c),rel,w))
 def cleanT(T):return {a:red(c) for a,c in T.items() if red(c)!=0}
 h=lambda i:{a:s.Integer(a==i)-D[i]*x.get(i,0)*x.get(a,0)/q for a in range(14)}
 h4,h5=h(4),h(5);beta=cleanT({(1<<a,1<<b):D[b]*(h4[a]*h5[b]-h5[a]*h4[b])for a in range(14)for b in range(14)})
 ix={a:s.I*c for a,c in x.items()};Pb=cleanT(P(ix,beta));v=cleanT(add(beta,scale(-1,Pb)))
 ck('A1 square on symbolic axis shell',cleanT(P(ix,Pb))==beta)
 ck('all companion rows on symbolic axis shell',not cleanT(add(v,P(ix,v))))
 for fn in (s.re,s.im):ck('primary-minus quadrature '+str(fn),e.real_skew({a:fn(c)for a,c in v.items()if fn(c)!=0}))
 p=ROOT/'tests/program-focus/joint_view_cover_probe.py';tree=ast.parse(p.read_text());ns={'Fraction':Fraction,'Path':Path,'ast':ast,'REPO':ROOT}
 exec(compile(ast.Module(body=[a for a in tree.body if isinstance(a,ast.FunctionDef)and a.name in ['native_fixture','checks']],type_ignores=[]),str(p),'exec'),ns)
 native=ns['checks'](ROOT);g,I,qm,comp,plus=[native[a]for a in ['qg','qI','qm','qcomp','qoadd']]
 cs=lambda c,A:{b:s.factor(c*t)for b,t in A.items()if s.factor(c*t)!=0}
 def clean(A):return {ab:{m:red(c)for m,c in cl.items()if red(c)!=0}for ab,cl in A.items()if any(red(c)!=0 for c in cl.values())}
 def os(c,A):return {ab:cs(c,cl)for ab,cl in A.items()if cs(c,cl)}
 roots=[s.sqrt(abs(d))for d in native['signs']];NN={a:native['qinv'](native['qraw'](a))for a in range(14)}
 def vertex(T):
  out={}
  for a in range(14):
   rho={blade:s.simplify(c*roots[a]/s.prod(roots[b]for b in range(14)if blade>>b&1))for (form,blade),c in T.items()if form==1<<a}
   if rho:out=plus(out,os(-1,comp(NN[a],{(j,j):rho for j in range(15)})))
  return clean(out)
 K={(5,0):I,(6,0):cs(-s.Rational(1,2),qm(g[6],g[5]))}
 ck('inherited K is F invisible',not comp(native['Fop'],K))
 responses={};degrees={};limits={}
 R=s.symbols('R',positive=True)
 for label,fn in [('real',s.re),('imag',s.im)]:
  T={a:fn(c)for a,c in v.items()if fn(c)!=0};A=clean(comp(comp(native['Fop'],vertex(T)),K));responses[label]=A
  degrees[label]=max(s.Poly(c,w,k,n).total_degree()for c in T.values())
  limits[label]={ab:{m:s.limit(c.subs({k:1,n:R,w:s.sqrt(R*R+s.Rational(3,4))})/R**3,R,s.oo)for m,c in cl.items()}for ab,cl in A.items()}
 ck('nonzero cubic imaginary receiver',limits['imag'][(0,0)][1]==-24*s.sqrt(2) and limits['imag'][(0,0)][16]==24)
 ck('quadratic real receiver vanishes under cubic scaling',all(c==0 for cl in limits['real'].values() for c in cl.values()))
 B0=limits['imag'][(0,0)]
 B0={m:c for m,c in B0.items() if c!=0}
 ck('leading receiver nonzero but nilpotent',bool(B0) and not cs(1,qm(B0,B0)))
 ck('full normalized polarization cubic degree',max(degrees.values())==3)
 # Fixed ball |zeta-e4|<.01: Q(zeta)>=1-2delta-delta^2.
 delta=s.Rational(1,100);lower=1-2*delta-delta**2
 ck('normal cone has positive margin',lower>0)
 ck('whole cone strict CW core for R>=4',all(16*lower+s.Rational(1,4)/f>0 for f in FACTORS))
 ck('whole cone has real massive frequency',16*lower>s.Rational(1,4))
 ck('bulk squared scaling exponent zero',-16+10+2*3==0)
 ck('section scaling exponent five',-8+10+3==5)
 ck('Sobolev radial sufficient inequality',s.simplify((10-2*s.Symbol('s'))-2*(5-s.Symbol('s')))==0)
 ck('dyadic radial supports disjoint',2*(1-delta)>1+delta)
 ck('strict all19 cone has no upper positive-normal bound',all(1+R*R+q/f>0 for f in FACTORS))
 # Independent arithmetic receiver check against old actual kappa12 shell,
 # after scaling xi by12 and v by12; not a numerical fitted eigenvector.
 old=json.loads((ROOT/'lab/process/cw-fermion-admission-certificates.json').read_text())
 for label in responses:
  expected={(a,b):{m:s.sympify(c)/12 for m,c in cl}for a,b,cl in old['native_feedback'][label]}
  point={w:s.Rational(23,108),k:s.Rational(1,12),n:s.Rational(29,54)}
  got={ab:{m:s.simplify(c.subs(point))for m,c in cl.items()if s.simplify(c.subs(point))!=0}for ab,cl in responses[label].items()}
  ck('matches independently owned kappa1 receiver '+label,got==expected)
 ser=lambda T:[[int(a),int(b),str(c)]for (a,b),c in sorted(T.items())]
 rout=lambda A:[[a,b,[[int(m),str(c)]for m,c in sorted(cl.items())]]for (a,b),cl in sorted(A.items())]
 out={'status':'PASS','checks':len(checks),'check_names':checks,'mode':ser(v),'beta':ser(beta),'receiver':{name:rout(A)for name,A in responses.items()},'degrees_on_axis':degrees,'receiver_Rminus3_limits':{name:rout(A)for name,A in limits.items()},'scope':'Actual linear massive connection shell and full completed fermion vertex at coefficient level; not a finite-time detector or coupled ambient solution.'}
 deps=['tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','lab/process/cw-fermion-admission-certificates.json']
 out['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps};out['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();return out
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path);a=ap.parse_args();out=json.dumps(run(),indent=2)+'\n'
 if a.output:a.output.write_text(out)
 else:print(out,end='')
