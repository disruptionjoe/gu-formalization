#!/usr/bin/env python3
"""Parameter-uniform rational contraction tubes for the owned W2 polynomial.

Numerical endpoints are scouts. Verification recomputes rational inequalities
from the frozen bank and endpoint strings; no numerical inverse enters proof.
Use the existing python-flint/numpy CAS environment, one BLAS thread.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[key]='1'
import argparse, hashlib, json, time
from fractions import Fraction
from pathlib import Path
from flint import fmpq as Q, fmpq_mat as Mat
ROOT=Path(__file__).resolve().parents[2]
BANK=ROOT/'lab/process/source-action-deep-coefficients.json'
CONSTRAINTS=ROOT/'lab/process/source-action-kappa1-constraints.json'
OUT=ROOT/'lab/process/stationary-continuation-certificates.json'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(A): return max(sum(abs(A[i,j]) for j in range(A.ncols())) for i in range(A.nrows()))
def vec(v): return Mat([[x] for x in v])
def vals(A): return [A[i,0] for i in range(A.nrows())]

def system():
    D=json.loads(BANK.read_text()); n=D['dimension']; assert n==59 and D['closed']
    g=list(map(Q,D['gram']))
    def prod(mask):
        z=Q(1)
        for i,a in enumerate(g):
            if int(mask)>>i&1:z*=a
        return z
    scales=[]
    for row in D['basis']:
        a=sum(abs(prod(c)/prod(e))*Q(v)**2 for e,c,v in row);s=Q(1)
        while s*s<a:s*=2
        while (s/2)**2>=a:s/=2
        assert (s/2)**2<a<=s*s;scales.append(s)
    S=[Q(0)]*n;K=Mat(n,n);N=[];qn=[Q(0)]*n
    for i,v in D['S'].items():S[int(i)]=scales[int(i)]*Q(v)
    for j,row in D['K'].items():
        for i,v in row.items():K[int(i),int(j)]=scales[int(i)]*Q(v)/scales[int(j)]
    for pair,row in D['N'].items():
        i,j=map(int,pair.split(','))
        for k,v in row.items():
            k=int(k);c=Q(v)*scales[k]/scales[i]/scales[j];N.append((k,i,j,c));qn[k]+=(1 if i==j else 2)*abs(c)
    cs=json.loads(CONSTRAINTS.read_text())['exact_probe']['spin7']['isolated_scalar_eigenvalues']
    factors=[(z['kernel_index'],[Q(c)/s for c,s in zip(z['background59_coefficients'],scales)]) for z in cs]
    assert len(factors)==2
    return n,scales,vec(S),K,N,qn,factors

def polynomial(n,S,K,N,m,d,hm,dh):
    """Exact u coefficients of F(hm+dh*u,m+d*u) and D_yF."""
    P0=vals(S+K*vec(m));P1=vals(K*vec(d));P2=[Q(0)]*n
    B0=Mat(K);B1=Mat(n,n)
    for k,i,j,c in N:
        f=1 if i==j else 2
        P0[k]+=f*c*m[i]*m[j];P1[k]+=f*c*(m[i]*d[j]+d[i]*m[j]);P2[k]+=f*c*d[i]*d[j]
        B0[k,i]+=2*c*m[j];B1[k,i]+=2*c*d[j]
        if i!=j:B0[k,j]+=2*c*m[i];B1[k,j]+=2*c*d[i]
    F=[vec([m[i]+hm*P0[i] for i in range(n)]),vec([d[i]+dh*P0[i]+hm*P1[i] for i in range(n)]),vec([dh*P1[i]+hm*P2[i] for i in range(n)]),vec([dh*P2[i] for i in range(n)])]
    I=Mat([[int(i==j) for j in range(n)] for i in range(n)])
    J=[I+hm*B0,dh*B0+hm*B1,dh*B1]
    return F,J,I

def tube(sys,h0,h1,x0,x1):
    n,scales,S,K,N,qn,factors=sys;m=[(a+b)/2 for a,b in zip(x0,x1)];d=[(b-a)/2 for a,b in zip(x0,x1)];hm=(h0+h1)/2;dh=(h1-h0)/2
    F,J,I=polynomial(n,S,K,N,m,d,hm,dh)
    try:R=J[0].inv()
    except ZeroDivisionError:return {'accepted':False,'reason':'singular predictor-midpoint Jacobian'}
    RF=[R*f for f in F];RJ=[I-R*J[0],-R*J[1],-R*J[2]]
    e=max(sum(abs(f[i,0]) for f in RF) for i in range(n))
    a=max(sum(sum(abs(z[i,j]) for z in RJ) for j in range(n)) for i in range(n))
    b=max(sum(abs(R[i,k])*qn[k] for k in range(n)) for i in range(n))*max(abs(h0),abs(h1))
    r=2*e/(1-a) if a<1 and e else ((1-a)/(4*b) if a<1 and b else Q(1))
    image=e+a*r+b*r*r;lip=a+2*b*r;ok=a<1 and r>0 and image<=r and lip<1
    out={'accepted':bool(ok),'e':str(e),'a':str(a),'b':str(b),'radius':str(r),'image_bound':str(image),'lipschitz':str(lip),'display':dict(e=float(e),a=float(a),b=float(b),r=float(r),lip=float(lip))}
    if ok:
        out['constraint_factors']=[]
        for idx,c in factors:
            cm=sum(z*t for z,t in zip(c,m));cd=sum(z*t for z,t in zip(c,d));z0=1+hm*cm
            err=abs(dh*cm+hm*cd)+abs(dh*cd)+max(abs(h0),abs(h1))*r*sum(map(abs,c))
            out['constraint_factors'].append({'kernel_index':idx,'lower':str(z0-err),'upper':str(z0+err),'sign':'positive' if z0-err>0 else ('negative' if z0+err<0 else 'UNDETERMINED')})
    return out

def controls():
    # F=x-h and a noninvertible derivative control. Full pipeline, n=1.
    s=(1,[Q(1)],vec([-Q(1)]),Mat([[0]]),[],[Q(0)],[])
    t=tube(s,Q(0),Q(1),[Q(0)],[Q(1)]);assert t['accepted'] and Q(t['e'])==0
    # F=x+h*x^2: broad erroneous predictor must not be certified.
    z=(1,[Q(1)],vec([Q(0)]),Mat([[0]]),[(0,0,0,Q(1))],[Q(1)],[])
    bad=tube(z,Q(1),Q(1),[-Q(1)/2],[-Q(1)/2]);assert not bad['accepted']
    # Independently evaluate all polynomial coefficients against direct sums.
    n=2;S=vec([Q(1),Q(-2)]);K=Mat([[1,2],[-3,4]]);N=[(0,0,1,Q(3)),(1,1,1,Q(-2))];m=[Q(1,3),Q(2,5)];d=[Q(-1,7),Q(3,8)];hm=Q(2,3);dh=Q(1,4)
    F,J,I=polynomial(n,S,K,N,m,d,hm,dh)
    for u in [Q(-1),Q(0),Q(2,7),Q(1)]:
        x=[a+u*b for a,b in zip(m,d)];h=hm+u*dh;v=vals(vec(x)+h*(S+K*vec(x)));A=I+h*K
        for k,i,j,c in N:
            v[k]+=h*(1 if i==j else 2)*c*x[i]*x[j];A[k,i]+=2*h*c*x[j]
            if i!=j:A[k,j]+=2*h*c*x[i]
        assert all(sum(u**p*f[i,0] for p,f in enumerate(F))==v[i] for i in range(n))
        assert all(sum(u**p*a[i,j] for p,a in enumerate(J))==A[i,j] for i in range(n) for j in range(n))
    return ['affine exact tube','singular midpoint rejected','independent polynomial/Jacobian substitution at four points']

def generate():
    import numpy as np
    sys=system();n,scales,S,K,N,qn,factors=sys
    Sn=np.array([float(x) for x in vals(S)]);Kn=np.array([[float(K[i,j]) for j in range(n)] for i in range(n)]);Nn=np.zeros((n,n,n))
    for k,i,j,c in N:Nn[k,i,j]=Nn[k,j,i]=float(c)
    def newton(h,x):
        x=np.array([float(v) for v in x]);h=float(h)
        for it in range(30):
            f=x+h*(Sn+Kn@x+np.einsum('ijk,j,k->i',Nn,x,x));J=np.eye(n)+h*(Kn+2*np.einsum('ijk,k->ij',Nn,x))
            try:delta=np.linalg.solve(J,f)
            except np.linalg.LinAlgError: return None
            x-=delta
            if not np.all(np.isfinite(x)):return None
            if np.max(np.abs(delta))<1e-13:return [Q(str(Fraction(format(v,'.20f')))) for v in x]
        return None
    started=time.monotonic();h=Q(0);x=[Q(0)]*n;step=Q(1,1000);target=Q(3,20);records=[];fails=[];trials=0;last={};stop='target'
    while h<target:
        if len(records)>=1000 or trials>=5000 or time.monotonic()-started>=600:stop='preregistered resource cap';break
        if step<Q(1,1073741824):stop='preregistered minimum step';break
        end=min(h+step,target);trials+=1;y=newton(end,x)
        t=tube(sys,h,end,x,y) if y is not None else {'accepted':False,'reason':'Newton scout did not converge'}
        if t['accepted']:
            records.append({'h0':str(h),'h1':str(end),'x1':list(map(str,y)),'certificate':t});h=end;x=y;step=min(step*2,Q(1,100));print(json.dumps({'accepted':len(records),'h':float(h),'step':float(step),'elapsed':round(time.monotonic()-started,2)}),flush=True)
        else:
            last={'h0':str(h),'h1':str(end),'certificate':t};fails.append({'h0':str(h),'h1':str(end),'reason':t.get('reason','contraction inequality'),'display':t.get('display')});step/=2
    out={'schema_version':1,'basis_revision':'8d037f7e4c8fb9bdd280afb616121bced76fc8dd','preregistration_commit':'174ca4ec7','bank_sha256':sha(BANK),'constraints_sha256':sha(CONSTRAINTS),'scales':list(map(str,scales)),'controls':controls(),'slabs':records,'failures':fails,'last_failure':last,'last_h':str(h),'stop':stop,'trials':trials,'elapsed_seconds':time.monotonic()-started,'claim_ceiling':'Real stationary59 branch with invertible D_tF on certified chain; not full M_N regularity, complex disk, printed endpoint, physical domain or tilt/trace classification.'}
    OUT.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k] for k in ('last_h','stop','trials','elapsed_seconds')}))

def verify():
    controls();D=json.loads(OUT.read_text());assert D['bank_sha256']==sha(BANK) and D['constraints_sha256']==sha(CONSTRAINTS)
    s=system();assert list(map(str,s[1]))==D['scales'];x=[Q(0)]*59;h=Q(0)
    for rec in D['slabs']:
        assert Q(rec['h0'])==h;end=Q(rec['h1']);assert end>h;y=list(map(Q,rec['x1']));t=tube(s,h,end,x,y);assert t==rec['certificate'] and t['accepted']
        assert Q(t['image_bound'])<=Q(t['radius']) and Q(t['lipschitz'])<1
        x=y;h=end
    assert str(h)==D['last_h'] and D['slabs']
    # Corruption must fail strict comparison (test the verifier's comparison seam).
    wrong=dict(D['slabs'][0]['certificate']);wrong['e']=str(Q(wrong['e'])+1);assert wrong!=tube(s,Q(0),Q(D['slabs'][0]['h1']),[Q(0)]*59,list(map(Q,D['slabs'][0]['x1'])))
    print(json.dumps({'verified_slabs':len(D['slabs']),'last_h':str(h),'controls':len(D['controls'])+1,'native_hashes':True}))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--verify',action='store_true');z=a.parse_args();verify() if z.verify else generate()
