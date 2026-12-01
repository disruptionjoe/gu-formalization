"""Reader safety: preserve source uncertainty, exact scope and live provenance."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('rule_layer_view', ROOT / 'scripts/rule_layer_view.py')
view = importlib.util.module_from_spec(spec)
spec.loader.exec_module(view)


class RuleLayerViewTest(unittest.TestCase):
    def test_json_pointer(self):
        self.assertEqual(view.pointer({'a/b': [{'~key': 7}]}, '/a~1b/0/~0key'), 7)
        with self.assertRaises(KeyError):
            view.pointer({}, '/missing')

    def test_explicit_unknown_has_priority(self):
        for suffix in ('', '/0'):
            status, state, _ = view.classify('No selected map', '/three_state/NOT_MODELED_UNDETERMINED'+suffix, 'accepted_internal_T1', 'owned result')
            self.assertEqual(status, 'OPEN')
            self.assertEqual(state, 'NOT MODELED / UNDETERMINED')

    def test_pending_never_promotes(self):
        for acceptance in ('synthesis_proposal', 'pending_T1', 'provisional', 'withdrawn', 'draft', 'unreviewed'):
            self.assertEqual(view.classify('ESTABLISHED', '/three_state/ESTABLISHED', acceptance, 'owned result')[0], 'CANDIDATE')

    def test_mixed_and_source_attribution(self):
        self.assertEqual(view.classify('ESTABLISHED: finite control. UNDETERMINED: physical rule.', '/result', 'accepted_internal_T1', 'owned result')[0], 'MIXED — read scope')
        self.assertEqual(view.classify('source says X', 'claim:SC-GEO-03', None, 'source assertion')[1], 'ESTABLISHED attribution only')

    def test_safe_references(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for path in ('../outside', '/tmp/outside'):
                with self.assertRaises(ValueError): view.safe_path(root, path)
            (root / 'link').symlink_to('/tmp')
            with self.assertRaises(ValueError): view.safe_path(root, 'link/outside')

    def test_source_mutation_updates_hash_and_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); p = root / 'result.json'
            p.write_text(json.dumps({'status': 'accepted_internal_T1', 'result': 'ESTABLISHED: control'}))
            first = view.Sources(root).excerpt('result.json', '/result', 'owned result')
            p.write_text(json.dumps({'status': 'pending', 'result': 'UNDETERMINED: correction'}))
            second = view.Sources(root).excerpt('result.json', '/result', 'owned result')
            self.assertNotEqual(first['sha256'], second['sha256'])
            self.assertEqual(second['statement'], 'UNDETERMINED: correction')
            self.assertEqual(second['status'], 'CANDIDATE')

    def test_live_catalog_and_user_corrections(self):
        data = view.build(ROOT)
        self.assertEqual(data['warnings'], [])
        rows = {r['id']: r for r in data['rows']}
        self.assertEqual(rows['L5.7']['status'], 'OPEN')
        self.assertEqual(rows['L7.1']['status'], 'OPEN')
        self.assertIn('Record-kernel preservation', rows['L5.5']['query'])
        self.assertIn('not bits', rows['L5.6']['query_note'])
        self.assertIn('local and joint', rows['L4.3']['query'].lower())
        self.assertIn('changed lower completion', rows['L3.2']['query'])
        self.assertEqual(rows['L2.1']['evidence_flag'], 'UNVERIFIED')
        self.assertEqual(rows['L2.1']['status'], 'OPEN')
        self.assertTrue(all(r['type'] in {'theorem','owned result','pattern','hypothesis','comparator','interpretation'} for r in data['rows']))
        self.assertEqual(view.outputs(data), view.outputs(view.build(ROOT)))
        rendered = view.render(data)
        self.assertIn('Status badges describe the cited statements', rendered)
        data['notice'] = '<script>alert(1)</script>'
        self.assertIn('&lt;script&gt;', view.render(data))

    def test_missing_evidence_not_silently_owned(self):
        catalog = [view.query('L0.1', 'Missing', [('missing-owner.json', '/result')])]
        data = view.build(ROOT, catalog)
        self.assertEqual(data['rows'][0]['status'], 'UNVERIFIED')
        self.assertEqual(len(data['warnings']), 1)


if __name__ == '__main__':
    unittest.main()
