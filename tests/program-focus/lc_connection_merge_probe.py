#!/usr/bin/env python3
"""Exact fixed-quotient connection defect and minimal joint predictive closure.
SPECULATIVE finite coefficient test; no full D2 solution or physical norm.
"""
from pathlib import Path
from fractions import Fraction as F
import ast,json,hashlib,sys,argparse
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]

def run():
    checks=[]
    def ck(name,ok):
        assert ok,name
        checks.append(name)
    src=ROOT/'tests/program-focus/joint_view_cover_probe.py'
    ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT};tree=ast.parse(src.read_text())
    exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
    n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];qa,qm,qs=n['qa'],n['qm'],n['qs'];I=n['qI'];gam=n['qg']
    N=n['qinv'](n['qraw'](6));C=n['C45']
    def unpack(A):return {(i,j):{m:F(c)for m,c in v}for i,j,v in A}
    def pack(A):return [[i,j,[[m,str(c)]for m,c in sorted(v.items())]]for(i,j),v in sorted(A.items())]
    d=json.loads((ROOT/'lab/process/lc-predictive-merge-certificates.json').read_text());Z=unpack(d['natural_four_view']);M=unpack(d['natural_four_view_symbol']);H3=unpack(d['natural_to_R']);piv=d['pivot_columns']
    ck('inherited certificate dependencies',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in d['sha256'].items()))
    T45=qs(qm(gam[4],gam[5]),F(1,4))
    ck('owned connection vertex',C==comp(n['qinv'](n['qraw'](4)),{(j,j):T45 for j in range(15)}))
    JR={(p,j):I for j,p in enumerate(piv)};J=comp(JR,H3);Q=add({(i,i):I for i in range(15)},scale(comp(J,Z),-1))
    ck('old right inverse',comp(Z,J)=={(i,i):I for i in range(4)})
    ck('old principal intertwiner',comp(Z,N)==comp(M,Z))
    ck('old kernel projector',comp(Q,Q)==Q and not comp(Z,Q))
    defect=comp(comp(Z,C),Q);W=comp(Q,{(14,0):I});response=comp(comp(Z,C),W)
    ck('hidden scalar-slot witness',not comp(Z,W))
    ck('principal derivative remains hidden',not comp(comp(Z,N),W))
    ck('connection response is invertible gamma5 gamma6',response=={(3,0):qm(gam[5],gam[6])})
    ck('response square minus four',qm(response[3,0],response[3,0])==qs(I,-4))
    ck('projector defect nonzero',bool(defect))
    ck('planted old closure rejected',comp(comp(Z,C),Q)!={})
    # Reuse the owned exact Clifford row algorithm, with monomial pivots only.
    p=ROOT/'tests/program-focus/lc_predictive_merge_probe.py';tree=ast.parse(p.read_text());env={'qm':qm,'qs':qs,'qa':qa,'I':I}
    exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['rows','mat','lm','sub','inverse_blade','insert']],type_ignores=[]),str(p),'exec'),env)
    rows,mat,insert=[env[k]for k in ['rows','mat','insert']]
    basis=[];history={};idx=0
    for row in rows(Z,4):
        for j,v in row.items():history[idx,j]=v
        ck('initial independent row'+str(idx),insert(basis,row,{idx:I}));idx+=1
    rounds=[]
    for step in range(15):
        R=mat([r for _,r,_ in basis]);before=len(basis)
        for name,G in [('N',N),('C',C)]:
            for row in rows(comp(R,G),before):
                for j,v in row.items():history[idx,j]=v
                insert(basis,row,{idx:I});idx+=1
        rounds.append({'round':step,'before_blocks':before,'after_blocks':len(basis)})
        if len(basis)==before:break
    else:raise AssertionError('bounded joint closure not reached')
    R=mat([r for _,r,_ in basis]);piv=[p for p,_,_ in basis];m=len(basis);H=mat([h for _,_,h in basis]);Jr={(p,j):I for j,p in enumerate(piv)}
    ck('history reconstructs joint rows',comp(H,history)==R)
    ck('six full spinor pivots',m==6 and comp(R,Jr)=={(i,i):I for i in range(m)})
    ck('history lies in final row span',comp(comp(history,Jr),R)==history)
    decoder=comp(Z,Jr);ck('old readout exactly decoded',comp(decoder,R)==Z)
    BN=comp(comp(R,N),Jr);BC=comp(comp(R,C),Jr)
    ck('joint principal intertwiner',comp(BN,R)==comp(R,N))
    ck('joint connection intertwiner',comp(BC,R)==comp(R,C))
    ck('two independent closure expansions',[(r['before_blocks'],r['after_blocks'])for r in rounds]==[(4,5),(5,6),(6,6)])
    # Keep the original four observations and append independent rows only.
    b2=[];selected=rows(Z,4);added=[]
    for i,row in enumerate(selected):insert(b2,row,{i:I})
    for i,row in enumerate(rows(R,m)):
        if len(b2)==m:break
        j=len(selected)
        if insert(b2,row,{j:I}):selected.append(row);added.append(i)
    E=mat(selected);HE=mat([h for _,_,h in b2]);TE=comp(E,Jr)
    ck('extension retains old readout',rows(E,m)[:4]==rows(Z,4))
    ck('extension and row basis same quotient',comp(HE,E)==R and comp(TE,R)==E)
    ck('two-sided extension coordinate maps',comp(HE,TE)==comp(TE,HE)=={(i,i):I for i in range(m)})
    EN=comp(comp(TE,BN),HE);EC=comp(comp(TE,BC),HE)
    ck('extended N intertwiner',comp(EN,E)==comp(E,N))
    ck('extended C intertwiner',comp(EC,E)==comp(E,C))
    ck('new extension detects old hidden witness',bool(comp(E,W)))
    ck('planted principal-only minimum rejected',m!=d['observable_complex_dimension']//128)
    ck('planted response sign rejected',response!={(3,0):qs(qm(gam[5],gam[6]),-1)})
    T=comp({(0,3):I},comp(Z,C));TN=comp(T,N)
    natural=dict(Z);natural.update({(4,j):v for (_,j),v in T.items()});natural.update({(5,j):v for (_,j),v in TN.items()})
    bn=[]
    for i,row in enumerate(rows(natural,6)):
        ck('natural extension independent row'+str(i),insert(bn,row,{i:I}))
    Hnat=mat([h for _,_,h in bn]);Tnat=comp(natural,Jr)
    ck('natural extension normalized basis',mat([row for _,row,_ in bn])==R)
    ck('natural extension two-sided coordinates',comp(Hnat,Tnat)==comp(Tnat,Hnat)=={(i,i):I for i in range(m)})
    nn=comp(comp(Tnat,BN),Hnat);nc=comp(comp(Tnat,BC),Hnat)
    ck('natural six-view principal closure',comp(nn,natural)==comp(natural,N))
    ck('natural six-view connection closure',comp(nc,natural)==comp(natural,C))
    deps=['lab/process/lc-connection-merge-preregistration-2026-12-17.json','lab/process/lc-predictive-merge-certificates.json','lab/process/lc-conserved-merge-certificates.json','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/lc_predictive_merge_probe.py','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md']
    return {'outcome':'RULED OUT','secondary':'ESTABLISHED minimal common N6,C4(T45) predictive quotient dimension768; not a physical or single-fixed-lambda minimum.',
      'checks':checks,'check_count':len(checks),'old_dimension':512,'joint_dimension':128*m,'additional_coordinates':128*(m-4),'joint_kernel_dimension':1920-128*m,
      'rounds':rounds,'pivot_columns':piv,'witness':pack(W),'witness_response':pack(response),'kernel_defect':pack(defect),'R':pack(R),'history':pack(history),'history_to_R':pack(H),
      'joint_N':pack(BN),'joint_C':pack(BC),'old_decoder':pack(decoder),'extended_readout':pack(E),'extended_N':pack(EN),'extended_C':pack(EC),'added_R_rows':added,
      'natural_readout':pack(natural),'natural_N':pack(nn),'natural_C':pack(nc),
      'scope':'SPECULATIVE frozen principal plus one owned connection variation. L=-iN6-lambda C. No on-shell perturbed background, full lower operator, physical norm/current or native domain supplied.',
      'sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();r=run();p=ROOT/'lab/process/lc-connection-merge-certificates.json'
    if args.write:p.write_text(json.dumps(r,indent=2)+'\n')
    else:assert json.loads(p.read_text())==r
    print(json.dumps({k:r[k]for k in ['outcome','secondary','check_count','rounds','witness','witness_response']}))
