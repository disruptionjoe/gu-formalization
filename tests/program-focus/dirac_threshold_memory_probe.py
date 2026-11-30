"""Native memory identities and verified small-coupling invariant subspaces.

Numerical Schur vectors are dyadic coordinates, not evidence by themselves.
The graph contraction uses directed native-entry intervals and conservative
binary64 matrix-product error bounds. No physical state restriction is chosen.
"""
from pathlib import Path
from fractions import Fraction as R
import importlib.util, json, hashlib, argparse
import numpy as np
import mpmath as mp
from sympy import QQ_I
from scipy.linalg import schur
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

ROOT = Path(__file__).resolve().parents[2]
sp = importlib.util.spec_from_file_location('owner', ROOT/'tests/program-focus/dirac_dressed_quotient_probe.py')
o = importlib.util.module_from_spec(sp); sp.loader.exec_module(o)

def up(x): return np.nextafter(float(x)*(1+1e-12)+1e-30, np.inf)
def norm(x): return up(np.linalg.norm(x, np.inf))
def gamma(n): return up((16*n+64)*2**-53/(1-(16*n+64)*2**-53))
def product_error(a,b): return up(gamma(a.shape[1])*norm(abs(a)@abs(b)))
def inverse_defect(a,b):
    p=a@b
    return up(norm(np.eye(p.shape[0])-p)+product_error(a,b)+gamma(p.shape[0])*(1+norm(p)))

def dense(en, rows, cols, detailed=False):
    a=np.zeros((rows,cols),complex); errs=np.zeros((rows,cols))
    for (i,j),v in en.items():
        a[i,j]=complex(o.val(v))
        errs[i,j]=o.hi(abs(o.ivval(v)-o.ivcomplex(complex(a[i,j]))))
    return (a,norm(errs),errs) if detailed else (a,norm(errs))

def observable_certificate(M,EM,V,EV,F,EF,eps,k,block):
    """Verified left inverse of [F; FV; FVM; ...; FVM^7].

    For nonzero epsilon its row span equals that of ordinary observability
    derivatives, using FM=DF+epsilon FV. No SVD rank threshold is evidence.
    """
    def mm(a,ea,b,eb):
        # Explicit sparse-column sums permit a sharper, auditable dot length;
        # do not charge 512 rounded additions for exact omitted zeros.
        c=np.zeros((a.shape[0],b.shape[1]),complex);length=0
        for j in range(b.shape[1]):
            nz=np.flatnonzero(b[:,j]);length=max(length,len(nz))
            c[:,j]=np.sum(a[:,nz]*b[nz,j],axis=1)
        er=(gamma(length)*(abs(a)@abs(b))+ea@abs(b)+abs(a)@eb+ea@eb)*(1+1e-11)
        return c,er
    rows=[F];ers=[EF];p,ep=mm(F,EF,V,EV)
    for j in range(8):
        rows.append(p);ers.append(ep)
        if j<7:p,ep=mm(p,ep,M,EM)
    obs=np.vstack(rows);eo=np.vstack(ers)
    # SVD supplies a candidate left inverse only. Its residual certifies rank.
    U,sv,Vh=np.linalg.svd(obs,full_matrices=False)
    left=(Vh.conj().T/sv)@U.conj().T
    defect=up(inverse_defect(left,obs)+norm(abs(left)@eo))
    assert defect<1,(eps,k,block,defect)
    return {'epsilon':eps,'k':k,'block':block,'columns':M.shape[0],
      'rows':obs.shape[0],'left_inverse_defect_upper':defect,
      'left_inverse_norm_upper':up(norm(left)/(1-defect)),
      'conclusion':'Full512 record block observable at this parameter point; arbitrary F-invisible initial data included.'}

def graph_certificate(A,ae,V,ve,F,fe,D,de,side,k):
    """One exact auxiliary-parity block, a four-dimensional isolated cluster.

    B=T^-1 A T. The graph U solves U=-R B21 + R[U(B11-cI)
    -(B22-cI-R^-1)U+U B12 U], with certified inverse R.
    The actual implementation absorbs the epsilon B22 change in that term.
    """
    center=complex(side*.73493205418446, .142618151581387)
    _,T,r=schur(A,output='complex',sort=lambda z:abs(z-center)<.01)
    assert r==4
    n=len(A); Y=T.conj().T
    eta=inverse_defect(Y,T)
    assert eta<1
    dy=up(eta*norm(Y)/(1-eta))
    def transform(a,err):
        bs=[]; es=[]
        for tt in [T[:,:r],T[:,r:]]:
            at=a@tt; eat=up(product_error(a,tt)+err*norm(tt))
            b=Y@at
            e=up(dy*(norm(at)+eat)+norm(Y)*eat+product_error(Y,at))
            bs.append(b);es.append(e)
        return np.column_stack(bs),es
    B,be=transform(A,ae); W,we=transform(V,ve)
    DD=B[r:,r:]-center*np.eye(n-r); RR=np.linalg.inv(DD)
    subtraction=up(gamma(n)*(norm(B[r:,r:])+abs(center)))
    etaR=up(inverse_defect(RR,DD)+norm(RR)*(be[1]+subtraction))
    assert etaR<1
    rn=up(norm(RR)/(1-etaR)) # inverse of exact zero-coupling B22-cI
    eps=1e-9; rho=1e-5
    b11=up(norm(B[:r,:r]-center*np.eye(r))+be[0]+gamma(r)*(norm(B[:r,:r])+abs(center))+eps*(norm(W[:r,:r])+we[0]))
    b21=up(norm(B[r:,:r])+be[0]+eps*(norm(W[r:,:r])+we[0]))
    b12=up(norm(B[:r,r:])+be[1]+eps*(norm(W[:r,r:])+we[1]))
    b22=up(eps*(norm(W[r:,r:])+we[1]))
    q=up(rn*(b11+b22+2*b12*rho)); image=up(rn*(b21+(b11+b22)*rho+b12*rho*rho))
    assert q<1 and image<rho,(q,image,rho)
    radius=up(b11+b12*rho)
    assert radius<abs(center.real)
    # F V on the graph: nonzero receiver for the entire epsilon interval.
    fv=F@V; efv=up(product_error(F,V)+fe*(norm(V)+ve)+norm(F)*ve)
    G=fv@T; eg=up(product_error(fv,T)+efv*norm(T))
    center_lower=max(o.lo(abs(o.ivcomplex(complex(v)))) for v in G[:,:r].flat)
    receiver=o.lo(mp.iv.mpf(center_lower)-mp.iv.mpf(eg)-(mp.iv.mpf(norm(G[:,r:]))+mp.iv.mpf(eg))*mp.iv.mpf(rho))
    assert receiver>0
    # Quantitative injectivity of F X_e / epsilon from its Sylvester equation.
    # Z K - D Z = F V X_e; K=center I + Delta.
    SS=np.linalg.inv(center*np.eye(128)-D)
    ds=up(inverse_defect(SS,center*np.eye(128)-D)+norm(SS)*(de+gamma(128)*(abs(center)+norm(D))))
    assert ds<1
    sn=up(norm(SS)/(1-ds)); es=up(ds*norm(SS)/(1-ds))
    G0=G[:,:r]; Z0=SS@G0
    ez0=up(product_error(SS,G0)+es*(norm(G0)+eg)+norm(SS)*eg)
    dg=up(eg+(norm(G[:,r:])+eg)*rho)
    assert sn*radius<1
    zd=up(ez0+sn*dg+sn*radius*(norm(Z0)+ez0+sn*dg)/(1-sn*radius))
    # Certify full column rank without trusting an SVD tolerance: fixed left inverse.
    left=np.linalg.solve(Z0.conj().T@Z0,Z0.conj().T)
    rankdef=up(inverse_defect(left,Z0)+norm(left)*zd)
    assert rankdef<1,rankdef
    return {'k':k,'side':side,'block_dimension':n,'cluster_dimension':r,
      'center':[center.real,center.imag],'epsilon_absolute_bound':eps,
      'graph_radius':rho,'graph_contraction_upper':q,'graph_image_upper':image,
      'eigenvalue_disk_radius':radius,'receiver_coordinate_lower':receiver,
      'scaled_readout_left_inverse_defect_upper':rankdef,
      'scaled_readout_norm_upper':up(norm(Z0)+zd),
      'scaled_readout_left_inverse_norm_upper':up(norm(left)/(1-rankdef)),
      'basis_inverse_defect_upper':eta,'B_column_error_upper':be,
      'complement_resolvent_inverse_defect_upper':etaR,'complement_resolvent_norm_upper':rn,
      'readout_statement':'F X_e has column rank4 for every 0<|epsilon|<=bound; F X_0=0.',
      'detectability_scope':'This four-dimensional invariant cluster only; full-carrier nonzero-coupling PBH classification not certified.'}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path);a=ap.parse_args()
    mp.mp.dps=80;mp.iv.dps=80
    n,red,F,O,ops=o.native(ROOT)
    comp,add=n['qcomp'],n['qoadd'];I=n['qI'];g=n['qg']
    def scale(op,c):
        return {ij:{m:QQ_I.convert(v)*QQ_I.convert(c) for m,v in cl.items() if v*c} for ij,cl in op.items() if c}
    J={(4,0):n['qs'](I,R(-1,5))}; identity={(i,i):I for i in range(8)}
    Q=add(identity,scale(comp(J,F),-1))
    assert comp(F,J)=={(0,0):I} and not comp(F,Q)
    assert comp(Q,Q)==Q and not comp(Q,J)
    B1=comp(comp(F,red['V']),Q);C1=comp(comp(Q,red['V']),J)
    A1=comp(comp(F,red['V']),J)
    assert B1
    encode=lambda op:{f'{i},{j}':{str(m):str(c)for m,c in cl.items()}for(i,j),cl in op.items()}
    exact=[];cases=[];observable=[]
    V,ve,EV=dense(o.exact_entries(red['V'],n['signs']),1024,1024,True)
    fentries=o.exact_entries(F,n['signs'])
    FF,fe,EF=dense(fentries,128,1024,True)
    for k in [1,-1]:
        M=add(red['L'],scale(red['N1'],-QQ_I.imag_unit*k))
        D=scale({(0,0):n['qm'](g[0],g[1])},-QQ_I.imag_unit*k)
        assert comp(F,M)==comp(D,F)
        assert not comp(comp(F,M),Q)
        C0=comp(comp(Q,M),J)
        K1=comp(B1,C0);K2=comp(B1,C1)
        H0=comp(comp(Q,M),Q);v=C0;memory_jet=[]
        for order in range(2):
            memory_jet.append({'derivative_order':order,'value':encode(comp(B1,v))})
            v=comp(H0,v)
        assert not K1 and K2=={(0,0):{0:QQ_I.convert(R(-9,200))}}
        assert comp(B1,comp(H0,C0))[(0,0)][9]==-QQ_I.imag_unit*R(3*k,40)
        exact.append({'k':k,'A1':encode(A1),'K_at_zero_linear':encode(K1),'K_at_zero_quadratic':encode(K2),'K1_nonzero':bool(K1),'K2_nonzero':bool(K2),'linear_epsilon_memory_jet':memory_jet})
        en=o.exact_entries(M,n['signs']);A,ae,EA=dense(en,1024,1024,True)
        _,lab=connected_components(csr_matrix(A),directed=False);ids=np.flatnonzero(lab==0);lookup=set(ids)
        assert len(ids)==512 and len(set(lab))==2
        # Every coefficient preserves this block, independently of epsilon.
        assert all((i in lookup)==(j in lookup)for i,j in en)
        assert all((i in lookup)==(j in lookup)for i,j in o.exact_entries(red['V'],n['signs']))
        for ep in [R(1,100),R(1)]:
            me,_,eme=dense(o.exact_entries(add(M,scale(red['V'],ep)),n['signs']),1024,1024,True)
            for block in [0,1]:
                jj=np.flatnonzero(lab==block);jset=set(jj)
                output0={i for i,j in fentries if j in jset}
                output1={i for i,j in fentries if j not in jset}
                assert output0.isdisjoint(output1)
                rr=np.array(sorted(output0))
                assert len(rr)==64
                assert not np.any(FF[np.ix_(rr,np.flatnonzero(lab!=block))])
                oo=observable_certificate(me[np.ix_(jj,jj)],eme[np.ix_(jj,jj)],V[np.ix_(jj,jj)],EV[np.ix_(jj,jj)],FF[np.ix_(rr,jj)],EF[np.ix_(rr,jj)],float(ep),k,block)
                observable.append(oo);print('PASS observable',k,block,ep,oo['left_inverse_defect_upper'],flush=True)
        DD,de=dense(o.exact_entries(D,n['signs']),128,128)
        for side in [1,-1]:
            c=graph_certificate(A[np.ix_(ids,ids)],ae,V[np.ix_(ids,ids)],ve,FF[:,ids],fe,DD,de,side,k)
            cases.append(c); print('PASS graph',k,side,c['eigenvalue_disk_radius'],c['graph_contraction_upper'],c['scaled_readout_left_inverse_defect_upper'],flush=True)
    # Calibration: hidden unstable mode, weak receiver, and no inferred noise.
    import sympy as s
    e=s.symbols('e',real=True);f=s.Matrix([[1,0]]);m=s.Matrix([[0,e],[1,1]])
    j=s.Matrix([1,0]);qq=s.eye(2)-j*f
    assert f*m*qq==s.Matrix([[0,e]]) and f*m*qq*m*j==s.Matrix([[e]])
    assert (s.Matrix([[0,0],[0,1]])-s.Matrix(s.symbols('l:2'))*f)*s.Matrix([0,1])==s.Matrix([0,1])
    out={'status':'PASS','scope':'Frozen K95 completed fermion O8; k=+/-1; unrestricted initial coefficients. No CW admission or bosonic-wedge identification.',
      'exact_memory':exact,'invariant_cluster_certificates':cases,'record_observability':observable,
      'calibrations':['hidden unstable unobservable mode remains under any output injection','memory kernel can be linear in epsilon when reverse coupling pre-exists'],
      'rounding':'80-digit directed intervals for exact native entries; IEEE binary64 dyadic bases, conservative gamma(16n+64) complex product bounds, norm padding1e-12; no overflow/underflow.',
      'CW_restricted_status':'NOT MODELED / UNDETERMINED: no owned carrier/generator/domain/readout intertwiner.',
      'provenance':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in ['tests/program-focus/dirac_threshold_memory_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py']}}
    if a.output:a.output.write_text(json.dumps(out,indent=2)+'\n')
    print('PASS native memory identities and four uniform small-coupling certificates')
if __name__=='__main__':main()
