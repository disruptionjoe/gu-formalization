#!/usr/bin/env python3
"""Frozen-basis digest and requirement cards. Quotes owners; never rates significance."""
from __future__ import annotations
import argparse,datetime,json,re,subprocess,sys
from pathlib import Path
import claims
from research_context import references
VERSION='digest-1.1';SYNTHESIS='docs/positivity-physical-state-requirements.md'
def interval(root,basis,since):
 try:
  start=claims.revision(root,since)
 except ValueError:
  try:date=datetime.datetime.fromisoformat(since.replace('Z','+00:00'))
  except ValueError:raise ValueError('since must be a commit or ISO date/time')
  if date.tzinfo is None:date=date.replace(tzinfo=datetime.timezone.utc)
  commits=claims.git(root,'rev-list','--reverse','--since=@'+str(int(date.timestamp())),basis).splitlines()
  return commits,{'time_utc':date.isoformat(),'boundary':'Git commit timestamp, not source event date'}
 if subprocess.run(['git','-C',str(root),'merge-base','--is-ancestor',start,basis],capture_output=True).returncode:raise ValueError('since commit is not ancestor of basis')
 return claims.git(root,'rev-list','--reverse',start+'..'+basis).splitlines(),{'commit_exclusive':start}
def remaining(text):
 # Literal excerpts, not a semantic conclusion about what remains.
 out=[]
 for paragraph in text.split('\n\n'):
  if re.search(r'\b(remain\w*|next|open|undetermined|missing|uncomputed|gap)\b',paragraph,re.I):out.append(paragraph)
 return '\n\n'.join(out).strip()or None

def note(root,basis,path,forecast,mapping):
 text=claims.source(root,basis,path);meta,body,_=claims.metadata(text)
 fs=[{'id':e['id'],'probabilities':e.get('forecast',{}).get('probabilities'),'actual_outcome':e.get('actual_outcome'),'score':e.get('brier_score')}for e in forecast.get('entries',[])if e.get('source')==path or e.get('result_ref')==path]
 _,rows,issues=claims.parse_note(path,text,claims.git(root,'log','-1','--format=%H',basis,'--',path).strip(),mapping,fs)
 # Preserve mixed table rows too, explicitly unclassified; never paraphrase them.
 raw_tables=[line for line in body.splitlines()if line.lstrip().startswith('|')and claims.STATUS.search(line)]
 table_blocks=[];block=[]
 for line in body.splitlines()+['']:
  if line.lstrip().startswith('|'):block.append(line)
  elif block:
   if any(claims.STATUS.search(x)for x in block):table_blocks.append('\n'.join(block))
   block=[]
 packets=[x for x in references(meta.get('premises',[]))if 'work-packets/'in x]
 return {'context_refs':claims.signature_context([path,text]),'file':path,'source_sha256':claims.sha(text),'packet':meta.get('packet')or packets or ['UNASSIGNED — no explicit packet in metadata'],'actual_delta':meta.get('actual_delta'),'class_covered':meta.get('class_covered'),'three_state_rows_verbatim':raw_tables,'three_state_tables_verbatim':table_blocks,'typed_claims':rows,'parse_issues':issues,'forecast':fs,'forecast_scope':'source-file association; no claim matching inferred','what_remains_verbatim':remaining(body),'significance':'[HUMAN/MODEL TO FILL — tool makes no judgment]'}
def build(root,basis,since):
 basis=claims.revision(root,basis);commits,boundary=interval(root,basis,since);changed={};log=[]
 for commit in commits:
  files=claims.git(root,'diff-tree','--root','--no-commit-id','--name-only','-r',commit).splitlines();log.append({'commit':commit,'subject':claims.git(root,'show','-s','--format=%s',commit).strip(),'files':files})
  for file in files:
   if (file.startswith('explorations/')or file.startswith('lab/process/work-packets/'))and file.endswith('.md'):changed.setdefault(file,[]).append(commit)
 forecast=json.loads(claims.source(root,basis,claims.FORECAST));mapping=json.loads(claims.source(root,basis,claims.MAP));notes=[];errors=[]
 for path in sorted(changed):
  try:n=note(root,basis,path,forecast,mapping);n['changed_in']=changed[path];notes.append(n)
  except (ValueError,TypeError,KeyError,claims.yaml.YAMLError)as e:errors.append({'file':path,'reason':str(e)})
 header={'notice':claims.NOTICE,'generator':VERSION,'generator_sha256':claims.sha(Path(__file__).read_text()),'basis_commit':basis,'source_files':[claims.FORECAST,claims.MAP,*sorted(changed)],'since':boundary,'coverage':'Changed exploration and work-packet Markdown notes only; packet/process material is not scientific evidence; other changed files listed in commit inventory, not interpreted.'}
 return {'header':header,'commits':log,'results':notes,'parse_errors':errors}
def cards(root,basis):
 # Read index bytes from the same frozen commit; do not trust a dirty local view.
 raw=claims.source(root,basis,'lab/process/claims.jsonl');data=[json.loads(x)for x in raw.splitlines()];h,rows=data[0],data[1:]
 synthesis=claims.source(root,basis,SYNTHESIS);stale=[]
 for path,expected in h['source_files'].items():
  try:
   if claims.sha(claims.source(root,basis,path))!=expected:stale.append(path)
  except ValueError:stale.append(path)
 status_cards=[]
 for requirement in ['i','ii','iii']:
  selected=[r for r in rows if requirement in r['requirement_tags']]
  status_cards.append({'requirement':requirement,'states':{s:[{'context_refs':claims.signature_context(r),'claim_id':r['id'],'statement':r['statement'],'class_covered':r['class_covered'],'owner_file':r['source_file'],'last_changed_commit':r['commit_hash'],'next_test':r['next_test']}for r in selected if r['outcome']==s]for s in claims.STATES},'coverage_note':'Explicit tags only; empty list is not an absence verdict.'})
 disagreements=[];matched=[]
 for row in rows:
  for line in synthesis.splitlines():
   if row['id']in line:
    statuses=set(claims.STATUS.findall(line));matched.append(row['id'])
    if statuses and statuses!={row['outcome']}:disagreements.append({'claim_id':row['id'],'owner_status':row['outcome'],'synthesis_line':line})
 header={'notice':claims.NOTICE,'generator':VERSION,'basis_commit':basis,'index_basis_commit':h['basis_commit'],'source_files':['lab/process/claims.jsonl',SYNTHESIS],'source_sha256':{'lab/process/claims.jsonl':claims.sha(raw),SYNTHESIS:claims.sha(synthesis)}}
 drift={'header':header,'stale_index_inputs':stale,'explicit_identity_disagreements':disagreements,'matched_claim_ids':sorted(set(matched)),'comparison_status':'DISAGREEMENT'if disagreements else'UNDETERMINED'if not matched or stale else'NO_EXPLICIT_DISAGREEMENT','unassessable':'No semantic equivalence inferred between differently scoped prose and indexed claims; source IDs are needed for mechanical status comparison.','untagged_claim_count':sum(not r['requirement_tags']for r in rows)}
 return {'header':header,'cards':status_cards},drift

def markdown(d):
 h=d['header'];lines=[f"<!-- {claims.NOTICE} Generator {VERSION}; basis {h['basis_commit']}; sources in whats-new-digest.json. -->",'# What changed — draft',f"{len(d['commits'])} commits; {len(d['results'])} changed result notes; {len(d['parse_errors'])} file parse errors.",'']
 groups={}
 for n in d['results']:
  packet=n['packet'];key='; '.join(packet)if isinstance(packet,list)else str(packet);groups.setdefault(key,[]).append(n)
 for group,notes in groups.items():
  lines+=['## '+group]
  for n in notes:
   lines+=['### '+n['file']]
   if n.get('context_refs'):lines+=[claims.signature_notice('K77')]
   lines+=['Actual delta (verbatim):',n['actual_delta']or'[not declared]','Class (verbatim): '+(n['class_covered']or'[not declared]'),'Three-state rows (verbatim):',*n['three_state_tables_verbatim'],'Forecast/score (file association only): '+json.dumps(n['forecast']),'What remains (verbatim keyword-selected excerpts; may include historical context):',n['what_remains_verbatim']or'[no explicit remaining-work keyword excerpt]','Significance: '+n['significance'],'']
 lines+=['## Parse errors',*[json.dumps(x)for x in d['parse_errors']]]
 return '\n'.join(lines)+'\n'
def write(root,d,c,drift):
 out=root/'lab/process'
 for name,obj in [('whats-new-digest.json',d),('requirement-state-cards.json',c),('requirement-state-drift.json',drift)]:
  (out/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
 (out/'whats-new-digest.md').write_text(markdown(d))
 lines=[f"<!-- {claims.NOTICE} Generator {VERSION}; basis {c['header']['basis_commit']}; sources claims.jsonl and {SYNTHESIS}. -->",'# Requirement state cards','Generated cross-check; hand-authored synthesis remains authoritative. Explicit-tag coverage only.','']
 for card in c['cards']:
  lines+=['## Requirement ('+card['requirement']+')',card['coverage_note']]
  for status,rows in card['states'].items():
   lines+=['### '+status]
   for row in rows:
    lines+=[f"- `{row['claim_id']}`: {row['statement']}\n  Class: {row['class_covered']or'not declared'}; owner `{row['owner_file']}` at `{row['last_changed_commit']}`. Next test: {row['next_test']or'not explicitly extracted'}"]
    if row.get('context_refs'):lines+=[claims.signature_notice('K77')]
   if not rows:lines+=['No indexed explicitly tagged entries; no scientific absence claim.']
 lines+=['## Drift comparison',drift['comparison_status'],drift['unassessable']]
 (out/'requirement-state-cards.md').write_text('\n'.join(lines)+'\n')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=claims.ROOT);p.add_argument('--since',required=True);p.add_argument('--basis',default='origin/main');p.add_argument('--no-fetch',action='store_true',help='Explicit historical/offline mode; no freshness claim');p.add_argument('--write',action='store_true');a=p.parse_args()
 try:
  if not a.no_fetch:claims.git(a.root,'fetch','origin')
  d=build(a.root,a.basis,a.since);d['header']['fetch']='not requested — historical/offline'if a.no_fetch else'origin fetched before basis freeze'
  c,drift=cards(a.root,d['header']['basis_commit'])
  if a.write:write(a.root,d,c,drift)
  print(json.dumps({'basis':d['header']['basis_commit'],'commits':len(d['commits']),'result_notes':len(d['results']),'parse_errors':d['parse_errors'],'state_card_counts':{x['requirement']:sum(len(v)for v in x['states'].values())for x in c['cards']},'drift':drift['comparison_status'],'stale_index_inputs':drift['stale_index_inputs']},indent=2))
 except (ValueError,OSError,claims.yaml.YAMLError)as e:p.exit(2,'ERROR: '+str(e)+'\n')
if __name__=='__main__':main()
