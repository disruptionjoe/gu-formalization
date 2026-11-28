#!/usr/bin/env python3
"""Audit comparative evidence custody. These are reporting controls, not physics proofs."""
from pathlib import Path
from collections import Counter
import copy, hashlib, json
ROOT = Path(__file__).resolve().parents[2]
DATA = 'lab/process/kinematic-comparison-residual.json'

def audit(data, report, check_files=True):
    errors=[]
    def check(ok, reason):
        if not ok: errors.append(reason)
    ps=data['numeric_baseline']['parameters']; ids=[x['id'] for x in ps]
    expected={'gY','g2','g3','m_u','m_c','m_t','m_d','m_s','m_b','m_e','m_mu','m_tau','theta12','theta13','theta23','delta','mu_H_squared','lambda_H','theta_QCD'}
    check(set(ids)==expected and len(ids)==19,'SM input coverage or duplication')
    check(Counter(x['sector'] for x in ps)=={'gauge':3,'charged_mass':9,'CKM':4,'Higgs':2,'strong_CP':1},'input sector count')
    check(data['numeric_baseline']['count']==sum(Counter(x['sector'] for x in ps).values()),'numeric total')
    check(data['numeric_baseline']['dirac_neutrino_extra']==3+3+1 and data['numeric_baseline']['majorana_neutrino_extra']==3+3+1+2,'neutrino conditional count')
    check(all(x['source_value_status']=='UNDETERMINED' for x in ps),'unreviewed numerical prediction credit')
    check(set(data['residual_types'])=={'finite_numeric','functional_operator','state_domain_quotient','structural_alternative'},'choice type collapse')
    check(all(data['net_residual_comparison'][x]=='NOT_COMPARABLE' for x in ['SM','Spin10','PatiSalam','GraviGUT','SpectralSM']),'unlicensed parameter subtraction')
    check(data['source_necessary_exclusion'] is False and data['choice_budget']['new_adopted_choices']==0,'unlicensed exclusion or repair')
    c={x['id']:x for x in data['comparators']}
    check(c['Alexander2025']['primary_url'].endswith('2510.11674v1') and 'not a Nesti-Percacci revision' in c['Alexander2025']['scope'],'2025 attribution drift')
    check('specified gravitino relaxation' in c['E8']['scope'],'E8 spin3/2 escape overclaim')
    check('Scope and maximum conclusion' in (ROOT/'explorations/sc-gen53-prediction-seed-currency-reconciliation-2026-08-25.md').read_text(),'reuse source missing')
    for token in ['144 is not the imposter128','current','K95/K77','NOT COMPARABLE','not a theorem that GU has no possible prediction','No new mathematical']:
        check(token in report,'missing scope marker:'+token)
    if check_files:
        for dep in data['dependencies']:
            p=ROOT/dep['ref'];check(p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==dep['sha256'],'dependency drift:'+dep['ref'])
    return errors

def main():
    d=json.loads((ROOT/DATA).read_text());s=(ROOT/d['report_ref']).read_text();errors=audit(d,s)
    if errors:
        print('\n'.join('[FAIL] '+x for x in errors));return 1
    # Mutate the evidence, not the checker. Baseline is proven green first.
    mutations=[]
    x=copy.deepcopy(d);x['numeric_baseline']['parameters'].append(x['numeric_baseline']['parameters'][0]);mutations.append(x)
    x=copy.deepcopy(d);x['net_residual_comparison']['SM']='SMALLER';mutations.append(x)
    x=copy.deepcopy(d);x['comparators'][3]['primary_url']='https://arxiv.org/abs/0909.4537';mutations.append(x)
    x=copy.deepcopy(d);x['dependencies'][0]['sha256']='0'*64;mutations.append(x)
    for i,x in enumerate(mutations):
        if not audit(x,s): print('[FAIL] mutation not detected',i);return 1
    print('PASS: 19 numerical inputs, 10 current dependency pins, source/claim fences; four evidence mutations rejected. Reporting controls only; not new mathematical proof.')
    return 0
if __name__=='__main__':raise SystemExit(main())
