#!/usr/bin/env python3
"""Incremental process checks. Checks record chronology, never execution timing or science.
Only newly added conditional-build result files in an explicit Git range/index are
adjudicated. Existing global validator debt is outside this incremental scope.
"""
from __future__ import annotations
import argparse, hashlib, json, math, re, subprocess, sys
from pathlib import Path
import yaml
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scientific_forecasts import score as forecast_score
from claims import StrictLoader
VERSION='1.0'
LEDGER='lab/process/scientific-forecasts.json'
RESULT_PREFIX='explorations/conditional-build/'
STATES=('ESTABLISHED','RULED OUT','UNDETERMINED')
TYPED_FIELDS=('result','carrier','pairing','real_structure','grading','action_owner','target')

def git(root,*args,check=True):
    p=subprocess.run(['git',*args],cwd=root,text=True,capture_output=True)
    if check and p.returncode: raise ValueError(p.stderr.strip() or 'git command failed')
    return p

def snapshot(root,ref,path):
    p=git(root,'show',f'{ref}:{path}',check=False)
    return p.stdout if p.returncode==0 else None

def entries(root,ref):
    raw=snapshot(root,ref,LEDGER)
    return json.loads(raw).get('entries',[]) if raw is not None else []

def metadata(text):
    if not text.startswith('---\n'):return {}
    end=text.find('\n---',4)
    if end<0:raise ValueError('unterminated front matter')
    x=yaml.load(text[4:end],Loader=StrictLoader);return x if isinstance(x,dict) else {}

def score_check(e):
    f=e.get('forecast',{});p=f.get('probabilities');a=e.get('actual_outcome')
    if not isinstance(p,dict) or set(p)!=set(STATES):return 'missing three-state probabilities'
    if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or not 0<=v<=1 for v in p.values()) or not math.isclose(sum(p.values()),1,abs_tol=1e-12):return 'invalid probability simplex'
    if f.get('predicted_outcome') not in STATES or p[f['predicted_outcome']]!=max(p.values()):return 'prediction is not modal'
    if a is not None:
        if a not in STATES:return 'invalid actual outcome'
        b=e.get('brier_score');expected=forecast_score(p,a)
        if isinstance(b,bool) or not isinstance(b,(int,float)) or not math.isclose(b,expected,abs_tol=1e-12):return 'wrong Brier score'
    elif e.get('brier_score') is not None:return 'pending forecast has a score'
    return None

def inspect(root,base=None,head='HEAD',staged=False,required_committed=()):
    root=Path(root).resolve();issues=[];checked=[]
    def issue(code,path,message,severity='error'):issues.append(dict(code=code,path=path,message=message,severity=severity))
    resolved=git(root,'rev-parse',head).stdout.strip()
    if staged:
        ref='';prior=resolved
        paths=git(root,'diff','--cached','--name-only','--diff-filter=A','-z').stdout.split('\0')
    else:
        if not base:raise ValueError('--base is required for committed-range mode')
        prior=git(root,'rev-parse',base).stdout.strip()
        if git(root,'merge-base','--is-ancestor',prior,resolved,check=False).returncode:raise ValueError('base must be an ancestor of head')
        ref=resolved;paths=git(root,'diff','--name-only','--diff-filter=A','-z',prior,resolved).stdout.split('\0')
    if git(root,'rev-parse','--is-shallow-repository').stdout.strip()=='true':raise ValueError('complete Git history required for chronology checks')
    current=entries(root,ref)
    all_commits=git(root,'rev-list','--reverse','--topo-order',resolved).stdout.splitlines()
    positions={c:i for i,c in enumerate(all_commits)}
    for path in paths:
        if not path.startswith(RESULT_PREFIX) or not path.endswith('.md'):continue
        text=snapshot(root,ref,path) or ''
        try:fm=metadata(text)
        except (ValueError,yaml.YAMLError)as e:raise ValueError(path+': '+str(e)) from e
        if fm.get('doc_type') in ('process','preregistration','process-document'):continue
        checked.append(path)
        for field in ('program_target','tier','expected_delta','actual_delta','class_covered','kill_condition'):
            if not fm.get(field):issue('RESULT_METADATA',path,f'missing {field}')
        if not re.search(r'(?<![A-Za-z])(?:ESTABLISHED|RULED OUT|UNDETERMINED)(?![A-Za-z])',text):issue('THREE_STATE',path,'no exact three-state outcome token in structural result')
        blocks=re.findall(r'(?ms)^```gu-typed-objects\s*\n(.*?)^```\s*$',text)
        if not blocks:issue('TYPED_OBJECTS',path,'no gu-typed-objects block')
        else:
            for field in TYPED_FIELDS:
                if not any(re.search(r'(?m)^'+re.escape(field)+r':\s*\S',b) for b in blocks):issue('TYPED_OBJECTS',path,f'missing typed {field}')
        matched=[e for e in current if (e.get('result_ref') or '').split('#')[0]==path]
        if not matched:issue('FORECAST_MISSING',path,'no forecast entry has this exact result_ref')
        for e in matched:
            err=score_check(e)
            if err:issue('FORECAST_INVALID',path,err)
            if e.get('forecast',{}).get('timing')!='pre-execution':issue('FORECAST_TIMING',path,'forecast is not declared pre-execution')
            # Locate first result addition and only inspect strict ancestors for a
            # pending matching forecast. Commit timestamps are not order evidence.
            if staged:cut=len(all_commits);result_commit=None
            else:
                additions=git(root,'log','--reverse','--format=%H','--diff-filter=A',resolved,'--',path).stdout.splitlines()
                if not additions:issue('CHRONOLOGY_UNKNOWN',path,'could not locate original result addition');continue
                result_commit=additions[0];cut=positions.get(result_commit,0)
            candidates=[]
            changes=git(root,'log','--reverse','--format=%H',resolved,'--',LEDGER).stdout.splitlines()
            for c in changes:
                if positions.get(c,len(all_commits))>=cut:continue
                if result_commit is not None and (c==result_commit or git(root,'merge-base','--is-ancestor',c,result_commit,check=False).returncode!=0):continue
                old=next((x for x in entries(root,c) if x.get('id')==e.get('id')),None)
                if old and old.get('actual_outcome') is None and old.get('forecast')==e.get('forecast') and old.get('source')==e.get('source'):
                    source=old.get('source');body=snapshot(root,c,source) if isinstance(source,str) else None
                    if body and re.search(r'(?i)\b(criteria|kill|pass|fail|expected.delta)\b',body):candidates.append(c)
            if not candidates:issue('PREREG_ORDER',path,'no strict prior commit contains matching pending forecast and declared criteria source')
        for n,line in enumerate(text.splitlines(),1):
            if re.search(r'(?i)\b(absent|does not exist|proves GU|kills GU|confirms GU|falsified)\b',line):issue('WORDING_REVIEW',path,f'line {n}: inspect absence/overclaim wording; lexical warning only','warning')
        if staged:issue('STAGED_RESULT',path,'precommit check only; result is not yet durably committed','warning')
    # Non-staged new results are mechanically visible; do not treat a staged
    # precommit invocation as an unmet publication requirement.
    if not staged:
        dirty=git(root,'ls-files','--others','--exclude-standard','-z').stdout.split('\0')
        dirty+=git(root,'diff','--name-only','HEAD','-z').stdout.split('\0')
        for p in sorted(set(dirty)):
            if p.startswith(RESULT_PREFIX) and p.endswith('.md'):
                issue('UNCOMMITTED_RESULT',p,'working/index result differs from HEAD; use --staged for precommit checking, then committed range for durability')
    for requested in required_committed:
        candidate=(root/requested).resolve()
        if not candidate.is_relative_to(root):raise ValueError('directive output escapes repository')
        recorded=snapshot(root,ref,requested)
        if recorded is None:issue('DIRECTIVE_UNCOMMITTED',requested,'declared output is not in the checked Git snapshot')
        elif not staged and (not candidate.is_file() or candidate.read_text()!=recorded):issue('DIRECTIVE_UNCOMMITTED',requested,'declared output differs from committed snapshot')
        elif staged:issue('DIRECTIVE_STAGED',requested,'declared output checked in index, not yet committed','warning')
    return dict(generated=True,hand_editable=False,tool='process_lint',version=VERSION,basis=prior,head=resolved,mode='staged' if staged else 'committed-range',sources=[LEDGER,*checked],source_hashes={p:hashlib.sha256((snapshot(root,ref,p) or '').encode()).hexdigest() for p in [LEDGER,*checked]},checked_results=checked,issues=issues,ok=not any(i['severity']=='error' for i in issues),ceiling='Record chronology and structural syntax only; no scientific acceptance, actual execution timing or complete global governance audit. Existing debt is not silently cleared.')

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--base');p.add_argument('--head',default='HEAD');p.add_argument('--staged',action='store_true');p.add_argument('--json',action='store_true');p.add_argument('--require-committed',action='append',default=[],metavar='PATH');a=p.parse_args(argv)
    try:r=inspect(a.root,a.base,a.head,a.staged,a.require_committed)
    except (ValueError,KeyError,json.JSONDecodeError,yaml.YAMLError) as e:r={'generated':True,'hand_editable':False,'tool':'process_lint','version':VERSION,'basis':a.base,'ok':False,'error':str(e)}
    print(json.dumps(r,indent=2));return 0 if r['ok'] else 1
if __name__=='__main__':raise SystemExit(main())
