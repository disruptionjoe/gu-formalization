#!/usr/bin/env python3
"""Opt-in, declared verify-only replay with content keys; never legacy discovery.
A manifest is a reviewed execution contract, not a sandbox or a scientific proof.
Unknown probes/contracts are not executed. Cache receipts are local optimizations.
"""
from __future__ import annotations
import argparse, hashlib, importlib.metadata, json, os, platform, subprocess, sys, tempfile, time
from pathlib import Path, PurePosixPath
VERSION='1.0'
ENV={'PYTHONDONTWRITEBYTECODE':'1','PYTHONHASHSEED':'0','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1'}

def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def path(root,value):
    if not isinstance(value,str) or not value or '\\' in value:raise ValueError('invalid repository path')
    p=PurePosixPath(value)
    if p.is_absolute() or '..' in p.parts:raise ValueError('path escapes repository')
    r=(root/value).resolve()
    if not r.is_relative_to(root):raise ValueError('symlink escapes repository')
    return r

def load_manifest(root,manifest):
    raw=json.loads(manifest.read_text())
    if raw.get('schema_version')!=1 or not isinstance(raw.get('probes'),list):raise ValueError('unsupported manifest schema')
    specs={}
    for x in raw['probes']:
        if not isinstance(x,dict):raise ValueError('malformed verifier entry')
        required={'id','script','args','cwd','inputs','certificates','packages','read_only','dependencies_complete','toolchain_inputs'}
        if set(x)!=required:raise ValueError('verifier contract fields do not match schema')
        if not isinstance(x['id'],str) or not x['id'] or x['id'] in specs:raise ValueError('duplicate/invalid verifier ID')
        if x['read_only'] is not True or x['dependencies_complete'] is not True:raise ValueError(x['id']+': UNCACHEABLE incomplete verify-only contract')
        # Narrow initial grammar. Add a different invocation only by reviewing and
        # extending this schema, never by executing arbitrary shell or -c strings.
        if x['args']!=['--verify']:raise ValueError(x['id']+': unsupported verifier argv')
        for field in ('inputs','certificates','packages','toolchain_inputs'):
            if not isinstance(x[field],list) or any(not isinstance(y,str) or not y for y in x[field]) or len(set(x[field]))!=len(x[field]):raise ValueError('invalid '+field)
        if not x['inputs'] or not x['certificates']:raise ValueError('empty dependency or certificate set')
        if x['script'] not in x['inputs']:raise ValueError('script must be a hashed input')
        for rel in x['inputs']+x['certificates']+x['toolchain_inputs']:
            if not path(root,rel).is_file():raise ValueError('missing input '+rel)
        if not path(root,x['cwd']).is_dir():raise ValueError('missing cwd')
        specs[x['id']]=x
    return specs

def fingerprint(root,manifest,spec):
    hashes={rel:digest(path(root,rel)) for rel in sorted(set(spec['inputs']+spec['certificates']+spec['toolchain_inputs']))}
    packages={name:importlib.metadata.version(name) for name in spec['packages']}
    runtime={'python':sys.version,'executable_sha256':digest(Path(sys.executable).resolve()),'implementation':platform.python_implementation(),'platform':platform.platform(),'machine':platform.machine(),'packages':packages,'environment':ENV}
    return dict(schema_version=1,runner_sha256=digest(__file__),manifest_sha256=digest(manifest),contract=spec,hashes=hashes,runtime=runtime)

def write_json(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    fd,name=tempfile.mkstemp(prefix='receipt-',dir=p.parent)
    with os.fdopen(fd,'w') as f:json.dump(x,f,indent=2);f.write('\n')
    os.replace(name,p)

def basis(root):
    p=subprocess.run(['git','rev-parse','HEAD'],cwd=root,capture_output=True,text=True)
    return p.stdout.strip() if p.returncode==0 else 'unversioned-fixture'

def run(root,manifest,ids=None,fresh=False,timeout=180,cache_dir=None):
    root=Path(root).resolve();manifest=Path(manifest).resolve()
    if not manifest.is_relative_to(root):raise ValueError('manifest must belong to repository')
    specs=load_manifest(root,manifest)
    chosen=sorted(specs) if not ids else ids
    if not chosen or len(set(chosen))!=len(chosen):raise ValueError('empty or duplicate selection')
    unknown=set(chosen)-set(specs)
    if unknown:raise ValueError('UNSUPPORTED probes: '+', '.join(sorted(unknown)))
    cache=Path(cache_dir).resolve() if cache_dir else root/'_local/verified-probe-cache'
    if not cache.is_relative_to(root/'_local'):raise ValueError('cache must be below repository _local')
    results=[]
    for name in chosen:
        spec=specs[name];fp=fingerprint(root,manifest,spec);key=hashlib.sha256(canonical(fp)).hexdigest();receipt=cache/(key+'.json')
        prev=None
        if receipt.is_file():
            try:
                old=json.loads(receipt.read_text())
                if old.get('status')=='PASS' and old.get('fingerprint')==fp and old.get('key')==key:prev=old
            except (ValueError,OSError):pass
        if prev and not fresh:
            results.append(dict(input_hashes=fp['hashes'],runtime=fp['runtime'],id=name,status='CACHED_PASS',freshly_executed=False,key=key,seconds=0,prior_seconds=prev['seconds'],receipt_sha256=digest(receipt),sources=list(fp['hashes'])))
            continue
        env={'PATH':os.environ.get('PATH',''),**ENV}
        # Python -I isolates PYTHONPATH/user-site injection; this initial manifest
        # supports standalone probes only, not dynamic sibling-import/Lean jobs.
        cmd=[sys.executable,'-I',str(path(root,spec['script'])),*spec['args']]
        start=time.monotonic()
        try:
            p=subprocess.run(cmd,cwd=path(root,spec['cwd']),env=env,text=True,capture_output=True,timeout=timeout)
            status='PASS' if p.returncode==0 else 'FAIL';tail=(p.stdout+p.stderr)[-4000:]
        except subprocess.TimeoutExpired as e:status='TIMEOUT';tail='timeout'
        elapsed=time.monotonic()-start
        after=fingerprint(root,manifest,spec)
        if after!=fp:status='MUTATED_INPUT';tail+='\nDeclared inputs changed during verify-only execution.'
        result=dict(input_hashes=fp['hashes'],runtime=fp['runtime'],id=name,status=status,freshly_executed=True,key=key,seconds=elapsed,sources=list(fp['hashes']),output_tail=tail)
        history_path=cache/'history.json';history={}
        if history_path.exists():
            try:history=json.loads(history_path.read_text())
            except (ValueError,OSError):history={}
        runs=history.setdefault(key,[]);runs.append({'status':status,'seconds':elapsed});write_json(history_path,history)
        observed={x['status'] for x in runs};result['inconsistent_observed_statuses']=len(observed)>1
        result['observed_runs_same_key']=len(runs)
        if status=='PASS':write_json(receipt,dict(generated=True,hand_editable=False,tool='verified_probes',version=VERSION,basis=basis(root),key=key,status='PASS',fingerprint=fp,seconds=elapsed))
        else:receipt.unlink(missing_ok=True)
        results.append(result)
    return dict(generated=True,hand_editable=False,tool='verified_probes',version=VERSION,basis=basis(root),manifest=str(manifest.relative_to(root)),results=results,ok=all(x['status'] in ('PASS','CACHED_PASS') for x in results),fresh_count=sum(x['freshly_executed'] for x in results),cache_hit_count=sum(x['status']=='CACHED_PASS' for x in results),ceiling='Declared verify-only contracts and runtime/package identities. Cached success is not fresh verification; no scientific grade or dependency-completeness proof. Manifest execution is trusted, not sandboxed.')

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--manifest',type=Path,default=Path('scripts/verify-manifest.json'));p.add_argument('--probe',action='append');g=p.add_mutually_exclusive_group();g.add_argument('--incremental',action='store_true');g.add_argument('--fresh',action='store_true');g.add_argument('--full',action='store_true',help='freshly run every declared safe verifier, never legacy discovery');p.add_argument('--timeout',type=float,default=180);a=p.parse_args(argv)
    try:
        if a.full and a.probe:raise ValueError('--full cannot be narrowed by --probe')
        if a.timeout<=0:raise ValueError('timeout must be positive')
        r=run(a.root,a.manifest if a.manifest.is_absolute() else a.root/a.manifest,a.probe,fresh=a.fresh or a.full,timeout=a.timeout)
    except (ValueError,KeyError,OSError,importlib.metadata.PackageNotFoundError) as e:r={'generated':True,'hand_editable':False,'tool':'verified_probes','version':VERSION,'basis':basis(a.root),'sources':[str(a.manifest)],'ok':False,'error':str(e)}
    print(json.dumps(r,indent=2));return 0 if r['ok'] else 1
if __name__=='__main__':raise SystemExit(main())
