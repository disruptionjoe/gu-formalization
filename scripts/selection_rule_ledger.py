#!/usr/bin/env python3
"""Render the documentary rule index; no authority, status inference or owner writes."""
from pathlib import Path
from collections import Counter
import argparse,copy,json,subprocess
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'lab/process/selection-rule-ledger.json';VIEW=ROOT/'docs/selection-rule-ledger.md'
KINDS=['REQUIREMENT','CONSTRAINT','EXCLUDED','PARTIAL','CANDIDATE','OPEN OBJECT','SOURCE','PRECEDENT','GUIDELINE']
STATES={'ESTABLISHED','RULED OUT','UNDETERMINED'}
def validate(d,check_git=True):
 assert len({e['id'] for e in d['entries']})==len(d['entries']),'duplicate ID'
 for e in d['entries']:
  assert e['kind'] in KINDS and e['status'] in STATES
  for k in ['statement','exact_class','construction','implication_for_rule','revival_or_kill_trigger']:assert e[k]
  assert e['owners'],'missing owner'
  for o in e['owners']:
   assert (ROOT/o['path']).is_file(),o['path']
   assert len(o['commit'])==40 and all(c in '0123456789abcdef' for c in o['commit'])
   if check_git:subprocess.run(['git','cat-file','-e',o['commit']+':'+o['path']],cwd=ROOT,check=True,capture_output=True)
 for p in d['not_duplicated'].values():assert (ROOT/p).is_file(),p
 for e in d['entries']:
  if 'atlas' in e:
   a=e['atlas']; graph=json.loads((ROOT/a['source']).read_text())
   assert (ROOT/a['view']).is_file()
   assert set(a['edges']) <= {x['id'] for x in graph['edges']}
 assert set(d['found_criteria']['owner_refs']+d['most_constraining'])<={e['id'] for e in d['entries']}
 return d

def render(d):
 counts=Counter(e['kind']for e in d['entries'])
 out=['---','title: Selection-rule ledger — generated reading view','status: process','doc_type: generated-view',"created: '2026-12-12'",'classification: BRIDGE_OR_SEMANTIC_BOUNDARY','---','','# Selection-rule ledger','',f"GENERATED, NOT HAND-EDITABLE. Generator scripts/selection_rule_ledger.py v2; source lab/process/selection-rule-ledger.json; basis `{d['basis_commit']}`. Pinned owner commits are per entry. This snapshot is not a claim of automatic currency.",'',d['notice'],'','**GU-COMPARATOR-ROUTING.** Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`; [lab/methods/source-native-comparator-routing.md](../lab/methods/source-native-comparator-routing.md). K95 held; K77 only as control/SOURCE track. No physical choices adopted.','',d['coverage'],'','## Coverage','', '| Kind | Entries |','|---|---:|']
 out += [f'| {k} | {counts[k]} |'for k in KINDS]
 out+=['','## What would count as the rule being found','',d['found_criteria']['statement'],'','Criteria owners: '+', '.join(d['found_criteria']['owner_refs'])+'.','','Most constraining in this assessment: '+', '.join(d['most_constraining'])+'. This is a judgment, not priority authority.','','## Existing tables retained','']
 out +=[f'- [{k}](../{p})'for k,p in d['not_duplicated'].items()]
 for kind in KINDS:
  out+=['','## '+kind,'']
  for e in d['entries']:
   if e['kind']!=kind:continue
   out += [f"### {e['id']} — {e['status']}",'',e['statement'],'',f"**Class/construction:** {e['exact_class']}",'',f"**For a rule:** {e['implication_for_rule']}",'',f"**Trigger:** {e['revival_or_kill_trigger']}",'']
   if 'atlas' in e:
    a=e['atlas'];out+=['**Construction bridges:** ['+', '.join(a['edges'])+'](../'+a['view']+'). Documentary map; owner status unchanged.','']
   out+=['**Owners:** '+ '; '.join(f"[{o['path']}](../{o['path']}) at `{o['commit']}`; {o['locator']}"for o in e['owners'])+'.','']
 return '\n'.join(out).rstrip()+'\n'
def selftest(d):
 validate(d)
 for mode in ['duplicate','status','owner']:
  b=copy.deepcopy(d)
  if mode=='duplicate':b['entries'].append(b['entries'][0])
  if mode=='status':b['entries'][0]['status']='PROMOTED'
  if mode=='owner':b['entries'][0]['owners']=[]
  try:validate(b,False)
  except AssertionError:continue
  raise AssertionError('failed to reject '+mode)
 assert render(d)==render(copy.deepcopy(d))
 for e in d['entries']:assert render(d).count('### '+e['id']+' — ')==1
 print('PASS selftest: duplicate/status/owner failures rejected; deterministic rendering')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--check',action='store_true');p.add_argument('--self-test',action='store_true');a=p.parse_args();d=validate(json.loads(DATA.read_text()));v=render(d)
 if a.self_test:selftest(d)
 if a.write:VIEW.write_text(v)
 if a.check:assert VIEW.read_text()==v,'generated view stale'
 print('PASS',len(d['entries']),'entries',dict(Counter(e['kind']for e in d['entries'])))
