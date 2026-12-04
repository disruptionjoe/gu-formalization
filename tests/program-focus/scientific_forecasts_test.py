"""Scoring/missingness controls, not scientific evidence."""
import importlib.util,unittest,math
from pathlib import Path
p=Path(__file__).resolve().parents[2]/'scripts/scientific_forecasts.py';s=importlib.util.spec_from_file_location('f',p);f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
class Checks(unittest.TestCase):
 def test_exact(self):
  self.assertEqual(f.score(dict(zip(f.STATES,[1,0,0])),'ESTABLISHED'),0)
  self.assertEqual(f.score(dict(zip(f.STATES,[1,0,0])),'RULED OUT'),2)
 def test_missing_not_imputed(self):self.assertIsNone(f.score(None,'RULED OUT'))
 def test_uniform(self):self.assertAlmostEqual(f.score(dict.fromkeys(f.STATES,1/3),'UNDETERMINED'),2/3)
 def test_invalid_simplex(self):
  for values in [[.5,.2,.2],[math.nan,0,1],[-1,1,1],[True,0,0]]:
   with self.assertRaises(ValueError):f.score(dict(zip(f.STATES,values)),'ESTABLISHED')
 def test_unknown_outcome(self):
  with self.assertRaises(ValueError):f.score(dict.fromkeys(f.STATES,1/3),'survives')
 def test_undetermined_is_resolution_outcome(self):self.assertEqual(f.score(dict(zip(f.STATES,[0,0,1])),'UNDETERMINED'),0)
if __name__=='__main__':unittest.main()
