#!/usr/bin/env python3
"""Documentary ledger currency: integrity/accounting, not proof of physics.

Controls plant a verdict move, an evidence-prefix loss and LC absorption.
The independently fixed acceptance boundary is five evidence-only rows, no
new scientific fields except required LT-SM3 context/claim typing.
"""
from pathlib import Path
from collections import Counter
import copy, hashlib, json, subprocess
import yaml

ROOT = Path(__file__).resolve().parents[2]
BASE = 'lab/process/conditional-physics-ledger-v0.264.json'
NEW = 'lab/process/conditional-physics-ledger-v0.265.json'
AUDIT = 'lab/process/ledger-currency-audit-2026-12-03.json'
PROPOSALS = 'lab/process/ledger-v265-row-proposals.json'
EXPECTED = {'LT-GR1', 'LT-GR5', 'LT-GR6b', 'LT-SM3', 'LT-SM8'}
TYPING = {'context', 'target_claim', 'target_claim_note'}

def read(p):
    return json.loads((ROOT / p).read_text())

def git_bytes(rev, p):
    return subprocess.check_output(['git', 'show', f'{rev}:{p}'], cwd=ROOT)

def check(before, after, audit, proposals):
    old = {r['id']: r for r in before['rows']}
    new = {r['id']: r for r in after['rows']}
    assert len(old) == len(new) == 91 and old.keys() == new.keys()
    touched = {k for k in old if old[k] != new[k]}
    assert touched == EXPECTED
    proposed = {r['row_id']: r for r in proposals['row_proposals']}
    assert proposed.keys() == EXPECTED
    for k in old:
        if k not in EXPECTED:
            assert new[k] == old[k]
            continue
        assert proposed[k]['old'] == old[k] and proposed[k]['new'] == new[k]
        assert new[k]['evidence'].startswith(old[k]['evidence'])
        assert len(new[k]['evidence']) > len(old[k]['evidence'])
        allowed = {'evidence'} | (TYPING if k == 'LT-SM3' else set())
        for f in set(old[k]) | set(new[k]):
            if f not in allowed:
                assert old[k].get(f) == new[k].get(f), (k, f)
        assert 'context' in new[k] and new[k]['target_claim'] == 'NONE-NOT-A-KILL'
        if k == 'LT-SM3':
            assert all(f not in old[k] for f in TYPING)
            assert new[k]['context']['layer'] == new[k]['context']['grant'] == 'UNTYPED'
    for f in ['denominator','taxonomy','aliases','residue','conditional_hypotheses',
              'wave_row_dispositions','next_work_queue','over_determined_escalations']:
        assert after[f] == before[f], f
    active = [r for r in after['rows'] if r.get('row_status') != 'SUPERSEDED']
    counts = dict(Counter(r['verdict'] for r in active))
    assert len(active) == 88 and counts == before['progress']['verdict_counts'] == after['progress']['verdict_counts']
    assert after['predecessor'] == BASE and after['schema_version'] == '0.265'
    assert after['migration_history'][:-1] == before['migration_history']
    records = audit['records']
    assert len(records) == 42 and len({r['result_ref'] for r in records}) == 42
    incorporated = {p for q in proposals['row_proposals'] for p in q['result_refs']}
    assert sum(r['disposition'] == 'NOT_UPDATED_LC_NONABSORPTION' for r in records) == 7
    for r in records:
        if r['disposition'] != 'SCOPED_EVIDENCE_ONLY':
            assert r['evidence_added_to'] == [], r['result_ref']
            assert r['result_ref'] not in incorporated
        else:
            assert r['result_ref'] in incorporated
            assert not r['program_target'].startswith('BET-')
            assert r['source_bridge']['status'] == 'conditional'
        for k in r['evidence_added_to']:
            assert r['result_ref'] in proposed[k]['result_refs']
            assert r['commit'] in new[k]['evidence']
        assert r['reason'] and (r['ledger_rows'] or r['mapping'] == 'no corresponding row')
    return {'rows':91,'active':88,'evidence_rows':5,'verdict_changes':0,'counts':counts,'inventory':42,'LC_nonupdates':7}

def main():
    before, after, audit, proposals = [read(p) for p in [BASE, NEW, AUDIT, PROPOSALS]]
    result = check(before, after, audit, proposals)
    basis = audit['basis_revision']
    assert (ROOT/BASE).read_bytes() == git_bytes(basis, BASE)
    assert hashlib.sha256((ROOT/BASE).read_bytes()).hexdigest() == after['base_sha256'] == audit['base_sha256'] == proposals['base_sha256']
    for r in audit['records']:
        raw = (ROOT/r['result_ref']).read_bytes()
        assert raw == git_bytes(r['commit'], r['result_ref'])
        assert hashlib.sha256(raw).hexdigest() == r['sha256']
    dated = set(subprocess.check_output(['git','ls-tree','-r','--name-only',basis,'explorations/conditional-build'],cwd=ROOT,text=True).splitlines())
    dated = {p for p in dated if any(p.endswith('-2026-12-0'+str(i)+'.md') for i in [1,2,3])}
    assert len(dated) == 34 and dated <= {r['result_ref'] for r in audit['records']}
    for path in ['lab/sources/source-claim-register.yaml','lab/sources/claim-ledger.md',
                 'lab/process/action-constraint-matrix.json','lab/process/action-class.json',
                 'lab/process/discovery-bets.json','lab/process/research-reuse-index.json',
                 'lab/process/work-packets/regular-run-priorities-2026-12-03.md']:
        assert (ROOT/path).read_bytes() == git_bytes(basis,path), path
    oldstate=yaml.safe_load(git_bytes(basis,'CURRENT-STATE.yaml'))
    state=yaml.safe_load((ROOT/'CURRENT-STATE.yaml').read_text())
    delta=state.pop('physics_ledger_currency_2026_12_03')
    state['revision_basis']=oldstate['revision_basis']
    assert state == oldstate and delta['ledger_ref'] == NEW
    mapref='lab/process/falsification-progress-map.json'
    oldmap=json.loads(git_bytes(basis,mapref));mapping=read(mapref)
    mapping.pop('ledger_currency_2026_12_03');mapping['basis_revision']=oldmap['basis_revision']
    assert mapping == oldmap
    contract='lab/methods/research-evidence-contract-v1.0.json'
    oldc=json.loads(git_bytes(basis,contract));c=read(contract)
    assert c['standing_ledger']['ref']==NEW
    for f in ['ref','human_ref']:c['standing_ledger'][f]=oldc['standing_ledger'][f]
    assert c==oldc
    idx='lab/process/conditional-evidence-deltas/index.json';oldi=json.loads(git_bytes(basis,idx));i=read(idx)
    assert i['integration_cursor']==oldi['integration_cursor'] and i['deltas'][:-1]==oldi['deltas']
    assert i['deltas'][-1]['delta_id']=='GU-LEDGER-CURRENCY-20261203'
    # A positive baseline is mandatory before sensitivity mutations.
    for mutation in ['verdict','prefix','LC']:
        damaged=copy.deepcopy(after);inv=copy.deepcopy(audit)
        if mutation=='verdict':damaged['rows'][0]['verdict']='SAME'
        elif mutation=='prefix':
            {r['id']:r for r in damaged['rows']}['LT-SM8']['evidence']='lost provenance'
        else:[r for r in inv['records'] if r['disposition']=='NOT_UPDATED_LC_NONABSORPTION'][0]['evidence_added_to']=['LT-SM8']
        try:check(before,damaged,inv,proposals)
        except AssertionError:pass
        else:raise AssertionError('undetected '+mutation)
    print(json.dumps({'status':'PASS',**result,'planted_mutations':3,'protected_current_state':'unchanged except dated audit/basis'}))

if __name__=='__main__':
    main()
