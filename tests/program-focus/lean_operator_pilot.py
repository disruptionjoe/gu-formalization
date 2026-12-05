#!/usr/bin/env python3
"""Replay the pinned Lean operator pilot; serialize elaborations, audit axioms.
No external libraries, generated proof axioms, native GU matrix checks or upgrade.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse, hashlib, json, os, re, subprocess, tempfile, time
ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'Lean/GUFormalization/OperatorCertificate.lean'
OUT = ROOT / 'lab/process/lean-operator-pilot.json'
PREFIX = 'GUFormalization.OperatorCertificate.'
NAMES = ['power_contraction_unit', 'block_residual_bound', 'remainder_transfer',
         'sylvester_iterate', 'sylvester_bound', 'two_sided_power',
         'sylvester_exists_unique', 'sylvester_equation_iff',
         'original_sylvester_exists_unique', 'scalar_instance',
         'small_certificate', 'damping_window', 'resolvent_transfer',
         'threshold_countercontrol']
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
def run(file):
    t = time.perf_counter()
    p = subprocess.run(['lake', 'env', 'lean', '-j1', str(file)], cwd=ROOT,
                       text=True, capture_output=True, timeout=180,
                       env={**os.environ, 'LEAN_NUM_THREADS': '1'})
    return p, time.perf_counter()-t

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--verify', action='store_true')
    args = ap.parse_args()
    source = SOURCE.read_text()
    assert not re.search(r'\b(sorry|admit|native_decide)\b', source)
    assert 'import GUFormalization.OperatorCertificate' in (ROOT/'Lean/GUFormalization.lean').read_text()
    timings=[]; dependencies={}
    for _ in range(2):
        p,t=run(SOURCE); timings.append(t)
        assert p.returncode == 0, p.stdout+p.stderr
        assert 'warning:' not in p.stdout+p.stderr, p.stdout+p.stderr
        pairs=re.findall(r"'([^']+)' depends on axioms:\s*\[([^]]*)\]", p.stdout)
        dependencies={name.removeprefix(PREFIX): sorted(x.strip() for x in ax.split(',') if x.strip()) for name,ax in pairs}
        assert set(dependencies)==set(NAMES), dependencies
        assert all(set(ax)<=ALLOWED for ax in dependencies.values()), dependencies
    # Independent exact-rational check of the published conditional arithmetic.
    assert F(14938)/(1-F(3,100)) == 15400  # illustrative numerator only
    assert F(28899000000)*F(1,100000000000) == F(28899,100000)
    assert -F(91,100)-F(28899,100000) == -F(119899,100000)
    assert -F(9,10)+F(28899,100000) == -F(61101,100000)
    # Harness must reject an intentionally false theorem, not merely emit axioms.
    with tempfile.TemporaryDirectory(prefix='gu-lean-negative-') as d:
        bad=Path(d)/'Negative.lean'
        bad.write_text('import Mathlib.Tactic\nexample : (1 : ℚ) < 0 := by norm_num\n')
        p,t=run(bad)
        assert p.returncode != 0 and 'error:' in p.stdout+p.stderr, p.stdout+p.stderr
    mathlib=json.loads((ROOT/'lake-manifest.json').read_text())['packages'][0]['rev']
    result={'schema_version':1,'classification':'T3 proof infrastructure; no scientific counter credit',
            'status':'ESTABLISHED abstract proofs and small controls; native instantiation UNDETERMINED',
            'basis':'b0854d65cd40678e961d425792caaa1da2c924cf',
            'toolchain':(ROOT/'lean-toolchain').read_text().strip(), 'mathlib':mathlib,
            'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            'theorems':dependencies, 'exact_controls':'PASS', 'false_theorem_rejected':True,
            'elaboration_seconds':timings, 'timing_scope':'two fresh single-thread Lean processes; existing dependency cache warm',
            'full_native_matrix_certificate_checked':False,
            'external_numerics_libraries_installed_or_benchmarked':False,
            'coverage_limits':['No native matrix assembly or norm-enclosure import',
              'No PDE realization, unbounded-operator domain, physical norm or state selection',
              'Resolvent transfer is pointwise, not eigenvalue counting or evolution stability',
              'Scalar and rational controls do not verify the native 1920-dimensional numerator']}
    if args.verify:
        old=json.loads(OUT.read_text())
        for key in result:
            if key!='elaboration_seconds': assert old[key]==result[key], key
    else:
        OUT.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','theorems':len(NAMES),'seconds':timings,'axioms':sorted(ALLOWED),'negative_control':'rejected'}))
if __name__=='__main__': main()
