"""Replay the bounded Dec11 process audit. No science or ledger writes."""
import collections,hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'scripts'))
import claims
REPORT='lab/process/learning-efficiency-retrospective-2026-12-11.json'
def favorites(prior):
 p=(prior or{}).get('probabilities')or{}
 return sorted(k for k,v in p.items()if v==max(p.values()))if p else[]
def verify():
 d=json.loads((ROOT/REPORT).read_text());checks=0
 def check(x):
  nonlocal checks
  assert x;checks+=1
 check(favorites(None)==[])
 check(favorites({'probabilities':{'ESTABLISHED':.5,'RULED OUT':0,'UNDETERMINED':.5}})==['ESTABLISHED','UNDETERMINED'])
 check(favorites({'probabilities':{'ESTABLISHED':.1,'RULED OUT':.2,'UNDETERMINED':.7}})==['UNDETERMINED'])
 for p,h in d['inputs_sha256'].items():check(claims.sha((ROOT/p).read_text())==h)
 ledger=json.loads((ROOT/'lab/process/scientific-forecasts.json').read_text());u=[e for e in ledger['entries']if e.get('actual_outcome')=='UNDETERMINED'];check(len(u)==d['summary']['u_entries']);check(dict(collections.Counter(str(e.get('actual_outcome'))for e in ledger['entries']))==d['summary']['actual_outcomes'])
 check({e['id']for e in u}=={e['id']for e in d['u_entries']})
 source={e['id']:e for e in u}
 for e in d['u_entries']:
  check(e['primary_favorites']==favorites(source[e['id']].get('forecast')))
  check(e['source_sha256']==claims.sha((ROOT/e['owner']).read_text()))
 check(sum(e['u_strict_favorite']for e in d['u_entries'])==d['summary']['u_favorite'])
 owners=d['delivery_annotations'];check(set(e['owner']for e in d['u_entries']if e['u_strict_favorite'])=={o['path']for o in owners})
 for o in owners:
  check(set(o['forecast_ids'])=={e['id']for e in d['u_entries']if e['u_strict_favorite']and e['owner']==o['path']})
  if o['actual_delta_verbatim']:check(o['actual_delta_verbatim']in claims.metadata((ROOT/o['path']).read_text())[0]['actual_delta'])
 check(dict(collections.Counter(c for o in owners if not o['dispatch_only']for c in o['categories']))==d['summary']['non_dispatch_delivery_counts'])
 h,rows=claims.load(ROOT);reg=claims.registry(rows,json.loads((ROOT/claims.MAP).read_text()));check(reg==d['missing_object_coverage']['rows']);check(h['basis_commit']==d['missing_object_coverage']['index_basis'])
 check(len(rows)==d['missing_object_coverage']['frozen_index_coverage']['claim_count'])
 check(sum(r['outcome']=='UNDETERMINED'for r in rows)==d['missing_object_coverage']['u_claims'])
 for x in reg:
  check(x['result_count']==len(set(x['source_files'])))
  check(x['claim_count']==len(x['claim_ids']))
 registry=json.loads((ROOT/'lab/process/source-native-comparator-routing-registry.json').read_text())
 for row in registry['supplemental_context_notes']:
  t=(ROOT/row['path']).read_text()
  check('GU-COMPARATOR-ROUTING' in t and 'lab/methods/source-native-comparator-routing.md' in t)
  check('Classification: `'+row['classification']+'`' in t)
 print(json.dumps({'checks':checks,'status':'pass','basis':d['basis_commit'],'scope':'counts, hashes, literal excerpts, references and annotation consistency; editorial novelty judgments not machine proved'}))
if __name__=='__main__':
 if sys.argv[1:]not in [[],['--verify']]:raise SystemExit('usage: --verify')
 verify()
