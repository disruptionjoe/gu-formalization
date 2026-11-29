"""Exact two-direction resonance exclusion for fixed real normal controls.
All witness data are explicit coefficients; no modular rank or approximate solve
enters the certificate. Reuse the prior hash-pinned native fixture and controls.
"""
from pathlib import Path
import argparse,ast,hashlib,json
from fractions import Fraction
import sympy as s
from sympy.polys.matrices import DomainMatrix
ROOT=Path(__file__).resolve().parents[2]
MINUS_SEED=[[0, '1'], [3, '-1'], [5, 'sqrt(6)/3 - sqrt(3)*I/3'], [6, '-sqrt(6)/3 + sqrt(3)*I/3'], [9, '1/3 + sqrt(2)*I/3'], [10, '-1/3 - sqrt(2)*I/3'], [12, 'sqrt(3)*I/3'], [15, '-sqrt(3)*I/3'], [17, '-1'], [18, '-1'], [20, 'sqrt(6)/3 - sqrt(3)*I/3'], [23, 'sqrt(6)/3 - sqrt(3)*I/3'], [24, '1/3 + sqrt(2)*I/3'], [27, '1/3 + sqrt(2)*I/3'], [29, '-sqrt(3)*I/3'], [30, '-sqrt(3)*I/3']]
AXIS2_SEED=[[0, '1'], [3, '-1 + sqrt(2)/2 - sqrt(2)*I/2 + I'], [5, '-sqrt(3)/3 + sqrt(6)/3 - 2*sqrt(3)*I/3 + sqrt(6)*I/3'], [6, '-sqrt(6)/6 + sqrt(3)/3 + sqrt(6)*I/6 + sqrt(3)*I/3'], [9, '-I'], [10, '-1 + sqrt(2)/2 - I + sqrt(2)*I/2'], [12, '-sqrt(6)/3 + 2*sqrt(3)/3 - sqrt(3)*I/3 + sqrt(6)*I/3'], [15, 'sqrt(6)/6 + sqrt(3)/3 - sqrt(3)*I/3 + sqrt(6)*I/6'], [17, '-sqrt(2)/2 + 1 - sqrt(2)*I/2 + I'], [18, '-I'], [20, '-sqrt(3)/3 - sqrt(6)/6 - sqrt(6)*I/6 + sqrt(3)*I/3'], [23, '-sqrt(6)/3 + 2*sqrt(3)/3 - sqrt(3)*I/3 + sqrt(6)*I/3'], [24, '-sqrt(2)/2 + 1 - I + sqrt(2)*I/2'], [27, '1'], [29, '-sqrt(3)/3 + sqrt(6)/6 - sqrt(3)*I/3 - sqrt(6)*I/6'], [30, '-sqrt(3)/3 + sqrt(6)/3 - 2*sqrt(3)*I/3 + sqrt(6)*I/3']]
AXIS2_W1=[[512, '-3*sqrt(2)/4 + 1 - I/2 + 3*sqrt(2)*I/4'], [515, '3*sqrt(2)/4 - I/2 + sqrt(2)*I/4'], [517, '-sqrt(6)/4 + sqrt(3)/3 - sqrt(3)*I/2 - sqrt(6)*I/12'], [518, '-2*sqrt(3)/3 + sqrt(6)/4 - sqrt(3)*I/2 + 5*sqrt(6)*I/12'], [521, 'sqrt(2)/4 + 1/2 + sqrt(2)*I/4'], [522, '-sqrt(2)/4 + 1/2 - I + 3*sqrt(2)*I/4'], [524, '-sqrt(6)/12 + sqrt(3)/6 - 5*sqrt(6)*I/12 + 2*sqrt(3)*I/3'], [527, 'sqrt(6)/12 + sqrt(3)/6 + sqrt(6)*I/12 + sqrt(3)*I/3'], [529, '-1/2 + sqrt(2)/4 + sqrt(2)*I/4 + I'], [530, '-3*sqrt(2)/4 + 3/2 - 3*sqrt(2)*I/4 + I'], [532, '-5*sqrt(3)/6 + 7*sqrt(6)/12 - 5*sqrt(6)*I/12 + sqrt(3)*I/3'], [535, '-5*sqrt(6)/12 - sqrt(3)/6 - sqrt(6)*I/12 + sqrt(3)*I/3'], [536, 'sqrt(2)/4 - sqrt(2)*I/4 + I/2'], [539, 'sqrt(2)/4 - sqrt(2)*I/4 + I/2'], [541, 'sqrt(6)/12 - sqrt(3)*I/6 + sqrt(6)*I/4'], [542, 'sqrt(6)/12 - sqrt(3)*I/6 + sqrt(6)*I/4'], [608, '-1/2 + 3*sqrt(2)/4 - I + 3*sqrt(2)*I/4'], [611, '-1/2 + sqrt(2)/4 - 3*sqrt(2)*I/4'], [613, '-sqrt(3)/2 - sqrt(6)/12 - sqrt(3)*I/3 + sqrt(6)*I/4'], [614, '-sqrt(3)/2 + 5*sqrt(6)/12 - sqrt(6)*I/4 + 2*sqrt(3)*I/3'], [617, 'sqrt(2)/4 - I/2 - sqrt(2)*I/4'], [618, '-1 + 3*sqrt(2)/4 - I/2 + sqrt(2)*I/4'], [620, '-5*sqrt(6)/12 + 2*sqrt(3)/3 - sqrt(3)*I/6 + sqrt(6)*I/12'], [623, 'sqrt(6)/12 + sqrt(3)/3 - sqrt(3)*I/6 - sqrt(6)*I/12'], [625, 'sqrt(2)/4 + 1 - sqrt(2)*I/4 + I/2'], [626, '-3*sqrt(2)/4 + 1 - 3*I/2 + 3*sqrt(2)*I/4'], [628, '-5*sqrt(6)/12 + sqrt(3)/3 - 7*sqrt(6)*I/12 + 5*sqrt(3)*I/6'], [631, '-sqrt(6)/12 + sqrt(3)/3 + sqrt(3)*I/6 + 5*sqrt(6)*I/12'], [632, '-sqrt(2)/4 + 1/2 - sqrt(2)*I/4'], [635, '-sqrt(2)/4 + 1/2 - sqrt(2)*I/4'], [637, '-sqrt(3)/6 + sqrt(6)/4 - sqrt(6)*I/12'], [638, '-sqrt(3)/6 + sqrt(6)/4 - sqrt(6)*I/12'], [1664, '-2*I'], [1667, '-sqrt(2) + 2 - sqrt(2)*I + 2*I'], [1669, '-4*sqrt(3)/3 + 2*sqrt(6)/3 - 2*sqrt(6)*I/3 + 2*sqrt(3)*I/3'], [1670, 'sqrt(6)/3 + 2*sqrt(3)/3 - 2*sqrt(3)*I/3 + sqrt(6)*I/3'], [1673, '-2'], [1674, '-2 + sqrt(2) - sqrt(2)*I + 2*I'], [1676, '-2*sqrt(3)/3 + 2*sqrt(6)/3 - 4*sqrt(3)*I/3 + 2*sqrt(6)*I/3'], [1679, '-2*sqrt(3)/3 + sqrt(6)/3 - 2*sqrt(3)*I/3 - sqrt(6)*I/3'], [1681, '-sqrt(2) + 2 - 2*I + sqrt(2)*I'], [1682, '-2'], [1684, '-sqrt(6)/3 + 2*sqrt(3)/3 + sqrt(6)*I/3 + 2*sqrt(3)*I/3'], [1687, '-2*sqrt(3)/3 + 2*sqrt(6)/3 - 4*sqrt(3)*I/3 + 2*sqrt(6)*I/3'], [1688, '-2 + sqrt(2) - 2*I + sqrt(2)*I'], [1691, '-2*I'], [1693, '-2*sqrt(3)/3 - sqrt(6)/3 - sqrt(6)*I/3 + 2*sqrt(3)*I/3'], [1694, '-4*sqrt(3)/3 + 2*sqrt(6)/3 - 2*sqrt(6)*I/3 + 2*sqrt(3)*I/3']]

def fixture(r):
    owner=r/'tests/program-focus/dirac_quotient_deformation_probe.py'
    tree=ast.parse(owner.read_text());fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='run')
    assert isinstance(fn.body[-1],ast.Return)
    fn.body[-1]=ast.Return(value=ast.Call(func=ast.Name(id='locals',ctx=ast.Load()),args=[],keywords=[]))
    tree.body=[x for x in tree.body if not isinstance(x,ast.If)];ast.fix_missing_locations(tree)
    ns={'__file__':str(owner)};exec(compile(tree,str(owner),'exec'),ns)
    return ns['run'](r)

def run(r):
    q=fixture(r)
    n,app,K,ii,FF,L,N,comp,add,scale,Top,g,enc,va,vs,cv=[q[x]for x in ['n','app','K','ii','FF','L','N','comp','add','scale','Top','g','enc','va','vs','cv']]
    checks={}
    def ok(name,b):checks[name]=bool(b);assert b,name
    # Normalize simple radical expressions recursively, avoiding expensive
    # algebraic-number embedding for every coefficient.
    rt2=cv(s.sqrt(2));rt3=cv(s.sqrt(3))
    def fld(e):
        e=s.sympify(e)
        if e.is_Rational:return K.convert(int(e.p))/K.convert(int(e.q))
        if e==s.I:return ii
        if e==s.sqrt(2):return rt2
        if e==s.sqrt(3):return rt3
        if e==s.sqrt(6):return rt2*rt3
        if e.is_Add:return sum((fld(x)for x in e.args),K.zero)
        if e.is_Mul:
            o=K.one
            for x in e.args:o*=fld(x)
            return o
        if e.is_Pow and e.exp.is_Integer:return fld(e.base)**int(e.exp)
        raise ValueError(e)
    parse=lambda data:{j:fld(v)for j,v in data}
    rm,ra=parse(MINUS_SEED),parse(AXIS2_SEED)
    m0={}
    for j,v in rm.items():
        for slot,offset,c in [(0,0,K.one),(1,0,-K.one),(2,96,ii),(3,96,-K.one),(14,64,-12*ii/5)]:m0[slot*128+offset+j]=c*v
    def addnormal(v0):
        nu={j-1792:v for j,v in v0.items()if j//128==14}
        v0.update({512+j:v/K.convert(6)for j,v in app({(0,0):g[4]},nu).items()})
    addnormal(m0)
    m1={1664+j:ii*v for j,v in rm.items()};m1.update({512+96+j:v for j,v in rm.items()if j>=16})
    a0={}
    for j,v in ra.items():
        for slot,offset,c in [(0,0,K.one),(0,96,ii),(1,0,-K.one),(1,96,ii),(2,0,K.one),(2,96,ii),(3,0,-ii),(3,96,-K.one),(14,32,K.convert(12)/5),(14,64,-12*ii/5)]:a0[slot*128+offset+j]=c*v
    addnormal(a0);a1=parse(AXIS2_W1)
    N2=n['qinv'](n['qraw'](2));B2={(0,0):n['qm'](g[0],g[2])};ID={(0,0):n['qI']};P2=scale(add(ID,scale(B2,-1)),Fraction(1,2))
    ok('axis2 free quotient',comp(FF,N2)==comp(B2,FF))
    ok('axis2 spectral projector',comp(P2,B2)==scale(P2,-1))
    ok('axis2 projector idempotent',comp(P2,P2)==P2)
    for tag,v0,v1,NN,sign in [('minus',m0,m1,N,-1),('axis2',a0,a1,N2,1)]:
        ok(tag+' Fw0 zero',not app(FF,v0));ok(tag+' Fw1 zero',not app(FF,v1))
        ok(tag+' principal w0',app(NN,v0)==vs(v0,-sign*K.one))
        ok(tag+' lower w1 zero',not app(L,v1))
        ok(tag+' all-k coefficient identity',va(vs(app(NN,v1),-ii),app(L,v0))==vs(v1,sign*ii))
    pm=lambda v:{j:c for j,c in v.items()if j>=64}
    ok('axis1 both full spectral row blocks',all(q['blade'](3,j)==(j,-K.one if j<64 else K.one)for j in range(128)))
    ctrl=[];axisrow=[];line=[0,0,0,1,1,-2,0,0,0,-2];Vl={}
    for a in range(4,14):
        vv=scale(comp(n['qinv'](n['qraw'](a)),Top),-1)
        ok('minus w0 receiver zero '+str(a),not pm(app(FF,app(vv,m0))))
        ctrl.append(pm(app(FF,app(vv,m1))))
        ar=app(P2,app(FF,app(vv,va(a0,a1))));axisrow.append(s.re(K.to_sympy(ar.get(32,K.zero))).expand())
        Vl=add(Vl,scale(vv,line[a-4]))
    obsminus=s.Matrix([[s.re(K.to_sympy(v.get(j,K.zero))).expand()for v in ctrl]for j in range(64,128)]+[[s.im(K.to_sympy(v.get(j,K.zero))).expand()for v in ctrl]for j in range(64,128)])
    joint=q['obs'].col_join(obsminus);u=s.Matrix(line)
    ok('two axis1 witnesses leave line',joint*u==s.zeros(256,1))
    def rankminor(mat):
        _,cols=DomainMatrix.from_Matrix(mat,extension=True).to_field().rref()
        _,rows=DomainMatrix.from_Matrix(mat[:,list(cols)].T,extension=True).to_field().rref()
        det=s.simplify(mat[list(rows),list(cols)].det())
        return len(cols),{'rows':list(rows),'cols':list(cols),'det':str(det)}
    rank9,minor9=rankminor(joint);ok('axis1 real rank9',rank9==9 and minor9['det']!='0')
    rank4,minor4=rankminor(obsminus*q['B']);ok('old blind four-plane now rank3',rank4==3)
    rr0=app(P2,app(FF,app(Vl,a0)));rr1=app(P2,app(FF,app(Vl,a1)))
    ok('axis2 line w0 receiver zero',not rr0)
    ok('axis2 line exact receiver',rr1[32]==3*rt2/4)
    aug=joint.col_join(s.Matrix([axisrow]));rank10,minor10=rankminor(aug)
    ok('two directions real rank10',rank10==10 and minor10['det']!='0')
    h=s.zeros(4)
    for a,c in enumerate(line):h+=s.Rational(c,n['signs'][a+4])*s.Matrix(q['normals'][a])
    ok('line shape propagation plane',h==s.diag(-1,1,0,0))
    ok('line normal null', (u.T*s.diag(*[s.Rational(1,d)for d in n['signs'][4:]])*u)[0]==0)
    for k in [-2,1,3]:
        wk=va(a0,vs(a1,K.one/K.convert(k)))
        ok('axis2 full frequency '+str(k),va(vs(app(N2,wk),-k*ii),app(L,wk))==vs(wk,k*ii))
        ok('axis2 scaled receiver '+str(k),app(P2,app(FF,app(Vl,wk)))[32]==3*rt2/(4*k))
    # Zero normal control is a real surviving control; horizontal legs are
    # invariant under the same fixed compact spin action.
    for a in range(4):
        vv=scale(comp(n['qinv'](n['qraw'](a)),Top),-1)
        j={(14,0):n['qs'](n['qI'],Fraction(-1,5))}
        ok('horizontal exact quotient '+str(a),comp(FF,vv)==comp(comp(comp(FF,vv),j),FF))
        ba=ID if a==0 else {(0,0):n['qm'](g[0],g[a])}
        if a:ok('horizontal free symbol '+str(a),comp(FF,n['qinv'](n['qraw'](a)))==comp(ba,FF))
        ka=scale(comp(ba,{(0,0):Top[0,0]}),-1)
        ok('horizontal exact generator '+str(a),comp(comp(FF,vv),j)==ka)
    return {'status':'PASS','inherited_checks':len(q['checks']),'new_checks_passed':len(checks),'checks':checks,'native':{'minus_seed':enc(rm),'axis2_seed':enc(ra),'minus_w0':enc(m0),'minus_w1':enc(m1),'axis2_w0':enc(a0),'axis2_w1':enc(a1),'joint_axis1_real_rank':rank9,'joint_axis1_kernel':line,'joint_axis1_minor':minor9,'old_blind_plane_detector_rank':rank4,'axis2_line_receiver':'3*sqrt(2)/(4*k)','two_direction_real_rank':rank10,'two_direction_minor':minor10,'axis2_detector_row32':list(map(str,axisrow))},'scope':'Fixed background/basis/T45, real momentum-independent normal control, C1 stationary quotient through F at both axes. Pointwise axis1 line solvability is not decided. Continuous residual+a.e. equality requires open-positive measure and epsilon differentiability at tested points.','dependencies_sha256':{p:hashlib.sha256((r/p).read_bytes()).hexdigest()for p in ['tests/program-focus/dirac_quotient_deformation_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py']},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=ROOT);ap.add_argument('--verify',action='store_true');args=ap.parse_args();r=args.repo.resolve();o=run(r);text=json.dumps(o,indent=2)+'\n';dest=r/'lab/process/dirac-quotient-null-plane-certificates.json'
    if args.verify:assert dest.read_text()==text,'certificate drift'
    else:dest.write_text(text)
    print('PASS',o['new_checks_passed'],'new exact checks;',o['inherited_checks'],'inherited; joint rank10')
