#!/usr/bin/env python3
"""Native horizontal compact module certificate, using multiplicity-30 blocks.

Writes only the requested certificate output. Run serialized. The only
large carrier objects are sparse Clifford-block operators; no dense 1920-square
matrix, spectrum, commutant, or rank calculation is formed.

Exact rational Clifford identities give the invariant W=ker(3Gamma_H−5nu).
A nonzero844-minor and the independent parabolic upper bound certify a full
parabolic corner.  Original-word reach certificates prove every nonzero
invariant module in each auxiliary operator grade contains W in that grade.  This is NOT
irreducibility of the whole grade, and does not classify graphs between grades.

Safe lift: all coefficients are in Q(i,sqrt2,sqrt3), with p=97 and roots
(22,14,10).  Only nonzero modular minors giving an ambient-dimension upper
bound are lifted.  Modular membership/rank deficits remain scouting evidence.
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('VECLIB_MAXIMUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import argparse, ast, hashlib, json, sys, time
import sympy as s
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import numpy as np

ap=argparse.ArgumentParser()
ap.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2])
ap.add_argument('--output',type=Path)
ap.add_argument('--algebra',action='store_true',default=True,help='attempt full 30x30 corner algebra after cheap seed closure')
ap.add_argument('--max-seconds',type=float,default=90)
ap.add_argument('--max-products',type=int,default=100000)
args=ap.parse_args(); root=args.repo.resolve(); start=time.perf_counter(); p=97
args.algebra=True
checks={}
def ok(n,v):
    checks[n]=bool(v)
    if not v: raise AssertionError(n)
def progress(s): print(s,flush=True)
def fp(x):
    x=F(x); return x.numerator*pow(x.denominator%p,-1,p)%p
def digest(a):return hashlib.sha256(np.asarray(a,dtype='<i8').tobytes()).hexdigest()
def timeout():return time.perf_counter()-start>args.max_seconds

# Reuse exactly the owned geometry/Clifford prefix, before any rank computation.
native=root/'tests/program-focus/local_dual_closure_second_fundamental_form_probe.py'
txt=native.read_text(); marker='B=project(A)'; ok('unique native prefix marker',txt.count(marker)==1)
ns={'__file__':str(native),'__name__':'compact_native_inputs'}
saved=sys.argv;sys.argv=[str(native),'--repo',str(root)]
try:exec(compile(txt.split(marker)[0],str(native),'exec'),ns)
finally:sys.argv=saved
gam=ns['gamma']; normals=ns['normals']; ds=[int(ns['D'][i][i])for i in range(10)]
eta=[-1,1,1,1]; signs=eta+ds; E=np.eye(128,dtype=np.int64)

# Sparse Clifford blades, using the ACTUAL unnormalised K95 Gram.
I={0:1}; Z={}; gg=[{1<<i:1}for i in range(14)]
def add(a,b):
    c=dict(a)
    for k,v in b.items():c[k]=(c.get(k,0)+v)%p
    return {k:v for k,v in c.items()if v}
def scale(a,c):return {k:(v*c)%p for k,v in a.items()if(v*c)%p}
def mul(a,b):
    c={}
    for x,u in a.items():
        for y,v in b.items():
            sg=(-1)**sum((y&((1<<j)-1)).bit_count()for j in range(14)if(x>>j)&1)
            for j in range(14):
                if(x&y)&(1<<j):sg*=signs[j]
            k=x^y;c[k]=(c.get(k,0)+u*v*sg)%p
    return {k:v for k,v in c.items()if v}
def summ(xs):
    r={}
    for x in xs:r=add(r,x)
    return r
def clean(A):return {k:v for k,v in A.items()if v}
def block(A,a,b):return A.get((a,b),{})
def raw(j):
    """Full unit-weight raw A(dx^j), including NW/NE/SW/SE."""
    out={};cj=scale(gg[j],eta[j])
    for a in range(14):
        for b in range(14):
            v={}
            if a==b:v=add(v,cj)
            if a==j:v=add(v,scale(gg[b],-fp(F(1,signs[b]))))
            v=add(v,scale(mul(gg[a],mul(cj,gg[b])),fp(F(1,signs[b]))))
            if b==j:v=add(v,scale(gg[a],-eta[j]))
            if v:out[a,b]=v
    out[j,14]=I;out[14,j]=scale(I,eta[j]);out[14,14]=scale(cj,fp(F(-11,12)))
    return clean(out)
def inverse_time(Y):
    """Owned exact full inverse, applied columnwise to Clifford blocks."""
    out={}
    for b in range(15):
        nu=block(Y,0,b)
        z0=add(scale(mul(gg[0],nu),fp(F(11,12))),scale(block(Y,14,b),-1))
        K=summ(scale(mul(gg[a],mul(gg[0],block(Y,a,b))),fp(F(1,signs[a])))for a in range(1,14))
        out[14,b]=nu;out[0,b]=z0
        for a in range(1,14):out[a,b]=add(mul(gg[0],block(Y,a,b)),scale(mul(gg[a],K),fp(F(-1,12))))
    return clean(out)
def op_scale(A,c):return clean({k:scale(v,c)for k,v in A.items()})
def op_add(A,B):
    return clean({k:add(A.get(k,{}),B.get(k,{}))for k in set(A)|set(B)})
def op_comp(A,B):
    out={}
    byrow={}
    for (b,c),v in B.items():byrow.setdefault(b,[]).append((c,v))
    for(a,b),u in A.items():
        for c,v in byrow.get(b,[]):out[a,c]=add(out.get((a,c),{}),mul(u,v))
    return clean(out)
ID={(a,a):I for a in range(15)}
A0=raw(0)
ok('raw temporal NW row cancels on every column',all(not block(A0,0,b)for b in range(14)))
ok('full inverse composed with raw time is identity',inverse_time(A0)==ID)
N=[inverse_time(raw(j))for j in (1,2,3)]

# Actual raw lower operator C_h=B_h-gamma_h G, C_n=A_n-gamma_n G.
A={};G={};C={}
for n in range(10):
    for j in range(4):
        A[n,j]=summ(scale(gg[h],fp(-F(1,2)*eta[h]*eta[j]*normals[n][j][h]))for h in range(4))
for j in range(4):G[j]=summ(scale(mul(gg[n+4],A[n,j]),fp(F(1,ds[n])))for n in range(10))
for h in range(4):
    for j in range(4):
        bh=summ(scale(gg[n+4],fp(F(1,2)*eta[j]*normals[n][j][h]/ds[n]))for n in range(10))
        C[h,j]=add(bh,scale(mul(gg[h],G[j]),-1))
for n in range(10):
    for j in range(4):C[n+4,j]=add(A[n,j],scale(mul(gg[n+4],G[j]),-1))
C=clean(C)
L=op_scale(inverse_time(C),-1)
ops={'N1':N[0],'N2':N[1],'N3':N[2],'L':L}
for name,X in ops.items():
    ok('auxiliary operator grade parity '+name,all((m.bit_count()%2)==int((a==14)!=(b==14))for(a,b),v in X.items()for m in v))
ok('all actual NW raw blocks odd',all(m.bit_count()%2==1 for j in range(4)for(a,b),v in raw(j).items()if a<14 and b<14 for m in v))
ok('all actual lower raw blocks odd',all(a<14 and b<14 and m.bit_count()%2==1 for(a,b),v in C.items()for m in v))

# CHARACTERISTIC-ZERO rational Clifford certificate.  The native Gram is
# rational; no spin-matrix representation or modular membership is needed for
# these complete operator identities.  Scalar F below is the actual
# contraction F(z,nu)=3 Gamma_H z-5nu, not the literal multi-slot readout q.
def qa(a,b):
    c=dict(a)
    for k,v in b.items():c[k]=c.get(k,F(0))+v
    return {k:v for k,v in c.items()if v}
def qs(a,c):return {k:v*F(c)for k,v in a.items()if v*F(c)}
def qm(a,b):
    c={}
    for x,u in a.items():
        for y,v in b.items():
            sg=(-1)**sum((y&((1<<j)-1)).bit_count()for j in range(14)if(x>>j)&1)
            for j in range(14):
                if(x&y)&(1<<j):sg*=signs[j]
            k=x^y;c[k]=c.get(k,F(0))+u*v*sg
    return {k:v for k,v in c.items()if v}
def qsum(xs):
    r={}
    for x in xs:r=qa(r,x)
    return r
qI={0:F(1)};qg=[{1<<j:F(1)}for j in range(14)]
def qb(A,a,b):return A.get((a,b),{})
def qc(A):return {k:v for k,v in A.items()if v}
def qoadd(A,B):return qc({k:qa(A.get(k,{}),B.get(k,{}))for k in set(A)|set(B)})
def qos(A,c):return qc({k:qs(v,c)for k,v in A.items()})
def qcomp(A,B):
    out={};br={}
    for(b,c),v in B.items():br.setdefault(b,[]).append((c,v))
    for(a,b),u in A.items():
        for c,v in br.get(b,[]):out[a,c]=qa(out.get((a,c),{}),qm(u,v))
    return qc(out)
def qraw(j):
    out={};cj=qs(qg[j],F(1,signs[j]));ij=F(1,signs[j])
    for a in range(14):
        for b in range(14):
            v={}
            if a==b:v=qa(v,cj)
            if a==j:v=qa(v,qs(qg[b],-F(1,signs[b])))
            v=qa(v,qs(qm(qg[a],qm(cj,qg[b])),F(1,signs[b])))
            if b==j:v=qa(v,qs(qg[a],-ij))
            if v:out[a,b]=v
    out[j,14]=qI;out[14,j]=qs(qI,ij);out[14,14]=qs(cj,F(-11,12))
    return qc(out)
def qinv(Y):
    out={}
    for b in range(15):
        nu=qb(Y,0,b);out[14,b]=nu
        out[0,b]=qa(qs(qm(qg[0],nu),F(11,12)),qs(qb(Y,14,b),-1))
        K=qsum(qs(qm(qg[a],qm(qg[0],qb(Y,a,b))),F(1,signs[a]))for a in range(1,14))
        for a in range(1,14):out[a,b]=qa(qm(qg[0],qb(Y,a,b)),qs(qm(qg[a],K),F(-1,12)))
    return qc(out)
qA={};qG={};qC={};qBH={}
for n in range(10):
    for j in range(4):qA[n,j]=qsum(qs(qg[h],-F(1,2)*eta[h]*eta[j]*normals[n][j][h])for h in range(4))
for j in range(4):qG[j]=qsum(qs(qm(qg[n+4],qA[n,j]),F(1,ds[n]))for n in range(10))
for h in range(4):
    for j in range(4):
        qBH[h,j]=qsum(qs(qg[n+4],F(1,2)*eta[j]*normals[n][j][h]/ds[n])for n in range(10))
        qC[h,j]=qa(qBH[h,j],qs(qm(qg[h],qG[j]),-1))
for n in range(10):
    for j in range(4):qC[n+4,j]=qa(qA[n,j],qs(qm(qg[n+4],qG[j]),-1))
qC=qc(qC);qL=qos(qinv(qC),-1)
qF={(0,h):qs(qg[h],3*eta[h])for h in range(4)};qF[0,14]=qs(qI,-5)
qJ={(h,0):qs(qg[h],F(1,2))for h in range(4)};qJ[14,0]=qI
ok('RATIONAL full temporal inverse',qinv(qraw(0))=={(a,a):qI for a in range(15)})
ok('RATIONAL F right inverse Jhalf',qcomp(qF,qJ)=={(0,0):qI})
for j in range(1,4):
    qNj=qinv(qraw(j));right={key:qm(qm(qg[0],qg[j]),v)for key,v in qF.items()}
    ok('RATIONAL F horizontal principal intertwiner '+str(j),qcomp(qF,qNj)==right)
    ok('RATIONAL Jhalf principal splitting '+str(j),qcomp(qNj,qJ)=={key:qm(v,qm(qg[0],qg[j]))for key,v in qJ.items()})
ok('RATIONAL F actual lower zero',not qcomp(qF,qL))
ok('RATIONAL actual lower destroys principal splitting',bool(qcomp(qL,qJ)))
for j in range(4):
    hb=qsum(qs(qm(qg[h],qBH[h,j]),eta[h])for h in range(4))
    ok('RATIONAL actual shape trace identity '+str(j),hb==qG[j])
for a in range(10):
    for b in range(a+1,10):
        if ds[a]*ds[b]<0:continue
        t=qm(qg[a+4],qg[b+4]);opT={(j,j):t for j in range(15)}
        ok('RATIONAL F compact intertwiner '+str((a,b)),qcomp(qF,opT)=={key:qm(t,v)for key,v in qF.items()})
# One normal primitive is enough to invalidate extending the horizontal
# quotient to all14 ambient connection legs. Covectors are correctly raised.
qN4=qinv(qraw(4));z5={(5,0):qI}
normal_defect=qcomp(qF,qcomp(qN4,z5))
ok('RATIONAL normal-leg state belongs kerF',not qcomp(qF,z5))
ok('RATIONAL normal-leg exact nonzero defect',normal_defect=={(0,0):qs(qm(qg[0],qm(qg[4],qg[5])),F(-3,4))})
t45=qs(qm(qg[4],qg[5]),F(1,4));opT45={(j,j):t45 for j in range(15)}
ok('RATIONAL actual compact normal vertex defect',qcomp(qF,qcomp(qN4,qcomp(opT45,z5)))=={(0,0):qs(qg[0],F(3,4))})
qID={(a,a):qI for a in range(15)};qPW=qoadd(qID,qos(qcomp(qJ,qF),-1))
normal_leg_results={}
for n in range(4,14):
    bad=qcomp(qF,qcomp(qinv(qraw(n)),qPW))
    normal_leg_results[str(n)]={'F_kernel_preserved':not bool(bad),'nonzero_Clifford_blocks':len(bad)}
def reduce_qop(X):return {key:{m:fp(c)for m,c in v.items()if fp(c)}for key,v in X.items()}
ok('RATIONAL and MODULAR actual lower agree',reduce_qop(qL)==L)
Fop=reduce_qop(qF);Jhalf=reduce_qop(qJ)

# Known survivors are also proved over Q, not inferred from modular zeros.
qfree={(n+4,0):qg[n+4]for n in range(10)};qfree[14,0]=qs(qI,10)
ok('RATIONAL free branch lower zero',not qcomp(qL,qfree))
for j in range(1,4):
    right={key:qm(v,qm(qg[0],qg[j]))for key,v in qfree.items()}
    ok('RATIONAL free branch principal invariant '+str(j),qcomp(qinv(qraw(j)),qfree)==right)
for a in range(1,6):
    qa_embed={(4,0):qg[4],(a+4,0):qs(qg[a+4],-1)}
    ok('RATIONAL positive kernel lower zero '+str(a),not qcomp(qL,qa_embed))
    for j in range(1,4):
        right={key:qm(v,qm(qg[0],qg[j]))for key,v in qa_embed.items()}
        ok('RATIONAL positive kernel principal '+str((a,j)),qcomp(qinv(qraw(j)),qa_embed)==right)
    for b in range(6,10):
        for c in range(b+1,10):
            tt=qm(qg[b+4],qg[c+4]);optt={(j,j):tt for j in range(15)}
            ok('RATIONAL negative compact preserves positive kernel '+str((a,b,c)),qcomp(optt,qa_embed)=={key:qm(v,tt)for key,v in qa_embed.items()})

# Explicit monomial representation of each Clifford blade, cached lazily.
gp=[np.argmax(g!=0,axis=1)for g in gam]
gv=[g[np.arange(128),q]for g,q in zip(gam,gp)]
bc={0:(np.arange(128),np.ones(128,dtype=np.int64))}
def blade(m):
    if m not in bc:
        perm=np.arange(128);val=np.ones(128,dtype=np.int64)
        for j in range(14):
            if(m>>j)&1:val=val*gv[j][perm]%p;perm=gp[j][perm]
        bc[m]=(perm,val)
    return bc[m]
def spin(v,x):
    y=np.zeros_like(x)
    for m,c in v.items():
        pm,va=blade(m);y=(y+c*va*x[pm])%p
    return y
def apply(X,x):
    y=np.zeros_like(x)
    for(a,b),v in X.items():y[a]=(y[a]+spin(v,x[b]))%p
    return y
def tr(x):return sum((spin(scale(gg[a],fp(F(1,signs[a]))),x[a])for a in range(14)),np.zeros(128,dtype=np.int64))%p
def qzero(x):return not np.any(x[:4])and not np.any(x[14])and not np.any(tr(x))
def M(x):return (apply(L,x)-22*apply(N[0],x))%p # k=(1,0,0), actual PDE time sign

# Native witness: parse the owned exact number-field coefficients without floats.
def field_expr(s):
    def rec(n):
        if isinstance(n,ast.Constant):return int(n.value)%p
        if isinstance(n,ast.Name)and n.id=='I':return 22
        if isinstance(n,ast.UnaryOp):return(-rec(n.operand)if isinstance(n.op,ast.USub)else rec(n.operand))%p
        if isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id=='sqrt':return {2:14,3:10,6:14*10%p}[int(n.args[0].value)]
        if isinstance(n,ast.BinOp):
            a,b=rec(n.left),rec(n.right)
            if isinstance(n.op,ast.Add):return(a+b)%p
            if isinstance(n.op,ast.Sub):return(a-b)%p
            if isinstance(n.op,ast.Mult):return a*b%p
            if isinstance(n.op,ast.Div):return a*pow(b,-1,p)%p
        raise ValueError(ast.dump(n))
    return rec(ast.parse(s,mode='eval').body)
cert=json.loads((root/'lab/process/fermion-response-certificates.json').read_text())
psi=np.zeros(128,dtype=np.int64)
for i,v in cert['spinor_support']:psi[i]=field_expr(v)
omega=np.array([(-1)**i.bit_count()%p for i in range(128)],dtype=np.int64)
alpha=scale(mul(gg[0],gg[1]),-1)
Q=[]
for h in range(4):Q.append(summ(scale(gg[n+4],fp((-normals[n][0][h]+normals[n][1][h])/F(2*ds[n])))for n in range(10)))
witnesses={}
for grade,ps in [(1,psi),(-1,spin(gg[2],psi))]:
    tag=str(grade)
    ok('witness auxiliary operator grade '+tag,np.array_equal(omega*ps%p,grade*ps%p))
    ok('common normal annihilator '+tag,all(not np.any(spin(v,ps))for v in Q))
    d=np.zeros((15,128),dtype=np.int64);d[0]=ps;d[1]=ps
    low=apply(L,d)
    ok('full lower literal observed zero '+tag,qzero(low))
    ok('principal observed null mode '+tag,qzero((-22*apply(N[0],d)-22*d)%p))
    r=(M(M(d))+d)*pow(44,-1,p)%p
    g=(M(d)+22*d)*pow(44,-1,p)%p
    ok('actual eigen receiver '+tag,not np.any((M(r)-22*r)%p))
    ok('actual generalized equation '+tag,not np.any((M(g)-22*g-r)%p))
    ok('actual receiver hidden '+tag,qzero(r))
    expected=-(ps+spin(alpha,ps))*pow(4,-1,p)%p
    ok('R3 equals minus half Pplus psi '+tag,np.array_equal(r[7],expected))
    ok('both grade receiver nonzero '+tag,np.any(r[7]))
    witnesses[grade]={'d':d,'r':r,'g':g}
    # Project to the +alpha eigenspace BEFORE making the longitudinal input.
    # This puts the entire Jordan chain inside W=kerF, with R3=-psi_hat/2.
    phat=(ps+spin(alpha,ps))*pow(2,-1,p)%p
    dw=np.zeros((15,128),dtype=np.int64);dw[0]=phat;dw[1]=phat
    rw=(M(M(dw))+dw)*pow(44,-1,p)%p;gw=(M(dw)+22*dw)*pow(44,-1,p)%p
    ok('W Jordan initial F zero '+tag,not np.any(apply(Fop,dw)))
    ok('W Jordan generalized F zero '+tag,not np.any(apply(Fop,gw)))
    ok('W Jordan receiver F zero '+tag,not np.any(apply(Fop,rw)))
    ok('W Jordan eigen equation '+tag,not np.any((M(rw)-22*rw)%p))
    ok('W Jordan generalized equation '+tag,not np.any((M(gw)-22*gw-rw)%p))
    ok('W Jordan receiver exact nonzero component '+tag,np.array_equal(rw[7],-phat*pow(2,-1,p)%p)and np.any(phat))
    witnesses[grade].update({'W_d':dw,'W_r':rw,'W_g':gw})

# Source-grade/normal-weight slots.  Normal Pauli bits are the low five bits.
types={n:(n>>2).bit_count()%2*2+(n&3).bit_count()%2 for n in range(32)}
weights_by_type={a:[n for n in range(32)if types[n]==a]for a in range(4)}
ok('four compact types each eight weights',all(len(v)==8 for v in weights_by_type.values()))
indices={}
for grade in (1,-1):
    for n in range(32):
        idx=[]
        for a in range(15):
            hs=[h for h in range(4)if((-1)**(h.bit_count()+n.bit_count()))*(1 if a<14 else -1)==grade]
            idx.extend(a*128+32*h+n for h in hs)
        indices[grade,n]=np.array(idx,dtype=np.int64)
        ok('weight slot dimension '+str((grade,n)),len(idx)==30)

# All21 actual compact generators are monomial root transports, scalar on the
# multiplicity coordinates; these give exact matrix units within each8 type.
roots=[14]*4+[14*10%p,20]+[14]*3+[2]
compact=[]; transport={}
for a in range(10):
    for b in range(a+1,10):
        if ds[a]*ds[b]<0:continue
        T=scale(mul(gg[a+4],gg[b+4]),pow((2*roots[a]*roots[b])%p,-1,p))
        compact.append((a,b,T));pm,va=blade((1<<(a+4))|(1<<(b+4)))
        tc=next(iter(T.values()))
        ok('compact square '+str((a,b)),mul(T,T)==scale(I,fp(F(-1,4))))
        for n in range(32):
            # row convention: output n receives input nprime.
            nprime=int(pm[n])%32; coeff=int(tc*va[n]%p)
            ok('root preserves compact type '+str((a,b,n)),types[nprime]==types[n])
            ok('root multiplicity scalar '+str((a,b,n)),all(int(pm[32*h+n])==32*h+nprime and int(tc*va[32*h+n]%p)==coeff for h in range(4)))
            if nprime!=n:transport[n,nprime]={'pair':[a,b],'coefficient':coeff}
transport_words={}
for typ,ww in weights_by_type.items():
    base=ww[0];paths={base:[]};todo=deque([base])
    while todo:
        n=todo.popleft()
        for m in ww:
            if m not in paths and(m,n)in transport:paths[m]=paths[n]+[{'out':m,'in':n,**transport[m,n]}];todo.append(m)
    ok('compact type root connectivity '+str(typ),len(paths)==8)
    transport_words[str(typ)]={str(k):v for k,v in paths.items()}

# Extract every30x30 arrow.  Each blade has one normal XOR shift, so never
# assemble a dense full-carrier operator.
def extract(X):
    out={}
    slot_checks=0
    for(a,b),v in X.items():
        for mask,coeff in v.items():
            pm,va=blade(mask)
            for grade in(1,-1):
                for no in range(32):
                    ro=indices[grade,no][2*a:2*a+2]-a*128
                    inp=pm[ro];ni=int(inp[0])%32
                    ci=indices[grade,ni][2*b:2*b+2]-b*128
                    if not all(int(t)in set(int(x)for x in ci)for t in inp):
                        raise AssertionError('blade source slot '+str((mask,a,b,grade,no)))
                    slot_checks+=1
                    key=(grade,no,ni)
                    if key not in out:out[key]=np.zeros((30,30),dtype=np.int64)
                    for h in range(2):
                        col=0 if inp[h]==ci[0]else 1
                        out[key][2*a+h,2*b+col]=(out[key][2*a+h,2*b+col]+coeff*int(va[ro[h]]))%p
    ok('all extracted blade slots respect auxiliary operator grade '+digest([slot_checks,len(X)]),slot_checks>0)
    return {k:v for k,v in out.items()if np.any(v)}

class Span:
    """RREF membership with original accepted vectors and determinant trace."""
    def __init__(self,n):self.n=n;self.b=np.empty((0,n),dtype=np.int64);self.piv=[];self.original=[];self.labels=[];self.det=1
    def add(self,v,label=None):
        original=np.asarray(v,dtype=np.int64).reshape(-1)%p;v=original.copy()
        if self.piv:v=(v-v[self.piv]@self.b)%p
        nz=np.flatnonzero(v)
        if not len(nz):return False
        j=int(nz[0]);pivot=int(v[j]);self.det=self.det*pivot%p;v=v*pow(pivot,-1,p)%p
        if self.piv:self.b=(self.b-self.b[:,j,None]*v[None,:])%p
        self.b=np.vstack((self.b,v));self.piv.append(j);self.original.append(original);self.labels.append(label)
        return True
    @property
    def dim(self):return len(self.piv)
    def contains(self,v):
        v=np.asarray(v,dtype=np.int64).reshape(-1)%p
        if self.piv:v=(v-v[self.piv]@self.b)%p
        return not np.any(v)
    def report(self,include_words=True):
        ans={'rank_mod97':self.dim,'ambient_dimension':self.n,'pivot_columns':self.piv,'determinant_pivot_minor_mod97':self.det,
             'accepted_vectors_sha256':digest(self.original),'rref_sha256':digest(self.b)}
        if include_words:ans['accepted_labels']=self.labels
        return ans

arrows={1:[], -1:[]};arrow_meta={1:[], -1:[]};arrow_seen={1:set(),-1:set()}
for name,X in ops.items():
    progress('extract '+name)
    for(grade,no,ni),mat in extract(X).items():
        target,source=types[no],types[ni];key=(target,source,mat.tobytes())
        if key in arrow_seen[grade]:continue
        arrow_seen[grade].add(key);aid=len(arrows[grade]);arrows[grade].append((target,source,mat))
        arrow_meta[grade].append({'id':aid,'operator':name,'weight_out':no,'weight_in':ni,'type_out':target,'type_in':source,'matrix_sha256':digest(mat)})

# Select a modularly independent subset of original arrows. This generates a
# sufficient characteristic-zero subalgebra; no equality claim is needed.
# Original accepted arrow IDs retain the provenance of every generated word.
gens={};generator_spans={}
for grade in(1,-1):
    spans={(b,a):Span(900)for b in range(4)for a in range(4)};keep=[]
    for aid,(b,a,mat)in enumerate(arrows[grade]):
        if spans[b,a].add(mat,aid):keep.append((aid,b,a,mat))
    gens[grade]=keep;generator_spans[grade]={str(k):v.report()for k,v in spans.items()}
    progress('grade '+str(grade)+' unique arrows '+str(len(arrows[grade]))+' independent generators '+str(len(keep)))

# Explicit characteristic-zero W embedding in a weight slot: all28 zeta
# coordinates are free, and nu=(3/5)Gamma_H zeta.  The last two slots are nu.
# Its rational Clifford invariance was proved above, before reduction.
Wbases={};Wrestricted={};Wbasis_reports={}
for grade in(1,-1):
    bases={};reports={}
    for typ,ww in weights_by_type.items():
        n=ww[0];ix=indices[grade,n];spinout=ix[-2:]-14*128
        fm=np.zeros((2,30),dtype=np.int64)
        for a in range(15):
            spininput=ix[2*a:2*a+2]-a*128
            for mask,co in block(Fop,0,a).items():
                pm,va=blade(mask)
                for i,ro in enumerate(spinout):
                    for j,ci in enumerate(spininput):
                        if pm[ro]==ci:fm[i,2*a+j]=(fm[i,2*a+j]+co*int(va[ro]))%p
        ok('F weight scalar block '+str((grade,typ)),np.array_equal(fm[:,-2:],-5*np.eye(2,dtype=np.int64)%p))
        emb=np.vstack((np.eye(28,dtype=np.int64),fm[:,:28]*pow(5,-1,p)%p))
        ok('explicit W embedding '+str((grade,typ)),not np.any(fm@emb%p))
        bases[typ]=emb
        reports[str(typ)]={'weight':n,'F_matrix_mod97':fm.tolist(),'W_embedding_mod97':emb.tolist(),
            'exact_formula':'[I28; (3/5) Gamma_H], in the original physical weight slot; nu is the last2 coordinates'}
    wg=[]
    for aid,b,a,mat in gens[grade]:
        image=mat@bases[a]%p;co=image[:28]
        ok('all W generator restrictions '+str((grade,aid)),not np.any((image-bases[b]@co)%p))
        wg.append((aid,b,a,co))
    Wbases[grade]=bases;Wrestricted[grade]=wg;Wbasis_reports[grade]=reports

def small_module_reach(generators,dim,base,reverse=False):
    spans=[Span(dim)for _ in range(4)];queue=deque();nodes=[];eye=np.eye(dim,dtype=np.int64)
    for j in range(dim):
        nid=len(nodes);spans[base].add(eye[:,j],nid);nodes.append({'seed_type':base,'seed_column':j});queue.append((base,eye[:,j],nid))
    products=0
    while queue:
        a,v,nid=queue.popleft()
        for aid,b,c,mat in generators:
            if reverse:b,c,mat=c,b,mat.T
            if c!=a or spans[b].dim==dim:continue
            w=mat@v%p;products+=1;newid=len(nodes)
            if spans[b].add(w,newid):nodes.append({'arrow_id':aid,'parent':nid,'reverse':reverse});queue.append((b,w,newid))
    return {'dimensions':[s.dim for s in spans],'products':products,'nodes':nodes,'certificates':[s.report()for s in spans]}

def module_closure(grade,initial,reverse=False):
    spans=[Span(30)for _ in range(4)];queue=deque();nodes=[]
    for a,v,label in initial:
        nid=len(nodes)
        if spans[a].add(v,nid):nodes.append({'kind':'seed','type':a,'seed':label});queue.append((a,np.array(v,dtype=np.int64)%p,nid))
    products=0
    while queue:
        a,v,nid=queue.popleft()
        for aid,b,c,mat in gens[grade]:
            if reverse:b,c,mat=c,b,mat.T
            if c!=a or spans[b].dim==30:continue
            w=mat@v%p;products+=1;newid=len(nodes)
            if spans[b].add(w,newid):nodes.append({'kind':'arrow','arrow_id':aid,'parent':nid,'reverse':reverse});queue.append((b,w,newid))
    return spans,{'dimensions':[s.dim for s in spans],'products':products,'nodes':nodes,'certificates':[s.report()for s in spans]}

# Actual free branch: physical z_n=gamma_n v, scalar nu=10v.
free=[]
for k in range(128):
    v=np.zeros(128,dtype=np.int64);v[k]=1;x=np.zeros((15,128),dtype=np.int64)
    for n in range(10):x[n+4]=spin(gg[n+4],v)
    x[14]=10*v;free.append(x)
    ok('free branch lower zero '+str(k),not np.any(apply(L,x)))
    for j in range(3):
        av=spin(scale(mul(gg[0],gg[j+1]),-1),v)
        target=np.zeros_like(x)
        for n in range(10):target[n+4]=spin(gg[n+4],av)
        target[14]=10*av
        ok('free branch principal invariant '+str((k,j)),np.array_equal(-apply(N[j],x)%p,target%p))
closures={}
for grade in(1,-1):
    initial=[]
    for k,x in enumerate(free):
        flat=x.reshape(-1)
        for n in range(32):
            v=flat[indices[grade,n]]
            if np.any(v):initial.append((types[n],v,{'free_spinor_column':k,'weight':n}))
    spans,report=module_closure(grade,initial)
    report['full_grade_generated']=all(s.dim==30 for s in spans)
    report['modular_witness_membership_only']={label:all(spans[types[n]].contains(x.reshape(-1)[indices[grade,n]])for n in range(32))for label,x in witnesses[grade].items()}
    report['lift_ceiling']='Full dimension in every type proves characteristic-zero entire-grade reach; lower-rank membership is modular scouting only.'
    closures[grade]=report;progress('free branch closure grade '+str(grade)+' '+str(report['dimensions']))

# A genuine restricted-subgroup survivor, at all spinor inputs: ker Gamma6
# supported in the positive normal6-plane.  Dimension5s=640.  It is invariant
# under the full negative Spin(4), hence either SU(2) ideal.  The separately
# owned maximal SU(2) core has dimension832; this probe does not recompute it.
subgroup_checks=[]
for a in range(1,6):
    J={(4,0):gg[4],(a+4,0):scale(gg[a+4],-1)}
    ok('positive kernel lower annihilation '+str(a),not op_comp(L,J))
    for j in range(3):
        right={}
        al=scale(mul(gg[0],gg[j+1]),-1)
        for(key,v)in J.items():right[key]=mul(v,al)
        ok('positive kernel horizontal preservation '+str((a,j)),op_scale(op_comp(N[j],J),-1)==right)
    for b,c,T in compact:
        if b<6:continue
        opT={(k,k):T for k in range(15)}
        right={key:mul(v,T)for key,v in J.items()}
        ok('negative compact preserves positive hidden kernel '+str((a,b,c)),op_comp(opT,J)==right)
        # C_j=N_j T, including C0=T, consequently preserves this subspace.
    subgroup_checks.append(a)

# A sufficient SMALL subalgebra in one corner.  Each generator is an explicit
# integer linear combination of actual closed quiver paths of length1,2,3.
# Coefficients are fixed SHA256-derived integers in1..96, not inferred actions
# or floating approximations.  Their characteristic-zero expressions are
# literal finite sums/products, so nonzero modular minors lift safely.
# Only8 left generators are used in each saturation, not the848+ raw arrows.
def small_corner_generators(grade,base,trial):
    sums={};defs={};zero30=np.zeros((30,30),dtype=np.int64)
    def edge_sum(seed,b,a):
        key=(seed,b,a)
        if key not in sums:
            z=zero30.copy();terms=[]
            for aid,out,inn,mat in gens[grade]:
                if(out,inn)!=(b,a):continue
                label=f'gu-ci-small-corner-v1:{grade}:{base}:{trial}:{seed}:{b}:{a}:{aid}'
                coeff=1+int.from_bytes(hashlib.sha256(label.encode()).digest()[:8],'big')%96
                z=(z+coeff*mat)%p;terms.append({'arrow_id':aid,'coefficient_integer':coeff})
            name=f'E{seed}_{b}_{a}';sums[key]=z
            defs[name]={'kind':'integer_linear_combination','type_out':b,'type_in':a,'terms':terms,'matrix_sha256':digest(z)}
        return f'E{seed}_{b}_{a}',sums[key]
    generators=[];gdefs=[]
    for g in range(8):
        terms=[];z=zero30.copy()
        if g<2:
            name,z=edge_sum(10*g,base,base);terms=[{'factors_left_to_right':[name]}]
        elif g<6:
            for b in range(4):
                ln,lm=edge_sum(10*g,base,b);rn,rm=edge_sum(10*g+1,b,base)
                z=(z+lm@rm)%p;terms.append({'factors_left_to_right':[ln,rn]})
        else:
            for b in range(4):
                for c in range(4):
                    ln,lm=edge_sum(10*g,base,b);mn,mm=edge_sum(10*g+1,b,c);rn,rm=edge_sum(10*g+2,c,base)
                    z=(z+(lm@mm%p)@rm)%p;terms.append({'factors_left_to_right':[ln,mn,rn]})
        generators.append(z)
        gdefs.append({'id':g,'kind':'sum_of_closed_paths','path_terms':terms,'matrix_sha256':digest(z)})
    return generators,{'coefficient_rule':'1+big_endian(first8bytes(SHA256(label)))%96; label fields recorded by code',
      'trial':trial,'base_type':base,'edge_sum_definitions':defs,'corner_generators':gdefs}

def algebra_attempt(grade,base):
    trials=[];eye=np.eye(30,dtype=np.int64);products_total=0
    for trial in range(1):
        if timeout():break
        small,definitions=small_corner_generators(grade,base,trial)
        span=Span(900);queue=deque();nodes=[{'kind':'identity','type':base}]
        span.add(eye,0);queue.append((eye,0));products=0
        while queue and span.dim<844 and products_total<args.max_products and not timeout():
            v,nid=queue.popleft()
            for aid,mat in enumerate(small):
                w=mat@v%p;products+=1;products_total+=1;newid=len(nodes)
                if span.add(w,newid):nodes.append({'kind':'small_corner_generator','generator_id':aid,'parent':nid});queue.append((w,newid))
                if span.dim==844 or products_total>=args.max_products or timeout():break
        trial_report={'trial':trial,'corner_dimension_mod97':span.dim,'products':products,'nodes':nodes,
                      'definitions':definitions,'corner_certificate':span.report(),
                      'queue_exhausted':not queue,'stopped_by_budget':timeout()or products_total>=args.max_products}
        trials.append(trial_report)
        progress('small corner trial '+str((grade,trial))+' dimension '+str(span.dim)+' products '+str(products))
        if span.dim==844 or products_total>=args.max_products:break
    successful=next((t for t in trials if t['corner_dimension_mod97']==844),None)
    best=max((t['corner_dimension_mod97']for t in trials),default=0)
    report={'base_type':base,'corner_dimension_mod97':best,'products':products_total,'trials':trials,
            'stopped_by_budget':timeout()or products_total>=args.max_products,
            'method':'8 deterministic sums of closed paths; stop at844 using the independently proved W-invariance upper bound30^2−28*2',
            'characteristic_zero_upper_bound':844,'upper_bound_owner':'Exact rational F identities and explicit dimension28 weight kernel'}
    if successful:
        report['full_parabolic_corner_certified']=True
        report['W_forward_reach']=small_module_reach(Wrestricted[grade],28,base)
    else:report['full_parabolic_corner_certified']=False
    return report

algebras={}
if args.algebra:
    for grade in(1,-1):
        if timeout():algebras[grade]={'not_attempted':'global wall budget'};continue
        # Most numerous initial diagonal arrows gives a cheap deterministic start.
        base=max(range(4),key=lambda a:sum(b==a and c==a for _,b,c,_ in gens[grade]))
        progress('corner algebra grade '+str(grade)+' base '+str(base))
        first=algebra_attempt(grade,base);corners={str(base):first}
        global_back=small_module_reach(gens[grade],30,base,True)
        wback=small_module_reach(Wrestricted[grade],28,base,True)
        first_ok=first.get('full_parabolic_corner_certified',False)and first['W_forward_reach']['dimensions']==[28]*4
        minimal=first_ok and global_back['dimensions']==[30]*4
        proof='one full parabolic corner, W forward reach, and whole-carrier backward observability'
        if not minimal and not timeout():
            # Robust fallback: a full parabolic corner and W reach at EVERY
            # compact type removes any need for whole-carrier observability.
            for other in range(4):
                if other==base:continue
                corners[str(other)]=algebra_attempt(grade,other)
            minimal=all(z.get('full_parabolic_corner_certified',False)and z.get('W_forward_reach',{}).get('dimensions')==[28]*4 for z in corners.values())and len(corners)==4
            proof='all four full parabolic corners, each with W forward reach'
        algebras[grade]={'corners':corners,'whole_carrier_backward_reach':global_back,'W_backward_reach':wback,
            'every_nonzero_invariant_submodule_contains_W':minimal,'W_irreducible':minimal,
            'proof_method':proof,'ceiling':'Per auxiliary operator grade; no unsupported direct-sum/inequivalence assertion.'}
        progress('minimal W result '+str(grade)+' '+str(minimal)+' backward '+str(global_back['dimensions']))


def analytic_checks():
 checks={}
 def ok(k,v):
  checks[k]=bool(v)
  if not v:raise AssertionError(k)
 w,t,a,b,c=s.symbols('w t a b c',real=True, nonzero=True)
 f=s.Function('f')(w);g=s.Function('g')(w)
 T=lambda x:-s.I*(s.diff(x,w)+x/w)
 ok('radial half-density conjugacy',s.simplify(w*T(f)+s.I*s.diff(w*f,w))==0)
 ok('radial commutator',s.simplify(T(s.I*w*f)-s.I*w*T(f)-f)==0)
 phase=s.exp(s.I*w*t)
 ok('free time-domain preservation identity',s.simplify(T(phase*f)-phase*(T(f)+t*f))==0)
 ok('native chain diagonal conjugacy',s.simplify(s.I*w*g+f-T(s.I*w*f)-s.I*w*(g-T(f)))==0)
 tr=s.exp(s.I*a*w)
 ok('spatial translation commutator',s.simplify(T(tr*f)-tr*(T(f)+a*f))==0)
 ok('origin family covariance',s.simplify(tr*g-(T(tr*f)+(b-a)*tr*f)-tr*(g-T(f)-b*f))==0)
 # Same form domain, different form values; changing origin restores family covariance.
 u,v=s.symbols('u v',real=True)
 ok('translation shear cost',s.expand((-a*v)**2+v*v-(1+a*a)*v*v)==0)
 G=s.Matrix([[1,-a],[-a,1+a*a]])
 ok('translation metric determinant',G.det()==1)
 ok('translation metric trace',s.trace(G)==2+a*a)
 ok('translation metric positive minors',G[0,0]==1 and G.det()==1)
 N=s.Matrix([[0,1],[0,0]]);x,y,z=s.symbols('x y z',real=True)
 H=s.Matrix([[x,y+s.I*z],[y-s.I*z,b]])
 ok('stationary finite positive obstruction',N.H*H+H*N==s.Matrix([[0,x],[x,2*y]]))
 # A harmless constant positive multiplier, a nonconstant unbounded one, and proper support
 # illustrate the homogeneous theorem without asserting a finite model proves it.
 lam=s.symbols('lam',positive=True)
 P=s.diag(1,0);R=s.diag(1/(1+lam),0)
 ok('range resolvent support',P*R==R and R*P==R)
 ok('inverse resolvent recovers form',s.simplify(1/R[0,0]-1-lam)==0)
 ok('resolvent nonnegative contraction',s.simplify(1-R[0,0]-lam/(1+lam))==0)
 # Compact action generation identity, a single normalized T with square -1/4.
 I=s.I;Tm=s.diag(I/2,-I/2);Nm=s.Matrix([[1,2],[3,4]])
 ok('temporal spatial vertices generate principal',s.simplify((Nm*Tm)*Tm+Nm/4)==s.zeros(2))
 # Scalar commutant is insufficient: upper-triangular algebra preserves e1.
 E11=s.diag(1,0);E12=s.Matrix([[0,1],[0,0]]);E22=s.diag(0,1)
 X=s.Matrix(2,2,s.symbols('x0:4'))
 sol=s.linsolve(list(X*E11-E11*X)+list(X*E12-E12*X)+list(X*E22-E22*X),list(X))
 ok('scalar commutant reducible countercontrol',sol==s.FiniteSet((X[1,1],0,0,X[1,1])))
 ok('triangular invariant line',all((A*s.Matrix([1,0]))[1]==0 for A in [E11,E12,E22]))
 # Cyclic vector alone also fails to imply irreducibility.
 ok('triangular cyclic vector control',s.Matrix.hstack(s.Matrix([0,1]),E12*s.Matrix([0,1])).det()!=0)
 # Matrix-unit ideal proof coefficient, finite realization.
 E=lambda i,j:s.eye(3)[:,i]*s.eye(3)[j,:]
 V=s.Matrix([2,3,5]);jj=1
 ok('matrix units generate every coordinate',all(E(i,jj)*V==V[jj]*s.eye(3)[:,i] for i in range(3)))
 # Resonant positive form passes readout but not current-domain closure.
 r=s.Matrix([1,0,0]);gg=s.Matrix([0,1,0]);C=s.Matrix([[0,0,0],[0,0,0],[1,0,0]])
 ok('current leaves chain control',s.Matrix.hstack(r,gg,C*r).det()==1)
 # Complementary auxiliary-grade intertwiner is even for alpha, odd for Omega.
 sx=s.Matrix([[0,1],[1,0]]);sz=s.diag(1,-1)
 ok('grade flip control',sz*sx+sx*sz==s.zeros(2))
 # Required localized coefficient ring reduces to the prime field; denominators in native formulas unit.
 ok('field97 i square',22*22%97==96)
 ok('field97 sqrt2 square',14*14%97==2)
 ok('field97 sqrt3 square',10*10%97==3)
 ok('field97 safe native denominators',all(x%97!=0 for x in [2,3,4,6,12,24,48,192]))
 return checks


def native_checks(root):
 owned=root/'tests/program-focus/paired_current_probe.py';txt=owned.read_text();marker='# Changed connection controls:';assert txt.count(marker)==1
 ns={'__file__':str(owned),'__name__':'compact_invariant_native'};saved=sys.argv;sys.argv=[str(owned),'--repo',str(root)]
 try:exec(compile(txt.split(marker)[0],str(owned),'exec'),ns)
 finally:sys.argv=saved
 gam,ds,signs,zero,add,simp,van,norm=[ns[k]for k in ['gam','ds','signs','zero','add','simp','van','norm']]
 normal=ns['ns']['normal'];psi=ns['ns']['psi'];Id=s.SparseMatrix(s.eye(128));Om=s.SparseMatrix(s.kronecker_product(*([s.diag(1,-1)]*7)));alpha=-gam[0]*gam[1]
 checks={};witness=[]
 def ok(k,v):
  checks[k]=bool(v)
  if not v:raise AssertionError(k)
 eta=[-1,1,1,1]
 for grade,p in [(1,psi),(-1,gam[2]*psi)]:
  label=str(grade);p=simp((p+alpha*p)/2);b=[p,p,zero(),zero()]
  ok('native auxiliary operator grade '+label,van(Om*p-grade*p))
  Q=[sum((s.Rational(-normal[n][0][h]+normal[n][1][h])*gam[n+4]/(2*ds[n])for n in range(10)),s.zeros(128))for h in range(4)]
  ok('normal null annihilator '+label,all(van(x*p)for x in Q))
  A=[simp(add(-s.Rational(1,2)*eta[h]*eta[j]*s.Rational(normal[n][j][h])*gam[h]*b[j]for h in range(4)for j in range(4)))for n in range(10)]
  G=simp(add(gam[n+4]*A[n]/ds[n]for n in range(10)))
  BH=[simp(sum((s.Rational(1,2)*eta[j]*s.Rational(normal[n][j][h])*gam[n+4]*b[j]/ds[n]for n in range(10)for j in range(4)),zero()))for h in range(4)]
  ok('full observed lower zero '+label,van(G)and all(van(x)for x in BH))
  z=b+[zero()for _ in range(10)];nu=zero();tr=ns['gamma'](z)
  yj=[simp(gam[1]*z[a]-(tr if a==1 else zero())+gam[a]*(gam[1]*tr-z[1])+(nu if a==1 else zero()))for a in range(14)];sj=simp(z[1]-s.Rational(11,12)*gam[1]*nu)
  y0,s0=ns['raw_time'](z,nu)
  ok('actual full null principal '+label,all(van(x+y)for x,y in zip(y0,yj))and van(s0+sj))
  Cr=[zero()for _ in range(4)]+A
  Lz,Lnu=ns['time_inverse'](Cr,zero())
  ok('actual lower time inverse hidden '+label,ns['qzero'](Lz,Lnu))
  rr=[simp(-(x+alpha*x)/2)for x in Lz]
  ok('actual resonant receiver formula '+label,van(rr[7]+(p+alpha*p)/4))
  ok('actual both-grade resonance nonzero '+label,not van(rr[7]))
  ok('actual resonant grade '+label,all(van(Om*x-grade*x)for x in rr))
  ok('actual resonant literal hidden '+label,ns['qzero'](rr,zero()))
  ok('Jordan seed in F kernel '+label,van(3*add(gam[h]*z[h]/eta[h] for h in range(4))-5*nu))
  def nativeM(zz,nn):
   tt=ns['gamma'](zz)
   yy=[simp(gam[1]*zz[a]-(tt if a==1 else zero())+gam[a]*(gam[1]*tt-zz[1])+(nn if a==1 else zero()))for a in range(14)]
   sy=simp(zz[1]-s.Rational(11,12)*gam[1]*nn);nz,nnu=ns['time_inverse'](yy,sy)
   aa=[simp(add(-s.Rational(1,2)*eta[h]*eta[j]*s.Rational(normal[n][j][h])*gam[h]*zz[j]for h in range(4)for j in range(4)))for n in range(10)]
   gt=simp(add(gam[n+4]*aa[n]/ds[n]for n in range(10)))
   bh=[simp(add(s.Rational(1,2)*eta[j]*s.Rational(normal[n][j][h])*gam[n+4]*zz[j]/ds[n]for n in range(10)for j in range(4)))for h in range(4)]
   cy=[simp(bh[h]-gam[h]*gt)for h in range(4)]+[simp(aa[n]-gam[n+4]*gt)for n in range(10)]
   lz,ln=ns['time_inverse'](cy,zero())
   return [simp(-s.I*x-y)for x,y in zip(nz,lz)],simp(-s.I*nnu-ln)
  md,mn=nativeM(z,nu);gz=[simp((x+s.I*y)/(2*s.I))for x,y in zip(md,z)];gn=simp((mn+s.I*nu)/(2*s.I))
  mg,mgn=nativeM(gz,gn);rz=[simp(x-s.I*y)for x,y in zip(mg,gz)];rn=simp(mgn-s.I*gn)
  mr,mrn=nativeM(rz,rn)
  ok('full exact Jordan eigen receiver '+label,all(van(x-s.I*y)for x,y in zip(mr,rz))and van(mrn-s.I*rn))
  ok('full exact Jordan receiver nonzero '+label,not van(rz[7]))
  ok('full exact Jordan receiver F kernel '+label,van(3*add(gam[h]*rz[h]/eta[h]for h in range(4))-5*rn))
  ok('full exact generalized vector F kernel '+label,van(3*add(gam[h]*gz[h]/eta[h]for h in range(4))-5*gn))
  witness.append({'grade':grade,'receiver_norm2':str(norm(rr[7])),'spinor_norm2':str(norm(p))})
 ok('opposite grade Clifford intertwiner',van(Om*gam[2]+gam[2]*Om)and van(alpha*gam[2]-gam[2]*alpha))
 return checks,len(ns['checks']),witness

analytic=analytic_checks()
native_exact,native_prefix_count,native_witnesses=native_checks(root)
for label,value in analytic.items():ok('analytic_control: '+label,value)
for label,value in native_exact.items():ok('native_characteristic_zero: '+label,value)
ok('both auxiliary-grade minimal W certificates pass',len(algebras)==2 and all(x['every_nonzero_invariant_submodule_contains_W'] for x in algebras.values()))

dependencies=['tests/program-focus/local_dual_closure_second_fundamental_form_probe.py',
 'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py',
 'tests/program-focus/evolution_complement_probe.py','tests/program-focus/paired_current_probe.py',
 'tests/program-focus/fermion_response_probe.py','lab/process/fermion-response-certificates.json',
 'tests/program-focus/two_plus_one_resonant_current_probe.py','tests/program-focus/compact_current_probe.py']
out={'status':'PASS','prime':97,'coefficient_field':'Q(i,sqrt2,sqrt3)',
 'residue_roots':{'i':22,'sqrt2':14,'sqrt3':10},'checks_passed':len(checks),'checks':checks,
 'native_prefix_checks':ns['checks'],
 'characteristic_zero_Jordan_checks':native_exact,'native_current_prefix_count':native_prefix_count,'native_characteristic_zero_witnesses':native_witnesses,
 'analytic_control_checks':analytic,
 'verification_boundary':'Modular zero checks are crosschecks only. Quotient invariance is proved by Fraction Clifford arithmetic; actual both-grade Jordan identities are separately replayed over characteristic zero. Nonzero modular minors plus exact invariant upper bounds certify ranks.','operator_signs':'N=A0^-1 Aj, L=−A0^-1 C_raw, actual M(k)=−i k.N+L',
 'operator_sparse_block_counts':{k:len(v)for k,v in ops.items()},
 'weights':{'covered':'all nonzero constant chiral weights by explicit similarity, supported by fresh odd-block checks',
 'identity':'S_W=diag(I_zeta,Wsharp_nu), D_W=diag(Wsharp_zeta,I_scalar); A_mu(W)S_W=D_W A_mu(1), C_raw(W)S_W=D_W C_raw(1); hence normalized operators and compact vertices are S_W conjugates'},
 'domain_ceiling':'All temporal and spatial compact primitive vertex closure is an additional physical-domain premise; fixed-form spin variation, completed K95 reference only.',
 'root_transport_words':transport_words,'arrow_metadata':arrow_meta,'generator_span_certificates':generator_spans,
 'free_branch_closure':closures,'algebra_attempts':algebras,'explicit_W_weight_embeddings':Wbasis_reports,
 'exact_normal_leg_results':normal_leg_results,
 'exact_quotient':{'map':'F(z,nu)=3Gamma_H z−5nu; F_W=F S_W^-1 for nonzero chiral weights',
   'principal':'F Nj=gamma0 gammaj F (j1,2,3 only)','actual_lower':'F L=0','compact':'F T_hat=T F',
   'free_evolution':'M_q(k)=i sum k_j alpha_j, alpha_j=−gamma0 gammaj',
   'current':'C0_q=T; Cj_q=−alpha_j T; coefficient-positive quotient G_q=I is compatible with real horizontal compact coefficients',
   'literal_readout':'F factors through q, but kerF contains states with nonzero q; keeping only F changes the readout.',
   'normal_countercontrol':'z5=v lies in kerF but F C4(T45) z=3gamma0 v/4 is onto S; full normal-leg admission is a separate premise.'},
 'structural_consequences':{'horizontal':'At the tested nonzero horizontal frequency, if both grade certificates pass: every nonzero invariant admitted fibre has a projected image containing a W Jordan chain; no nonzero invariant fibre has stationary positive-definite conserved form. Extension over an annulus uses the separately owned native rotation/frequency transport.',
   'PSD_full_carrier':'At the tested nonzero resonant fibres (and transported patch under stated common-domain hypotheses), a stationary conserved Fourier-multiplier PSD form on the full carrier whose radical is invariant under all tested horizontal compact vertices kills W and therefore factors through F.',
   'normal_extension':'At those tested resonant fibres, adding the displayed normal vertex to radical invariance forces the F-quotient radical to contain all S, hence forces the full-carrier PSD form to be zero.',
   'source_ceiling':'No selected source physical state/readout/current or actual normal-vertex domain is inferred; no action or physical rule is adopted.'},
 'restricted_control':{'verified_dimension':640,'subgroup':'negative Spin4 including either SU2 ideal','readout':'zero',
 'owned_maximal_SU2_dimension_not_recomputed':832},
 'central_control':'T=iI gives Cj=iNj; verified nonzero observed free branch is invariant.',
 'full_algebra_claim_ceiling':'The corner algebra is parabolic of dimension844, not Mat30. W is the unique minimal nonzero invariant submodule per grade when the reported reach certificates pass. No grade-inequivalence or complete direct-sum invariant-lattice claim.',
 'dependencies_sha256':{z:hashlib.sha256((root/z).read_bytes()).hexdigest()for z in dependencies},
 'producer_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
encoded=json.dumps(out,indent=2)+'\n'
if args.output:args.output.write_text(encoded)
else:print(encoded)
progress(json.dumps({'status':'PASS','checks':len(checks),'seconds':time.perf_counter()-start,
 'closure_dimensions':{str(g):x['dimensions']for g,x in closures.items()},
 'minimal_W_certified':{str(g):x.get('every_nonzero_invariant_submodule_contains_W',False)for g,x in algebras.items()}}))
