#!/usr/bin/env python3
"""Exact controls for local current selection and retained-connection residues."""
import argparse,hashlib,json
from pathlib import Path
import sympy as s
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--output',type=Path);a=p.parse_args();checks=[]
def zero(name,x):
    v=list(x) if isinstance(x,s.MatrixBase) else [x]
    assert all(s.simplify(y)==0 for y in v),name
    checks.append(name)
def truth(name,x):
    assert bool(x),name
    checks.append(name)
A,c,e,g,se,q,z=s.symbols('a c e g se q z');F=A+13*c
C=s.Matrix([[0,-12*A,e],[0,-F*z,0],[g*q,g*z,se*z]])
zero('noncharacteristic small block determinant',C.det()-e*F*g*q*z)
zero('simple F',F.subs(c,0)-A)
zero('triple F',F.subs(c,-A)+12*A)
zero('semisimple F',F.subs(c,-A/12)+A/12)
for qv,cv in [(1,s.diag(1,-1)),(-1,s.diag(s.I,-s.I))]:
    I=s.eye(2);Z=s.zeros(2);M=(Z.row_join(-12*I).row_join(I)).col_join(Z.row_join(-s.Rational(2)*cv).row_join(Z)).col_join((qv*I).row_join(cv).row_join(s.Rational(3)*cv))
    truth('full spin control invertible '+str(qv),M.det()!=0)
    zero('time dual invertible '+str(qv),(-M.T).inv()*(-M.T)-s.eye(6))
# Singular F is genuinely excluded; a symbolic kernel exists.
Cs=C.subs(c,-A/13);v=s.Matrix([-(g*z+se*z*12*A/e)/(g*q),1,12*A/e])
zero('F0 singular control',Cs*v)
truth('F0 mutation has kernel',Cs.det()==0)
# Exact affine analytic solutions with arbitrary initial spatial jets.
t,x=s.symbols('t x',real=True);E=s.Matrix([[1,2],[0,-1]])
K=s.Matrix([[0,1],[0,0]]);KV=s.diag(2,3);v0=s.Matrix([3,4]);jet=s.Matrix([1,2]);row=s.Matrix([[2,5]])
psi=v0+(x*s.eye(2)-t*E)*jet
zero('column affine solution',s.diff(psi,t)+E*s.diff(psi,x))
eta=row+s.Matrix([[1,3]])*(x*s.eye(2)-t*E)
zero('independent dual affine solution',s.diff(eta,t)+s.diff(eta,x)*E)
zero('arbitrary column initial value',psi.subs({t:0,x:0})-v0)
zero('arbitrary row initial value',eta.subs({t:0,x:0})-row)
# Keep point column value zero; derivative still changes its algebraic current.
p0=(x*s.eye(2)-t*E)*jet;jU=(row*K*p0)[0];jV=(row*KV*p0)[0]
zero('all point currents vanish',jV.subs({t:0,x:0}))
truth('temporal selector fails on exact solution',s.diff(jU,t).subs({t:0,x:0})!=0)
zero('column jet coefficient',s.diff(jU,t)+(row*K*E*jet)[0])
# Independent row derivative control.
rj=s.Matrix([[1,3]])*(x*s.eye(2)-t*E);j=(rj*K*v0)[0]
zero('row jet coefficient',s.diff(j,t)+(s.Matrix([[1,3]])*E*K*v0)[0])
truth('row derivative coefficient visible',s.diff(j,t)!=0)
# Common-kernel countercontrol: dropping invertible spatial transport matters.
Es=s.diag(1,0);Ks=s.diag(0,1)
zero('singular transport survivor left',Es*Ks)
zero('singular transport survivor right',Ks*Es)
truth('singular survivor nonzero',Ks!=s.zeros(2))
zero('ODE survivor',s.zeros(2)*K)
# Unchanged-current quotient: coordinate currents separate both mode coordinates.
Q=s.Matrix([[1,0]]);hidden=s.Matrix([0,1]);J=s.eye(2)
zero('quotient deletes mode',Q*hidden)
truth('deleted mode current visible',J*hidden!=s.zeros(2,1))
# Faithful two-mode Clifford-like coefficient control; no full native census.
U=s.Matrix([[0,1],[-1,0]]);V=s.diag(1,-1)
truth('two mode matrix span',s.Matrix.hstack(s.Matrix(list(U)),s.Matrix(list(V))).rank()==2)
# Exact spectral response of owned retained block, plus planted wrong detectors.
k,w,ss=s.symbols('k w ss',nonzero=True,real=True);sig=s.Matrix([[0,-s.I],[s.I,0]]);I=s.eye(2);Pp=(I+sig)/2;Pm=(I-sig)/2
D=ss*(k*I+6*w*sig);Di=D.inv()
zero('Pauli square',sig*sig-I)
zero('projector plus',Pp*Pp-Pp);zero('projector minus',Pm*Pm-Pm);zero('projector orthogonality',Pp*Pm);zero('projector sum',Pp+Pm-I)
truth('projector ranks',Pp.rank()==Pm.rank()==1)
zero('spectral inverse',Di-(Pp/(k+6*w)+Pm/(k-6*w))/ss)
Rp=Di.applyfunc(lambda v:s.limit((w+k/6)*v,w,-k/6));Rm=Di.applyfunc(lambda v:s.limit((w-k/6)*v,w,k/6))
zero('negative frequency residue',Rp-Pp/(6*ss));zero('positive frequency residue',Rm+Pm/(6*ss))
zero('ordinary source exchange',Di[0,0]-k/(ss*(k*k-36*w*w)))
m=s.Matrix([1,6*s.I*w/k]);ml=m.subs(w,-w).T
zero('differential source image',D*s.Matrix([1/(ss*k),0])-m)
zero('paired differential contact',(ml*Di*m)[0]-1/(ss*k))
# Dropping the detector dressing need not preserve an arbitrary field readout.
truth('dressed field differs from ordinary',Di*m!=Di*s.Matrix([1,0]))
m0=s.Matrix([[1,2],[3,4]])
zero('constant-map residues sum',m0.T*Pp*m0+m0.T*Pm*m0-m0.T*m0)
truth('constant nonzero map cannot hide poles',m0.T*Pp*m0!=s.zeros(2))
# Nonzero local primitive current does not itself supply resonant source support.
zero('pole-filtered source vanishes at both poles',(k*k-36*w*w).subs(w,k/6))
zero('other pole filtered',(k*k-36*w*w).subs(w,-k/6))
# Completed-square source identity, with the direct Einstein source term retained.
pv=s.Matrix(s.symbols('p0:3'));tv=s.Matrix([2,-1,3]);S=s.Matrix([[2,1,0],[1,3,1],[0,1,4]]);R=s.Matrix([[2,0,1],[0,3,0],[1,0,4]])
bb,aa,ll=s.symbols('B alpha lambda');L=bb*s.eye(3)-2*aa*S*R;EE=L*S
res=S*pv-ll*tv
act=bb*(pv.T*S*pv)[0]/2-ll*bb*(pv.T*tv)[0]-aa*(res.T*R*res)[0]
grad=s.Matrix([s.diff(act,z) for z in pv])
zero('full shifted curvature target',grad-EE*pv+ll*L*tv)
truth('square alone misses direct source',s.simplify(grad+ll*bb*tv-(EE*pv-ll*L*tv))!=s.zeros(3,1))
truth('wrong shifted LT target mutation',s.simplify(ll*tv-ll*L*tv)!=s.zeros(3,1))
for n,Cb in enumerate([s.Matrix([[2,1],[1,3]]),s.Matrix([[-2,1],[1,3]])]):
    J=s.Matrix([1,2]);jc=s.Matrix([3,-1]);ts=-Cb.inv()*(J+jc)
    val=(ts.T*Cb*ts)[0]/2+(ts.T*(J+jc))[0]
    zero('automatic displacement square '+str(n),val+((J+jc).T*Cb.inv()*(J+jc))[0]/2)
H,rate=s.symbols('H rate',positive=True);stable=-3*H-rate
zero('future stable scalar root',stable**2+3*H*stable-(rate**2+3*H*rate))
truth('future convergence is not zero mode',stable<0)
deps=['explorations/conditional-build/source-symbol-quotient-membership-2026-11-12.md','explorations/conditional-build/wedge-native-contact-2026-11-28.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-prescription-current-2026-11-13.md']
res={'status':'PASS','checks':len(checks),'check_names':checks,'dependencies':[{'ref':f,'sha256':hashlib.sha256((a.repo/f).read_bytes()).hexdigest()}for f in deps],'ceiling':'Finite exact controls and mutation tests. CK/local-germ theorem, source applicability and physical spectral admission remain reviewed prose; no native-background ghost inference.'}
if a.output:a.output.write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({'status':res['status'],'checks':len(checks)}))
