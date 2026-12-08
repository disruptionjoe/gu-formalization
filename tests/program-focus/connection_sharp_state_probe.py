#!/usr/bin/env python3
"""Exact state-obstruction witness for a declared connection-sharp observable star.
No physical algebra, state, or boundary law is selected by this probe.
"""
from pathlib import Path
from fractions import Fraction as Q
import argparse,hashlib,json
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/connection-sharp-state-certificates.json'

def independent_product(a,b,d):
    # Concatenate ordered generator words and reduce duplicates by adjacent swaps.
    word=[i for i in range(len(d)) if a>>i&1]+[i for i in range(len(d)) if b>>i&1]
    c=Q(1); changed=True
    while changed:
        changed=False
        for k in range(len(word)-1):
            if word[k]>word[k+1]:
                word[k],word[k+1]=word[k+1],word[k];c=-c;changed=True;break
            if word[k]==word[k+1]:
                c*=d[word[k]];del word[k:k+2];changed=True;break
    return sum(1<<i for i in word),c

def run():
    assert D==[-1,1,1,1]+[1]*6+[-1]*4
    e=engine(D);checks=[]
    def ck(name,value):
        assert value,name
        checks.append(name)
    def sharp_sign(mask):
        r=mask.bit_count();return (-1)**(r*(r+1)//2)
    counts={'full_positive':0,'full_negative':0,'even_positive':0,'even_negative':0}
    for m in range(1<<14):
        out,c=e.cmul(m,m)
        alt=independent_product(m,m,D)
        assert (out,c)==alt
        n=sharp_sign(m)*c
        assert out==0 and n in [-1,1]
        counts['full_positive' if n>0 else 'full_negative']+=1
        if m.bit_count()%2==0:counts['even_positive' if n>0 else 'even_negative']+=1
        # Same product but computational dagger gamma_i^dagger=D_i gamma_i.
        dsign=(-1)**(m.bit_count()*(m.bit_count()-1)//2)
        for i in range(14):
            if m>>i&1:dsign*=D[i]
        assert dsign*c==1
    ck('all 16384 native blade squares match independent word reduction',True)
    ck('full trace Gram has 8192 positive and 8192 negative blades',counts['full_positive']==counts['full_negative']==8192)
    ck('even trace Gram has 4096 positive and 4096 negative blades',counts['even_positive']==counts['even_negative']==4096)
    ck('computational dagger control all blade norms positive',True)
    # Primary-minus anti-involution on generator pairs; formula is extended anti-linearly.
    for i in range(14):
        for j in range(14):
            m,c=e.cmul(1<<i,1<<j); n,z=e.cmul(1<<j,1<<i)
            assert m==n and c*sharp_sign(m)==z
    ck('sharp reverses all 196 generator products',True)
    witnesses=[]
    for name,mask in [('gamma4',1<<4),('gamma4_gamma10',(1<<4)|(1<<10))]:
        m,c=e.cmul(mask,mask);sign=sharp_sign(mask)
        ck(name+' square is +1',m==0 and c==1)
        ck(name+' is sharp-skew',sign==-1)
        ck(name+' sharp square is -1',sign*c==-1)
        witnesses.append({'name':name,'blade_mask':mask,'degree':mask.bit_count(),'square':str(c),'sharp_sign':sign,'sharp_square':'-1'})
    # A sharp-closed opposite-sign grade-two witness in the raw scaled frame as control.
    raw=[-1,1,1,1,2,2,2,2,6,12,-2,-2,-2,-4]
    er=engine(raw)
    ck('positive rescaling cannot repair odd witness',er.cmul(16,16)==(0,Q(2)))
    ck('positive rescaling cannot repair even witness',er.cmul(1040,1040)==(0,Q(4)))
    deps=['tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','explorations/conditional-build/native-john-real-form-2026-12-03.md']
    return {'status':'PASS','scope':'declared full/even K95 coefficient Clifford algebra with primary-minus star; not native physical observable identification','checks':checks,'witnesses':witnesses,'trace_gram_counts':counts,'dependencies':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in deps},'positive_control':'scalar coefficient trace for computational dagger has diagonal Gram identity; not adopted as physical star','does_not_claim':['a physical observable algebra','state-history-boundary transfer','positivity for every subalgebra','SOURCE GU exclusion']}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');a=p.parse_args();r=run()
    if a.verify:assert json.loads(OUT.read_text())==r
    else:OUT.write_text(json.dumps(r,indent=2)+'\n')
    print('PASS',len(r['checks']),'exact checks; witnesses',r['witnesses'])
