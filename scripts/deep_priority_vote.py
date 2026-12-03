#!/usr/bin/env python3
"""One-run ballot arithmetic. Does not infer scientific truth or generate preferences."""
from pathlib import Path
from collections import Counter
import argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'lab/process/deep-priorities-ballots.json'
OUT=ROOT/'lab/process/deep-priorities-results.json'
def rank(ids,ballots,reverse=False):
 n=len(ballots);counts={a:{b:0 for b in ids} for a in ids}
 for ballot in ballots:
  assert len(ballot)==len(ids) and set(ballot)==set(ids)
  pos={a:i for i,a in enumerate(ballot)}
  for a in ids:
   for b in ids:
    if a!=b and pos[a]<pos[b]:counts[a][b]+=1
 margins={a:{b:counts[a][b]-counts[b][a] for b in ids}for a in ids}
 wins=[a for a in ids if all(a==b or margins[a][b]>0 for b in ids)]
 triples=[(a,b,c)for i,a in enumerate(ids)for b in ids[i+1:]for c in ids if c not in (a,b) and margins[a][b]>0 and margins[b][c]>0 and margins[c][a]>0]
 lexical={a:i for i,a in enumerate(sorted(ids,reverse=reverse))}
 edges=sorted([(a,b)for a in ids for b in ids if margins[a][b]>0],key=lambda e:(-margins[e[0]][e[1]],-counts[e[0]][e[1]],lexical[e[0]],lexical[e[1]]))
 graph={a:set()for a in ids};locked=[];skipped=[]
 def path(a,b,seen=None):
  seen=set()if seen is None else seen
  if a==b:return True
  if a in seen:return False
  seen.add(a);return any(path(c,b,seen)for c in graph[a])
 for a,b in edges:
  if path(b,a):skipped.append([a,b,margins[a][b]])
  else:graph[a].add(b);locked.append([a,b,margins[a][b]])
 result=[];ties=[]
 while len(result)<len(ids):
  rem=set(ids)-set(result);zero=sorted([a for a in rem if not any(a in graph[b]for b in rem)],key=lexical.get);assert zero
  if len(zero)>1:ties.append(zero)
  result.append(zero[0])
 assert not wins or result[0]==wins[0]
 return {'voters':n,'ranking':result,'condorcet_winner':wins[0]if wins else None,'pairwise_counts':counts,'pairwise_margins':margins,'pairwise_ties':[[a,b]for i,a in enumerate(ids)for b in ids[i+1:]if margins[a][b]==0],'cycle_witnesses':[list(t) for t in triples[:20]],'cycle_edges_rejected':skipped,'toposort_ties':ties,'locked_edges':locked,'minimum_winner_margin':min(margins[result[0]][b]for b in ids if b!=result[0])}
def controls():
 assert rank(['a','b','c'],[['a','b','c'],['a','c','b'],['b','a','c']])['condorcet_winner']=='a'
 cyc=rank(['a','b','c'],[['a','b','c'],['b','c','a'],['c','a','b']]);assert cyc['condorcet_winner']is None and cyc['cycle_edges_rejected']
 tied=rank(['a','b'],[['a','b'],['b','a']]);assert tied['pairwise_ties']==[['a','b']]
 assert rank(['a','b'],[['a','b'],['b','a']],True)['ranking']==['b','a']
def compute():
 controls();d=json.loads(DATA.read_text());assert [x['round'] for x in d['rounds']]==list(range(1,len(d['rounds'])+1));ids=[c['id']for c in d['candidates']];lenses=d['lenses'];assert len(lenses)==50 and Counter(l['category']for l in lenses)==dict.fromkeys('ABCDE',10)
 out={'basis_revision':d['basis_revision'],'ballots_sha256':hashlib.sha256(DATA.read_bytes()).hexdigest(),'method':d['method'],'rounds':[],'controls_passed':4}
 for rnd in d['rounds']:
  if out['rounds']:
   assert rnd['responds_to']['computed_top10']==out['rounds'][-1]['top10']
   assert rnd['responds_to']['computed_top5']==out['rounds'][-1]['ranking'][:5]
  else:
   assert rnd['state_summary_sha256']==hashlib.sha256((ROOT/'lab/process/deep-priorities-state-2026-12-03.md').read_bytes()).hexdigest()
  bs=rnd['ballots'];assert len(bs)==50 and {b['lens_id']for b in bs}=={l['id']for l in lenses}
  for b in bs:
   assert 0<b['confidence']<1 and [x['item'] for x in b['top_choices']]==b['ranking'][:3]
   assert b['argument'] and all(x['rationale'] and x['evidence'] for x in b['top_choices'])
   for v in b['top_choices']:assert v['modes']==next(c['modes']for c in d['candidates']if c['id']==v['item'])
  r=rank(ids,[b['ranking']for b in bs]);r['round']=rnd['round'];r['top10']=r['ranking'][:10]
  if out['rounds']:r['movement']={x:out['rounds'][-1]['ranking'].index(x)-r['ranking'].index(x)for x in ids}
  r['reverse_tie_order']=rank(ids,[b['ranking']for b in bs],True)['ranking'];out['rounds'].append(r)
 if len(d['rounds'])==3:
  bs=d['rounds'][-1]['ballots'];cats={l['id']:l['category']for l in lenses};out['leave_one_category_out']={c:rank(ids,[b['ranking']for b in bs if cats[b['lens_id']]!=c])['ranking']for c in 'ABCDE'}
  r=out['rounds'][-1];top=r['ranking'][:5];out['final_top5_pairs']=[{'a':a,'b':b,'votes':[r['pairwise_counts'][a][b],r['pairwise_counts'][b][a]],'margin':r['pairwise_margins'][a][b]}for i,a in enumerate(top)for b in top[i+1:]]
 return out
def main():
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();o=compute()
 if a.write:OUT.write_text(json.dumps(o,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==o
 for r in o['rounds']:print(json.dumps({k:r[k]for k in ['round','condorcet_winner','top10','minimum_winner_margin','pairwise_ties','cycle_edges_rejected','toposort_ties']}))
 if 'final_top5_pairs'in o:print(json.dumps(o['final_top5_pairs']))
if __name__=='__main__':main()
