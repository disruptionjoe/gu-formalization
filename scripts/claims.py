#!/usr/bin/env python3
"""Frozen-commit, literal claim projection. Owners remain authoritative."""
from __future__ import annotations
import argparse, hashlib, json, random, re, subprocess, sys
from collections import Counter
from pathlib import Path
import yaml
from research_context import references
ROOT=Path(__file__).resolve().parents[1]
VERSION='claims-1.2'
MAP='scripts/claims-normalization.json'
FORECAST='lab/process/scientific-forecasts.json'
STATES=('ESTABLISHED','RULED OUT','UNDETERMINED')
STATUS=re.compile(r'(?<![A-Za-z])(?:ESTABLISHED|RULED OUT|UNDETERMINED)(?![A-Za-z])')
NOTICE='GENERATED — not hand-editable, not a claim/grade authority. Literal declarations only; omitted or unparsed evidence is not absent.'
class StrictLoader(yaml.SafeLoader):pass
# Display context only: these locators identify existing prose/record IDs, not
# Markdown anchors. They do not modify the frozen source/index or its outcomes.
SIGNATURE_CONTEXT_REFS = [
 {'file':'lab/sources/source-claim-register.yaml','locator':'SC-SIG-04'},
 {'file':'GEOMETER-VS-PHYSICS-OBJECTS.md','locator':'T02'},
 {'file':'lab/process/layer0-fork-registry.yaml','locator':'SIGNATURE-AMBIENT'},
]
def signature_context(value):
 return SIGNATURE_CONTEXT_REFS.copy() if re.search(r'(?<![a-z0-9])k77(?![0-9])',json.dumps(value,ensure_ascii=False),re.I) else []
def signature_notice(value):
 refs=signature_context(value)
 if not refs:return ''
 return 'Signature context (presentation pointer only; original scope unchanged): '+ '; '.join(f"[{x['locator']}](../../{x['file']})" for x in refs)+'.'

def unique(loader,node,deep=False):
 out={}
 for k,v in node.value:
  key=loader.construct_object(k,deep=deep)
  if key in out:raise ValueError('duplicate frontmatter key: '+str(key))
  out[key]=loader.construct_object(v,deep=deep)
 return out
StrictLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,unique)
def git(root,*args):
 p=subprocess.run(['git','-C',str(root),*args],text=True,capture_output=True)
 if p.returncode:raise ValueError(p.stderr.strip()or'git failed')
 return p.stdout
def revision(root,value='HEAD'):
 return git(root,'rev-parse','--verify',value+'^{commit}').strip()
def source(root,basis,path):return git(root,'show',basis+':'+path)
def sha(text):return hashlib.sha256(text.encode()).hexdigest()
def metadata(text):
 if not text.startswith('---\n'):raise ValueError('missing YAML frontmatter')
 end=text.find('\n---\n',4)
 if end<0:raise ValueError('unterminated YAML frontmatter')
 obj=yaml.load(text[4:end],Loader=StrictLoader)
 if not isinstance(obj,dict):raise ValueError('frontmatter must be a mapping')
 for key in ['title','status','doc_type']:
  if not isinstance(obj.get(key),str):raise ValueError('missing/non-string '+key)
 for key in ['actual_delta','class_covered','program_target','tier']:
  if key in obj and not isinstance(obj[key],str):raise ValueError('non-string '+key)
 if 'premises'in obj and (not isinstance(obj['premises'],list)or not all(isinstance(x,str)for x in obj['premises'])):raise ValueError('premises must be string list')
 return obj,text[end+5:],text[:end+5].count('\n')
def tags(statement,meta,mapping):
 req=meta.get('requirements',meta.get('requirement',[]))
 if isinstance(req,str):req=[req]
 if not isinstance(req,list):req=[]
 found=set(str(x).strip('() ')for x in req if str(x).strip('() ')in ['i','ii','iii'])
 # Explicit numbered references only, not thematic inference.
 for match in re.finditer(r'\brequirement\s*\(?\s*(iii|ii|i)\s*\)?(?=[\s,:.;]|$)',statement,re.I):found.add(match[1].lower())
 return sorted(found)
def missing(statement,meta,row,mapping,outcome):
 if outcome!='UNDETERMINED':return None
 raw=None;origin=None
 for key in ('missing object','missing_object','missing input','missing term','remaining obligation'):
  if isinstance(row.get(key),str) and row[key].strip():raw=row[key];origin='explicit table column: '+key;break
 if raw is None:
  raw=meta.get('missing_object');origin='explicit frontmatter field'
  if isinstance(raw,dict):raw=raw.get('text')
 if raw is not None and not isinstance(raw,str):raw=None
 if not raw:
  # Only an explicitly labeled span in this claim. Never infer from topic words,
  # other paragraphs, an alias, or a generic "what remains" sentence.
  match=re.search(r'(?i)\b(?:missing[ _](?:object|input|term)|remaining obligation)\s*\*{0,2}\s*:\s*\*{0,2}\s*([^|\n]+)',statement)
  if match:raw=match[1].strip();origin='literal labeled span in claim'
 hits=[]
 for item in mapping['missing_objects']:
  for alias in item['aliases']:
   if alias.casefold()in (raw or statement).casefold():hits.append({'tag':item['tag'],'matched_alias':alias})
 return {'text':raw or None,'exact_context':statement,'normalizations':hits,'extraction':origin if raw else 'alias matches only; exact missing-object span otherwise UNDETERMINED'}

def parse_note(path,text,commit,mapping,forecasts):
 meta,body,offset=metadata(text);claims=[];issues=[];candidates=[]
 if meta.get('actual_delta'):candidates.append(('frontmatter:actual_delta',meta['actual_delta'],{}))
 header=None;fence=False
 for number,line in enumerate(body.splitlines(),offset+1):
  if re.match(r'^\s*(```|~~~)',line):fence=not fence;continue
  if fence:continue
  if not line.lstrip().startswith('|'):header=None;continue
  # Escaped pipes/math expressions are unsupported, visibly, not silently split.
  if r'\|'in line:issues.append({'line':number,'reason':'escaped table pipe unsupported'});header=None;continue
  cells=[x.strip()for x in line.strip().strip('|').split('|')]
  if all(re.fullmatch(r':?-+:?',x)for x in cells):continue
  if header is None:header=[x.lower()for x in cells];continue
  if len(cells)!=len(header):issues.append({'line':number,'reason':'table column count mismatch'});continue
  if STATUS.search(line):candidates.append((f'line:{number}',line,dict(zip(header,cells))))
 for locator,statement,row in candidates:
  outcomes=sorted(set(STATUS.findall(statement)))
  if len(outcomes)!=1:
   issues.append({'locator':locator,'reason':'mixed or missing exact three-state outcome','quoted':statement});continue
  outcome=outcomes[0]
  # Do not index a forecast/criterion as an actual result.
  if any(x in ' '.join(row).lower()for x in ['forecast','predicted','pass criterion','outcome criterion']):issues.append({'locator':locator,'reason':'forecast/criterion table, not result','quoted':statement});continue
  id='claim-'+sha(path+'\0'+locator+'\0'+statement)[:20]
  cl=row.get('class')or row.get('scope')or row.get('class covered')or meta.get('class_covered')
  next_test=row.get('next test')or row.get('next')or row.get('revival trigger')or meta.get('next_test')or meta.get('revival_trigger')
  claims.append({'id':id,'source_file':path,'locator':locator,'source_sha256':sha(text),'program_target':meta.get('program_target'),'tier':meta.get('tier'),'requirement_tags':tags(statement,{**meta,**({'requirement':row['requirement']}if 'requirement'in row else{})},mapping),'class_covered':cl,'statement':statement,'outcome':outcome,'premises':meta.get('premises',[]),'forecast':forecasts,'forecast_scope':'source-file association only; not a claim-specific prediction unless the owner says so','commit_hash':commit,'classification':meta.get('classification'),'kill_condition':meta.get('kill_condition'),'revival_trigger':meta.get('revival_trigger'),'next_test':next_test,'missing_object':missing(statement,meta,row,mapping,outcome),'depends_on':references(meta.get('premises',[])),'untyped_fields':[k for k,v in [('class_covered',cl),('next_test',next_test)]if v is None]})
 if not claims:issues.append({'reason':'no supported unambiguous actual_delta or three-state result-table row'})
 return meta,claims,issues

def snapshot(root,basis,limit=200,paths=None):
 basis=revision(root,basis);allpaths=git(root,'ls-tree','-r','--name-only',basis).splitlines()
 candidates=paths or [p for p in allpaths if p.startswith('explorations/')and p.endswith('.md')]
 def order(p):
  dates=re.findall(r'20\d\d-\d\d-\d\d',p)
  return (0 if p.startswith('explorations/conditional-build/')else 1, -(int((dates[-1]if dates else'0000-00-00').replace('-',''))),p)
 candidates=sorted(candidates,key=order);selected=candidates[:limit]if limit else candidates
 mapping=json.loads(source(root,basis,MAP));forecasts=json.loads(source(root,basis,FORECAST))
 claims=[];records=[];inputs={MAP:sha(source(root,basis,MAP)),FORECAST:sha(source(root,basis,FORECAST))}
 for path in selected:
  try:
   text=source(root,basis,path);inputs[path]=sha(text);last=git(root,'log','-1','--format=%H',basis,'--',path).strip()
   fs=[{'id':e['id'],'probabilities':e.get('forecast',{}).get('probabilities'),'score':e.get('brier_score'),'actual_outcome':e.get('actual_outcome')}for e in forecasts.get('entries',[])if e.get('result_ref')==path or e.get('source')==path]
   meta,rows,issues=parse_note(path,text,last,mapping,fs);claims.extend(rows);records.append({'file':path,'parsed':True,'claims':len(rows),'issues':issues,'actual_delta':meta.get('actual_delta'),'last_changed_commit':last})
  except (ValueError,yaml.YAMLError,KeyError,TypeError)as e:records.append({'file':path,'parsed':False,'claims':0,'issues':[{'reason':str(e)}]})
 meta={'record_type':'header','notice':NOTICE,'generator':VERSION,'generator_sha256':sha(Path(__file__).read_text()),'basis_commit':basis,'source_files':inputs,'coverage':{'candidate_files':len(candidates),'attempted':len(selected),'parsed':sum(x['parsed']for x in records),'claim_bearing':sum(x['claims']>0 for x in records),'claim_count':len(claims),'unattempted':candidates[len(selected):],'ordering':'conditional-build first, filename date descending, then path; dates unknown sort last','scope':'explorations Markdown only; other roots not covered','limit':limit}}
 return meta,claims,records,mapping

def registry(claims,mapping):
 rows=[]
 for item in mapping['missing_objects']:
  matched=[c for c in claims if c['missing_object']and any(x['tag']==item['tag']for x in c['missing_object']['normalizations'])]
  files=sorted({c['source_file']for c in matched},reverse=True)
  rows.append({'tag':item['tag'],'aliases':item['aliases'],'result_count':len(files),'claim_count':len(matched),'requirement_tags':sorted({r for c in matched for r in c['requirement_tags']}),'source_files':files,'claim_ids':[c['id']for c in matched],'most_recent_result':max(files,key=lambda p:(re.findall(r'20\d\d-\d\d-\d\d',p)or[''])[0])if files else None,'ceiling':'literal alias mentions in UNDETERMINED claims; not proof of dependency or whole-repo blocker count'})
 return rows

def header(meta):return f"<!-- {NOTICE}\nGenerator: {meta['generator']}; basis: {meta['basis_commit']}; exact source hashes: claims.jsonl header. -->\n\n"
def write_views(root,meta,claims,records,mapping):
 out=root/'lab/process';out.mkdir(parents=True,exist_ok=True)
 def dump(name,data):(out/name).write_text(json.dumps({'header':meta,**data},indent=2,ensure_ascii=False)+'\n')
 (out/'claims.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False)for x in [meta,*claims])+'\n')
 dump('claims-parse-report.json',{'files':records})
 lines=[header(meta),'# Claim parse coverage',f"Parsed {meta['coverage']['parsed']} of {meta['coverage']['candidate_files']} candidate files; attempted {len(records)}. {len(claims)} literal claims.",'','Errors/unsupported shapes are listed below; all unattempted paths are in the JSON header. No cleanup performed.','']
 for r in records:
  for issue in r['issues']:lines.append(f"- `{r['file']}` {issue.get('locator',issue.get('line',''))}: {issue['reason']}")
 lines+=['','## Oldest unattempted files (last20 of explicit ordered coverage)']+[f'- `{p}`'for p in meta['coverage']['unattempted'][-20:]]
 (out/'claims-parse-report.md').write_text('\n'.join(lines)+'\n')
 reg=registry(claims,mapping);dump('missing-object-registry.json',{'mapping':mapping,'rows':reg})
 lines=[header(meta),'# Missing-object mentions','Literal matches only. Distinct source-result counts, not inferred causal blockage. Mapping is reversible through retained aliases and source excerpts.','','| Tag | Results | Claims | Requirements | Latest named result |','|---|---:|---:|---|---|']
 for r in reg:lines.append(f"| {r['tag']} | {r['result_count']} | {r['claim_count']} | {','.join(r['requirement_tags'])or'UNDETERMINED'} | {r['most_recent_result']or'none in parsed coverage'} |")
 (out/'missing-object-registry.md').write_text('\n'.join(lines)+'\n')
 for req in ['i','ii','iii']:
  rows=[c for c in claims if req in c['requirement_tags']];lines=[header(meta),f'# Requirement ({req}) — literal claim summary','Only explicit requirement tags/references; untagged results are not assigned by inference.','']
  omitted=[]
  for c in rows:
   entry=f"- **{c['outcome']}** `{c['id']}` [{c['source_file']}](../../{c['source_file']}) {c['statement']}\n  Class: {c['class_covered'] or 'UNDETERMINED (not declared)'}\n"
   notice=signature_notice(c)
   if notice:entry+='  '+notice+'\n'
   if len(('\n'.join(lines)+entry).encode())>19000:omitted.append(c['id'])
   else:lines.append(entry)
  lines.append(f'\nSelected {len(rows)} claims; {len(omitted)} omitted from this size-bounded summary. Complete entries and IDs are in claims.jsonl. No scientific log truncated.')
  (out/f'requirement-claims-{req}.md').write_text('\n'.join(lines)+'\n')

def load(root):
 data=[json.loads(x)for x in (root/'lab/process/claims.jsonl').read_text().splitlines()if x.strip()]
 if not data or data[0].get('record_type')!='header':raise ValueError('claims header missing')
 return data[0],data[1:]
def query(root,command,arg=None,requirement=None):
 h,rows=load(root)
 if command in ['established','ruled-out','undetermined']:rows=[r for r in rows if r['outcome']=={'established':'ESTABLISHED','ruled-out':'RULED OUT','undetermined':'UNDETERMINED'}[command]]
 if requirement:rows=[r for r in rows if requirement in r['requirement_tags']]
 if command=='owns':rows=[r for r in rows if arg.casefold()in json.dumps(r,ensure_ascii=False).casefold()]
 if command=='depends':rows=[r for r in rows if arg in r['depends_on']or arg in r['premises']]
 if command=='since':
  base=revision(root,arg)
  if subprocess.run(['git','-C',str(root),'merge-base','--is-ancestor',base,h['basis_commit']],capture_output=True).returncode:raise ValueError('since commit is not ancestor of index basis')
  files=set(git(root,'diff','--name-only',base,h['basis_commit']).splitlines());rows=[r for r in rows if r['source_file']in files]
 return {'header':{'notice':h['notice'],'generator':h['generator'],'basis_commit':h['basis_commit'],'coverage':{k:v for k,v in h['coverage'].items()if k!='unattempted'},'full_provenance':'lab/process/claims.jsonl header; claims-parse-report.json','presentation_generator':VERSION,'context_refs':signature_context(rows)},'matches':rows}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT);sub=p.add_subparsers(dest='command',required=True)
 b=sub.add_parser('build');b.add_argument('--basis',default='HEAD');b.add_argument('--limit',type=int,default=200);b.add_argument('--write',action='store_true')
 for name in ['owns','depends','since']:
  q=sub.add_parser(name);q.add_argument('argument')
 for name in ['established','ruled-out','undetermined']:
  q=sub.add_parser(name);q.add_argument('--requirement',choices=['i','ii','iii'])
 a=p.parse_args()
 try:
  if a.command=='build':
   if a.limit<0:raise ValueError('limit must be nonnegative')
   h,c,r,m=snapshot(a.root,a.basis,a.limit)
   if a.write:write_views(a.root,h,c,r,m)
   print(json.dumps({'basis':h['basis_commit'],'coverage':{k:v for k,v in h['coverage'].items()if k!='unattempted'},'issues':sum(len(x['issues'])for x in r)},indent=2))
  else:print(json.dumps(query(a.root,a.command,getattr(a,'argument',None),getattr(a,'requirement',None)),indent=2,ensure_ascii=False))
 except (ValueError,OSError,yaml.YAMLError,json.JSONDecodeError)as e:p.exit(2,'ERROR: '+str(e)+'\n')
if __name__=='__main__':main()
