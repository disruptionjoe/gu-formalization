#!/usr/bin/env python3
"""B434: exact same-clock native metric source test; no solution/domain inference."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s
from d2_principal_order_probe import BASIS, ETA, PAIRS, mixed_native_symbol
from shiab_graded_derivation_probe import prod
from fractions import Fraction as F

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/d2-clock-metric-certificates.json'


def run():
    checks = []
    plants = []

    def ck(name, condition):
        assert condition, name
        checks.append(name)

    def plant(name, wrong, correct):
        assert wrong != correct, 'undetected: ' + name
        plants.append(name)

    y = s.diag(-1, 2, 3, 4)
    ell = s.Matrix([1, 0, 0, 0])
    a = s.diag(1, 1/s.sqrt(2), 1/s.sqrt(3), s.Rational(1, 2))
    ck('same-clock group fixes dt', ell.T*a == ell.T)
    ck('orientation-preserving orbit map', a.det().is_positive)
    ck('contragredient orbit sends eta to y', a.inv().T*ETA*a.inv() == y)
    ck('both points have rho one', -(ell.T*y.inv()*ell)[0] == -(ell.T*ETA.inv()*ell)[0] == 1)
    ck('orbit map is not a symmetry of the fixed basic eta', a.T*ETA*a != ETA)

    t = s.Symbol('t', real=True)
    profile = t**3*s.exp(-t**2)/6
    jets = [s.diff(profile, t, j).subs(t, 0) for j in range(4)]
    ck('actual analytic profile isolates third temporal jet', jets == [0, 0, 0, 1])
    low = s.symbols('a0:4')
    ck('arbitrary lower source coefficients drop out at t zero', sum(low[j]*jets[j] for j in range(4)) == low[3])
    plant('using t squared retains a lower source term', s.diff(t**2/2, t, 2).subs(t, 0), jets[2])

    xi = (1, 0, 0, 0)
    p_iso = s.diag(0, 1, 1, 1)
    witness, metric, *_ = mixed_native_symbol(p_iso, xi, y)
    section_iso, *_ = mixed_native_symbol(p_iso, xi, ETA)
    ck('fixed isotropic spatial source is nonzero off section', bool(witness))
    ck('same source is zero at section on same orbit', not section_iso)
    ck('source uses real native Clifford grade one', all(b.bit_count() == 1 for _, b in witness))
    test = {(1 << 8, 1 << 1): F(1)}
    paired = prod(test, witness, metric)
    pairing = paired.get(((1 << 14)-1, 0), F(0))
    ck('fixed allowed-real test pairs nontrivially', pairing != 0)
    ck('test gamma1 spatial square positive', metric[1] == 2)

    columns = []
    for p in BASIS:
        res, *_ = mixed_native_symbol(p, xi, y)
        sec, *_ = mixed_native_symbol(p, xi, ETA)
        columns.append(res)
        ck('section source zero for amplitude ' + str(PAIRS[len(columns)-1]), not sec)
    keys = sorted(set().union(*(set(c) for c in columns)))
    matrix = s.Matrix([[c.get(k, 0) for c in columns] for k in keys])
    spatial = [j for j, (a0, b0) in enumerate(PAIRS) if a0 > 0]
    gauge = [j for j, (a0, b0) in enumerate(PAIRS) if a0 == 0]
    ck('off-section source rank six', matrix.rank() == 6)
    ck('four pure-time gauge columns vanish', matrix[:, gauge] == s.zeros(len(keys), 4))
    ck('all six spatial metric amplitudes independent', matrix[:, spatial].rank() == 6)
    rows = list(matrix[:, spatial].T.rref()[1])
    minor = matrix.extract(rows, spatial)
    ck('explicit six by six minor nonzero', minor.det() != 0)
    iso_vector = s.Matrix([1 if pair in [(1, 1), (2, 2), (3, 3)] else 0 for pair in PAIRS])
    ck('direct isotropic source equals matrix image', matrix*iso_vector == s.Matrix([witness.get(k, 0) for k in keys]))
    scaled, *_ = mixed_native_symbol(p_iso, (2, 0, 0, 0), y)
    ck('actual source is cubic in the base covector', scaled == {k: 8*v for k, v in witness.items()})
    _, metric, _, th, curvature = mixed_native_symbol(p_iso, xi, y)
    left, right = prod(th, curvature, metric), prod(curvature, th, metric)
    ck('curvature commutator vanishes but Euler anticommutator does not', left == right and bool(left))
    plant('wrong commutator substitutes zero source', {}, witness)
    plant('section sampling misses actual source', section_iso, witness)
    plant('all metric amplitudes are clock-source compatible', 10, 10-matrix.rank())

    dependencies = [
        'tests/program-focus/d2_principal_order_probe.py',
        'tests/program-focus/shiab_graded_derivation_probe.py',
        'tests/program-focus/wedge_shiab_action_recheck_probe.py',
        'explorations/conditional-build/d2-principal-order-2026-12-13.md',
        'explorations/conditional-build/d2-clock-mode-2026-12-20.md',
        'explorations/conditional-build/d2-clock-analytic-2026-12-20.md',
        'lab/process/d2-clock-metric-preregistration-2026-12-20.json',
    ]
    return {
        'status': 'PASS', 'checks': len(checks), 'check_names': checks,
        'planted_failures': plants, 'profile': str(profile), 'jets': list(map(str, jets)),
        'points': {'section': list(map(int, ETA.diagonal())), 'off_section': list(map(int, y.diagonal())), 'rho': 1},
        'orbit_matrix': [[str(z) for z in a.row(i)] for i in range(4)],
        'amplitude_order': PAIRS, 'source_keys': keys,
        'source_matrix': [[str(z) for z in matrix.row(i)] for i in range(matrix.rows)],
        'source_rank': matrix.rank(), 'kernel_amplitudes': [PAIRS[j] for j in gauge],
        'spatial_minor_rows': rows, 'spatial_minor': [[str(z) for z in minor.row(i)] for i in range(6)],
        'spatial_minor_determinant': str(minor.det()),
        'isotropic_witness': [[a0, b0, str(c)] for (a0, b0), c in sorted(witness.items())],
        'allowed_test': {'form_index': 8, 'Clifford_index': 1, 'normalized_trace_pairing': str(pairing)},
        'normalization': 'Native Euler 13-form source, common nonzero adapted volume factor omitted; same producer as principal-order owner.',
        'limits': ['Top-jet kernel is not a full lower-source or coupled-solution classification.',
                   'Fixed basic eta is not transformed in this test; this is not a failure of simultaneous diffeomorphism covariance.',
                   'Source real, existing clock solutions imaginary; even ignoring that distinction source fails G0 invariance.',
                   'No physical gauge quotient, integrated metric Hessian rank, exterior or SOURCE inference.'],
        'probe_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'dependencies': {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in dependencies},
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = run()
    serialized = json.dumps(result, indent=2) + '\n'
    if args.write:
        OUT.write_text(serialized)
    else:
        assert json.loads(OUT.read_text()) == json.loads(serialized), 'certificate mismatch'
    print('PASS', result['checks'], 'exact controls; rank', result['source_rank'], 'pairing', result['allowed_test']['normalized_trace_pairing'])
