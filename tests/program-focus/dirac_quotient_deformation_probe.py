"""Exact C1 quotient obstruction, native frequency family and control filter.

No modular kernel or numerical eigenvalue is used for verification. The
16-entry spinor seed is replayed in QQ(i,sqrt(2),sqrt(3)); the carrier is the
owned completed K95 coefficient reference, not a selected physical state.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse,ast,hashlib,importlib.util,json
import sympy as s
from sympy.polys.matrices import DomainMatrix
ROOT=Path(__file__).resolve().parents[2]

def run(r):
    owner=r/'tests/program-focus/joint_view_cover_probe.py';tree=ast.parse(owner.read_text())
    ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':r}
    exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['native_fixture','checks']],type_ignores=[]),str(owner),'exec'),ns)
    n=ns['checks'](r)
    src=r/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py';sp=importlib.util.spec_from_file_location('native_shape',src);sh=importlib.util.module_from_spec(sp);sp.loader.exec_module(sh);sh.MUT=''
    tr,D=sh.adapted_congruence(sh.dewitt(F(1,2)))
    normals=[sh.vec_to_sym([tr[j][i]for j in range(10)])for i in range(10)]
    ns2={**n,'eta':[-1,1,1,1],'ds':n['signs'][4:],'normals':normals,'F':F}
    own=r/'tests/program-focus/compact_invariant_state_probe.py';txt=own.read_text();begin='qA={};qG={};qC={};qBH={}';end='qF={(0,h)';assert txt.count(begin)==txt.count(end)==1
    exec(compile(txt[txt.index(begin):txt.index(end)],str(own),'exec'),ns2)
    comp,add,scale,g,I=[n[x]for x in ['qcomp','qoadd','qos','qg','qI']]
    L=ns2['qL'];N=n['qinv'](n['qraw'](1));FF=n['Fop'];V=scale(n['C45'],-1)
    checks={}
    def ok(name,b):checks[name]=bool(b);assert b,name
    ok('held normal Gram',n['signs'][4:]==[2,2,2,2,6,12,-2,-2,-2,-4])
    Bop={(0,0):n['qm'](g[0],g[1])}
    ok('F principal intertwiner',comp(FF,N)==comp(Bop,FF))
    ok('F full lower zero',not comp(FF,L))
    # Exact number field and sparse monomial Clifford action.
    K=s.QQ.algebraic_field(s.I,s.sqrt(2),s.sqrt(3));ii=K.from_sympy(s.I)
    cv=lambda x:K.from_sympy(s.sympify(x))
    sc=[s.I,1,1,1]+[s.sqrt(2)]*4+[s.sqrt(6),2*s.sqrt(3)]+[s.I*s.sqrt(2)]*3+[2*s.I]
    G=[]
    for a in range(14):
        rr=a//2;bit=1<<(6-rr)
        G.append([(col^bit,cv((-1)**((col>>(7-rr)).bit_count())*(1 if a%2==0 else s.I*(1 if not col&bit else -1))*sc[a]))for col in range(128)])
    def gg(a,b,col):
        ro,co=G[b][col];rr,cc=G[a][ro]
        return rr,co*cc
    ok('Pauli adapter all fourteen squares',all(gg(a,a,col)==(col,K.convert(n['signs'][a]))for a in range(14)for col in range(128)))
    ok('Pauli adapter all ninety-one anticommutators',all(gg(a,b,col)[0]==gg(b,a,col)[0] and gg(a,b,col)[1]+gg(b,a,col)[1]==K.zero for a in range(14)for b in range(a)for col in range(128)))
    cache={}
    def blade(mask,col):
        key=(mask,col)
        if key not in cache:
            ro=col;co=K.one
            for a in reversed(range(14)):
                if mask>>a&1:ro,v=G[a][ro];co*=v
            cache[key]=(ro,co)
        return cache[key]
    def va(a,b):
        o=a.copy()
        for j,v in b.items():o[j]=o.get(j,K.zero)+v
        return {j:v for j,v in o.items()if v}
    def vs(a,c):return {j:v*c for j,v in a.items()if v*c}
    def app(op,w):
        out={};bc={}
        for(a,b),cl in op.items():bc.setdefault(b,[]).append((a,cl))
        for idx,v in w.items():
            b,col=divmod(idx,128)
            for a,cl in bc.get(b,[]):
                for mask,cc in cl.items():
                    ro,sg=blade(mask,col);j=a*128+ro
                    out[j]=out.get(j,K.zero)+K.convert(cc.numerator)/K.convert(cc.denominator)*sg*v
        return {j:v for j,v in out.items()if v}
    enc=lambda a:[[j,str(s.expand(K.to_sympy(v)))]for j,v in sorted(a.items())]
    seed={1:1,2:-1,4:(-s.sqrt(6)+s.I*s.sqrt(3))/3,7:(s.sqrt(6)-s.I*s.sqrt(3))/3,8:-(1+s.I*s.sqrt(2))/3,11:(1+s.I*s.sqrt(2))/3,13:s.I*s.sqrt(3)/3,14:-s.I*s.sqrt(3)/3,16:1,19:1,21:(s.sqrt(6)-s.I*s.sqrt(3))/3,22:(s.sqrt(6)-s.I*s.sqrt(3))/3,25:(1+s.I*s.sqrt(2))/3,26:(1+s.I*s.sqrt(2))/3,28:s.I*s.sqrt(3)/3,31:s.I*s.sqrt(3)/3}
    spin={j:cv(v)for j,v in seed.items()}
    # Horizontal Pauli labels: |10>, |01>, |00>; normal labels j=0..31.
    w0={}
    for j,v in spin.items():
        for slot,offset,co in [(0,64,K.one),(1,64,K.one),(2,32,-ii),(3,32,K.one),(14,0,-12*ii/5)]:w0[128*slot+offset+j]=co*v
    nu={j:v for j,v in vs(spin,-12*ii/5).items()}
    w0.update({512+j:v/K.convert(6)for j,v in app({(0,0):g[4]},nu).items()})
    w1={13*128+64+j:-ii*v for j,v in spin.items()}
    w1.update({512+32+j:-v for j,v in spin.items()if j>=16})
    w=va(w0,w1)
    ok('seed nonzero',spin[1]==K.one)
    ok('F w0 zero',not app(FF,w0));ok('F w1 zero',not app(FF,w1))
    ok('principal w0 eigen minus',app(N,w0)==vs(w0,-K.one))
    ok('lower w1 zero',not app(L,w1))
    ok('frequency family coefficient identity',va(vs(app(N,w1),-ii),app(L,w0))==vs(w1,ii))
    ok('full native k1 eigenvector',va(vs(app(N,w),-ii),app(L,w))==vs(w,ii))
    ok('full lower is essential',bool(app(L,w)))
    pplus=lambda a:{j:v for j,v in a.items()if j<64}
    receiver=app(FF,app(V,w));c=3*cv(s.sqrt(2))*ii/8
    ok('same frequency receiver',receiver[1]==c and bool(c))
    ok('left Dirac eigenrow',blade(3,1)==(1,-K.one))
    ok('no resonant w0 receiver',not pplus(app(FF,app(V,w0))))
    ok('w1 resonant receiver',app(FF,app(V,w1))[1]==c)
    # Hence w(k)=w0+w1/k and receiver c/k for every real k !=0.
    for kval in [-3,-1,1,2]:
        wk=va(w0,vs(w1,K.one/K.convert(kval)))
        ok('sample full frequency '+str(kval),va(vs(app(N,wk),-kval*ii),app(L,wk))==vs(wk,kval*ii))
        ok('sample resonant receiver '+str(kval),app(FF,app(V,wk))[1]==c/K.convert(kval))
    # Universal exact principal-only tangent: F1=i X/k; D1=R J.
    FV=comp(FF,V);X=scale(comp(Bop,FV),F(1,2));J={(14,0):n['qs'](I,F(-1,5))}
    ID={(a,a):I for a in range(15)};PW=add(ID,scale(comp(J,FF),-1))
    R=add(add(comp(X,N),scale(comp(Bop,X),-1)),FV)
    ok('principal quotient section',comp(FF,J)=={(0,0):I})
    ok('principal tangent residual factors F',not comp(R,PW))
    ok('principal tangent explicit D1',R==comp(comp(R,J),FF))
    XL=comp(X,L)
    ok('full tangent residual has nonzero XL',bool(XL))
    ok('full tangent residual resonance',ii*app(XL,w0)[1]==c)
    ok('full tangent residual w1 zero',not app(XL,w1))
    # Exact necessary filter for all real normal legs with fixed T45.
    Top={(a,a):n['qs'](n['qm'](g[4],g[5]),F(1,4))for a in range(15)}
    controls=[];rows=[]
    for a in range(14):
        vaa=scale(comp(n['qinv'](n['qraw'](a)),Top),-1)
        out=pplus(app(FF,app(vaa,w1)))
        ok('w0 no resonant control '+str(a),not pplus(app(FF,app(vaa,w0))))
        if a<4:ok('horizontal quotient control '+str(a),not out)
        else:
            ok('individual normal detector '+str(a),bool(out));controls.append(out);rows.append(str(s.expand(K.to_sympy(out.get(1,K.zero)))))
    # Typed Clifford-annihilator factorization, distinct from the old Q_h plane.
    chi=app({(0,0):Top[0,0]}, {j-13*128:v for j,v in w1.items()if j//128==13})
    pref=n['qs'](n['qm'](g[0],g[13]),F(3,4))
    ok('annihilator spinor nonzero',bool(chi))
    for a in range(4,14):
        gu=n['qs'](g[a],F(1,n['signs'][a]))
        rhs=app({(0,0):pref},app({(0,0):gu},chi))
        ok('normal annihilator factorization '+str(a),controls[a-4]==rhs)
    complex_obs=s.Matrix([[K.to_sympy(v.get(j,K.zero))for v in controls]for j in range(64)])
    _,cpiv=DomainMatrix.from_Matrix(complex_obs,extension=True).to_field().rref()
    complex_rank=len(cpiv)
    ok('complex annihilator exact rank5',complex_rank==5)
    obs=s.Matrix([[s.re(K.to_sympy(v.get(j,K.zero))).expand()for v in controls]for j in range(64)]+[[s.im(K.to_sympy(v.get(j,K.zero))).expand()for v in controls]for j in range(64)])
    B=s.Matrix([[0,0,0,1,1,4,-2,0,0,0],[1,0,0,0,0,0,0,1,0,0],[0,1,0,0,0,0,0,0,1,0],[0,0,0,1,1,-2,0,0,0,-2]]).T
    ok('four blind controls',obs*B==s.zeros(128,4));ok('blind controls independent',B.rank()==4)
    dm=DomainMatrix.from_Matrix(obs,extension=True).to_field();rr,piv=dm.rref();rank=len(piv)
    _,rowpiv=DomainMatrix.from_Matrix(obs[:,list(piv)].T,extension=True).to_field().rref()
    minor=obs[list(rowpiv),list(piv)];det=s.simplify(minor.det())
    ok('normal detector exact rank6',rank==6 and det!=0)
    gram=s.diag(*[s.Rational(1,d)for d in n['signs'][4:]])
    ok('blind control plane totally null',B.T*gram*B==s.zeros(4))
    comparator=[]
    for sign in [-1,1]:
        Q=s.Matrix([[(-normals[a][0][h]+sign*normals[a][1][h])/2 for h in range(4)]for a in range(10)])
        joined=B.row_join(Q).rank();comparator.append(joined)
        ok('not old null plane '+str(sign),joined>4)
    # Small diagnostics: exact obstruction, distinct-frequency survivor, singular escape.
    t,e=s.symbols('t e',real=True);q=s.Matrix([[0,1]]);v=s.Matrix([[0,0],[1,0]]);m=s.Matrix([[0,1],[0,0]])
    qe=s.Matrix([[s.sqrt(e),1]])
    ok('continuous nonsmooth quotient countercontrol',s.simplify(qe*(m+e*v)-s.sqrt(e)*qe)==s.zeros(1,2))
    aa,bb=s.symbols('a b');x=s.Matrix([[aa,bb]])
    ok('resonant first order inconsistent',(x*m+q*v)[0]==1)
    mm=s.diag(1,2);ff=s.Matrix([[0,1]]);xx=s.Matrix([[1,0]])
    ok('nonresonant tangent survivor',xx*mm+ff*v==2*xx)
    cc=s.symbols('c');f=-cc*t
    ok('moving resonant slope',s.diff(f,t)==-cc)
    lam=s.symbols('lam');response=cc*t*s.exp(lam*t)
    ok('forced secular response',s.simplify(s.diff(response,t)-lam*response-cc*s.exp(lam*t))==0)
    # Scalar row gives c4=i c5, excluding every nonzero REAL pair.
    u4,u5=s.symbols('u4 u5',real=True);pair=3*s.sqrt(2)*(s.I*u4+u5)/8
    ok('real pair norm detects both',s.expand(s.conjugate(pair)*pair)==s.Rational(9,32)*(u4**2+u5**2))
    deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py']
    return {'status':'PASS','checks_passed':len(checks),'checks':checks,'native':{'seed':enc(spin),'w0_support':enc(w0),'w1_support':enc(w1),'frequency':'w(k)=w0+w1/k, every real nonzero axial k','same_frequency_receiver':'3*sqrt(2)*I/(8*k)','normal_row1_receivers_at_k1':rows,'normal_detector_real_rank':rank,'normal_detector_complex_rank':complex_rank,'annihilator_spinor':enc(chi),'blind_control_basis_columns':[[int(v)for v in row]for row in B.tolist()],'nonzero_minor':{'rows':list(rowpiv),'cols':list(piv),'det':str(det)},'old_null_plane_joined_ranks':comparator},'principal_control':'F1=i*(gamma0 gamma1*FV/2)/k; R= X N1-gamma0 gamma1 X+FV; D1=R J, J_scalar=-I/5; R= D1 F exactly. Only first order claimed.','scope':'Completed frozen K95, fixed T45, all nonzero axial momenta; no source physical quotient, current, positivity, K77, arbitrary momentum rotation or PDE claim. Blind kernel is necessary only.','dependencies_sha256':{p:hashlib.sha256((r/p).read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=ROOT);ap.add_argument('--verify',action='store_true');args=ap.parse_args();r=args.repo.resolve();o=run(r);text=json.dumps(o,indent=2)+'\n';dest=r/'lab/process/dirac-quotient-deformation-certificates.json'
    if args.verify:assert dest.read_text()==text,'certificate drift'
    else:dest.write_text(text)
    print('PASS',o['checks_passed'],'exact checks; all axial frequencies; normal detector rank6')
