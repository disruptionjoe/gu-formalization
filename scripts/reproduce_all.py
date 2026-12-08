#!/usr/bin/env python3
r"""reproduce_all.py — one-step reproducibility harness for the gu-formalization certificates.

This harness discovers Python certificate scripts within the selected roots,
runs each in a fresh subprocess with a timeout, and prints a
PASS/FAIL/TIMEOUT/ERROR summary. A green run means every discovered check in the
printed scope exited successfully. Each certificate's own claim ceiling still
applies: finite controls, stored-report replay, numerical evidence, and a full
proof are different forms of evidence. This runner does not run Lean or validate
source-to-physics bridges. Shared library modules (LIBRARY_MODULES below) are
engines imported by other certificates and are excluded from discovery.

The runner does not edit certificate sources. Subprocess behavior and optional
output files remain owned by each certificate.

USAGE
    python scripts/reproduce_all.py            # all certs: tests/ + paper/draft certs
    python scripts/reproduce_all.py --quick    # only tests/ (skips the slower paper certs)
    python scripts/reproduce_all.py --quick --tracked-only
                                            # local/scheduled sweep of committed certs only
    python scripts/reproduce_all.py --timeout 300   # per-cert timeout in seconds (default 180)
    python scripts/reproduce_all.py --list     # just list what would run, don't run it
    python scripts/reproduce_all.py -k krein   # only certs whose repo-relative path contains "krein"

EXIT CODE
    0  every discovered check in the printed scope exited successfully
    1  at least one certificate FAILED / TIMED OUT / ERRORED
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time

# Repo root = parent of the directory holding this script.
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Directory trees to sweep for certificates.
TESTS_DIR = os.path.join(REPO_ROOT, "tests")
# Paper/draft certificate roots (skipped under --quick). Only dirs that exist are used.
PAPER_CERT_DIRS = [
    os.path.join(REPO_ROOT, "papers", "drafts", "hardening-pass-2026-07-03"),
    os.path.join(REPO_ROOT, "papers", "drafts", "declared-content-extra-vector-obstruction"),
    os.path.join(REPO_ROOT, "papers", "drafts", "sigma-dark-energy-sign-nonselection"),
    os.path.join(REPO_ROOT, "papers", "drafts", "pati-salam-representation-channel-theorem"),
    os.path.join(REPO_ROOT, "papers", "drafts", "literal-observation-gamma-kernel-obstruction"),
    os.path.join(REPO_ROOT, "papers", "candidates"),
    # Added 2026-08-08 (register P-H9): general_krein_grading_sign.py lived under
    # papers/drafts/ but outside every declared root, so no harness swept it. It
    # runs green. The companion gate now discovers certificate-shaped files under
    # papers/ independently, so a future orphan fails loudly instead of silently.
    os.path.join(REPO_ROOT, "papers", "drafts", "structurally-forced-internally-undecidable"),
]

# Path fragments that mark a directory as non-certificate scratch/cache; never run these.
SKIP_DIR_FRAGMENTS = ("__pycache__", ".cache", ".pytest_cache", ".git", "research-cycles")

# Library modules: shared engines imported by other certificates (named seeds plus every
# tests module imported by >= 3 other tracked tests modules). They are NOT certificates —
# running them top-level executes none of their importers' checks — so counting them as
# passing certs inflates the sweep (audit A8: gen_sector_bridge.py, imported by >100 certs,
# was counted as a pass while its docstring anchors never executed). Excluded from
# discovery here; process_gates/certificate_shape_audit.py keeps this list honest against
# the programmatically detected import graph.
LIBRARY_MODULES = frozenset({
    "tests/ahat_genus_y14_i16.py",
    "tests/channel-swings/actual_sym2_c14_orbit_probe.py",
    "tests/channel-swings/b5_curved_coflip_green_transport_probe.py",
    "tests/channel-swings/b5_native_rs_bv_hessian_lift_probe.py",
    "tests/channel-swings/full20_dewitt_loop_transport_probe.py",
    "tests/channel-swings/k105_k155_carrier_weyl_action_bv_green_probe.py",
    "tests/channel-swings/k1061_k1060_four_mode_residual_witness.py",
    "tests/channel-swings/k1064_k1063_high_mode_robustness_tradeoff.py",
    "tests/channel-swings/k1211_pauli_channel_cp_tetrahedron.py",
    "tests/channel-swings/k149_sparse_differential_jet_api.py",
    "tests/channel-swings/k150_moving_selected_shiab_coordinate_adapter.py",
    "tests/channel-swings/k151_moving_distortion_pairing_adapter.py",
    "tests/channel-swings/k152_curved_metric_bridge_adapter.py",
    "tests/channel-swings/k153_null_fivefold_first_lower_adapter.py",
    "tests/channel-swings/k154_null_fivefold_second_lower_adapter.py",
    "tests/channel-swings/p77_real_index_twin.py",
    "tests/channel-swings/k77_exact_bank_api.py",
    "tests/channel-swings/nguyen_c1c2_real_form_probe.py",
    "tests/channel-swings/unified_source_datum_packet_v0_probe.py",
    "tests/channel-swings/uniformity_execution_probe.py",
    "tests/channel-swings/w177_ym_residual_and_mode_closure_probe.py",
    "tests/generation-sector/gen_sector_bridge.py",
    "tests/hessian-z3/criticality_torsion_lambda_epsilon.py",
    "tests/lib/exact_gimmel_derivatives.py",
    "tests/oq_rk1_cl95_explicit_rep.py",
    "tests/rs_bicomplex_gimmel_curvature_physical_nullplane.py",
    "tests/rs_clifford_projector_model.py",
    "tests/shiab_b5_krein_mirror_orbit_reduction.py",
    "tests/shiab_b5_native_packet_contract.py",
    "tests/shiab_b5_observer_symbol_multiplicity_matrix.py",
    "tests/shiab_family_basis.py",
})

# Statuses
PASS, FAIL, TIMEOUT, ERROR = "PASS", "FAIL", "TIMEOUT", "ERROR"


def repo_rel(path):
    """Return a repository-relative slash path."""
    return os.path.relpath(path, REPO_ROOT).replace("\\", "/")


def tracked_certificate_files(roots):
    """Return absolute tracked *.py files under roots according to Git."""
    pathspecs = [
        repo_rel(root).rstrip("/")
        for root in roots
        if os.path.isdir(root)
    ]
    if not pathspecs:
        return set()

    proc = subprocess.run(
        ["git", "ls-files", "-z", "--", *pathspecs],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or "git ls-files failed")

    tracked = set()
    for rel in proc.stdout.split("\0"):
        if not rel or not rel.endswith(".py") or os.path.basename(rel) == "__init__.py":
            continue
        parts = rel.replace("\\", "/").split("/")
        if any(part in SKIP_DIR_FRAGMENTS for part in parts):
            continue
        tracked.add(os.path.abspath(os.path.join(REPO_ROOT, *parts)))
    return tracked


def discover(roots, tracked_only=False):
    """Yield absolute paths of candidate certificate *.py files under the given roots, sorted."""
    found = []
    for root in roots:
        if not os.path.isdir(root):
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            # prune skip dirs in place so os.walk doesn't descend into them
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIR_FRAGMENTS]
            if any(frag in dirpath.replace("\\", "/").split("/") for frag in SKIP_DIR_FRAGMENTS):
                continue
            for fn in filenames:
                if fn.endswith(".py") and fn != "__init__.py":
                    found.append(os.path.join(dirpath, fn))

    if tracked_only:
        tracked = tracked_certificate_files(roots)
        found = [path for path in found if os.path.abspath(path) in tracked]

    # library modules are engines for other certs, not certs themselves — never count them
    found = [path for path in found if repo_rel(path) not in LIBRARY_MODULES]

    # de-dupe (roots can overlap) and sort for a stable, reviewable order
    return sorted(set(found))


def run_cert(path, timeout):
    """Run one certificate in a subprocess. Return (status, seconds, tail_of_output)."""
    start = time.monotonic()
    try:
        proc = subprocess.run(
            [sys.executable, path],
            cwd=os.path.dirname(path),  # certs may read sibling files by relative path
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return TIMEOUT, time.monotonic() - start, ""
    except Exception as exc:  # pragma: no cover - launcher failure, not a cert failure
        return ERROR, time.monotonic() - start, f"{type(exc).__name__}: {exc}"
    elapsed = time.monotonic() - start
    if proc.returncode == 0:
        return PASS, elapsed, ""
    tail = (proc.stderr or proc.stdout or "").strip().splitlines()
    return FAIL, elapsed, "\n".join(tail[-6:])


def filter_certificates(certs, pattern):
    """Return certs whose repository-relative slash path contains pattern."""
    if not pattern:
        return list(certs)
    return [cert for cert in certs if pattern in repo_rel(cert)]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Run every computational certificate and summarize.")
    ap.add_argument("--quick", action="store_true",
                    help="run only tests/ (skip the slower paper/draft certs)")
    ap.add_argument("--timeout", type=float, default=180.0,
                    help="per-certificate timeout in seconds (default 180)")
    ap.add_argument("--list", action="store_true", dest="list_only",
                    help="list the certificates that would run, then exit")
    ap.add_argument("--tracked-only", action="store_true",
                    help="discover only Git-tracked certificates; useful for local/scheduled "
                         "runs when untracked work-in-progress exists under tests/")
    ap.add_argument("-k", dest="filter", default=None,
                    help="only run certs whose repository-relative slash path contains this substring")
    ap.add_argument("--verified-manifest", help="Explicit safe verifier manifest; bypass legacy discovery")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--incremental", action="store_true")
    mode.add_argument("--fresh", action="store_true")
    mode.add_argument("--full", action="store_true", help="Freshly replay every declared safe verifier")
    ap.add_argument("--probe", action="append", help="Exact declared verifier ID")
    args = ap.parse_args(argv)
    if args.verified_manifest:
        if args.quick or args.tracked_only or args.filter or args.list_only:
            ap.error("verified mode does not use legacy discovery/filter/list options")
        import verified_probes
        forwarded = ["--root", REPO_ROOT, "--manifest", args.verified_manifest,
                     "--timeout", str(args.timeout)]
        for flag in ("incremental", "fresh", "full"):
            if getattr(args, flag): forwarded.append("--" + flag)
        for probe in args.probe or []: forwarded += ["--probe", probe]
        return verified_probes.main(forwarded)
    if args.incremental or args.fresh or args.full or args.probe:
        ap.error("verified-mode options require --verified-manifest")

    roots = [TESTS_DIR] if args.quick else [TESTS_DIR] + PAPER_CERT_DIRS
    certs = discover(roots, tracked_only=args.tracked_only)
    if args.filter:
        certs = filter_certificates(certs, args.filter)

    if not certs:
        print("No certificates discovered. (Are you in the repo? Looked under tests/ and papers/.)")
        return 1

    rel = lambda p: os.path.relpath(p, REPO_ROOT).replace("\\", "/")

    if args.list_only:
        for c in certs:
            print(rel(c))
        scope = "quick: tests/ only" if args.quick else "full: tests/ + paper certs"
        if args.tracked_only:
            scope += "; tracked only"
        print(f"\n{len(certs)} certificate(s) would run ({scope}).")
        return 0

    print("=" * 78)
    print(f"gu-formalization reproducibility harness  —  {len(certs)} certificate(s)")
    mode_label = "quick (tests/ only)" if args.quick else "full (tests/ + paper certs)"
    if args.tracked_only:
        mode_label += " tracked-only"
    print(f"mode: {mode_label}   timeout: {args.timeout:g}s/cert   python: {sys.version.split()[0]}")
    print("=" * 78)

    results = []  # (status, seconds, relpath, tail)
    t0 = time.monotonic()
    for i, c in enumerate(certs, 1):
        status, secs, tail = run_cert(c, args.timeout)
        results.append((status, secs, rel(c), tail))
        marker = {PASS: "ok  ", FAIL: "FAIL", TIMEOUT: "TIME", ERROR: "ERR "}[status]
        print(f"[{i:3d}/{len(certs)}] {marker} {secs:6.1f}s  {rel(c)}", flush=True)
        if status != PASS and tail:
            for line in tail.splitlines():
                print(f"            | {line}")
    total_secs = time.monotonic() - t0

    counts = {PASS: 0, FAIL: 0, TIMEOUT: 0, ERROR: 0}
    for status, *_ in results:
        counts[status] += 1

    print("=" * 78)
    print("SUMMARY")
    print(f"  PASS    : {counts[PASS]}")
    print(f"  FAIL    : {counts[FAIL]}")
    print(f"  TIMEOUT : {counts[TIMEOUT]}")
    print(f"  ERROR   : {counts[ERROR]}")
    print(f"  TOTAL   : {len(results)}   wall: {total_secs:.1f}s")

    bad = [(s, secs, rp) for (s, secs, rp, _) in results if s != PASS]
    if bad:
        print("-" * 78)
        print("NOT PASSING:")
        for s, secs, rp in bad:
            print(f"  {s:8s} {secs:6.1f}s  {rp}")

    # Surface the slowest few so a reviewer knows where the time went.
    slow = sorted(results, key=lambda r: r[1], reverse=True)[:5]
    print("-" * 78)
    print("SLOWEST:")
    for status, secs, rp, _ in slow:
        print(f"  {secs:6.1f}s  {rp}")
    print("=" * 78)
    verdict = "GREEN — all discovered checks in the printed scope exited successfully." if not bad else \
              f"RED — {len(bad)} certificate(s) did not pass (see above)."
    print(f"VERDICT: {verdict}")
    print("=" * 78)

    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())
