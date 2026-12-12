#!/usr/bin/env python3
"""Documentary construction atlas renderer. Never computes or infers a bridge."""
from pathlib import Path
from collections import Counter
import argparse, copy, json, subprocess, tempfile
from unittest.mock import patch
ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path('lab/process/construction-atlas.json')
VIEW = Path('docs/construction-atlas.md')
KINDS = {'SAME OBJECT', 'SECTOR', 'AGREES TO ORDER n', 'MAP WITH DEFECT', 'PROVABLY ABSENT', 'UNPROVED'}

def validate(d, root=ROOT, check_git=True):
    nodes = {n['id'] for n in d['nodes']}
    assert len(nodes) == len(d['nodes']), 'duplicate node'
    assert len({e['id'] for e in d['edges']}) == len(d['edges']), 'duplicate edge'
    refs = d['references']
    for r in refs.values():
        assert (root/r['path']).is_file(), r['path']
        assert r['locator'] and len(r['commit']) == 40
        assert all(c in '0123456789abcdef' for c in r['commit'])
        if check_git:
            subprocess.run(['git', 'cat-file', '-e', r['commit']+':'+r['path']], cwd=root, check=True, capture_output=True)
    for n in d['nodes']:
        for key in ('name','action_owner','carrier_signature','field_set','real_structure','pairing','domain','result_kinds','ceiling'):
            assert n[key], (n['id'],key)
        assert n['owners'] and set(n['owners']) <= refs.keys()
    ranks = []
    for e in d['edges']:
        assert e['source'] in nodes and e['target'] in nodes, 'dangling endpoint'
        assert e['relation'] in KINDS
        expected = 'UNDETERMINED' if e['relation']=='UNPROVED' else 'RULED OUT' if e['relation']=='PROVABLY ABSENT' else 'ESTABLISHED'
        assert e['status'] == expected, 'edge/status mismatch'
        assert e['owners'] and set(e['owners']) <= refs.keys()
        assert e['exact_class'] and e['statement'] and e['depends_on_bridge']
        if e['relation']=='AGREES TO ORDER n': assert isinstance(e['order'],int) and e['stops']
        if e['relation']=='UNPROVED':
            for key in ('gap_category','first_typable_step','missing_inputs','authority','reach','readiness'): assert e[key]
            ranks.append(e['rank'])
    assert sorted(ranks)==list(range(1,len(ranks)+1)), 'rank coverage'
    for a in d['aliases']: assert a['node'] in nodes and a['scope']
    for row in d['common_test_point']['rows']: assert set(row['nodes'])<=nodes
    appendix = d.get('rank_appendix')
    if appendix:
        assert len(appendix['basis_commit']) == 40 and appendix['scope']
        assert len({r['id'] for r in appendix['rows']}) == len(appendix['rows'])
        for r in appendix['rows']:
            assert all(r[k] for k in ('id','rank','slot_description','limit','owners'))
            assert set(r['owners']) <= refs.keys(), 'unowned rank annotation'
    for r in d.get('assessment_links', []):
        assert (root/r['path']).is_file() and r['summary'] and len(r['basis_commit']) == 40
    return d

def refs_line(keys, d):
    return '; '.join(f"[{k}](../{d['references'][k]['path']})" for k in keys)

def render(d):
    counts=Counter(e['relation'] for e in d['edges'])
    out=['---','title: Construction atlas — generated documentary view','status: process','doc_type: generated-view',"created: '2026-12-12'",'tier: T3','program_target: LB-CLASS','classification: BRIDGE_OR_SEMANTIC_BOUNDARY','---','','# Construction atlas','',
         f"GENERATED, NOT HAND-EDITABLE. Source [construction-atlas.json](../{SOURCE}); generator scripts/construction_atlas.py v{d['generator_version']}; basis `{d['basis_commit']}`. Per-owner revisions appear below. This is a pinned snapshot, not an automatic currency claim.",'',
         '**GU-COMPARATOR-ROUTING.** Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`; [routing](../lab/methods/source-native-comparator-routing.md).','',d['notice'],'',
         '**ESTABLISHED — documentary inventory:** '+d['coverage'],'',d['scientific_ceiling'],'',
         '## Reading the map','',d['assessment']['disposition'],'',
         'Relation labels type individual propositions, not all possible relations between two nodes. SECTOR includes an explicitly conditional reduction where stated; it does not assert an exact dynamical truncation. PROVABLY ABSENT means only the named relation is RULED OUT in its class. UNPROVED means UNDETERMINED, never nonexistent. No new status is adjudicated here.','',
         '| Edge kind | Count |','|---|---:|']
    out += [f'| {k} | {counts[k]} |' for k in sorted(KINDS)]
    out += ['', '```gu-typed-objects', 'result: documentary construction and bridge inventory, no scientific computation', 'carrier: distinct node carriers listed below LAYER=ambient+observed+toy BRIDGE=per-node-owner CHIRALITY=S-CHIRALITY-UNTYPED', 'pairing: each node retains its own form and real structure ON=owner-specific-carrier', 'real_structure: no K95/K77, independent-dual/sharp or real/antilinear identification inferred', 'grading: node/edge provenance, not physical grading', 'action_owner: repository-construction -- D2, W2, own-wedge, printed and reduced models remain separate', 'target: scoped relation inventory MAP-TYPE=not-a-map', '```', '', '## Organizational hub','',d['hub']['decision'],'',d['hub']['reason'],'',d['hub']['does_not_imply'],'','Owners: '+refs_line(d['hub']['owners'],d)+'.','',
            '## Diagram source','', 'Solid arrows are scoped owned relations or measured failures; dotted arrows are unproved. The label, rather than arrow direction, controls the meaning. Multiple edges between a pair are intentional.','', '```mermaid','flowchart LR']
    out += [f'  {n["id"]}["{n["id"]}: {n["name"]}"]' for n in d['nodes']]
    out += [f'  {e["source"]} {"-.->" if e["relation"]=="UNPROVED" else "-->"}|"{e["id"]}: {e["relation"]}"| {e["target"]}' for e in d['edges']]
    out += ['```','','## Nodes','']
    for n in d['nodes']:
        out += [f"### {n['id']} — {n['name']}",'']
        for k,label in [('action_owner','Action'),('carrier_signature','Carrier/signature'),('field_set','Fields'),('real_structure','Real structure'),('pairing','Pairing'),('domain','Domain'),('result_kinds','Results'),('ceiling','Ceiling')]: out += [f"- **{label}:** {n[k]}"]
        out += ['- **Owners:** '+refs_line(n['owners'],d)+'.','']
    out += ['## Merged aliases','']
    for a in d['aliases']: out += [f"- {', '.join(a['names'])} → **{a['node']}**. {a['scope']}"]
    out += ['','## Typed bridges','']
    for e in d['edges']:
        out += [f"### {e['id']} — {e['source']} → {e['target']}: {e['relation']}",'',f"**{e['status']}**, in the stated scope. {e['statement']}",'',f"**Class:** {e['exact_class']}",'']
        if 'order' in e: out += [f"**Order {e['order']}; stopping point:** {e['stops']}",'']
        out += ['**Dependent uses:** '+', '.join(e['depends_on_bridge'])+'.','','**Owners:** '+refs_line(e['owners'],d)+'.','']
    out += ['## Common homogeneous test point','',d['common_test_point']['scope'],'', '| Nodes | Owned comparison inputs | What could be compared | What it would not license |','|---|---|---|---|']
    for r in d['common_test_point']['rows']: out += [f"| {', '.join(r['nodes'])} | {r['available']} | {r['compare']} | {r['limit']} |"]
    out += ['','Owners: '+refs_line(d['common_test_point']['owners'],d)+'.','','No comparison is computed in this run.','','## Missing bridges: reach and readiness','',d['assessment']['ranking_method'],'']
    for e in sorted((x for x in d['edges'] if x['relation']=='UNPROVED'), key=lambda x:x['rank']):
        out += [f"### Rank {e['rank']}: {e['id']} ({e['source']} → {e['target']})",'']
        for key,label in [('reach','Reach'),('readiness','Readiness'),('gap_category','Operational gap'),('first_typable_step','First typable step'),('missing_inputs','Still needed'),('authority','Authority boundary')]: out += [f"- **{label}:** {e[key]}"]
        out += ['']
    out += ['## Corrections and limits','']+[f'- {s}' for s in d['assessment']['corrections']+d['assessment']['limitations']]
    if d.get('rank_appendix'):
        a=d['rank_appendix']
        out += ['', '## Rank maps: documentary appendix', '', f"Appendix basis `{a['basis_commit']}`. "+a['scope'], '', '| Map | Rank | Owner-specific slots / map | Limit | Owners |', '|---|---|---|---|---|']
        for r in a['rows']:
            out += [f"| {r['id']} | {r['rank']} | {r['slot_description']} | {r['limit']} | {refs_line(r['owners'],d)} |"]
    if d.get('assessment_links'):
        out += ['', '## Linked assessments', '']
        for r in d['assessment_links']:
            out += [f"- [{r['path']}](../{r['path']}), basis `{r['basis_commit']}`: {r['summary']}"]
    out += ['','## Completeness and reproduction','',d['assessment']['criteria'],'','Run `python3 scripts/construction_atlas.py --write --check --self-test` after editing the JSON. A stale view, dangling endpoint, invalid relation/status, missing owner or incomplete gap entry fails explicitly. The reader reports changed pinned owners and requires expansion; it does not retag edges. This validator checks documentary consistency, not mathematical truth.','','## Owner revisions','', '| Key | Owner / locator | File revision at basis |','|---|---|---|']
    out += [f"| {k} | [{r['path']}](../{r['path']}); {r['locator']} | `{r['commit']}` |" for k,r in d['references'].items()]
    out += ['', '## Validation record', '', d['validation']['scope'], '']
    out += ['- '+v for v in d['validation']['passed']]
    out += ['', d['validation']['existing_failures']]
    out += ['','## Closeout','',
            f"The reviewed frontier contains {len(d['nodes'])} constructions and {len(d['edges'])} typed relations: {counts['SECTOR']} scoped sectors, {counts['AGREES TO ORDER n']} order-limited agreements, {counts['MAP WITH DEFECT']} measured-defect comparisons, {counts['PROVABLY ABSENT']} ruled-out exact relations and {counts['UNPROVED']} unproved bridges. Genuine aliases were merged, not counted as bridges. D2 is useful as the common-action hub, but the atlas needs separate W2 and printed centers. The bridge to build first is U01: evaluate D2's primitive coupled differential blocks, then supply the solution/domain and boundary estimates it still lacks. Local reference fermion authentication is already done. This recommendation supplies no new dispatch, cap extension, physical choice or SOURCE claim.",'']
    return '\n'.join(out)

def opening(root=ROOT):
    """Small pointer in the existing reader; explicit expansion on error or owner drift."""
    base={'source':str(SOURCE),'view':str(VIEW),'role':'Documentary bridge index, not selection authority; expand the edge and its owners before transfer.'}
    try:
        d=json.loads((root/SOURCE).read_text())
        base.update(basis_commit=d['basis_commit'],nodes=len(d['nodes']),edges=len(d['edges']),first_bridge=d['assessment']['first_bridge'])
        paths=[r['path'] for r in d['references'].values()]
        result=subprocess.run(['git','diff','--name-only',d['basis_commit'],'--',*paths],cwd=root,text=True,capture_output=True,check=True)
        changed=result.stdout.splitlines()
        base['changed_owner_paths']=changed
        base['expansion_required']=changed
        base['currency']='Pinned owners changed: expand before reuse.' if changed else 'Pinned owner paths unchanged since atlas basis; scope remains a reviewed subset.'
    except (OSError,ValueError,KeyError,TypeError,subprocess.CalledProcessError) as exc:
        base.update(expansion_required=[str(SOURCE)],error=type(exc).__name__+': '+str(exc))
    return base

def selftest(d):
    for mode in ('endpoint','status','scope','gap','duplicate','order'):
        b=copy.deepcopy(d)
        if mode=='endpoint': b['edges'][0]['target']='UNKNOWN'
        if mode=='status': b['edges'][0]['status']='UNDETERMINED'
        if mode=='scope': b['edges'][0]['exact_class']=''
        if mode=='gap': next(e for e in b['edges'] if e['relation']=='UNPROVED')['missing_inputs']=''
        if mode=='duplicate': b['nodes'].append(b['nodes'][0])
        if mode=='order': next(e for e in b['edges'] if e['relation']=='AGREES TO ORDER n')['stops']=''
        try: validate(b,check_git=False)
        except AssertionError: continue
        raise AssertionError('missed deliberate violation: '+mode)
    if d.get('rank_appendix'):
        b=copy.deepcopy(d); b['rank_appendix']['rows'][0]['owners']=['NOT-AN-OWNER']
        try: validate(b,check_git=False)
        except AssertionError: pass
        else: raise AssertionError('missed unowned rank annotation')
    with tempfile.TemporaryDirectory() as t:
        assert opening(Path(t))['expansion_required']==[str(SOURCE)]
    with patch.object(subprocess, 'run', return_value=subprocess.CompletedProcess([],0,'explorations/changed.md\n','')):
        assert opening()['expansion_required']==['explorations/changed.md']
    with patch.object(subprocess, 'run', side_effect=subprocess.CalledProcessError(1,['git'])):
        assert opening()['expansion_required']==[str(SOURCE)]
    out=render(d)
    for n in d['nodes']: assert out.count('### '+n['id']+' — ')==1
    for e in d['edges']: assert out.count('### '+e['id']+' — ')==1
    assert out==render(copy.deepcopy(d))
    print('PASS: six malformed edge mutations and optional rank-owner mutation rejected; missing atlas expands explicitly; deterministic single-entry rendering')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for flag in ('write','check','self-test'): p.add_argument('--'+flag,action='store_true')
    a=p.parse_args();d=validate(json.loads((ROOT/SOURCE).read_text()));view=render(d)
    if a.self_test:selftest(d)
    if a.write:(ROOT/VIEW).write_text(view)
    if a.check:assert (ROOT/VIEW).read_text()==view,'generated atlas stale'
    print('PASS',len(d['nodes']),'nodes',len(d['edges']),'edges',dict(Counter(e['relation'] for e in d['edges'])))
