#!/usr/bin/env python3
"""Exact normal-jet/dual controls and native E1920 time-symbol authentication.
The 2x2 fields below are formula controls, never native D2 solutions.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import argparse,hashlib,json
import sympy as s
import ast
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/native-boundary-extension-certificates.json'
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 def zero(m):return all(s.simplify(z)==0 for z in m)
 t,x=s.symbols('t x',real=True)
 A=s.Matrix([[1,t],[0,1]])
 B=s.Matrix([[x,t],[1,0]])
 V=s.Matrix([[0,1],[x,t]])
 C=A*V; Ax=A*B; w=s.exp(t+x)
 L=lambda u:-B*u.diff(x)-V*u
 R=lambda p:-(p*B).diff(x)+p*V
 # Taylor recursion with variable, noncommuting coefficients.
 def jets(op,f):
  out=[f]
  for n in range(3):
   poly=sum((t**k*z for k,z in enumerate(out)),s.zeros(*f.shape))
   out.append(op(poly).diff(t,n).subs(t,0)/s.factorial(n+1))
  return out
 us=jets(L,s.Matrix([1+x,x*x]));ps=jets(R,s.Matrix([[1,x]]))
 u=sum((t**k*z for k,z in enumerate(us)),s.zeros(2,1));p=sum((t**k*z for k,z in enumerate(ps)),s.zeros(1,2))
 for n in range(3):
  ck('column jet residual order '+str(n),zero((u.diff(t)-L(u)).diff(t,n).subs(t,0)))
  ck('dual jet residual order '+str(n),zero((p.diff(t)-R(p)).diff(t,n).subs(t,0)))
 ck('noncommuting coefficient control',not zero(B*V-V*B))
 bar=p*A.inv()/w
 raw=-(w*bar*A).diff(t)-(w*bar*Ax).diff(x)+w*bar*C
 ck('native-grammar dual normalization identity',zero(raw-(-p.diff(t)+R(p))))
 ck('column normalization identity',zero(A.inv()*(A*u.diff(t)+Ax*u.diff(x)+C*u)-(u.diff(t)-L(u))))
 # Product identity holds off shell, so no invalid claim of full polynomial solutions.
 current=(p*u).diff(t)+(p*B*u).diff(x)
 residual=(p.diff(t)-R(p))*u+p*(u.diff(t)-L(u))
 ck('off-shell bilinear divergence identity',zero(current-residual))
 for n in range(3):ck('on-jet current order '+str(n),zero(current.diff(t,n).subs(t,0)))
 wrong= -w*bar.diff(t)*A-w*bar*A.diff(t)-(w*bar*Ax).diff(x)+w*bar*C
 ck('omitted density derivative detected',not zero((wrong-raw).subs(t,0)))
 wrongR=lambda z:-z.diff(x)*B+z*V
 ck('omitted tangential coefficient derivative detected',not zero((wrongR(p)-R(p)).subs(t,0)))
 # Homogeneous zero Cauchy data produce zero jets for every linear coefficient.
 zeros=jets(L,s.zeros(2,1));ck('zero data force zero all tested normal jets',all(zero(z) for z in zeros))
 bad=t*s.Matrix([1,0]);ck('crossing-face values agree at corner',zero(bad.subs(t,0)))
 ck('crossing-face first derivative violates forced zero jet',not zero(bad.diff(t).subs(t,0)-zeros[1].subs(x,0)))
 good=u.subs(x,0)
 for n in range(4):ck('computed crossing-face jet '+str(n),zero(good.diff(t,n).subs(t,0)/s.factorial(n)-us[n].subs(x,0)))
 # Existing native raw time symbol and exact inverse: full 15x128 carrier.
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py'
 tree=ast.parse(src.read_text());ns={'Fraction':Fraction,'Path':Path,'ast':ast,'REPO':ROOT}
 exec(compile(ast.Module(body=[z for z in tree.body if isinstance(z,ast.FunctionDef) and z.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);identity={(j,j):n['qI']for j in range(15)}
 inverse=n['qinv'](identity);raw0=n['qraw'](0)
 ck('native E1920 A0 left inverse',n['qcomp'](inverse,raw0)==identity)
 ck('native E1920 A0 right inverse',n['qcomp'](raw0,inverse)==identity)
 deps=['explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/e2-action-adjoint-2026-12-08.md','explorations/conditional-build/native-onshell-current-2026-11-28.md','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','lab/process/e2-action-adjoint-certificates.json','lab/process/native-boundary-extension-preregistration-2026-12-14.json']
 return {'status':'PASS','outcome':'ESTABLISHED','basis_revision':'c9281032f9645c9a885175a4cd856bfdd4e1b310','checks':len(checks),'check_names':checks,'native_carrier_complex':1920,'normal_jet_order':3,'control_kind':'2x2 variable coefficient formula controls, not native D2 solutions; native A0 inverse checked separately','limits':['Analytic existence and joint trace classification are proved in the owner using the reused CK theorem, not by finite jets.','No full coupled D2 solution, finite uniform collar, Sobolev stability or physical state claimed.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=run()
 if a.write:OUT.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert r==json.loads(OUT.read_text())
 print(json.dumps({k:r[k]for k in ['status','checks','outcome']}))
