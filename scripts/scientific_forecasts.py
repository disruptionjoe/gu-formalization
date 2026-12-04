#!/usr/bin/env python3
"""Validate process forecasts; never infer missing probabilities or scientific grades."""
from pathlib import Path
import argparse,json,math
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'lab/process/scientific-forecasts.json'; VIEW=DATA.with_suffix('.md')
STATES=('ESTABLISHED','RULED OUT','UNDETERMINED')
def score(p,actual):
    if p is None:return None
    if actual not in STATES:raise ValueError('unknown actual outcome')
    if set(p)!=set(STATES) or any(isinstance(v,bool) or not isinstance(v,(float,int)) or not math.isfinite(v) or not 0<=v<=1 for v in p.values()) or not math.isclose(sum(p.values()),1,abs_tol=1e-12):raise ValueError('invalid probability simplex')
    return sum((p[k]-(k==actual))**2 for k in STATES)
def validate(d):
    ids=[x['id']for x in d['entries']];assert len(ids)==len(set(ids)),'duplicate test'
    reports={x['id'] for x in d['attempt_inventory']};assert len(reports)==len(d['attempt_inventory'])
    for x in d['attempt_inventory']:assert (ROOT/x['source']).is_file(),x['source']
    for r in d['requirements'].values():assert set(r['reported_attempt_ids'])<=reports
    for e in d['entries']:
        f=e['forecast'];p=f['probabilities'];a=e['actual_outcome'];assert a is None or a in STATES
        assert e.get('attempt_id') and e['requirement'] in d['requirements']
        if p is not None:
            score(p,STATES[0]);assert f['predicted_outcome'] in STATES
            assert p[f['predicted_outcome']]==max(p.values()),'prediction differs from modal outcome'
            odds=f['odds_multiplier_by_outcome'];assert set(odds)==set(STATES)
            assert all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) and v>0 for v in odds.values())
            assert f.get('target_hypothesis') and f.get('provenance')
        if e['kind'].startswith('prospective'):
            assert p is not None and f['timing']=='pre-execution'
            assert e['attempt_count_at_registration']>=1
        if a is None:assert e['brier_score'] is None
        elif p is None:assert e['brier_score'] is None and e['score_exclusion']
        else:assert math.isclose(e['brier_score'],score(p,a),abs_tol=1e-12),'wrong Brier score'
    return True
def render(d):
    rows=['# Scientific forecasts and attempts','', 'Process only. No scientific grade, source verdict or posterior probability of GU follows. JSON is the sole editable ledger; regenerate this view.','',f"Historical inventory: **{len(d['attempt_inventory'])} committed report attempts**, December1–3 at `{d['basis_revision'][:12]}`. This is a lower bound; subtests and undocumented abandoned lines are not fully reconstructed. Cross-target reports can count in more than one requirement, so counts are not additive.",'','| Requirement | Historical report attempts | New registered attempts | Total including undocumented/older attempts |','|---|---:|---:|---|']
    for k,r in d['requirements'].items():
        newer={e['attempt_id']for e in d['entries']if e['requirement']==k and e['kind'].startswith('prospective')}
        rows.append(f"|{k}|{len(r['reported_attempt_ids'])}|{len(newer)}|UNDETERMINED|")
    rows+=['','## Forecasts','', '| Test | Stratum | Predicted / p | Actual | Brier |','|---|---|---|---|---|']
    for e in d['entries']:
        f=e['forecast'];p=f['probabilities'];pred=f['predicted_outcome']or'not documented';prob='unavailable'if p is None else str(p[f['predicted_outcome']]);sc='unscored'if e['brier_score'] is None else f"{e['brier_score']:.6f}"
        rows.append(f"|{e['id']}|{e['kind']}|{pred} / {prob}|{e['actual_outcome'] or 'pending'}|{sc}|")
    rows+=['','Historical qualitative expectations are backfilled and unscored. No numeric historical forecast was recovered in this bounded inventory. Replication forecasts are known-answer controls and must not be pooled with novel exploratory tests. A low replication score is not calibration of GU belief.','','## Deferred theory work','']
    for k,v in d['pending_theory'].items():rows.append(f'- **{k}:** {v}')
    return '\n'.join(rows)+'\n'
def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--write-view',action='store_true');a=p.parse_args();d=json.loads(DATA.read_text());validate(d);v=render(d)
    if a.write_view:VIEW.write_text(v)
    if a.check:assert VIEW.read_text()==v,'generated view stale'
    print('PASS forecasts',len(d['entries']),'report attempts',len(d['attempt_inventory']))
if __name__=='__main__':main()
