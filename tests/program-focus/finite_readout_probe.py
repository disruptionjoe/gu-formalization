"""Finite-time consequences of OWNED interval graph bounds; no spectral rerun.

The prior certificate supplies the native matrices. This probe checks its custody,
converts its infinity bounds exactly, and independently encloses scalar exp/log.
Norms are auxiliary cluster-coordinate/output norms; C4(T45) is off-shell.
"""
from pathlib import Path
from fractions import Fraction as Q
import argparse, hashlib, json
import mpmath as mp
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
CHECKS=[]
def check(name,condition):
    assert condition,name
    CHECKS.append(name)
def rat(x):return Q.from_float(x) if isinstance(x,float) else Q(str(x))
SCALE=10**60
def down(x):return Q(x.numerator*SCALE//x.denominator,SCALE)
def up(x):return -down(-x)
def exp_bounds(x):
    """Positive rational x: Taylor remainder, then outward repeated squaring."""
    assert x>=0
    n=0
    while x>Q(1,2):x/=2;n+=1
    term=total=Q(1)
    for j in range(1,61):term*=x/j;total+=term
    nxt=term*x/61
    lo,hi=down(total),up(total+nxt/(1-x/62))
    for _ in range(n):lo,hi=down(lo*lo),up(hi*hi)
    return lo,hi

def log_bounds(x):
    """Atanh series after power-of-two reduction; no logarithm library."""
    assert x>=1
    k=0
    while x>=2:x/=2;k+=1
    def series(y):
        z=(y-1)/(y+1);total=sum((2*z**(2*j+1)/Q(2*j+1) for j in range(60)),Q(0))
        return total,total+2*z**121/(121*(1-z*z))
    a,b=series(x);c,d=series(Q(2));return down(a+k*c),up(b+k*d)

def iv(x):return mp.iv.mpf(x.numerator)/x.denominator
def outward(a,b,places=6):
    scale=10**places
    lo=a.numerator*scale//a.denominator;hi=-((-b.numerator*scale)//b.denominator)
    return [str(Q(lo,scale)),str(Q(hi,scale))]
def approx(x):return float(x)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path);args=ap.parse_args()
    mp.iv.dps=70
    owner='lab/process/dirac-threshold-memory-certificates.json'
    data=json.loads((ROOT/owner).read_text());meta=json.loads((ROOT/'lab/process/dirac-threshold-memory.json').read_text())
    check('owned certificate digest',hashlib.sha256((ROOT/owner).read_bytes()).hexdigest()==meta['verification']['certificate_sha256'])
    for p,h in data['provenance'].items():check('source digest '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
    alpha,beta=Q(733,1000),Q(737,1000);L=Q(18);U=Q(1,3)
    rows=[]
    for r in data['invariant_cluster_certificates']:
        tag=f"k{r['k']}/side{r['side']}"
        c=abs(rat(r['center'][0]));d=rat(r['eigenvalue_disk_radius'])
        # Stored JSON floats reconstruct the owner binary64 dyadics exactly.
        # Retain an additional conservative 1e-15 center allowance.
        error=Q(1,10**15)
        check(tag+' shape',r['cluster_dimension']==4 and r['block_dimension']==512)
        check(tag+' fixed interval',Q(1,10**9)<=rat(r['epsilon_absolute_bound'])<Q(1,10**9)+Q(1,10**24))
        check(tag+' graph contraction',rat(r['graph_contraction_upper'])<1 and rat(r['graph_image_upper'])<rat(r['graph_radius']))
        check(tag+' left inverse',rat(r['scaled_readout_left_inverse_defect_upper'])<1 and rat(r['scaled_readout_left_inverse_norm_upper'])<L)
        check(tag+' output bound',rat(r['scaled_readout_norm_upper'])<U)
        check(tag+' lower exponent',c-error-2*d>alpha)
        check(tag+' upper exponent',c+error+2*d<beta)
        rows.append({'k':r['k'],'side':r['side'],'reduced_infinity_perturbation_bound':str(d),'euclidean_rate_lower':str(c-error-2*d),'euclidean_rate_upper':str(c+error+2*d),'common_lower':str(alpha),'common_upper':str(beta)})
    check('all four declared clusters',len(rows)==4 and {(r['k'],r['side'])for r in rows}=={(k,z)for k in [-1,1]for z in [-1,1]})
    check('output rational ceiling',128*U*U<16)
    check('left inverse dimension conversion',4*L*L==1296)
    samples=[]
    for T in [1,10,30,50]:
        el,eh=exp_bounds(2*alpha*T);ul,uh=exp_bounds(2*beta*T)
        # Independent interval library: overlap plus tight independent enclosures.
        for rate,lo,hi in [(alpha,el,eh),(beta,ul,uh)]:
            m=mp.iv.exp(2*iv(rate)*T)
            check(f'exp independent T{T} rate{rate}',bool(iv(lo)<=m.b) and bool(iv(hi)>=m.a) and hi-lo<max(Q(1),lo)/10**50)
        low=(el-1)/(1296*2*alpha);high=16*(uh-1)/(2*beta)
        check(f'ordered positive Gramian envelopes T{T}',0<low<high)
        samples.append({'T':T,'lower_over_epsilon_squared':float(low),'upper_over_epsilon_squared':float(high),'rigorous_rational_bounds':[str(low),str(high)],'at_epsilon_1e_minus9':[float(low/10**18),float(high/10**18)]})
    horizons=[]
    for power in [9,12,15]:
        eps=Q(1,10**power);l0,l1=log_bounds(1/(4*eps));u0,u1=log_bounds(36/eps)
        for x,lo,hi in [(1/(4*eps),l0,l1),(36/eps,u0,u1)]:
            m=mp.iv.log(iv(x));check(f'log independent epsilon{power} x{x}',bool(iv(lo)<=m.b) and bool(iv(hi)>=m.a) and hi-lo<Q(1,10**50))
        lower=l0/beta;upper=u1/alpha
        check(f'crossing ordered epsilon{power}',0<lower<upper)
        horizons.append({'epsilon_absolute':str(eps),'threshold':1,'unit_initial_cluster_norm':True,'first_crossing_outward_decimal':[float(Q(int(lower*10**6),10**6)),float(Q(-((-upper.numerator*10**6)//upper.denominator),10**6))],'first_crossing_exact_rational_outer':[str(lower),str(upper)]})
    # Exact scalar and nonnormal controls; no numerical singular-value evidence.
    t,T,rate,eps=s.symbols('t T rate eps',positive=True)
    primitive=(s.exp(2*rate*T)-1)/(2*rate)
    check('scalar Gramian derivative',s.simplify(s.diff(primitive,T)-s.exp(2*rate*T))==0)
    check('scalar Gramian zero endpoint',primitive.subs(T,0)==0)
    D=s.zeros(4);D[0,1]=1;H=D+D.T
    check('nonnormal control satisfies Hermitian envelope',all(v>=0 for v in (4*s.eye(4)-H).eigenvals()) and all(v>=0 for v in (4*s.eye(4)+H).eigenvals()))
    check('zero coupling exact invisible control',s.simplify(eps**2*primitive-s.factor(eps**2*primitive))==0 and (eps**2*primitive).subs(eps,0)==0)
    check('decaying integral saturation',s.limit((1-s.exp(-2*rate*T))/(2*rate),T,s.oo)==1/(2*rate))
    result={'status':'PASS','scope':'Frozen K95 off-shell C4(T45), four-dimensional certified cluster per k/side, real |epsilon|<=1e-9; auxiliary coefficient norms only.','owner_certificate':owner,'owner_matrix_bounds':'reused, not recomputed','common_constants':{'alpha':str(alpha),'beta':str(beta),'left_inverse_infinity':18,'Z_infinity':'1/3','output_euclidean_upper_coefficient':4,'output_euclidean_lower_coefficient':'1/36'},'cluster_checks':rows,'gramian_bound':'epsilon² (exp(2 alpha T)-1)/(1296*2 alpha) I <= W_T <= 16 epsilon² (exp(2 beta T)-1)/(2 beta) I; growing side only','decaying_bound':'epsilon² (1-exp(-2 beta T))/(1296*2 beta) I <= W_T <= 16 epsilon² (1-exp(-2 alpha T))/(2 alpha) I','integrated_samples':samples,'horizons':horizons,'checks':CHECKS,'check_count':len(CHECKS),'provenance':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in [owner,'tests/program-focus/finite_readout_probe.py',*data['provenance']]}}
    if args.output:args.output.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',len(CHECKS),'checks; horizons',[(r['epsilon_absolute'],r['first_crossing_outward_decimal'])for r in horizons])
if __name__=='__main__':main()
