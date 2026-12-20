#!/usr/bin/env python3
"""Minimal exact row closures on the owned native mixed principal module.
No assertion of lower-coefficient invariance or differential-order closure.
"""
import argparse, hashlib, json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
source=ROOT/'lab/process/d2-mixed-factor-certificates.json'
c=json.loads(source.read_text()); checks=[]
def ck(name, condition):
    assert bool(condition), name
    checks.append(name)
def matrix(key):return s.Matrix(c[key])
def ser(m):return [[str(x) for x in row] for row in m.tolist()]
def rows(m):
    rr,p=m.T.rref()
    return m[list(p),:]
def close(d, hs):
    w=rows(d); history=[w.rows]
    for _ in range(13):
        enlarged=rows(s.Matrix.vstack(w,*(w*h for h in hs)))
        history.append(enlarged.rows)
        if enlarged.rows==w.rows:break
        w=enlarged
    else:raise AssertionError('closure cap')
    generators=[]
    for h in hs:
        f=(w.T).gauss_jordan_solve((w*h).T)[0].T
        ck('closure intertwining '+str(len(checks)),w*h==f*w)
        generators.append(ser(f))
    ck('initial readout retained '+str(len(checks)),w.col_join(d).rank()==w.rows)
    return dict(rank_sequence=history,dimension=w.rows,rows=ser(w),generators=generators),w
A=matrix('normal_matrix'); Ps=[matrix('positive_matrix'),matrix('negative_matrix')]
K=matrix('kernel_basis'); V=matrix('image_basis'); U=K.row_join(V); Ui=U.inv(); nk=K.cols; nr=V.cols
Kc=Ui[:nk,:]; Rc=Ui[nk:,:]; Pi=K*Kc; G=(A+Pi).inv()-Pi
ck('owned semisimple split',U.det()!=0 and nk==7 and nr==12)
ck('group inverse',G*A==s.eye(19)-Pi and A*G==s.eye(19)-Pi)
Ds=[Kc*p*V for p in Ps]; Hs=[-Rc*G*p*V for p in Ps]
ck('owned D1',Ds[0]==matrix('D1'));ck('owned D10',Ds[1]==matrix('D10'))
joint,W=close(s.Matrix.vstack(*Ds),Hs)
x,y=s.symbols('x y'); P=x*Ps[0]+y*Ps[1]; D=x*Ds[0]+y*Ds[1]; H=x*Hs[0]+y*Hs[1]
S=Kc*P*G*P*V
ck('principal response equals negative residual',s.simplify(D*H+S)==s.zeros(nk,nr))
# Any matrix M on this module's kernel gives quadratic update T(M)=Rc G P K M D.
# It annihilates ker W because row D lies in row W. Verify all 49 matrix-unit M.
nullW=W.nullspace(); units=0
for a in range(nk):
 for b in range(nk):
  m=s.zeros(nk);m[a,b]=1; t=Rc*G*P*K*m*D
  for z in nullW: assert s.simplify(t*z)==s.zeros(nr,1)
  units+=1
ck('all kernel-matrix quadratic terms preserve kerW',units==49)
controls=[]
for sign in (1,-1):
 d=Ds[0]+sign*Ds[1];h=Hs[0]+sign*Hs[1];cc,w=close(d,[h]);controls.append(dict(sign=sign,**cc))
 peta=Ps[0]+sign*Ps[1]
 for a in range(nk):
  for b in range(nk):
   m=s.zeros(nk);m[a,b]=1;t=Rc*G*peta*K*m*d
   for z0 in w.nullspace():assert t*z0==s.zeros(nr,1)
 ck('nontrivial null-channel kernel preserved by all quadratic terms '+str(sign),len(w.nullspace())==6)
 prev=next(z for z in c['plane_controls']if z['covector']==[1,sign]);z=s.Matrix(prev['image_coordinates']);expected=s.Matrix(prev['residual_kernel_coordinates'])
 ck('null readout vanishes '+str(sign),d*z==s.zeros(nk,1))
 ck('null next response is seen '+str(sign),d*h*z==-expected and expected!=s.zeros(nk,1))
 ck('closure sees prior hidden vector '+str(sign),w*z!=s.zeros(w.rows,1))
 controls[-1].update(old_hidden_vector=[str(v)for v in z],first_response=[str(v)for v in d*h*z])
# Do not confuse pointwise row closure with eliminating derivative order.
ck('nonzero tangential Schur quadratic survives',Rc*G*Ps[0]*K*Ds[0]!=s.zeros(nr))
# Joint minimality follows from monotone row spans of all words; no rank tolerance.
paths=['lab/process/d2-mixed-factor-certificates.json','tests/program-focus/d2_mixed_factor_probe.py','lab/process/d2-response-closure-preregistration-2026-12-20.json']
out=dict(id='d2-response-closure-2026-12-20',status='ESTABLISHED',joint=joint,null_controls=controls,H1=ser(Hs[0]),H10=ser(Hs[1]),checks=checks,checks_passed=len(checks),kernel_matrix_units=units,owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},scope='Native principal response module only; variable coefficient and lower-term domain transfer UNDETERMINED')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();assert args.write or args.verify
path=ROOT/'lab/process/d2-response-closure-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps(dict(status=out['status'],joint_ranks=joint['rank_sequence'],null_ranks=[z['rank_sequence']for z in controls],checks=len(checks)),indent=2))
