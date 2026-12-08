#!/usr/bin/env python3
"""Final-wave native periodic-profile computation. Numerical scouts are not proofs."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('OMP_NUM_THREADS','1')
import argparse,hashlib,json,sys
from pathlib import Path
sys.dont_write_bytecode=True
import numpy as np
import sympy as sp
from scipy.optimize import root
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/john-profile-validation-certificates.json'
DEP='lab/process/bet-mass-gap-forced-lattice-certificates.json'
Y=sp.symbols('y0:6')
D=json.loads((ROOT/DEP).read_text())['john_elimination']
G=sp.Matrix([sp.sympify(v)for v in D['reduced_vector_field']]);JG=G.jacobian(Y)
gfun=sp.lambdify(Y,list(G),'numpy',cse=True)
jfun=sp.lambdify(Y,list(JG),'numpy',cse=True)
ODD=[True,False,True,False,True,False]

def evaluate(fun,ys):
    vals=fun(*ys);return np.array([np.broadcast_to(v,(ys.shape[1],)) for v in vals])

class Fourier:
    def __init__(self,N):
        self.N=N;self.M=6*N+1;theta=np.arange(self.M)*2*np.pi/self.M
        self.b=[];self.db=[];self.pr=[];self.sl=[];start=0
        for odd in ODD:
            ks=np.arange(1 if odd else 0,N+1);b=np.sin(ks[:,None]*theta)if odd else np.cos(ks[:,None]*theta)
            db=ks[:,None]*(np.cos(ks[:,None]*theta)if odd else -np.sin(ks[:,None]*theta))
            kk=np.arange(0 if odd else 1,N+1);out=np.cos(kk[:,None]*theta)if odd else np.sin(kk[:,None]*theta)
            out*=2/self.M
            if odd:out[0]*=.5
            self.b.append(b);self.db.append(db);self.pr.append(out);self.sl.append(slice(start,start+len(ks)));start+=len(ks)
        self.dim=start+1
    def state(self,x):return np.array([x[sl]@b for sl,b in zip(self.sl,self.b)])
    def residual(self,x,eps):
        ys=self.state(x);dy=np.array([x[sl]@b for sl,b in zip(self.sl,self.db)]);rhs=x[-1]*dy-evaluate(gfun,ys)
        return np.r_[np.concatenate([p@v for p,v in zip(self.pr,rhs)]),6*x[self.sl[1].start+1]-eps]
    def jac(self,x,eps):
        ys=self.state(x);jj=evaluate(jfun,ys).reshape(6,6,self.M);rows=[]
        for i in range(6):
            rr=[self.pr[i]@((x[-1]*self.db[j] if i==j else 0)-jj[i,j]*self.b[j]).T for j in range(6)]
            rr.append((self.pr[i]@(x[self.sl[i]]@self.db[i]))[:,None]);rows.append(np.hstack(rr))
        last=np.zeros(self.dim);last[self.sl[1].start+1]=6
        return np.vstack(rows+[last[None,:]])
    def initial(self,eps):
        x=np.zeros(self.dim);x[self.sl[0].start]=eps;x[self.sl[1].start+1]=eps/6;x[-1]=1;return x
    def prolong(self,x,Nold):
        old=Fourier(Nold);ans=np.zeros(self.dim);ans[-1]=x[-1]
        for a,b in zip(old.sl,self.sl):ans[b.start:b.start+a.stop-a.start]=x[a]
        return ans
    def detail(self,x,eps):
        ys=self.state(x);dy=np.array([x[sl]@b for sl,b in zip(self.sl,self.db)])
        residual=x[-1]*dy-evaluate(gfun,ys)
        return dict(epsilon=eps,omega=float(x[-1]),projected_residual=float(np.max(np.abs(self.residual(x,eps)))),sample_full_residual=float(np.max(np.abs(residual))),max_y=list(np.max(np.abs(ys),axis=1)),coefficients=x.tolist(),fourier_order=self.N,status='NUMERICAL_SCOUT_NOT_CERTIFIED')

def scout():
    N=16;f=Fourier(N);x=f.initial(.01);rows=[]
    for eps in np.linspace(.01,.1,19):
        sol=root(lambda a:f.residual(a,eps),x,jac=lambda a:f.jac(a,eps),tol=1e-10)
        x=sol.x;r=f.detail(x,float(eps));r['solver_success']=bool(sol.success);rows.append(r)
        print(eps,x[-1],r['projected_residual'],r['sample_full_residual'],sol.success,flush=True)
        if not np.all(np.isfinite(x))or r['projected_residual']>1e-7:break
    return rows

def certificate_for(row,N):
    """A-posteriori Fourier contraction. Interval polynomial construction;
    IEEE754 gamma bounds for finite matrix products, including inverse defect.
    """
    from mpmath import iv
    iv.dps=35
    assert N in [16,32,64]
    f=Fourier(N);x=f.prolong(np.array(row['coefficients']),row['fourier_order'])
    sol=root(lambda a:f.residual(a,row['epsilon']),x,jac=lambda a:f.jac(a,row['epsilon']),tol=1e-11)
    x=sol.x;eps=float(row['epsilon']);w=iv.mpf(float(x[-1]));I=iv.mpc(0,1)
    labels=lambda L,out=False:[(i,n) for i,odd in enumerate(ODD) for n in range(0 if odd==out else 1,L+1)]
    li=labels(N);lo=labels(N,True);bi=labels(3*N);bo=labels(3*N,True)
    H=sp.Matrix(json.loads((ROOT/'lab/process/john-nonlinear-family-certificates.json').read_text())['split_matrix']).applyfunc(sp.Rational)
    dd=[int(sum(abs(v)for v in H[:,i]))for i in range(6)]
    def inflate(a):
        a=np.asarray(a,dtype=float);assert np.all(np.isfinite(a)) and np.all(a>=0)
        return np.nextafter(a*(1+1e-12)+1e-300,np.inf)
    def bounds(v):return np.nextafter(float(v.a),-np.inf),np.nextafter(float(v.b),np.inf)
    def upper(v):return bounds(v)[1]
    assert bounds(w)[0]>0
    def rat(v):return iv.mpf(int(sp.numer(v)))/int(sp.denom(v))
    def series_conv(a,b):
        out=[iv.mpc(0)for _ in range(len(a)+len(b)-1)]
        for i,v in enumerate(a):
            if v==0:continue
            for j,z in enumerate(b):
                if z!=0:out[i+j]+=v*z
        return out
    ys=[]
    for i,sl in enumerate(f.sl):
        arr=[iv.mpc(0)for _ in range(2*N+1)]
        for j,coef in enumerate(x[sl]):
            n=j+(1 if ODD[i] else 0);v=iv.mpf(float(coef))
            if n==0:arr[N]=v
            elif ODD[i]:arr[N+n]=-I*v/2;arr[N-n]=I*v/2
            else:arr[N+n]=v/2;arr[N-n]=v/2
        ys.append(arr)
    cache={():[iv.mpc(1)]}
    def monomial(ids):
        if ids not in cache:cache[ids]=series_conv(monomial(ids[:-1]),ys[ids[-1]])
        return cache[ids]
    def polyseries(expr,L):
        out=[iv.mpc(0)for _ in range(2*L+1)]
        for powers,coef in sp.Poly(expr,*Y).terms():
            ids=tuple(i for i,e in enumerate(powers)for _ in range(e));v=monomial(ids);off=L-len(ids)*N
            for k,z in enumerate(v):out[off+k]+=rat(coef)*z
        return out
    gf=[polyseries(v,3*N)for v in G]
    jf=[[polyseries(JG[i,j],2*N)for j in range(6)]for i in range(6)]
    linear=JG.subs(dict.fromkeys(Y,0));S=sp.diag(*[1 if b else -1 for b in ODD]);z=sp.Symbol('z');kinv=(z*S-linear).inv()
    def peval(p,zv):
        ans=iv.mpf(0)
        for c in sp.Poly(p,z).all_coeffs():ans=ans*zv+rat(c)
        return ans
    def K(n):
        ans=[]
        for i in range(6):
            rr=[]
            for j in range(6):
                a,b=sp.fraction(sp.cancel(kinv[i,j]));rr.append(peval(a,n*w)/peval(b,n*w))
            ans.append(rr)
        return ans
    def kout(L):
        # True entrywise supremum for n>=L: denominator leading term less absolute lower terms.
        ku=np.zeros((6,6));du=np.zeros((6,6));nw=L*w
        for i in range(6):
            for j in range(6):
                a,b=sp.fraction(sp.cancel(kinv[i,j]));pa=sp.Poly(a,z);pb=sp.Poly(b,z)
                if a==0:continue
                assert pa.degree()+1<=pb.degree()
                den=abs(rat(pb.LC()))*nw**pb.degree()-sum(abs(rat(c))*nw**p[0]for p,c in pb.terms()if p[0]!=pb.degree())
                assert bounds(den)[0]>0
                num=sum(abs(rat(c))*nw**p[0]for p,c in pa.terms());ku[i,j]=upper(num/den);du[i,j]=upper(L*num/den)
        return ku,du
    def realcoef(v,n,odd):return (-2*v.imag if odd else 2*v.real) if n else v.real
    def jac_entry(i,n,j,m):
        # -Dg acting on real cosine/sine input; Fourier coefficient at n.
        def coeff(k):return jf[i][j][k+2*N]if abs(k)<=2*N else iv.mpc(0)
        if m==0:v=-coeff(n)
        elif ODD[j]:v=I*(coeff(n-m)-coeff(n+m))/2
        else:v=-(coeff(n-m)+coeff(n+m))/2
        result=realcoef(v,n,not ODD[i])
        if i==j and n==m and m:result+=(1 if ODD[i]else -1)*w*m
        return result
    def dycoef(i,n):
        if n==0 or n>N:return iv.mpf(0)
        ind=f.sl[i].start+n-(1 if ODD[i]else 0)
        return iv.mpf(float(x[ind]))*n*(1 if ODD[i]else -1)
    def midrad(A):
        mids=np.empty((len(A),len(A[0])));rads=np.empty_like(mids)
        for i,rr in enumerate(A):
            for j,v in enumerate(rr):
                a,b=bounds(v);m=float(v.mid);mids[i,j]=m;rads[i,j]=inflate(max(m-a,b-m))
        return mids,rads
    def weights(ls):
        ww=[rat(sp.Rational(11,10))**n*dd[i]for i,n in ls];return np.array([bounds(v)[0]for v in ww]),np.array([upper(v)for v in ww])
    il,iu=weights(li);ol,ou=weights(lo);il=np.r_[il,1];iu=np.r_[iu,1];ol=np.r_[ol,1];ou=np.r_[ou,1]
    ti=[v for v in bi if v[1]>N];to=[v for v in bo if v[1]>N];tl,tu=weights(ti);_,hu=weights(to)
    JL=[[jac_entry(i,n,j,m)for j,m in li]+[dycoef(i,n)]for i,n in lo];JL.append([iv.mpf(6 if i==1 and n==1 else 0)for i,n in li]+[iv.mpf(0)])
    jm,jr=midrad(JL);R=np.linalg.inv(jm)
    def updot(a,b):
        assert a.shape[1]<=1024
        assert np.all(a>=0)and np.all(b>=0)
        return inflate(a@b)
    def dot_enclose(a,b,rad):
        mid=a@b;error=inflate((a.shape[1]+2)*2**-53*updot(abs(a),abs(b))+updot(abs(a),rad));return mid,error
    def colnorm(M,out,inlo):return inflate(np.sum(inflate(M*out[:,None]),axis=0)/inlo)
    prod,err=dot_enclose(R,jm,jr);defect=inflate(abs(np.eye(len(R))-prod)+err+2**-52*(abs(prod)+np.eye(len(R))))
    lowcols=colnorm(defect,iu,il)
    Jlt=[[jac_entry(i,n,j,m)for j,m in ti]for i,n in lo];Jlt.append([iv.mpf(0)for _ in ti]);ltm,ltr=midrad(Jlt);prod,err=dot_enclose(R,ltm,ltr);ltcols=colnorm(inflate(abs(prod)+err),iu,tl)
    # Tail output from low input: multiply exact6x6 rational resolvent per harmonic.
    hl=np.zeros((len(to),len(li)+1));rf=[]
    for i,n in lo:
        rv=-realcoef(gf[i][n+3*N],n,not ODD[i])+w*dycoef(i,n)
        rf.append(rv)
    rf.append(iv.mpf(float(6*x[f.sl[1].start+1]))-iv.mpf(eps))
    # Correct last expression to exact arithmetic of binary candidate, not rounded6*x.
    rf[-1]=6*iv.mpf(float(x[f.sl[1].start+1]))-iv.mpf(str(eps))
    fm,fr=midrad([[v]for v in rf]);p,er=dot_enclose(R,fm,fr);Ylow=upper(sum(iv.mpf(float(iu[k]))*iv.mpf(float(inflate(abs(p[k,0])+er[k,0])))for k in range(len(iu))))
    Yhi=iv.mpf(0)
    for n in range(N+1,3*N+1):
        kn=K(n);Jn=[[jac_entry(i,n,j,m)for j,m in li]+[iv.mpf(0)]for i in range(6)]
        fn=[-realcoef(gf[i][n+3*N],n,not ODD[i])for i in range(6)]
        for i in range(6):
            idx=to.index((i,n));val=sum(kn[i][j]*fn[j]for j in range(6));Yhi+=rat(sp.Rational(11,10))**n*dd[i]*abs(val)
            for c in range(len(li)+1):hl[idx,c]=upper(abs(sum(kn[i][j]*Jn[j][c]for j in range(6))))
    hlcols=colnorm(hl,hu,il)
    # Banach algebra derivative and Hessian bounds, using complex Fourier norms.
    B=np.zeros((6,6));yn=[]
    for i in range(6):
        yn.append(upper(sum(rat(sp.Rational(11,10))**abs(n-N)*abs(v)for n,v in enumerate(ys[i]))))
        for j in range(6):
            cc=list(jf[i][j]);cc[2*N]-=rat(linear[i,j]);B[i,j]=upper(sum(rat(sp.Rational(11,10))**abs(n-2*N)*abs(v)for n,v in enumerate(cc)))
    kt,dt=kout(N+1);tailcols=colnorm(updot(kt,B),np.array(dd),np.array(dd));tailnorm=float(max(tailcols));Z1=float(inflate(max(max(inflate(lowcols+hlcols)),max(ltcols)+tailnorm)))
    Amax=float(max(max(colnorm(abs(R),iu,ol)),max(colnorm(kt,np.array(dd),np.array(dd)))))
    dl=np.zeros((len(lo)+1,len(li)+1))
    for c,(i,n)in enumerate(li):
        if n:dl[lo.index((i,n)),c]=(1 if ODD[i]else -1)*n
    dm,de=dot_enclose(R,dl,np.zeros_like(dl));AD=float(max(max(colnorm(inflate(abs(dm)+de),iu,il)),max(colnorm(dt,np.array(dd),np.array(dd)))))
    YY=float(inflate(Ylow+upper(Yhi)));radius=float(inflate(2*YY/(1-Z1))) if Z1<1 else None
    Hnorm=None;Z2=None;ball=None;contract=None
    if radius:
        radii=[iv.mpf(float(v))+iv.mpf(radius)/dd[i]for i,v in enumerate(yn)]
        HH=[]
        for j in range(6):
            for k in range(6):
                val=iv.mpf(0)
                for i in range(6):
                    vv=iv.mpf(0)
                    for powers,c in sp.Poly(sp.diff(G[i],Y[j],Y[k]),*Y).terms():
                        term=abs(rat(c))
                        for l,pow in enumerate(powers):term*=radii[l]**pow
                        vv+=term
                    val+=dd[i]*vv/(dd[j]*dd[k])
                HH.append(upper(val))
        Hnorm=max(HH);Z2=float(inflate(Amax*Hnorm+2*AD));ball=float(inflate(YY+Z1*radius+.5*Z2*radius**2));contract=float(inflate(Z1+Z2*radius))
    passed=bool(radius and ball<radius and contract<1 and max(lowcols)<1)
    lift_bounds=None;insertion_bound=None
    if passed:
        hs=sp.Matrix([sp.sympify(v)for v in D['solution']]);lift=H*sp.Matrix(list(Y)+list(hs));lift_bounds=[]
        for expr in lift:
            cc=polyseries(expr,2*N)
            center=sum(rat(sp.Rational(11,10))**abs(n-2*N)*abs(v)for n,v in enumerate(cc))
            derivative_bounds=[]
            for j in range(6):
                dv=iv.mpf(0)
                for powers,c in sp.Poly(sp.diff(expr,Y[j]),*Y).terms():
                    term=abs(rat(c))
                    for k,pow in enumerate(powers):term*=radii[k]**pow
                    dv+=term
                derivative_bounds.append(upper(dv/dd[j]))
            lift_bounds.append(upper(center+iv.mpf(radius)*max(derivative_bounds)))
        insertion_weights=[11,87,34,263,11,302,87,41]
        insertion_bound=upper(rat(sp.Rational(23,3))*sum(iv.mpf(v)*b for v,b in zip(lift_bounds,insertion_weights)))
    return dict(epsilon=eps,epsilon_exact=str(eps),order=N,nu='11/10',coordinate_weights=dd,omega_center=float(x[-1]),radius=radius,Y=YY,Z1=Z1,Z2=Z2,ball_bound=ball,contraction_bound=contract,finite_inverse_defect=float(max(lowcols)),low_to_tail=float(max(hlcols)),tail_to_low=float(max(ltcols)),tail_to_tail=tailnorm,preconditioner_norm=Amax,preconditioned_derivative_norm=AD,hessian_bound=Hnorm,certified=passed,coefficients=x.tolist(),solver_success=bool(sol.success),native_profile_Wiener_bounds=lift_bounds,native_insertion_upper=insertion_bound,arithmetic='35-decimal interval polynomial convolution; IEEE754 finite products with explicit gamma bound and1e-12 outward safety margin; no overflow/underflow relevant to margins')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--scout',action='store_true');ap.add_argument('--certify',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args()
    if args.scout:
        rows=scout();OUT.write_text(json.dumps({'status':'SCOUT_ONLY','scouts':rows,'dependency_sha256':hashlib.sha256((ROOT/DEP).read_bytes()).hexdigest()},indent=2)+'\n')

    if args.certify or args.verify:
        d=json.loads(OUT.read_text());certs=[]
        for row in [d['scouts'][0],d['scouts'][-1]]:
            for N in [16,32,64]:
                c=certificate_for(row,N);certs.append(c);print(json.dumps({k:v for k,v in c.items() if k not in ['coefficients']}),flush=True)
                if c['certified']:break
        if args.verify:
            assert len(certs)==len(d['profile_certificates'])
            for a,b in zip(certs,d['profile_certificates']):
                assert (a['epsilon_exact'],a['order'],a['certified'])==(b['epsilon_exact'],b['order'],b['certified'])
                for key in ['Y','Z1','finite_inverse_defect']:
                    assert abs(a[key]-b[key])<=1e-10*max(abs(a[key]),abs(b[key]))+1e-25
            assert d['probe_sha256']==hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
            for p,h in d['dependencies'].items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h
            print('PASS endpoint interval certificates; whole amplitude interval and full spectrum NOT certified')
        else:
            d['profile_certificates']=certs;d['status']='ENDPOINT_PROFILES_CERTIFIED_INTERVAL_AND_SPECTRUM_UNDETERMINED'
            d['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
            deps=[DEP,'lab/process/john-nonlinear-family-certificates.json','lab/process/john-transfer-certificates.json']
            d['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}
            import mpmath,scipy
            d['environment']={'python':sys.version.split()[0],'numpy':np.__version__,'scipy':scipy.__version__,'sympy':sp.__version__,'mpmath':mpmath.__version__,'BLAS_threads':1}
            d['claim_ceiling']='Two exact endpoint Fourier-amplitude periodic profiles only; no connected branch certificate, old finite-amplitude coordinate identity, native spectrum, backreaction or physical energy.'
            OUT.write_text(json.dumps(d,indent=2)+'\n')
