"""Process acceptance only: projections/labels cannot select or promote science."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
import yaml
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import research_context as context
import claims
spec=importlib.util.spec_from_file_location('routing',ROOT/'process_gates/source_native_comparator_routing_audit.py')
routing=importlib.util.module_from_spec(spec);spec.loader.exec_module(routing)
class EfficiencyTest(unittest.TestCase):
 def setUp(self):
  self.map=json.loads((ROOT/'scripts/claims-normalization.json').read_text())
 def test_explicit_labeled_missing_object_only(self):
  for s in ['UNDETERMINED; missing object: a native causal write map', '**UNDETERMINED**. **Missing input:** a boundary trace law']:
   r=claims.missing(s,{}, {},self.map,'UNDETERMINED')
   self.assertIsNotNone(r['text']);self.assertIn(r['text'],s);self.assertIn('labeled',r['extraction'])
  self.assertIsNone(claims.missing('UNDETERMINED because positivity is unknown',{}, {},self.map,'UNDETERMINED')['text'])
  self.assertIsNone(claims.missing('ESTABLISHED missing object: none',{}, {},self.map,'ESTABLISHED'))
 def test_missing_column_and_invalid_metadata(self):
  self.assertEqual(claims.missing('UNDETERMINED',{}, {'missing input':'owned term uncomputed'},self.map,'UNDETERMINED')['text'],'owned term uncomputed')
  self.assertIsNone(claims.missing('UNDETERMINED',{'missing_object':17},{},self.map,'UNDETERMINED')['text'])
 def test_no_unrelated_paragraph_or_outcome_change(self):
  text=(ROOT/'tests/process-tools/claims-fixture.md').read_text()
  a=claims.parse_note('f.md',text,'same',self.map,[])[1]
  b=claims.parse_note('f.md',text+'\nMissing object: attacker chosen rule\n','same',self.map,[])[1]
  for rows in (a,b):
   for row in rows:row.pop("source_sha256",None)
  self.assertEqual(a,b)
 def test_scoped_task_excerpts_and_visible_unknown(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/'docs').mkdir();p=root/'docs/task.md'
   p.write_text('---\ntitle: Test\nstatus: process\n---\n# Test\nNo construction.\n')
   view=context.task_projection(root,'docs/task.md');self.assertEqual(len(view['expansion_required']),2)
   p.write_text(p.read_text()+'\n```gu-typed-objects\naction_owner: fixture only\n```\n\n**Plain-English closeout:** Do not start work.\n')
   view=context.task_projection(root,'docs/task.md');self.assertFalse(view['expansion_required']);self.assertIn('fixture only',view['typed_objects'][0]);self.assertIn('Do not start',view['continuation_excerpts'][0])
   with self.assertRaises(ValueError):context.task_projection(root,'../outside.md')
 def test_opening_separates_full_and_expansion(self):
  state={'purpose':'test','current_question':'test','next_condition':'test','current_result':{},'program_focus':{'run_selection':['unchanged'],'forbidden':['must expand']}}
  full=context.render_context(state,'');opening=context.render_context(state,'',opening=True)
  self.assertIn('program_focus:',full);self.assertIn('authority_and_task_scope:',opening);self.assertIn('Previous decision revision not supplied',opening);self.assertNotIn('program_focus:\n',opening)
  self.assertIn('--full',opening);self.assertIn('program_focus.forbidden',opening)
 def test_explicit_registration_not_auto_classification(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/'lab/process').mkdir(parents=True);p=root/'lab/process/x.md';p.write_text('---\ndoc_type: assessment\n---\ntext')
   self.assertEqual(routing.explicit_artifacts([{'path':'lab/process/x.md'}],root),{'lab/process/x.md'})
   for rel in ['../escape.md','/escape.md','lab/sources/x.md','lab/process/missing.md']:
    with self.assertRaises(ValueError):routing.explicit_artifacts([{'path':rel}],root)
   p.write_text('---\ndoc_type: index\n---\ntext')
   if 'index' in routing.NON_ARTIFACT_DOC_TYPES:
    with self.assertRaises(ValueError):routing.explicit_artifacts([{'path':'lab/process/x.md'}],root)
 def test_authority_and_version_echo(self):
  brief=(ROOT/'lab/process/subagent-brief.md').read_text()
  self.assertIn('brief_version: 1.4',brief);self.assertIn('echo `brief_version: 1.4`',brief)
  self.assertIn('cannot grant authority or',brief);self.assertIn('applicable ratified',brief)
if __name__=='__main__':unittest.main()
