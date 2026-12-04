---
title: Curved FLRW slices do not supply a different constant-scalar vacuum
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: BET-COSMOLOGY
tier: T2
expected_delta: Resolve the declared blind-spot test at the owned scope, without selecting
  missing physics.
actual_delta: ESTABLISHED curved-FLRW constraint propagation and constant-F classification
  in the same leading action; curved de Sitter slicings are not new local vacua.
class_covered: "Owned positive-reference leading action, homogeneous isotropic metrics\
  \ with constant spatial curvature k=0,+1,-1; a,b,c>0, D=4bc-a\xB2>0, F>0."
premises:
- lab/process/blind-spot-packet.json
- explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md
- explorations/conditional-build/action-transgression-2026-12-03.md
- explorations/conditional-build/oa2-detectability-2026-12-04.md
source_bridge:
  status: conditional
  reason: GU* K95 repository constructions and explicitly declared reduced metric/action
    controls; no source-selected state, current, boundary or detector.
kill_condition: Only the declared class and typed map are tested; a missing common
  background or observable map is UNDETERMINED.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Counters/evidence only; no scientific cells, SOURCE, grades,
  choice budget or priority change.
---

# Curved FLRW slices do not supply a different constant-scalar vacuum

program_target: BET-COSMOLOGY
tier: T2
expected_delta: Resolve the declared blind-spot test at the owned scope, without selecting missing physics.
actual_delta: ESTABLISHED curved-FLRW constraint propagation and constant-F classification in the same leading action; curved de Sitter slicings are not new local vacua.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). External gravity, inflation and quantum-state constructions are typed comparators; no SOURCE identification. Observer premise: named coefficient maps are not physical detectors; no autonomous all-mode positive view is assumed. Property layer: declared reduced metric/action or coefficient carrier, with missing bridges explicit.

```gu-typed-objects
result: Curved FLRW slices do not supply a different constant-scalar vacuum
carrier: declared reduced metric and separate ambient coefficient carriers LAYER=observed BRIDGE=conditional-leading-reduction-only CHIRALITY=N/A
pairing: real metric contraction or action variation, not quantum positive pairing ON=declared_metric_or_forms
real_structure: real Lorentzian metric and primary-minus connection reality where owned
grading: differential degree and perturbation order, no particle grading
action_owner: repository-construction -- held own-wedge and conditional reduced action
target: declared comparison and metric functional MAP-TYPE=contraction
```

Preregistered f5b34a2ec/6013c9996 before new computation. [Packet](../../lab/process/blind-spot-packet.json), [forecast ledger](../../lab/process/scientific-forecasts.json), [exact probe](../../tests/program-focus/blind_spot_probe.py), [certificate](../../lab/process/blind-spot-certificates.json). No source verdict, ledger/pillar grade, physical choice or priority change.

## Due LC and new domain

Counter267 is due LC. COSMOLOGY and MASS-GAP both have7/24 remaining; choose COSMOLOGY's distinct spatial-curvature domain. Reuse the exact flat-FLRW owner [nonlinear roll](bet-cosmology-nonlinear-roll-2026-11-28.md) and [clock constraint](bet-cosmology-clock-constraint-2026-12-03.md). No new action, moment fit or guessed variant. This is a curvature-domain extension; no new credit for the already-owned scalaron growth sign.

The full leading action is −aR+alpha Ric²+(5alpha/2)R²+c. Every FLRW metric has C=0, so the Bach row vanishes; the constant Euler term is a local boundary variation. Thus its full local rows reduce to f(R)=bR²−aR+c, b=17alpha/6, also for nonflat spatial slices. This extends the symmetry class, not the validity order of the leading reduction. Write q=k/a_s², F=2bR−a, w=Fdot, mu²=a/(6b), F*=D/a, U=(F+a)²/(4b)−c, all in Jordan proper time.

    Hdot=(F+a)/(12b)−2H²−q,
    Fdot=w,
    wdot=mu²(F−F*)−3Hw,
    qdot=−2Hq,
    C=3F(H²+q)−U/2+3Hw=0.

Direct differentiation gives **Cdot=−4HC**, so the full00 constraint propagates. The scalar trace equation is unchanged. If F is constant, w=0 and the trace row forces F=F*. The constraint becomes H²+q=H*², H*²=c/(6a), and Hdot=q. Consequently the expanding branches are:

| k | H(t) | q(t) | Local geometry |
|---|---|---|---|
| 0 | H* | 0 | flat slicing of de Sitter |
| +1 | H*tanh(H*(t−t0)) | H*²sech²(H*(t−t0)) | closed slicing, expanding side of bounce |
| −1 | H*coth(H*(t−t0)) | −H*²csch²(H*(t−t0)) | open slicing |

Time translations and contracting pieces are also solutions, not additional scalar potential extrema. These are the same local constant-curvature geometry; their global spatial topology/patch and endpoint conditions may differ. No global equivalence or quantum vacuum equivalence is asserted.

An Einstein-static constant-a candidate would require H=w=0 and q=(F*+a)/(12b). Its constraint residual is F_* c/(2a)>0; it is not a vacuum solution in this positive-reference class. This is a finite coefficient/domain check, not a theorem excluding static spacetimes with matter, other signs or other geometry. The scalar perturbation equation around any constant-F branch is deltaFddot+3H(t)deltaFdot−mu²deltaF=0. The change of FLRW slicing does not change its covariant mass sign. No global stability classification is inferred merely from this sign.

## Verification and disposition

16 exact symbolic checks: curvature reconstruction, trace-source identity, constraint propagation, unique constantF row, constraint reduction, static residual and the three chart identities. Reproduce `python3 tests/program-focus/blind_spot_probe.py lc --verify`. Algebraic propagation is general on the declared FLRW domain; no nonlinear global existence theorem, new stationary14D branch or empirical cosmology claim. One internal specialist review is recorded in [review](../../lab/process/hostile-reviews/blind-spot-packet-2026-12-04.md).

Forecast E/R/U=.80/.05/.15; actualE, Brier .065, named attempt1. COSMOLOGY17→18/24; counter267→268; packet waves remain0/3. Other bets and scientific matrix cells unchanged. The new domain can inform the later vacuum inventory without re-counting this LC calculation as a new B-lane proof.
