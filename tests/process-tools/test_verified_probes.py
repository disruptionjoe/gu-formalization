"""Cache acceptance uses tiny isolated verify-only fixtures, never native heavy jobs."""
import importlib.util,json,tempfile,unittest
from pathlib import Path
SPEC=importlib.util.spec_from_file_location('verified_probes',Path(__file__).resolve().parents[2]/'scripts/verified_probes.py');m=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(m)
PROBE='''from pathlib import Path
import sys
r=Path(__file__).resolve().parents[1]
assert sys.argv[1:]==['--verify']
p=r/'_local/calls';p.write_text(str(int(p.read_text())+1) if p.exists() else '1')
assert (r/'input.txt').read_bytes()==(r/'certificate.txt').read_bytes()
'''
class CacheTest(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);(self.root/'scripts').mkdir();(self.root/'_local').mkdir();(self.root/'scripts/probe.py').write_text(PROBE);(self.root/'input.txt').write_text('A');(self.root/'certificate.txt').write_text('A');self.manifest=self.root/'scripts/manifest.json';self.spec={'id':'fixture','script':'scripts/probe.py','args':['--verify'],'cwd':'.','inputs':['scripts/probe.py','input.txt'],'certificates':['certificate.txt'],'packages':[],'toolchain_inputs':[],'read_only':True,'dependencies_complete':True};self.save()
 def tearDown(self):self.tmp.cleanup()
 def save(self):self.manifest.write_text(json.dumps({'schema_version':1,'probes':[self.spec]}))
 def runprobe(self,**kw):return m.run(self.root,self.manifest,**kw)
 def calls(self):return int((self.root/'_local/calls').read_text())
 def test_twice_hit_then_fresh(self):
  a=self.runprobe();b=self.runprobe();self.assertEqual(a['fresh_count'],1);self.assertEqual(b['cache_hit_count'],1);self.assertEqual(self.calls(),1);c=self.runprobe(fresh=True);self.assertEqual(c['fresh_count'],1);self.assertEqual(self.calls(),2)
 def test_dependency_change_and_certificate_corruption(self):
  self.runprobe();(self.root/'input.txt').write_text('B');r=self.runprobe();self.assertFalse(r['ok']);self.assertEqual(r['results'][0]['status'],'FAIL');self.assertEqual(self.calls(),2);self.assertFalse(self.runprobe()['ok']);self.assertEqual(self.calls(),3);(self.root/'certificate.txt').write_text('B');self.assertTrue(self.runprobe()['ok']);self.assertEqual(self.calls(),4)
 def test_unknown_probe_not_executed(self):
  with self.assertRaisesRegex(ValueError,'UNSUPPORTED'):self.runprobe(ids=['unknown'])
  self.assertFalse((self.root/'_local/calls').exists())
 def test_unknown_dependency_or_unsafe_argv_not_executed(self):
  self.spec['dependencies_complete']=False;self.save()
  with self.assertRaisesRegex(ValueError,'UNCACHEABLE'):self.runprobe()
  self.spec['dependencies_complete']=True;self.spec['args']=[];self.save()
  with self.assertRaisesRegex(ValueError,'argv'):self.runprobe()
 def test_mutation_is_rejected_not_cached(self):
  (self.root/'scripts/probe.py').write_text(PROBE+"(r/'input.txt').write_text('mutated')\n")
  r=self.runprobe();self.assertEqual(r['results'][0]['status'],'MUTATED_INPUT');self.assertFalse(r['ok'])
 def test_symlink_escape(self):
  (self.root/'escape').symlink_to('/etc/passwd');self.spec['inputs'].append('escape');self.save()
  with self.assertRaisesRegex(ValueError,'escape'):self.runprobe()
 def test_repeated_fresh_status_change_is_reported(self):
  (self.root/'scripts/probe.py').write_text(PROBE+"assert int((r/'_local/calls').read_text()) % 2 == 1\n")
  first=self.runprobe(fresh=True);second=self.runprobe(fresh=True)
  self.assertTrue(first['ok']);self.assertFalse(second['ok']);self.assertTrue(second['results'][0]['inconsistent_observed_statuses'])
 def test_manifest_change_invalidates(self):
  self.runprobe();self.manifest.write_text(self.manifest.read_text()+'\n');self.assertEqual(self.runprobe()['fresh_count'],1);self.assertEqual(self.calls(),2)
if __name__=='__main__':unittest.main()
