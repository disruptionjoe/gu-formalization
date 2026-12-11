import copy,json,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'scripts'))
import claims,digest
class SignatureContextTest(unittest.TestCase):
 def test_literal_matches_and_no_signature_inference(self):
  for x in ['K77','selected-k77-family.md','K77B2']:self.assertEqual(len(claims.signature_context(x)),3)
  for x in ['K95','K770','Cl(7,7)','unknown']:self.assertEqual(claims.signature_context(x),[])
 def test_query_adds_context_without_changing_rows(self):
  rows=[{'outcome':'UNDETERMINED','statement':'K77 current UNDETERMINED','class_covered':'local only'}];saved=copy.deepcopy(rows)
  h={'notice':'generated','generator':'old','basis_commit':'old-basis','coverage':{}}
  with patch('claims.load',return_value=(h,rows)):r=claims.query(ROOT,'undetermined')
  self.assertEqual(rows,saved);self.assertEqual(r['matches'],saved);self.assertEqual(len(r['header']['context_refs']),3);self.assertEqual(r['header']['basis_commit'],'old-basis')
 def test_digest_quotes_unchanged_and_notice_rendered(self):
  text='---\ntitle: fixture\nstatus: exploration\ndoc_type: structural-result\nactual_delta: UNDETERMINED K77 current\nclass_covered: finite fixture\n---\n| Test | Result |\n|---|---|\n| K77 current | UNDETERMINED physical map |\n'
  with patch('digest.claims.source',return_value=text),patch('digest.claims.git',return_value='basis'):
   n=digest.note(ROOT,'basis','x.md',{'entries':[]},{'missing_objects':[]})
  self.assertEqual(n['actual_delta'],'UNDETERMINED K77 current');self.assertEqual(n['three_state_rows_verbatim'],['| K77 current | UNDETERMINED physical map |']);self.assertEqual(len(n['context_refs']),3)
  d={'header':{'basis_commit':'basis'},'commits':[],'results':[n],'parse_errors':[]}
  self.assertIn('SC-SIG-04',digest.markdown(d));self.assertIn(n['three_state_rows_verbatim'][0],digest.markdown(d))
 def test_state_card_keeps_status_and_context(self):
  row={'id':'id1','outcome':'UNDETERMINED','statement':'K77 current','requirement_tags':['ii'],'class_covered':'local','source_file':'x.md','commit_hash':'old','next_test':'boundary'}
  raw=json.dumps({'basis_commit':'old','source_files':{}})+'\n'+json.dumps(row)
  with patch('digest.claims.source',side_effect=[raw,'id1 UNDETERMINED']):c,drift=digest.cards(ROOT,'basis')
  r=c['cards'][1]['states']['UNDETERMINED'][0];self.assertEqual(len(r['context_refs']),3);self.assertEqual(r['statement'],row['statement'])
  with tempfile.TemporaryDirectory()as tmp:
   root=Path(tmp);(root/'lab/process').mkdir(parents=True)
   d={'header':{'basis_commit':'basis'},'commits':[],'results':[],'parse_errors':[]};digest.write(root,d,c,drift)
   self.assertIn('SC-SIG-04',(root/'lab/process/requirement-state-cards.md').read_text())
 def test_requirement_summary_notice(self):
  row={'id':'id1','outcome':'UNDETERMINED','statement':'K77 current','requirement_tags':['ii'],'class_covered':'local','source_file':'x.md','commit_hash':'old','missing_object':{'normalizations':[]}}
  h={'generator':'fixture','basis_commit':'basis','coverage':{'parsed':1,'candidate_files':1,'unattempted':[]}}
  with tempfile.TemporaryDirectory()as tmp:
   root=Path(tmp);claims.write_views(root,h,[row],[],{'missing_objects':[]})
   self.assertIn('SC-SIG-04',(root/'lab/process/requirement-claims-ii.md').read_text())
   self.assertEqual(json.loads((root/'lab/process/claims.jsonl').read_text().splitlines()[1]),row)
 def test_all_context_targets_exist(self):
  for x in claims.SIGNATURE_CONTEXT_REFS:
   p=ROOT/x['file'];self.assertTrue(p.exists());self.assertIn(x['locator'],p.read_text())
if __name__=='__main__':unittest.main()
