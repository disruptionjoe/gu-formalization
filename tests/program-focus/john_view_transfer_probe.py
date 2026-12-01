#!/usr/bin/env python3
"""Exact announced-connection task transfer; not joint physical state admission."""
from pathlib import Path
from fractions import Fraction as Rat
import argparse,hashlib,json,sys,math,functools
sys.dont_write_bytecode=True
import sympy as s
from joint_record_transfer_probe import fixture
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/john-view-transfer-certificates.json'

def build():
 checks=[]
 def ck(name,b):
  assert b,name
  checks.append(name)
 n=fixture(ROOT);g,I,qm,comp,oa,qs=[n[k]for k in ['qg','qI','qm','qcomp','qoadd','qs']]
 def cs(c,A):return {b:s.simplify(c*t)for b,t in A.items()if s.simplify(c*t)!=0}
 def os(c,A):return {ab:cs(c,v)for ab,v in A.items()if cs(c,v)}
 def clean(A):return os(1,A)
 roots=[s.sqrt(abs(d))for d in n['signs']]
 NN={a:n['qinv'](n['qraw'](a))for a in range(14)}
 FN={a:comp(n['Fop'],NN[a])for a in range(14)}
 def adapter(T):
  native={}
  for(form,blade),v in T.items():
   assert form.bit_count()==1
   a=form.bit_length()-1
   native[a,blade]=s.simplify(v*roots[a]/s.prod(roots[b]for b in range(14)if blade>>b&1))
  return native
 def receiver(T):
  native=adapter(T);out={}
  for a in range(14):
   rho={blade:v for(row,blade),v in native.items()if row==a}
   if rho:out=oa(out,os(-1,comp(FN[a],{(j,j):rho for j in range(15)})))
  return clean(out)
 for a in range(14):ck('orthonormal Clifford adapter '+str(a),qm(cs(1/roots[a],g[a]),cs(1/roots[a],g[a]))=={0:D[a]})
 Z={(16,48):s.sqrt(2)/4}
 ck('old normalized vertex sign and frame',receiver(Z)==os(-1,comp(n['Fop'],n['C45'])))
 O,J=n['O'],n['J'];Oall=dict(n['Fop']);Jall={(0,0):qs(g[0],Rat(1,3))}
 for col,b in enumerate(range(4,14),1):
  Oall.update({(col,j):v for(_,j),v in FN[b].items()})
  for a in range(4,14):
   v=qs(qm(g[a],qm(g[b],g[0])),Rat(1,48))
   if a==b:v=n['qa'](v,qs(g[0],Rat(-n['signs'][a],6)))
   if v:Jall[a,col]=v
 W={(0,0):qs(g[0],Rat(5,3)),(14,0):I}
 W.update({(a,0):qs(g[a],Rat(-1,12))for a in range(4,14)})
 IE={(j,j):I for j in range(15)}
 ck('all normal cover right inverse',comp(Oall,Jall)=={(j,j):I for j in range(11)})
 ck('scalar-correlated all-cover kernel',not comp(Oall,W))
 Aug=dict(Oall);Aug[11,14]=I;Ja=dict(Jall);Ja.update({(a,11):v for(a,_),v in W.items()})
 ck('scalar-augmented rank1536 right inverse',comp(Aug,Ja)=={(j,j):I for j in range(12)})
 K=oa(IE,os(-1,comp(J,O)));Kall=oa(IE,os(-1,comp(Jall,Oall)));Ka=oa(IE,os(-1,comp(Ja,Aug)))
 H={(j,j-1):I for j in [1,2,3]}
 H.update({(0,j-1):qs(qm(g[0],g[j]),-1)for j in [1,2,3]})
 Extract={(j-1,j):I for j in [1,2,3]}
 ck('remaining kernel equals horizontal gamma-traceless384',not comp(Aug,H) and comp(Extract,H)=={(j,j):I for j in range(3)} and Ka==comp(H,Extract))
 ck('all normal connection rows ignore horizontal slots',all(not any(col<4 for(_,col)in FN[a])for a in range(4,14)))
 e=engine(D);seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
 def P(f,T):return e.Phi(e.wedge({(1<<i,0):s.I*v for i,v in f.items()if v},T))
 def mode(f):return add(scale(12,seed),scale(-1,P(f,seed)))
 a,b,r=s.symbols('a b r',real=True)
 for h in [6,-6]:
  f={0:a-b*r,1:a+b*r,2:b-a*r,10:b+a*r,4:h};T=mode(f)
  ck('all John modes free '+str(h),not add(scale(12,T),P(f,T)))
  ck('all John modes only form legs6and7 '+str(h),set(form for(form,blade)in T)=={64,128})
 f={0:1,1:1,4:6};T=mode(f);Treal={k:s.re(v)for k,v in T.items()if s.re(v)}
 rr=receiver(Treal);A=clean(comp(rr,W))
 ck('all normal leading defect exactly42gamma067',A=={(0,0):{193:s.Integer(42)}})
 ck('leading defect invertible square7056',qm(A[0,0],A[0,0])=={0:s.Integer(7056)})
 ck('small two-view cover also fails',bool(clean(comp(rr,K))))
 ck('augmented cover leading decoder',not clean(comp(receiver(T),Ka)) and clean(comp(comp(receiver(T),Ja),Aug))==receiver(T))
 # Actual first quadratic corrections of three declared John pairs.
 partners=[{0:1,1:-1,2:1,10:1,4:6},{0:-1,1:1,2:1,10:1,4:6},{0:1,1:-1,2:-1,10:-1,4:6}]
 sigma1=s.Matrix([[0,1],[1,0]]);sigma2=s.Matrix([[0,-s.I],[s.I,0]]);sigma3=s.diag(1,-1);ii=s.eye(2)
 gh=[s.I*s.kronecker_product(sigma3,ii),s.kronecker_product(sigma1,sigma1),s.kronecker_product(sigma1,sigma2),s.kronecker_product(sigma1,sigma3)]
 for i in range(4):
  for j in range(4):ck('horizontal faithful Clifford control '+str((i,j)),gh[i]*gh[j]+gh[j]*gh[i]==(2*D[i]*s.eye(4)if i==j else s.zeros(4)))
 def rep(cl):
  out=s.zeros(4)
  for blade,c in cl.items():
   assert blade<16
   mat=s.eye(4)
   for j in range(4):
    if blade>>j&1:mat=mat*gh[j]
   out+=c*mat
  return out
 ck('horizontal Clifford image spans Mat4',s.Matrix.hstack(*(rep({b:1}).reshape(16,1)for b in range(16))).rank()==16)
 rows=[];records=[];x=s.Symbol('x')
 for i,gf in enumerate(partners):
  U=mode(gf);v={j:f.get(j,0)+gf.get(j,0)for j in set(f)|set(gf)};q=sum(D[j]*v[j]**2 for j in v)
  for label,z in [('first',f),('second',gf)]:
   spatial=sum(D[j]*v*v for j,v in z.items()if j)
   ck('strict all19 CW input '+str(i)+label,sum(D[j]*v*v for j,v in z.items())==36 and all(spatial+36/s.Integer(A)>0 for A in FACTORS))
  ck('actual second mode free '+str(i),not add(scale(12,U),P(gf,U)))
  ck('output full scalarizer nonzero '+str(i),all(144+4*A*q!=0 for A in FACTORS))
  N=add(e.Phi(e.wedge(T,U)),e.Phi(e.wedge(U,T)));m=x*(x*x-48*q)*(x*x+4*q);hh=s.div(m-m.subs(x,-12),x+12,x)[0];vs=[N]
  for _ in range(4):vs.append(P(v,vs[-1]))
  U1={}
  for j in range(5):U1=add(U1,scale(hh.expand().coeff(x,j)/m.subs(x,-12),vs[j]))
  ck('native full correction residual '+str(i),not add(add(scale(12,U1),P(v,U1)),N))
  real={k:s.re(z)for k,z in U1.items()if s.re(z)};Rop=receiver(real);defect=clean(comp(Rop,H));values=[s.Rational(c)for cl in defect.values()for c in cl.values()]
  den=s.ilcm(*(v.q for v in values));num=functools.reduce(math.gcd,[abs(int(v*den))for v in values]);factor=s.Rational(num,den);normal=os(1/factor,defect)
  rows.append(s.Matrix.hstack(*(rep(normal.get((0,j),{}))for j in range(3))))
  if i==0:
   expected={3:s.Rational(47600,1507),6:-s.Rational(23800,1507)}
   ck('single response invertible horizontal witness',defect[0,0]==expected and qm(expected,expected)=={0:3*s.Rational(23800,1507)**2})
   # A task-specific128-coordinate message is sufficient and necessary.
   invblock=cs(1/(3*s.Rational(23800,1507)**2),expected);W1=comp(H,{(0,0):invblock})
   ck('targeted missing-message right inverse',not comp(Aug,W1) and clean(comp(Rop,W1))=={(0,0):I})
  serial=lambda A:[[int(a),int(b),[[int(m),str(c)]for m,c in sorted(cl.items())]]for(a,b),cl in sorted(A.items())]
  records.append({'partner':{str(j):str(z)for j,z in sorted(gf.items())},'output_Q':str(q),'real_defect_factor':str(factor),'normalized_horizontal_defect':serial(normal)})
 stack=s.Matrix.vstack(*rows);det=s.factor(stack.det())
 ck('three tasks separate every discarded horizontal coordinate',det!=0 and stack.rank()==12)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'ranks_complex':{'carrier':1920,'all_normal_record':1408,'with_scalar':1536,'remaining_kernel':384,'single_quadratic_defect':128,'single_task_augmentation':1664,'three_task_refinement_minimum':1920},'leading_defect':'42 gamma0 gamma6 gamma7; square7056','quadratic_tasks':records,'normalized_12_by12_det':str(det),'scope':'Known coefficient interventions and linear exact summary refinements on full fermion carrier; no joint CW state domain, physical observer, positivity or dynamical gluing claim.',
 'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in ['tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/joint_record_transfer_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/cw_fermion_admission_probe.py','tests/program-focus/source_action_deep_algebra.py','lab/process/john-packet-deformation-certificates.json']}}

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks'],'normalized_det':d['normalized_12_by12_det'],'ranks':d['ranks_complex']}))
