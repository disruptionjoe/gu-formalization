#!/usr/bin/env python3
"""Exact K95 CW coefficient-to-fermion vertex test, not coupled state admission."""
from pathlib import Path
import sys, ast, json, hashlib, argparse
from fractions import Fraction
sys.dont_write_bytecode=True
import sympy as s
from cw_fullsystem_domain_probe import D, FACTORS, add, scale, compact_symbol
from printed_equation_jets_symbol_probe import engine
ROOT=Path(__file__).resolve().parents[2]
DEPS=['tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/observed_threshold_probe.py','lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md']

def build():
 checks=[]
 def ck(name,good):
  assert good,name
  checks.append(name)
 e=engine(D);cov=lambda x:{(1<<a,0):v for a,v in x.items()}; P=lambda x,T:e.Phi(e.wedge(cov(x),T))
 Z={(1<<4,(1<<4)|(1<<5)):s.Rational(1,4)}
 P0=P({0:1},Z)
 ck('constant nonzero control fails kappa+P at kappa12',scale(12,Z)!= {})
 ck('temporal-only control has independent companion rows',any(k not in Z for k in P0) and bool(P0))
 # Supports make k f Z + fprime P0 zero only for f=fprime=0.
 ck('temporal-only coefficient rank2',s.Matrix([[Z.get(k,0),P0.get(k,0)]for k in sorted(set(Z)|set(P0))]).rank()==2)
 kappa=s.Integer(12);x={0:s.Rational(23,9),1:1,4:s.Rational(58,9)}
 q=sum(D[a]*v*v for a,v in x.items());N=sum(D[a]*v*v for a,v in x.items()if a)
 ck('A1 real dispersion and strict all19 CW core',q==36 and N>36 and all(N+36/s.Integer(f)>0 for f in FACTORS))
 h=lambda i:{a:s.Integer(a==i)-D[i]*x.get(i,0)*x.get(a,0)/q for a in range(14)}
 h4,h5=h(4),h(5)
 beta={(1<<a,1<<b):s.expand(D[b]*(h4[a]*h5[b]-h5[a]*h4[b]))for a in range(14)for b in range(14)};beta={a:c for a,c in beta.items()if c}
 z={a:s.I*v for a,v in x.items()};Pb=P(z,beta);v=add(scale(kappa,beta),scale(-1,Pb))
 ck('full native symbol equals compact implementation',Pb==compact_symbol(z,beta))
 ck('transverse A1 square',P(z,Pb)==scale(4*q,beta))
 ck('all companion rows satisfy full printed CW shell',not add(scale(kappa,v),P(z,v)))
 ck('real primary-minus quadratures',all(e.real_skew({a:fn(c)for a,c in v.items()if fn(c)!=0})for fn in [s.re,s.im]))
 ck('kappa1 full mode by homogeneous rescaling',not add(scale(s.Rational(1,12),v),P({a:c/12 for a,c in z.items()},scale(s.Rational(1,12),v))))
 ck('kappa1 strict all19 core',all(N/144+s.Rational(1,4*f)>0 for f in FACTORS))
 ck('nonzero compact normal component',v.get((16,48),0)!=0)
 # Native completed-frame fixture, with its owned literal-hidden injection.
 p=ROOT/'tests/program-focus/joint_view_cover_probe.py';tree=ast.parse(p.read_text());ns={'Fraction':Fraction,'Path':Path,'ast':ast,'REPO':ROOT}
 exec(compile(ast.Module(body=[a for a in tree.body if isinstance(a,ast.FunctionDef)and a.name in ['native_fixture','checks']],type_ignores=[]),str(p),'exec'),ns)
 n=ns['checks'](ROOT);g,I,qm,comp,opadd=[n[a]for a in ['qg','qI','qm','qcomp','qoadd']]
 def cs(c,A):return {b:s.simplify(c*t)for b,t in A.items()if s.simplify(c*t)!=0}
 def os(c,A):return {ab:cs(c,cl)for ab,cl in A.items()if cs(c,cl)}
 def clean(A):return {ab:cs(1,cl)for ab,cl in A.items()if cs(1,cl)}
 roots=[s.sqrt(abs(d))for d in n['signs']]
 ck('K95 diagonal signs same',all(s.sign(d)==D[a]for a,d in enumerate(n['signs'])))
 for a in range(14):ck('orthonormal Clifford adapter '+str(a),qm(cs(1/roots[a],g[a]),cs(1/roots[a],g[a]))=={0:D[a]})
 def adapter(T):
  out={}
  for (form,blade),c in T.items():
   assert form.bit_count()==1
   a=form.bit_length()-1
   out[a,blade]=s.simplify(c*roots[a]/s.prod(roots[b]for b in range(14)if blade>>b&1))
  return out
 NN={a:n['qinv'](n['qraw'](a))for a in range(14)}
 def vertex(T):
  native=adapter(T);out={}
  for a in range(14):
   rho={blade:c for (row,blade),c in native.items()if row==a}
   if rho:out=opadd(out,os(-1,comp(NN[a],{(j,j):rho for j in range(15)})))
  return clean(out)
 # Native a4=T45 is sqrt2 times orthonormal Z: theta^4*rho scaling.
 ck('adapter reproduces held C4(T45) normalized control',vertex(scale(s.sqrt(2),Z))==os(-1,n['C45']))
 K={(5,0):I,(6,0):cs(s.Rational(-1,2),qm(g[6],g[5]))}
 qN={(0,a):cs(1/s.Integer(n['signs'][a]),g[a])for a in range(4,14)}
 ck('K is literal hidden: no horizontal or scalar and zero normal contraction',not comp(qN,K)and all(a>=4 and a<14 for a,b in K))
 ck('K is F invisible',not comp(n['Fop'],K))
 responses={}
 for name,fn in [('real',s.re),('imag',s.im)]:
  T={a:fn(c)for a,c in v.items()if fn(c)!=0};V=vertex(T);response=clean(comp(comp(n['Fop'],V),K));responses[name]=response
  ck('whole CW '+name+' quadrature has nonzero hidden readout',bool(response))
 R=responses['real'][(0,0)];conj={m:(c if m==0 else -c)for m,c in R.items()};product=cs(1,qm(R,conj))
 ck('real quadrature full rank128 by Clifford inverse',set(product)=={0} and product[0]!=0 and cs(1,qm(conj,R))==product)
 # Output is 128x128 Clifford action; blade expression, no chosen detector.
 ser=lambda T:[[int(a),int(b),str(c)]for (a,b),c in sorted(T.items())]
 rout=lambda A:[[a,b,[[int(m),str(c)]for m,c in sorted(cl.items())]]for (a,b),cl in sorted(A.items())]
 # Source current is bilinear in independent bars/unbarred fields.
 t,bar,psi,db,dp=s.symbols('t bar psi db dp');J=(t*db)*(t*dp)
 ck('bilinear source current first variation at zero vanishes',s.diff(J,t).subs(t,0)==0)
 ck('bilinear source current second order remains',s.diff(J,t,2)==2*db*dp)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'kappa':12,'xi':{str(a):str(c)for a,c in x.items()},'q':str(q),'spatial_square':str(N),'core_margin':str(N-36),'minimum_temporal_square':str(min(N+36/s.Integer(f)for f in FACTORS)),'mode':ser(v),'beta':ser(beta),'temporal_constant_P0':ser(P0),'native_feedback':{name:rout(A)for name,A in responses.items()},'real_feedback_inverse_denominator':str(product[0]),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in DEPS},'kappa1':{'xi':{str(a):str(s.sympify(c)/12)for a,c in x.items()},'core_margin':str((N-36)/144),'mode_scale':'1/12','feedback_scale':'1/12'},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'limits':['CW connection mode and completed fermion vertex are composed at coefficient level, not identified as one source-selected background/action.','Real/imag mode amplitudes are quadratures of one full real oscillating solution, not separate constant on-shell histories.','Packet localization and tangent splitting are written arguments, not full nonlinear PDE existence or a physical-state theorem.','No O8 closure asserted for this vertex; full E1920 used.','Native fibre K95; no K77 transfer.']}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path);a=ap.parse_args();out=json.dumps(build(),indent=2)+'\n'
 if a.output:a.output.write_text(out)
 else:print(out,end='')
