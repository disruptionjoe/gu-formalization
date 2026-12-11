#!/usr/bin/env python3
"""Evidence-only currency integrity; not a scientific verification.

Checks the fixed five-row append boundary and sensitivity to verdict changes,
provenance loss and lane-C absorption. Original theorem certificates are reused.
"""
from pathlib import Path
from collections import Counter
import copy
import hashlib
import json
import subprocess
import yaml

ROOT = Path(__file__).resolve().parents[2]
BASE = 'lab/process/conditional-physics-ledger-v0.265.json'
NEW = 'lab/process/conditional-physics-ledger-v0.266.json'
AUDIT = 'lab/process/ledger-currency-audit-2026-12-11.json'
PROPOSALS = 'lab/process/ledger-v266-row-proposals.json'
EXPECTED = {'LT-GR1','LT-GR5','LT-GR6b','LT-SM3','LT-SM8'}


def read(path):
    return json.loads((ROOT/path).read_text())


def git_bytes(revision, path):
    return subprocess.check_output(['git','show',f'{revision}:{path}'],cwd=ROOT)


def check(before, after, audit, proposals):
    old = {row['id']:row for row in before['rows']}
    new = {row['id']:row for row in after['rows']}
    assert old.keys() == new.keys() and len(old) == 91
    assert {key for key in old if old[key] != new[key]} == EXPECTED
    proposed = {row['row_id']:row for row in proposals['row_proposals']}
    assert proposed.keys() == EXPECTED
    for key in old:
        if key not in EXPECTED:
            assert old[key] == new[key]
            continue
        assert proposed[key]['old'] == old[key]
        assert proposed[key]['new'] == new[key]
        assert new[key]['evidence'] == old[key]['evidence'] + proposed[key]['append_text']
        assert proposed[key]['append_text'] and new[key]['evidence'].startswith(old[key]['evidence'])
        assert {k:v for k,v in old[key].items() if k != 'evidence'} == {k:v for k,v in new[key].items() if k != 'evidence'}
        assert 'context' in new[key] and 'target_claim' in new[key]
    allowed_top = {'rows','schema_version','created','predecessor','base_sha256','updated_by_evidence','migration_history','mint_dispositions_v0_266'}
    assert {k:v for k,v in before.items() if k not in allowed_top} == {k:v for k,v in after.items() if k not in allowed_top}
    assert after['schema_version'] == '0.266' and after['predecessor'] == BASE
    assert after['migration_history'][:-1] == before['migration_history']
    active = [row for row in after['rows'] if row.get('row_status') != 'SUPERSEDED']
    counts = dict(Counter(row['verdict'] for row in active))
    assert len(active) == 88 and counts == before['progress']['verdict_counts'] == after['progress']['verdict_counts']
    records = audit['records']
    assert len(records) == 87 and len({row['result_ref'] for row in records}) == 87
    assert {row['row_id'] for row in audit['row_dispositions']} == old.keys()
    incorporated = {p for row in proposed.values() for p in row['result_refs']}
    assert len(incorporated) == 16
    lc = 0
    for row in records:
        is_lc = row['program_target'].startswith('BET-') or row['program_target'] == 'LC-BETS'
        if is_lc:
            lc += 1
            assert row['disposition'] == 'NOT_UPDATED_LC_NONABSORPTION'
            assert not row['evidence_added_to'] and row['result_ref'] not in incorporated
        if row['disposition'] == 'SCOPED_EVIDENCE_ONLY':
            assert row['result_ref'] in incorporated and not is_lc
            for key in row['evidence_added_to']:
                assert row['result_ref'] in proposed[key]['result_refs']
                assert row['commit'] in proposed[key]['append_text']
        else:
            assert not row['evidence_added_to']
        assert row['review_depth'] and row['reason']
    assert lc == 22
    return dict(rows=91,active=88,evidence_rows=5,verdict_changes=0,counts=counts,inventory=87,selected_owners=16,LC_nonupdates=22)


def main():
    before,after,audit,proposals = [read(p) for p in [BASE,NEW,AUDIT,PROPOSALS]]
    result = check(before,after,audit,proposals)
    basis = audit['basis_revision']
    raw = (ROOT/BASE).read_bytes()
    assert raw == git_bytes(basis,BASE)
    assert hashlib.sha256(raw).hexdigest() == after['base_sha256'] == audit['base_sha256'] == proposals['base_sha256']
    for row in audit['records']:
        raw = (ROOT/row['result_ref']).read_bytes()
        assert raw == git_bytes(row['commit'],row['result_ref'])
        assert hashlib.sha256(raw).hexdigest() == row['sha256']
    import re
    dated = subprocess.check_output(['git','ls-tree','-r','--name-only',basis,'explorations/conditional-build'],cwd=ROOT,text=True).splitlines()
    dated = {p for p in dated if re.search(r'-2026-12-(?:0[4-9]|1[01])\.md$',p)}
    assert dated == {row['result_ref'] for row in audit['records']}
    for p in ['lab/sources/source-claim-register.yaml','lab/sources/claim-ledger.md','lab/process/action-constraint-matrix.json','lab/process/action-class.json','lab/process/discovery-bets.json','lab/process/research-reuse-index.json','lab/process/scientific-forecasts.json']:
        if (ROOT/p).exists():
            assert (ROOT/p).read_bytes() == git_bytes(basis,p),p
    p='lab/methods/research-evidence-contract-v1.0.json'
    oldc=json.loads(git_bytes(basis,p));c=read(p)
    assert c['standing_ledger']['ref']==NEW
    for k in ['ref','human_ref']:
        c['standing_ledger'][k]=oldc['standing_ledger'][k]
    assert c==oldc
    p='lab/process/conditional-evidence-deltas/index.json'
    oi=json.loads(git_bytes(basis,p));i=read(p)
    assert i['integration_cursor']==oi['integration_cursor'] and i['deltas'][:-1]==oi['deltas']
    assert i['deltas'][-1]['delta_id']=='GU-LEDGER-CURRENCY-20261211'
    oldstate=yaml.safe_load(git_bytes(basis,'CURRENT-STATE.yaml'))
    state=yaml.safe_load((ROOT/'CURRENT-STATE.yaml').read_text())
    assert state.pop('physics_ledger_currency_2026_12_11')['ledger_ref']==NEW
    state['program_focus']['selection_explanation']=oldstate['program_focus']['selection_explanation']
    assert state['revision_basis']==basis
    state['revision_basis']=oldstate['revision_basis']
    assert state==oldstate
    for mutation in ['verdict','prefix','LC']:
        damaged=copy.deepcopy(after);inv=copy.deepcopy(audit)
        if mutation=='verdict':
            damaged['rows'][0]['verdict']='SAME'
        elif mutation=='prefix':
            {x['id']:x for x in damaged['rows']}['LT-SM8']['evidence']='lost provenance'
        else:
            [x for x in inv['records'] if x['disposition']=='NOT_UPDATED_LC_NONABSORPTION'][0]['evidence_added_to']=['LT-SM8']
        try:
            check(before,damaged,inv,proposals)
        except AssertionError:
            pass
        else:
            raise AssertionError('undetected '+mutation)
    print(json.dumps(dict(status='PASS',**result,planted_mutations=3,claim_ceiling='Documentary integrity, not physics.')))


if __name__=='__main__':
    main()
