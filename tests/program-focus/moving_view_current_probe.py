"""Exact moving readout/current derivatives; finite controls, no full PDE claim."""
import argparse,ast,hashlib,importlib.util,json
from fractions import Fraction as F
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]

def run(r):
    owner=r/'tests/program-focus/joint_view_cover_probe.py';tree=ast.parse(owner.read_text())
    ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':r}
    exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['native_fixture','checks']],type_ignores=[]),str(owner),'exec'),ns)
    n=ns['checks'](r);I,g,comp,add,scale,qs,qm=[n[k]for k in ['qI','qg','qcomp','qoadd','qos','qs','qm']]
    O,J=n['O'],n['J'];P=add({(i,i):I for i in range(15)},scale(comp(J,O),-1));T=qs(qm(g[4],g[5]),F(1,4));C={a:comp(n['qinv'](n['qraw'](a)),{(i,i):T for i in range(15)})for a in [4,5,6]}
    checks={}
    def ok(name,b):checks[name]=bool(b);assert b,name
    ok('owned kernel projector',not comp(O,P))
    for a in [4,5]:ok('initial current descends '+str(a),not comp(comp(O,C[a]),P))
    # Native shape tensors and exact lower operator from the same held owner.
    src=r/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py';sp=importlib.util.spec_from_file_location('native_shape',src);sh=importlib.util.module_from_spec(sp);sp.loader.exec_module(sh);sh.MUT=''
    tr,D=sh.adapted_congruence(sh.dewitt(F(1,2)));normals=[sh.vec_to_sym([tr[j][i]for j in range(10)])for i in range(10)]
    ok('held native Gram',[D[i][i]for i in range(10)]==n['signs'][4:])
    ns2={**n,'eta':[-1,1,1,1],'ds':n['signs'][4:],'normals':normals,'F':F}
    own=r/'tests/program-focus/compact_invariant_state_probe.py';txt=own.read_text();begin='qA={};qG={};qC={};qBH={}';end='qF={(0,h)';assert txt.count(begin)==txt.count(end)==1
    exec(compile(txt[txt.index(begin):txt.index(end)],str(own),'exec'),ns2);L=ns2['qL']
    ok('literal F kills native lower',not comp(n['Fop'],L))
    ok('joint record not free lower closed',bool(comp(comp(O,L),P)))
    for j in [1,2,3]:
        N=n['qinv'](n['qraw'](j))
        for a in [4,5]:
            comm=add(comp(C[a],N),scale(comp(N,C[a]),-1))
            ok('moving current principal defect vanishes '+str((a,j)),not comp(comp(O,comm),P))
    W={(4,0):qs(I,F(1,2)),(5,0):qs(qm(g[4],g[5]),F(-1,4))}
    ok('derivative witness initially discarded',not comp(O,W))
    receivers={}
    for a in [4,5]:
        comm=add(comp(C[a],L),scale(comp(L,C[a]),-1));v=comp(comp(O,comm),W);receivers[a]=v
        ok('actual lower moving-current defect '+str(a),bool(v))
        ok('defect literal F row zero '+str(a),all(i!=0 for i,j in v))
    A={1058:F(3,32),2084:F(3,32),4136:F(3,32),545:F(3,64),8225:F(5,128)}
    B={1042:F(-3,32),2068:F(-3,32),4120:F(-3,32),529:F(-3,64),8209:F(-5,128)}
    ok('exact C4 derivative receiver',receivers[4]=={(1,0):A,(2,0):B})
    ok('exact C5 derivative receiver',receivers[5]=={(1,0):qs(B,-1),(2,0):A})
    K=comp(comp(O,C[4]),J);K2=comp(K,K);IV={(i,i):I for i in range(3)};Ep=scale(add(IV,scale(K2,8)),F(1,2));Em=add(IV,scale(Ep,-1))
    ok('mixed square sectors retained',bool(Ep) and bool(Em) and comp(K2,Ep)==scale(Ep,F(1,8)) and comp(K2,Em)==scale(Em,F(-1,8)))
    # Moving data need a covariant derivative, not instantaneous invariance of M.
    t=s.symbols('t',real=True);N=s.Matrix([[0,1],[0,0]]);U=s.eye(2)+t*N;Ui=s.eye(2)-t*N;Q=s.Matrix([[1,0]])*Ui
    ok('moving record has zero induced generator',s.diff(Q,t)+Q*N==s.zeros(1,2))
    ok('moving record is not instantaneous invariant',Q*N!=s.zeros(1,2))
    lam=s.symbols('lam');p=lam*Q
    ok('dual annihilator moves compatibly',s.diff(p,t)+p*N==s.zeros(1,2))
    C0=s.diag(1,-1);Ct=U*C0*Ui
    ok('unchanged current leaves moving kernel',(Q*C0*U*s.Matrix([0,1]))[0]==2*t)
    ok('transported current restores kernel',(Q*Ct*U*s.Matrix([0,1]))[0]==0)
    ok('transported current obeys commutator',s.diff(Ct,t)==N*Ct-Ct*N)
    # Positive moving partial views can cover while their bare currents fail reality.
    M=s.diag(1,-1);Q1=s.Matrix([[s.exp(-t),0]]);Q2=s.Matrix([[0,s.exp(t)]]);H=Q1.H*Q1+Q2.H*Q2
    ok('moving cover is complete',(Q1.col_join(Q2)).det()==1)
    ok('positive cover transported',s.diff(H,t)+M.H*H+H*M==s.zeros(2))
    ok('current reality not repaired',(s.I*H*M).H!=s.I*H*M)
    # Ordinary Dirac/compact-current positive calibration, same diagnostic.
    Cd=s.I*s.diag(2,3);Hd=s.eye(2);Md=-s.I*s.diag(5,7)
    ok('Dirac norm conservation',Md.H*Hd+Hd*Md==s.zeros(2))
    ok('Dirac current reality',(s.I*Hd*Cd).H==s.I*Hd*Cd)
    for k in [0,1]:
        q=s.eye(2)[k:k+1,:];ok('Dirac partial current descent '+str(k),q*Cd==Cd[k,k]*q)
    # Different phases per view change the common-current assumption.
    Cphase=s.diag(1,s.I);q1=s.Matrix([[1,0]]);q2=s.Matrix([[0,1]])
    ok('view-specific phases evade common-phase condition',q1*Cphase==q1 and -s.I*q2*Cphase==q2)
    # Positive information coverage need not define each local physical current.
    Ccross=s.diag(1,-1,s.I,-s.I);Gcross=s.diag(s.Matrix([[0,1],[1,0]]),s.eye(2))
    ok('cross-view indefinite joint current survives',Ccross.H*Gcross+Gcross*Ccross==s.zeros(4))
    ok('positive coordinate cover has no local positive current',Ccross.H+Ccross!=s.zeros(4) and s.eye(4).rank()==4)
    # A finite jet cannot remember a past pulse; this is a control, not the theorem.
    tau=s.symbols('tau',real=True);pulse=tau**4*(1-tau)**4
    for j in range(4):ok('endpoint jet agreement '+str(j),s.diff(pulse,tau,j).subs(tau,1)==0)
    ok('history has nonzero integral',s.integrate(pulse,(tau,0,1))==s.Rational(1,630))
    a,b,c,u,v,w=s.symbols('a b c u v w');h=a+b*u+c*v;eq=b*v+c*w+2*u*h
    sol=s.solve(s.Poly(eq,u,v,w).coeffs(),[a,b,c],dict=True)
    ok('first-jet affine scalar conserved form impossible',sol==[{a:0,b:0,c:0}])
    theta=s.symbols('theta',real=True);gh=s.exp(-2*theta)
    ok('history positive graph transport',s.diff(gh,theta)*u+2*u*gh==0)
    deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','lab/process/fermion-canonical-view-certificates.json']
    enc=lambda v:{str(k):{str(mask):str(co)for mask,co in blade.items()}for k,blade in v.items()}
    return {'status':'PASS','checks_passed':len(checks),'checks':checks,'native_derivative_receivers':{str(a):enc(v)for a,v in receivers.items()},'scope':'Held K95 frozen coefficients and finite symbolic controls. General moving-cover/finite-jet theorems in reviewed prose; no physical state or global PDE claim.','dependencies_sha256':{p:hashlib.sha256((r/p).read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=ROOT);ap.add_argument('--verify',action='store_true');args=ap.parse_args();r=args.repo.resolve();o=run(r);text=json.dumps(o,indent=2)+'\n';dest=r/'lab/process/moving-view-current-certificates.json'
    if args.verify:assert dest.read_text()==text,'certificate drift'
    else:dest.write_text(text)
    print('PASS',o['checks_passed'],'exact moving-current controls')
