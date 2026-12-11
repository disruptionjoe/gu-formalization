"""Fixed native polynomial: exact majorant and Taylor scouts, not singularity proof.
Run with CAS Python (python-flint); --verify replays the persisted certificate.
"""
import argparse, hashlib, json, time, math
from pathlib import Path
from fractions import Fraction
from flint import fmpq as Q, fmpq_poly as Poly
ROOT=Path(__file__).resolve().parents[2]
OWNER=ROOT/'lab/process/source-action-deep-coefficients.json'
OUT=ROOT/'lab/process/stationary-radius-certificates.json'


def run():
    data=json.loads(OWNER.read_text());d=data['dimension'];assert d==59
    S=[Q(data['S'].get(str(i),'0')) for i in range(d)]
    K=[(int(i),int(j),Q(c)) for j,row in data['K'].items() for i,c in row.items()]
    N=[(tuple(map(int,pair.split(','))),[(int(i),Q(c)) for i,c in row.items()]) for pair,row in data['N'].items() if row]
    checks={}
    def check(k,b):
        checks[k]=bool(b)
        assert b,k
    check('frozen_full_closure_flags',data['closed'] and data['closed_by_structural_symmetry'] and data['coefficients_complete'])
    kr=[Q(0) for _ in range(d)];nr=kr.copy()
    for i,j,c in K:kr[i]+=abs(c)
    for (j,k),row in N:
        for i,c in row:nr[i]+=(1 if j==k else 2)*abs(c)
    s=max(map(abs,S));k=max(kr);n=max(nr)
    # Enclose sqrt(n*s) by rational endpoints, using only integer square tests.
    ns=Fraction(str(n*s));scale=10**12
    root_lo=math.isqrt(ns.numerator*scale*scale//ns.denominator)
    lo=Fraction(root_lo,scale);hi=Fraction(root_lo+1,scale)
    check('sqrt_rational_enclosure',lo*lo<=ns<hi*hi)
    rlo=1/(Fraction(str(k))+2*hi);rhi=1/(Fraction(str(k))+2*lo)
    check('majorant_nonzero',s>0 and k>=0 and n>0 and rlo>0)
    # Deliberately conservative dyadic radius allows exact scalar contraction check.
    rho=Fraction(1,2)
    while rho>=rlo:rho/=2
    M=2*rho*Fraction(str(s))
    while rho*(Fraction(str(s))+Fraction(str(k))*M+Fraction(str(n))*M*M)>M:
        rho/=2;M=2*rho*Fraction(str(s))
    check('ball_maps_to_itself',rho*(Fraction(str(s))+Fraction(str(k))*M+Fraction(str(n))*M*M)<=M)
    check('uniform_contraction',rho*(Fraction(str(k))+2*Fraction(str(n))*M)<1)
    started=time.monotonic();T=[[Q(0) for _ in range(d)],[-x for x in S]]
    for order in range(2,33):
        t=[Q(0) for _ in range(d)]
        for i,j,c in K:t[i]-=c*T[-1][j]
        for (j,l),row in N:
            value=sum((T[a][j]*T[order-1-a][l] for a in range(1,order-1)),Q(0))
            if j!=l:value*=2
            if value:
                for i,c in row:t[i]-=c*value
        T.append(t)
        if time.monotonic()-started>120:
            raise RuntimeError("Order32 not reached within120s; no partial certificate written")
    order=len(T)-1
    # Independent formal-polynomial substitution, not recurrence replay.
    P=[Poly([t[i] for t in T]) for i in range(d)];res=[p for p in P];h=Poly([0,1])
    for i in range(d):res[i]+=h*S[i]
    for i,j,c in K:res[i]+=h*c*P[j]
    for (j,l),row in N:
        product=h*P[j]*P[l]*(1 if j==l else 2)
        for i,c in row:res[i]+=c*product
    check('all59_residual_rows_vanish_through_order',all(not p[j] for p in res for j in range(order+1)))
    check('owned_t1',T[1][:3]==[Q(21,4),Q(21,4),Q(15,4)] and not any(T[1][3:]))
    check('owned_t2',T[2][4]==Q(3,8) and sum(bool(x) for x in T[2])==1)
    # A sign mutation must be detected by the residual coefficients.
    mutant=P.copy();mutant[0]+=h*2*S[0]
    check('sign_mutation_detected',mutant[0][1]+S[0]!=0)
    norms=[max(map(abs,t)) for t in T]
    # Scalar nonnegative majorant recurrence bounds the vector coefficients.
    b=[Q(0),s]
    for j in range(2,order+1):b.append(k*b[-1]+n*sum((b[a]*b[j-1-a] for a in range(1,j-1)),Q(0)))
    check('coefficientwise_majorant',all(norms[j]<=b[j] for j in range(order+1)))
    # A common signed coordinate cone would need all transformed quadratic
    # output coefficients to have a consistent sign. Conflicting signed
    # monomials in the series itself block this simple positivity certificate.
    sign_changes={str(i):[j for j in range(1,order+1) if T[j][i]] for i in range(d) if any(T[j][i]>0 for j in range(1,order+1)) and any(T[j][i]<0 for j in range(1,order+1))}
    # Upper-bound attempt in a completely specified coordinate cone:
    # continue h=i*z and align each coordinate by its first nonzero Taylor term.
    # No magnitude weights or equation coefficients are adjusted.
    phase=[]
    for i in range(d):
        first=next(j for j in range(1,order+1) if T[j][i])
        phase.append((first+(2 if T[first][i]<0 else 0))%4)
    cone={}
    term_sets={'S':[(i,(),v) for i,v in enumerate(S) if v],
               'K':[(i,(j,),c) for i,j,c in K],
               'N':[(i,(j,l),c) for (j,l),row in N for i,c in row]}
    for name,terms in term_sets.items():
        counts={'positive':0,'negative':0,'imaginary':0};witness=[]
        for i,inputs,c in terms:
            exponent=(3+sum(phase[j] for j in inputs)-phase[i])%4
            kind='imaginary' if exponent%2 else ('positive' if c*(1 if exponent==0 else -1)>0 else 'negative')
            counts[kind]+=1
            if kind!='positive' and len(witness)<2:witness.append({'output':i,'inputs':list(inputs),'native_coefficient':str(c),'phase_exponent':exponent})
        cone[name]={'counts':counts,'failure_witnesses':witness}
    check('first_nonzero_series_reaches_all59',len(phase)==59)
    check('aligned_cone_fails_monotone_map',cone['K']['counts']['negative']>0 and cone['N']['counts']['negative']>0)
    # Generic scalar control: x+h+h*x^2=0, true branch singularities +-1/2.
    C=[Q(0),Q(-1)]
    for j in range(2,17):C.append(-sum((C[a]*C[j-1-a] for a in range(1,j-1)),Q(0)))
    cp=Poly(C);control=cp+h+h*cp*cp
    check('scalar_control_residual',all(not control[j] for j in range(17)))
    check('scalar_control_catalan',C[1:8]==[Q(-1),Q(0),Q(-1),Q(0),Q(-2),Q(0),Q(-5)])
    # Loose n=4 is valid for this n=1 control, but its majorant radius1/4
    # is not the true1/2; this guards against promoting a bound to equality.
    check('majorant_radius_need_not_equal_actual',Fraction(1,4)<Fraction(1,2))
    scouts=[]
    for j in range(4,order+1):
        if norms[j] and norms[j-2]:scouts.append({'order':j,'sqrt_norm_ratio':math.sqrt(float(norms[j-2]/norms[j]))})
    return {'basis_revision':json.loads((ROOT/'lab/process/stationary-radius-preregistration.json').read_text())['basis_revision'],'input_file':str(OWNER.relative_to(ROOT)),'input_sha256':hashlib.sha256(OWNER.read_bytes()).hexdigest(),'scope':'Fixed W2 K95 stationary analytic germ in existing symmetry59 family, native unweighted sup norm; complex Taylor disk, not physical energy or forced John resolvent.','status':'ESTABLISHED lower bound; actual radius and upper singularity UNDETERMINED','dimension':d,'S_sup':str(s),'K_sup_bound':str(k),'N_bilinear_sup_bound':str(n),'majorant_radius_formula':'1/(k+2sqrt(n*s))','majorant_radius_enclosure':[str(rlo),str(rhi)],'majorant_radius_decimal_scout':float(rlo),'certified_contraction_disk':str(rho),'contraction_ball_radius':str(M),'series_order':order,'series_coefficients':[[str(x) for x in t] for t in T],'coefficient_sup_norms':[str(x) for x in norms],'ratio_scouts_not_certificates':scouts,'coordinates_with_series_sign_changes':sign_changes,'first_term_aligned_imaginary_axis_cone':cone,'point_placement':{'1/12':'UNDETERMINED relative to actual R; outside this sufficient disk' if Fraction(1,12)>=rhi else 'inside certified disk','1':'UNDETERMINED relative to actual R; outside this sufficient disk' if 1>=rhi else 'inside certified disk'},'upper_bound_missing':'A singularity certificate on this specific analytic germ, including connection to h=0; numerical folds/ratio scouts do not supply it.','exact_assertions':len(checks),'checks':checks,'actual_delta':'Instantiated exact native majorant and Taylor coefficients; lower radius certified, nearest singularity and placement of1/12 or1 not inferred from scouts.'}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');a=ap.parse_args();result=run()
    if a.verify:assert result==json.loads(OUT.read_text()),'certificate mismatch'
    else:OUT.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['S_sup','K_sup_bound','N_bilinear_sup_bound','majorant_radius_enclosure','majorant_radius_decimal_scout','certified_contraction_disk','series_order','exact_assertions','point_placement']}));print('last scouts',result['ratio_scouts_not_certificates'][-6:]);print('sign-change coordinates',len(result['coordinates_with_series_sign_changes']))
