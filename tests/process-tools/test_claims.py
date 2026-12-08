import json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'scripts'))
import claims
class ClaimsTest(unittest.TestCase):
 def setUp(self):
  self.text=(ROOT/'tests/process-tools/claims-fixture.md').read_text();self.mapping=json.loads((ROOT/'scripts/claims-normalization.json').read_text())
 def test_literal_rows_and_mixed_rejection(self):
  m,c,e=claims.parse_note('fixture.md',self.text,'basis',self.mapping,[])
  self.assertEqual([x['outcome']for x in c],list(claims.STATES[::2])+['RULED OUT'])
  self.assertTrue(any('mixed'in x['reason']for x in e));self.assertEqual(c[1]['missing_object']['normalizations'][0]['tag'],'common-realization')
  self.assertEqual(claims.registry(c,self.mapping)[0]['result_count'],1)
 def test_duplicate_keys_fail(self):
  with self.assertRaises(ValueError):claims.metadata(self.text.replace('tier: T3','tier: T3\ntier: T1'))
 def test_no_frontmatter_fail(self):
  with self.assertRaises(ValueError):claims.metadata('plain note')
 def test_premises_type_fail(self):
  with self.assertRaises(ValueError):claims.metadata(self.text.replace('[docs/synthetic-owner.md]','oops'))
 def test_requirements_not_inferred(self):
  self.assertEqual(claims.tags('physical energy and boundary',{},self.mapping),[])
 def test_no_missing_object_guess(self):
  x=claims.missing('UNDETERMINED unexplained',{}, {},self.mapping,'UNDETERMINED');self.assertIsNone(x['text']);self.assertEqual(x['normalizations'],[])
if __name__=='__main__':unittest.main()
