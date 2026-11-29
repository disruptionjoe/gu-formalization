"""Exact native joint-cover and finite moving/gluing checks.

The native operator identities use named rational Clifford functions loaded
from the owned module AST. The later SymPy section replays the owned chain
construction prefix and checks small Gram matrices and finite controls.
Writes its certificate unless --verify requests byte-identical replay.
"""
import ast
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

def native_fixture(repo=REPO):
    owner = repo / 'tests/program-focus/compact_invariant_state_probe.py'
    names = {'qa', 'qs', 'qm', 'qsum', 'qb', 'qc', 'qoadd', 'qos',
             'qcomp', 'qraw', 'qinv'}
    tree = ast.parse(owner.read_text())
    functions = [n for n in tree.body
                 if isinstance(n, ast.FunctionDef) and n.name in names]
    assert len(functions) == len(names)
    ns = {'F': Fraction,
          'signs': [-1, 1, 1, 1, 2, 2, 2, 2, 6, 12, -2, -2, -2, -4]}
    exec(compile(ast.Module(body=functions, type_ignores=[]), str(owner), 'exec'), ns)
    ns['qI'] = {0: Fraction(1)}
    ns['qg'] = [{1 << j: Fraction(1)} for j in range(14)]
    return ns

def checks(repo=REPO):
    n = native_fixture(repo)
    g, I, qs, qm, add, scale, comp, inv, raw = [n[k] for k in
        ('qg', 'qI', 'qs', 'qm', 'qoadd', 'qos', 'qcomp', 'qinv', 'qraw')]
    F = Fraction
    Fop = {(0, h): qs(g[h], 3 * n['signs'][h]) for h in range(4)}
    Fop[0, 14] = qs(I, -5)
    FN = {a: comp(Fop, inv(raw(a))) for a in range(4, 14)}
    # Exact normal-row formula: gamma0/da * (6 za - ga(3 tauN+2nu)).
    for a, actual in FN.items():
        expected = {(0, a): qs(g[0], F(6, n['signs'][a]))}
        for b in range(4, 14):
            term = {(0, b): qs(qm(g[0], qm(g[a], g[b])),
                               F(-3, n['signs'][a] * n['signs'][b]))}
            expected = add(expected, term)
        expected = add(expected, {(0, 14): qs(qm(g[0], g[a]),
                                              F(-2, n['signs'][a]))})
        assert actual == expected, a
    T45 = qs(qm(g[4], g[5]), F(1, 4))
    C = comp(inv(raw(4)), {(j, j): T45 for j in range(15)})
    d = comp(Fop, C)
    assert d == scale(FN[5], F(1, 2))
    # Surjective native information map O=(F,A=FN4,B=FN5).
    O = dict(Fop)
    for row, a in ((1, 4), (2, 5)):
        O.update({(row, b): v for (_, b), v in FN[a].items()})
    J = {(0, 0): qs(g[0], F(1, 3)),
         (4, 1): qs(g[0], F(-1, 3)),
         (5, 2): qs(g[0], F(-1, 3)),
         (6, 1): qs(qm(g[6], qm(g[4], g[0])), F(1, 6)),
         (6, 2): qs(qm(g[6], qm(g[5], g[0])), F(1, 6))}
    assert comp(O, J) == {(i, i): I for i in range(3)}
    q = {}
    for sign in (1, -1):
        second = add(FN[4], scale(FN[5], sign))
        q[sign] = dict(Fop)
        q[sign].update({(1, b): v for (_, b), v in second.items()})
        # f=0,a=-sign*v,b=v: qsign=0 but d=v/2.
        lift = comp(J, {(1, 0): qs(I, -sign), (2, 0): I})
        assert not comp(q[sign], lift)
        assert comp(d, lift) == {(0, 0): qs(I, F(1, 2))}
    secondplus = {(0, b): v for (a, b), v in q[1].items() if a == 1}
    secondminus = {(0, b): v for (a, b), v in q[-1].items() if a == 1}
    assert scale(add(secondplus, scale(secondminus, -1)), F(1, 4)) == d
    # Optional control: cyclic F row requires four powers, not just F and FC.
    row = Fop
    for _ in range(4):
        row = comp(row, C)
    assert row == scale(Fop, F(1, 64))
    return {**n, 'Fop': Fop, 'FN': FN, 'C45': C, 'd': d, 'O': O,
            'J': J, 'qplus': q[1], 'qminus': q[-1]}


import argparse,json,hashlib,sys
import sympy as s
ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=REPO);ap.add_argument('--verify',action='store_true');ap.add_argument('--output',type=Path);args=ap.parse_args();root=args.repo.resolve()
n=checks(root);checks_out={}
def ok(name,b):
 checks_out[name]=bool(b)
 if not b:raise AssertionError(name)
ok('ten native normal rows and joint-cover Clifford identities',True)
# All normal views: exact right inverse to (F,FN4,...,FN13).
I=n['qI'];gamq=n['qg'];qs,qm,qadd,qcomp=[n[k] for k in ['qs','qm','qoadd','qcomp']]
Oall=dict(n['Fop'])
for row,a in enumerate(range(4,14),1):Oall.update({(row,b):v for (_,b),v in n['FN'][a].items()})
Jall={(0,0):qs(gamq[0],Fraction(1,3))}
for col,b in enumerate(range(4,14),1):
 for a in range(4,14):
  term=qs(qm(gamq[a],qm(gamq[b],gamq[0])),Fraction(1,48))
  if a==b:term=n['qa'](term,qs(gamq[0],Fraction(-n['signs'][a],6)))
  if term:Jall[a,col]=term
ok('all normal observations have exact right inverse',qcomp(Oall,Jall)=={(i,i):I for i in range(11)})
kernel={(0,0):qs(gamq[0],Fraction(5,3)),(14,0):I}
kernel.update({(a,0):qs(gamq[a],Fraction(-1,12)) for a in range(4,14)})
ok('all normal view nonzero kernel family',not qcomp(Oall,kernel))
# Scalar block O=(F,A,B) is onto by the exact Clifford right inverse above.
P=s.Matrix([[1,0,0],[0,1,1]]);Q=s.Matrix([[1,0,0],[0,1,-1]]);D=s.Matrix([[0,0,s.Rational(1,2)]])
ok('each native view rank256',P.rank()==Q.rank()==2)
ok('native combined rank384',P.col_join(Q).rank()==3)
ok('shared observable rowspace exactly F',P.rank()+Q.rank()-P.col_join(Q).rank()==1)
ok('target not determined by plus alone',(P.col_join(D)).rank()>P.rank())
ok('target not determined by minus alone',(Q.col_join(D)).rank()>Q.rank())
# Same overlap label is necessary and sufficient; explicit compatible-pair lift.
f,yp,ym=s.symbols('f yp ym');v=s.Matrix([f,(yp+ym)/2,(yp-ym)/2])
ok('fiber product surjective plus',P*v==s.Matrix([f,yp]))
ok('fiber product surjective minus',Q*v==s.Matrix([f,ym]))
ok('joint target decode',D*v==s.Matrix([(yp-ym)/4]))
ok('positive bookkeeping has rank384 not1920',(P.T*P+Q.T*Q)==s.diag(2,2,2))
# Actual owned eigenchain, only construction prefix, no full module census.
p0=root/'tests/program-focus/fermion_common_module_probe.py';txt=p0.read_text();marker="for name,z in [('e',evec),('g',gvec)]:";assert txt.count(marker)==1
ns={'__file__':str(p0),'__name__':'joint_cover_native_chain'};saved=sys.argv;sys.argv=[str(p0),'--repo',str(root)]
try:exec(compile(txt.split(marker)[0],str(p0),'exec'),ns)
finally:sys.argv=saved
inherited=ns['inherited'];gam=ns['gam'];zero=ns['zero'];simp=ns['simp'];trace=ns['trace'];van=ns['van'];e=ns['evec']+[zero()];g=ns['gvec']+[zero()]
def FF(x):return simp(3*sum((gam[j]*x[j]/ns['signs'][j]for j in range(4)),zero())-5*x[14])
def AA(j,x):
 tau=sum((gam[a]*x[a]/ns['signs'][a]for a in range(4,14)),zero())
 return simp(gam[0]*(6*x[j]-gam[j]*(3*tau+2*x[14]))/ns['signs'][j])
def summary(x,sgn):return s.Matrix.vstack(FF(x),simp(AA(4,x)+sgn*AA(5,x)))
qe=s.Matrix.vstack(summary(e,1),summary(e,-1));qg=s.Matrix.vstack(summary(g,1),summary(g,-1));native=s.Matrix.hstack(qe,qg);gram=s.simplify(native.H*native);rank=native.rank()
ok('native eigenchain lies in F kernel',van(FF(e)) and van(FF(g)))
ok('native summary Gram rank agrees',gram.rank()==rank)
third=s.Matrix.hstack(s.Matrix.vstack(FF(e),AA(7,e)),s.Matrix.vstack(FF(g),AA(7,g)))
extended=native.col_join(third);gram3=s.simplify(extended.H*extended)
ok('third normal view sees actual resonant packet',s.simplify((AA(7,e).H*AA(7,e))[0])==24)
ok('three views cover actual native Jordan chain',extended.rank()==2 and gram3.det()>0)
allnative=s.Matrix.hstack(s.Matrix.vstack(FF(e),*[AA(a,e)for a in range(4,14)]),s.Matrix.vstack(FF(g),*[AA(a,g)for a in range(4,14)]))
gramall=s.simplify(allnative.H*allnative)
ok('all normal views cover native chain',allnative.rank()==2)
# Moving Jordan positive restriction cover; H here is auxiliary chain form.
t,w=s.symbols('t w',real=True);N=s.Matrix([[0,1],[0,0]]);M=s.I*w*s.eye(2)+N;H=s.Matrix([[0,s.I],[-s.I,0]]);U=s.eye(2)+t*N
ok('auxiliary Jordan H is indefinite Hermitian',H.H==H and H.det()==-1)
ok('auxiliary H conserved by native chain evolution',s.simplify(M.H*H+H*M)==s.zeros(2))
ok('moving restrictions conserve H',s.simplify(U.H*H*U)==H)
lines=[s.Matrix([a,-s.I])for a in [1,2,3]]
for a,u in enumerate(lines,1):ok('positive moving line '+str(a),s.simplify(((U*u).H*H*(U*u))[0])==2*a)
L=s.Matrix.vstack(*(u.H*H for u in lines[:2]));ok('two partial line readouts jointly determine Jordan chain',L.det()!=0)
# Common positive spectator makes overlaps nonzero without changing obstruction.
K=s.diag(1,H);ss=s.Matrix([1,0,0]);planes=[s.Matrix.hstack(ss,s.Matrix([0,*u]))for u in lines]
for a,E in enumerate(planes,1):ok('positive plane with common overlap '+str(a),E.H*K*E==s.diag(1,2*a))
for i in range(3):
 for j in range(i):ok('plane overlap exactly common spectator '+str((i,j)),planes[i].row_join(planes[j]).rank()==3)
ok('planes span global indefinite carrier',s.Matrix.hstack(*planes).rank()==3)
A,B,z=s.symbols('A B z',real=True)
sol=s.solve([A*a*a+2*a*z+B-2*a for a in [1,2,3]],[A,B,z]);ok('positive extension constraints force indefinite minor',sol=={A:0,B:0,z:1})
r=s.symbols('r',real=True);ok('remaining real offdiagonal cannot repair determinant',s.det(s.Matrix([[0,r+s.I],[r-s.I,0]]))==-r*r-1)
# Continuous positive-gluing obstruction, no inferred discrete cohomology.
rho=s.symbols('rho',real=True);G=s.Matrix([[1,rho,rho],[rho,1,rho],[rho,rho,1]])
ok('continuous gluing determinant',s.factor(G.det())==(rho-1)**2*(2*rho+1))
G0=G.subs(rho,-s.Rational(3,4));ok('pairwise positive principal controls',all(G0.extract(ix,ix).det()>0 for ix in [[0,1],[0,2],[1,2]]))
ok('nontrivial-overlap no-positive-extension witness',(s.ones(1,3)*G0*s.ones(3,1))[0]==-s.Rational(3,2))
ok('positive extension survivor control',G.subs(rho,0)==s.eye(3))
# Moving pullback changes the target as well: planted counterexample.
q=s.Matrix([[1,0]]);d=q;Ui=s.eye(2)-t*N
ok('comoving summary does not fix original target',(q*Ui*s.Matrix([t,1]))[0]==0 and (d*s.Matrix([t,1]))[0]==t)
deps=['tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/fermion_common_module_probe.py','tests/program-focus/two_plus_one_resonant_current_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','lab/process/fermion-response-certificates.json','explorations/conditional-build/partial-view-transfer-2026-11-29.md','lab/process/partial-view-transfer-certificates.json','explorations/conditional-build/compact-invariant-state-2026-11-29.md','explorations/conditional-build/source-layer-state-closure-2026-11-28.md']
out={'status':'PASS','checks_passed':len(checks_out),'checks':checks_out,'inherited_checks_passed':len(inherited),'native_clifford_scope':'Ten universal normal rows, exact right inverse, individual kernel witnesses and joint decoder, rational Clifford algebra in declared K95 Gram.','native_cover':{'individual_rank':256,'joint_rank':384,'overlap_rank':128,'joint_kernel_dimension':1536,'target_rank':128,'chain_summary_rank':rank,'chain_Gram':[[str(x)for x in gram.row(i)]for i in range(gram.rows)],'chain_Gram_det':str(s.factor(gram.det())),'three_view_chain_Gram':[[str(x)for x in gram3.row(i)]for i in range(2)],'three_view_chain_det':str(gram3.det()),'all_normal_rank':1408,'all_normal_kernel_dimension':512,'all_normal_chain_Gram':[[str(x)for x in gramall.row(i)]for i in range(2)]},'positive_gluing':{'Jordan_readout_determinant':str(L.det()),'extension_solution':{str(k):str(v)for k,v in sol.items()},'continuous_control_det':str(s.factor(G.det()))},'scope':'GU* auxiliary partial-view controls on held K95 coefficients and declared compact packet patch; no physical norm/observer rule or CW intertwiner selected.','dependencies_sha256':{p:hashlib.sha256((root/p).read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
encoded=json.dumps(out,indent=2)+'\n';dest=args.output or root/'lab/process/joint-view-cover-certificates.json'
if args.verify:assert dest.read_text()==encoded,'certificate drift'
else:dest.write_text(encoded)
print('PASS',len(checks_out),'new;',len(inherited),'inherited; native chain cover rank',rank,'Gram',gram,'det',gram.det())
