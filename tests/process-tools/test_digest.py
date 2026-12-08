import sys,unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'scripts'))
import digest
class DigestTest(unittest.TestCase):
 def test_remaining_verbatim(self):
  self.assertEqual(digest.remaining('# A\nx\n\n## What remains\nUNDETERMINED exact map\n\n## B\ny'),'## What remains\nUNDETERMINED exact map')
 def test_no_inferred_remainder(self):self.assertIsNone(digest.remaining('No headings.'))
 def test_mixed_rows_remain_literal(self):
  text='---\ntitle: fixture\nstatus: exploration\ndoc_type: structural-result\nactual_delta: UNDETERMINED physical map\nclass_covered: finite fixture\n---\n| Test | Result |\n|---|---|\n| X | ESTABLISHED algebra; UNDETERMINED physics |\n'
  with patch('digest.claims.source',return_value=text),patch('digest.claims.git',return_value='basis'):
   n=digest.note(ROOT,'basis','x.md',{'entries':[]},{'missing_objects':[]})
  self.assertEqual(n['actual_delta'],'UNDETERMINED physical map');self.assertEqual(len(n['three_state_rows_verbatim']),1);self.assertIn('UNDETERMINED physics',n['three_state_rows_verbatim'][0]);self.assertEqual(n['significance'],'[HUMAN/MODEL TO FILL — tool makes no judgment]')
 def test_status_disagreement_is_identity_based(self):
  import json
  row={'id':'id1','outcome':'UNDETERMINED','requirement_tags':[]};raw=json.dumps({'basis_commit':'old','source_files':{}})+'\n'+json.dumps(row)
  with patch('digest.claims.source',side_effect=[raw,'id1 ESTABLISHED']):c,d=digest.cards(ROOT,'basis')
  self.assertEqual(d['comparison_status'],'DISAGREEMENT')
if __name__=='__main__':unittest.main()
