"""Isolated Git branches exercise record-order checks; no owner repository writes."""
import importlib.util,json,subprocess,tempfile,unittest
from pathlib import Path
SPEC=importlib.util.spec_from_file_location('process_lint',Path(__file__).resolve().parents[2]/'scripts/process_lint.py');m=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(m)
RESULT='explorations/conditional-build/probe-2026-12-08.md'
SOURCE='lab/process/work-packets/probe.md'
TEXT='''---
program_target: LB-CLASS
tier: T3
expected_delta: test
actual_delta: ESTABLISHED fixture identity
class_covered: finite test
kill_condition: bad identity
doc_type: structural-result
---
# Result
```gu-typed-objects
result: test
carrier: finite
pairing: declared
real_structure: real
grading: none
action_owner: fixture
target: finite test
```
'''
def entry(done=False):return {'id':'probe','source':SOURCE,'result_ref':RESULT,'kind':'prospective','actual_outcome':'ESTABLISHED' if done else None,'brier_score':.14 if done else None,'forecast':{'timing':'pre-execution','predicted_outcome':'ESTABLISHED','probabilities':{'ESTABLISHED':.7,'RULED OUT':.1,'UNDETERMINED':.2}}}
class LintTest(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
  self.g('init','-q');self.g('config','user.email','fixture@example.invalid');self.g('config','user.name','Fixture');self.put(m.LEDGER,json.dumps({'entries':[]}));self.commit('base');self.base=self.g('rev-parse','HEAD')
 def tearDown(self):self.tmp.cleanup()
 def g(self,*a):return subprocess.check_output(['git',*a],cwd=self.root,text=True,stderr=subprocess.DEVNULL).strip()
 def put(self,p,s):p=self.root/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
 def commit(self,s):self.g('add','.');self.g('commit','-qm',s)
 def prereg(self):self.put(SOURCE,'# Fixed criteria\nPass iff identity holds. Kill on counterexample.\n');self.put(m.LEDGER,json.dumps({'entries':[entry()]}));self.commit('preregister')
 def result(self,text=TEXT):self.put(RESULT,text);self.put(m.LEDGER,json.dumps({'entries':[entry(True)]}));self.commit('result')
 def codes(self):return {i['code'] for i in m.inspect(self.root,self.base)['issues']}
 def test_valid_committed_chain(self):
  self.prereg();self.result();r=m.inspect(self.root,self.base);self.assertTrue(r['ok'],r)
 def test_violation_branch_missing_prereg(self):
  self.g('checkout','-qb','violation/no-prereg');self.result();self.assertIn('PREREG_ORDER',self.codes())
 def test_violation_branch_missing_typed_block(self):
  self.g('checkout','-qb','violation/no-typed-block');self.prereg();self.result(TEXT.split('```')[0]);self.assertIn('TYPED_OBJECTS',self.codes())
 def test_violation_branch_posthoc_forecast(self):
  self.g('checkout','-qb','violation/posthoc-forecast');self.prereg();e=entry(True);e['forecast']['probabilities']={'ESTABLISHED':.8,'RULED OUT':.1,'UNDETERMINED':.1};e['brier_score']=.06;self.put(RESULT,TEXT);self.put(m.LEDGER,json.dumps({'entries':[e]}));self.commit('result with changed forecast');self.assertIn('PREREG_ORDER',self.codes())
 def test_staged_allowed_but_not_durable(self):
  self.prereg();self.put(RESULT,TEXT);self.put(m.LEDGER,json.dumps({'entries':[entry(True)]}));self.g('add','.');r=m.inspect(self.root,staged=True);self.assertTrue(r['ok'],r);self.assertIn('STAGED_RESULT',{i['code'] for i in r['issues']});self.assertIn('UNCOMMITTED_RESULT',self.codes())
 def test_declared_directive_output_requires_commit(self):
  self.put('report.md','process output');r=m.inspect(self.root,self.base,required_committed=['report.md']);self.assertIn('DIRECTIVE_UNCOMMITTED',{i['code']for i in r['issues']});self.commit('finish process output');self.assertTrue(m.inspect(self.root,self.base,required_committed=['report.md'])['ok'])
 def test_duplicate_metadata_is_not_guessed(self):
  self.prereg();self.result(TEXT.replace("tier: T3","tier: T3\ntier: T1"))
  with self.assertRaisesRegex(ValueError,"duplicate frontmatter key"):m.inspect(self.root,self.base)
 def test_three_state_required(self):
  self.prereg();self.result(TEXT.replace('ESTABLISHED fixture identity','no outcome token'));self.assertIn('THREE_STATE',self.codes())
 def test_wrong_score(self):
  self.prereg();e=entry(True);e['brier_score']=.9;self.put(RESULT,TEXT);self.put(m.LEDGER,json.dumps({'entries':[e]}));self.commit('bad score');self.assertIn('FORECAST_INVALID',self.codes())
 def test_unrelated_null_result_ref(self):
  self.prereg();self.result();d=json.loads((self.root/m.LEDGER).read_text());d['entries'].append({'id':'unrelated-pending','result_ref':None});self.put(m.LEDGER,json.dumps(d));self.commit('unrelated pending');self.assertTrue(m.inspect(self.root,self.base)['ok'])
 def test_side_branch_prereg_is_not_result_ancestor(self):
  main=self.g('branch','--show-current');self.g('checkout','-qb','side-prereg');self.prereg();self.g('checkout',main);self.result();self.g('merge','-q','-s','ours','side-prereg','-m','merge unrelated prereg');self.assertIn('PREREG_ORDER',self.codes())
 def test_warning_is_not_semantic_verdict(self):
  self.prereg();self.result(TEXT+'\nNo claim that GU is falsified.\n');r=m.inspect(self.root,self.base);self.assertTrue(r['ok']);self.assertIn('WORDING_REVIEW',{i['code'] for i in r['issues']})
if __name__=='__main__':unittest.main()
