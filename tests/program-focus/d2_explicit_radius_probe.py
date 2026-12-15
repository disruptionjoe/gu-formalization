#!/usr/bin/env python3
"""Exact uniform D2 local sign certificate; no sampling inference or physical norm."""
from pathlib import Path
import argparse,hashlib,json,sys
sys.dont_write_bytecode=True
import sympy as sp
import d2_spectral_form_probe as owner
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-explicit-radius-certificates.json'

def construct():
    a,v1,v2,v3,t1,t2,z=sp.symbols('a v1 v2 v3 t1 t2 z')
    coords=(a,v1,v2,v3,t1,t2);v=sp.Matrix([v1,v2,v3]);T=sp.diag(t1,t2,-t1-t2)
    eta=sp.diag(-1,1,1,1);s=sp.zeros(4);s[0,0]=a
    for i in range(3):
        s[0,i+1]=s[i+1,0]=v[i]
        for j in range(3):s[i+1,j+1]=T[i,j]+(a/3 if i==j else 0)
    A=eta*s;X=sp.eye(4)+z*A
    cp=X.charpoly().all_coeffs();e=[-cp[1],cp[2],-cp[3],cp[4]]
    m=[-1,-X[0,0],-(X**2)[0,0],-(X**3)[0,0]]
    N=sp.Poly(sp.expand(owner.N0_of(e)-12*owner.N2_of(e,m)),z)
    B=sp.Rational(4,3)*a*T-(T*T-sp.trace(T*T)*sp.eye(3)/3)-(v*v.T-v.dot(v)*sp.eye(3)/3)
    J=sp.Matrix([[0,-v3,v2],[v3,0,-v1],[-v2,v1,0]]);C=T*J-J*T
    pairs=[(0,1),(0,2),(1,2)]
    Q=[sp.expand(B[i,i])for i in range(3)]+[sp.expand(B[i,j])for i,j in pairs]+[sp.expand(C[i,j])for i,j in pairs]
    weights=[6]*3+[12]*6
    n4=sp.expand(sum(w*q*q for w,q in zip(weights,Q)))
    return coords,A,N,Q,weights,n4

def verify(data):
    checks=[]
    def ck(name,value):
        assert value,name
        checks.append(name)
    coords,A,N,Q,w,n4=construct()
    ck('trace-normalized A',sp.trace(A)==0)
    ck('numerator has only degree four and six',set(N.monoms())=={(4,),(6,)})
    ck('quartic sum of squares',sp.expand(N.coeff_monomial(N.gens[0]**4)-n4)==0)
    ck('quadrics match certificate',data['quadrics']==[str(q)for q in Q])
    ck('weights match',data['weights']==w)
    # Certificate records a subset of coordinate x quadratic products; no implicit basis change.
    indices=[tuple(ij)for ij in data['generators']]
    ck('distinct product indices',len(set(indices))==len(indices))
    ck('all product indices in range',all(0<=i<6 and 0<=j<9 for i,j in indices))
    g=[coords[i]*Q[j]for i,j in indices];H=sp.zeros(len(g))
    for i,j,c in data['gram_terms']:
        c=sp.Rational(c)
        if i==j:H[i,i]+=c
        else:H[i,j]+=c/2;H[j,i]+=c/2
    ck('Gram symmetric',H==H.T)
    target=N.coeff_monomial(N.gens[0]**6)
    actual=sp.expand(sum(sp.Rational(c)*g[i]*g[j]for i,j,c in data['gram_terms']))
    ck('exact sextic Gram polynomial identity',sp.expand(actual-target)==0)
    ck('stored sextic agrees',sp.expand(sp.sympify(data['n6'])-target)==0)
    norm=max(sum(abs(H[i,j])for j in range(len(g)))for i in range(len(g)))
    ck('exact maximum row sum63',norm==63)
    ck('Frobenius dominates coordinate norm',sp.expand(sum(x*x for x in A)-sum(x*x for x in coords)-(coords[0]**2/3+sum(x*x for x in coords[1:4])+(coords[4]+coords[5])**2))==0)
    ck('minimum SOS weight6',min(w)==6)
    ck('radius one quarter leaves11/32',1-sp.Rational(63,6)*sp.Rational(1,4)**2==sp.Rational(11,32))
    ck('inverse estimate for metric radius one sixth',sp.Rational(1,6)/(1-sp.Rational(3,2)*sp.Rational(1,6))==sp.Rational(2,9))
    ck('two ninths inside one quarter',sp.Rational(2,9)<sp.Rational(1,4))
    ck('countercontrol incorrect Gram coefficient rejected',sp.expand(actual+g[0]**2-target)!=0)
    ck('countercontrol radius one third fails THIS bound',1-sp.Rational(21,2)*sp.Rational(1,3)**2<0)
    # Direct inherited rational coefficient checks are implementation controls, not the uniform proof.
    for raw in [sp.zeros(6,1),sp.Matrix([0,sp.Rational(1,10),0,0,0,0]),sp.Matrix([sp.Rational(1,20),0,sp.Rational(1,30),0,sp.Rational(1,40),0])]:
        sub=dict(zip(coords,raw));Ar=A.subs(sub);X=sp.eye(4)+Ar;eta=sp.diag(-1,1,1,1);y=eta*X.inv()
        native=owner.ell_closed([[owner.F(int(x.p),int(x.q))for x in row]for row in y.tolist()])
        predicted=sp.Rational(2,5)*(n4+target).subs(sub)/X.det()
        ck('inherited closed-form control '+str(list(raw)),predicted==sp.Rational(native.numerator,native.denominator))
    # Nonzero timelike, spacelike and null rank-one zero controls after inverse normalization.
    eta=sp.diag(-1,1,1,1)
    for wvec in [sp.Matrix([1,0,0,0]),sp.Matrix([0,1,0,0]),sp.Matrix([1,1,0,0])]:
        Ar=sp.Rational(1,20)*(eta*wvec*wvec.T-(wvec.T*eta*wvec)[0]*sp.eye(4)/4)
        sy=eta*Ar;aa=sy[0,0];sub=dict(zip(coords,[aa,sy[0,1],sy[0,2],sy[0,3],sy[1,1]-aa/3,sy[2,2]-aa/3]))
        ck('rank-one trace-free coordinates '+str(list(wvec)),A.subs(sub)==Ar)
        ck('rank-one within radius '+str(list(wvec)),sum(q*q for q in Ar)<sp.Rational(1,16))
        y=eta*(sp.eye(4)+Ar).inv()
        native=owner.ell_closed([[owner.F(int(q.p),int(q.q))for q in row]for row in y.tolist()])
        ck('rank-one native and polynomial zeros '+str(list(wvec)),native==0 and n4.subs(sub)==0 and target.subs(sub)==0)
    return {'outcome':'ESTABLISHED','inverse_normalized_radius':'1/4','metric_relative_sufficient_radius':'1/6','remainder_constant':'21/2','numerator_margin':'11/32','check_count':len(checks),'checks':checks,'gram_row_sum':str(norm),'generator_count':len(g),'gram_product_count':len(data['gram_terms'])}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args()
    d=json.loads(OUT.read_text());result=verify(d)
    deps=['tests/program-focus/d2_spectral_form_probe.py','tests/program-focus/d2_cone_decision_probe.py','lab/process/d2-spectral-form-certificates.json','lab/process/d2-explicit-radius-preregistration-2026-12-15.json']
    result['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}
    result['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    if args.write:d['validation']=result;OUT.write_text(json.dumps(d,indent=2)+'\n')
    if args.verify:assert d['validation']==result,'certificate replay mismatch'
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
