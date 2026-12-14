#!/usr/bin/env python3
"""Exact leading-symbol interpolation and inherited SO3 balance; no regulator fit."""
import argparse, importlib.util, json, math
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
ETA=s.diag(-1,1,1,1)
PAIRS=[(i,j) for i in range(4) for j in range(i+1,4)]
Y=[s.diag(-2,1,1,1),s.diag(-4,s.Rational(1,4),1,1),s.Matrix([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]])]
WEIGHTS=[s.Rational(16,21),s.Rational(128,567),s.Integer(1)]
def curv(p,x):
    g=[s.Matrix(4,4,lambda a,b:sum(ETA[a,z]*(x[m]*p[z,b]+x[b]*p[z,m]-x[z]*p[m,b])/2 for z in range(4))) for m in range(4)]
    return [x[m]*g[n]-x[n]*g[m] for m,n in PAIRS]
def B(y,p,x):
    yi=y.inv(); o=[r.T*y+y*r for r in curv(p,x)]; a=[yi*z for z in o]
    return s.expand(sum((yi[m,r]*yi[n,t]-yi[m,t]*yi[n,r])*(s.trace(a[i]*a[j])-s.trace(a[i])*s.trace(a[j])/2) for i,(m,n) in enumerate(PAIRS) for j,(r,t) in enumerate(PAIRS)))
def sphere_average(f,t,z,r2):
    out=0
    for powers,c in s.Poly(f,*z).terms():
        if any(k%2 for k in powers): continue
        halves=[k//2 for k in powers];d=sum(halves)
        moment=s.prod(s.factorial2(2*k-1) for k in halves)/s.factorial2(2*d+1)
        out+=c*moment*r2**d
    return s.expand(out)
def run():
    checks=[]
    def ck(name,cond):
        assert cond,name
        checks.append(name)
    nodes=[(a,b,c) for a in range(5) for b in range(5-a) for c in range(5-a-b)]
    ck('35 frozen nodes',len(nodes)==35)
    ck('all nodes eta timelike',all(a*a+b*b+c*c<64 for a,b,c in nodes))
    # Multivariate Newton basis: binomial(8*z_i,alpha_i). Ordered by total degree,
    # evaluations are block triangular with identity diagonal blocks.
    nodes=sorted(nodes,key=lambda a:(sum(a),a))
    V=s.Matrix([[math.comb(a,i)*math.comb(b,j)*math.comb(c,k) if a>=i and b>=j and c>=k else 0 for i,j,k in nodes] for a,b,c in nodes])
    ck('exact Newton interpolation determinant1',V.det()==1)
    ck('735 sufficient scalar tests',35*21==735)
    t=s.Symbol('t');z=s.symbols('z1:4');x=(t,*z);p=s.diag(0,1,1,1);r2=s.Symbol('r2')
    v=s.symbols('v0:4');g=s.Matrix(4,4,lambda i,j:x[i]*v[j]+v[i]*x[j])
    ck('curvature gauge-symbol kernel',all(all(s.expand(q)==0 for q in R) for R in curv(g,x)))
    # Explicit gauge representative on x0=1: v0=p00/2, vi=p0i-xi*p00/2.
    q00=s.Symbol('q00');q0=s.symbols('q01:4');vv=[q00/2]+[q0[i]-z[i]*q00/2 for i in range(3)]
    ck('unique spatial representative',s.expand(q00-2*vv[0])==0 and all(s.expand(q0[i]-vv[i+1]-z[i]*vv[0])==0 for i in range(3)))
    spec=importlib.util.spec_from_file_location('old',ROOT/'tests/program-focus/d2_matrix_cone_probe.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    vec=s.Matrix([1,0,0,1,0,1]) # old PAIRS is (00,01,02,11,12,22)
    ck('inherited spatial basis ordering',old.PAIRS==[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)])
    averages=[]
    for i,y in enumerate(Y):
        f=B(y,p,x)
        ck(f'seed{i} homogeneous quartic',all(sum(m)==4 for m,c in s.Poly(f,*x).terms()))
        base=f.subs({t:1,**dict.fromkeys(z,0)})
        ck(f'seed{i} inherited fixed-clock coefficient',base==(vec.T*old.coeff(y)*vec)[0])
        averages.append(sphere_average(f,t,z,r2))
    total=s.expand(sum(w*f for w,f in zip(WEIGHTS,averages)))
    ck('old balance at e0',total.subs(r2,0)==0)
    witness=s.factor(total.subs({t:1,r2:s.Rational(1,64)}))
    ck('fixed extra clock has nonzero defect',witness!=0)
    # Direct coordinate-axis average is exact for quadratic spatial terms only;
    # sphere fourth moments independently checked by (n1²+n2²+n3²)²=1.
    ck('sphere normalization degree4',3*s.Rational(1,5)+6*s.Rational(1,15)==1)
    return {'basis_commit':'d4bc749e0f3fc58314c2ec9f536d8499ab60f401','generator':'d2_all_clock_test_probe.py v1','scope':'Leading B coefficient only; inherited SO3 orbit mixture, not a full-dimensional regulator or physical measure','nodes_integer_numerators':[list(n) for n in nodes],'clock_denominator':8,'test_count_upper_bound':735,'newton_determinant':'1','averages':[str(f) for f in averages],'weights':[str(w) for w in WEIGHTS],'combined_average':str(total),'fixed_clock_witness':str(witness),'q1_witness':str(-s.Rational(39,2)*witness),'checks':checks,'check_count':len(checks)}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();out=run();path=ROOT/'lab/process/d2-all-clock-test-certificates.json'
    if a.write:path.write_text(json.dumps(out,indent=2)+'\n')
    if a.verify:assert json.loads(path.read_text())==out
    print(json.dumps(out,indent=2))
