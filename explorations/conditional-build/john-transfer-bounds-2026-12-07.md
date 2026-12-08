---
title: Native insertion bounds and full harmonic Duhamel control
status: exploration
doc_type: structural-result
created: '2026-12-07'
program_target: LB-CLASS
tier: T2
expected_delta: Test the preregistered full finite-time transfer statement without truncation or physical
  adoption.
actual_delta: ESTABLISHED explicit computational operator and insertion bounds for the full phase evolution;
  a numerical amplitude-to-profile radius remains UNDETERMINED.
class_covered: K95 frozen printed nonlinear John connection prescribed into the full completed fermion
  coefficient operator; single-phase Bloch/Wiener class.
premises:
- lab/process/work-packets/john-transfer-2026-12-07.md
- explorations/conditional-build/john-nonlinear-family-2026-12-03.md
- explorations/conditional-build/john-finite-coupling-2026-12-05.md
- explorations/conditional-build/john-transfer-domain-2026-12-07.md
source_bridge:
  status: conditional
  reason: Repository constructions; no common coupled source action, physical adjoint/state, boundary
    or calibrated detector.
kill_condition: No physical route killed; a failed bound is UNDETERMINED. Only the declared computational
  statement is tested.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Native insertion bounds and full harmonic Duhamel control

program_target: LB-CLASS
tier: T2
expected_delta: Full finite-time transfer on the declared class.
actual_delta: ESTABLISHED explicit computational operator and insertion bounds for the full phase evolution; a numerical amplitude-to-profile radius remains UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). SOURCE adjudication separate. No physical state, norm, boundary law or action is adopted.

## Scope and fixed problem

Continue after due LC, counter288. Use [stage1](john-transfer-domain-2026-12-07.md), its exact phase family, X,D and norm*. No new physical norm or state restriction. This stage evaluates native constants and proves a usable full-evolution bound, not another harmonic-existence census.

```gu-typed-objects
result: john-transfer-bounds
carrier: full E1920 coefficient Wiener profiles LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: computational l1 projector norm ON=phase_profiles
real_structure: real connection, complex fermions; no physical adjoint
grading: harmonic and amplitude order
action_owner: repository-construction -- same prescribed frozen connection/completed fermion grammar
target: native bounded perturbation estimate MAP-TYPE=intertwiner
```

`observer_readout_premise`: computational coefficient task, no physical detector. `property_layer`: restricted ambient histories.

## 1. Sparse native bounds

Every faithful Clifford blade is a monomial spin matrix with absolute entry product sqrt(product |s_i|). Summing its coefficients by block column gives a rigorous matrix1-norm upper bound without forming a dense1920 matrix. Exact rational/algebraic ceilings give

    ||P||_1<=40, ||A||_1<=73,
    |w|_1<=|w|_*<=(23/3)|w|_1,
    ||A||_*<= (23/3)73 <560=:K.

No lower term is dropped. The projector-equivalence estimate uses sqrt37>6. The eight native profile-basis insertions have matrix1-norm bounds

    b=(11,87,34,263,11,302,87,41).

For exact profile coordinates c_e,j(theta), this gives

    v(epsilon):=||V_e||_(Wiener,*)
       <= (23/3) sum_j b_j ||c_e,j||_Wiener.          (1)

These are conservative upper bounds, not spectral radii, physical strengths or selected energy weights. Analyticity gives v(epsilon)=O(|epsilon|), but the existing periodic-family proof has no numerical constant/radius. Formula(1) therefore gives a conditional numeric certificate endpoint, not an evaluated physical coupling window.

## 2. Full evolution bound, no harmonic truncation

Let U_e(t) be the exact evolution from stage1. Its unperturbed transport is isometric, so the bounded-perturbation series gives ||U_e(t)||<=exp((K+v)t), t>=0. Let U_free,omega retain the same phase frequency omega and A but set V=0; its norm is at most exp(Kt). Duhamel yields, for every u_in∈X,

    ||U_e(t)u_in−U_free,omega(t)u_in||_X
       <= exp(Kt)[exp(vt)−1] ||u_in||_X.             (2)

This compares generators with the SAME transport coefficient. Comparing different omega on all X data would introduce an unbounded derivative; that invalid shortcut is avoided. Constant-mode input makes the free solution exp(At)u_in independent of omega, which is used only in stage3.

The estimate controls all harmonics at once and includes every nonlinear connection coefficient through v. It is not an error bound relative to A+epsilon²G2. The old formal order3/order4 residual formulas and G2 damping remain separate.

## 3. Explicit sufficient smallness test

Let gamma be a certified positive lower bound on a free eigenvalue real part; K>=gamma. For T>0 set d=exp(−KT)(exp(gamma T)−1), so0<d<1. If

    v <= d/(4T),                                    (3)

then vT<=1/4 and exp(vT)−1<=2vT; the error in(2) is at most(exp(gamma T)−1)/2. This is a sufficient condition, not an optimal coupling bound.

An exact illustrative certificate uses T=1/100, gamma=3/5 and v<=1/2000. A rational64-term Taylor sum plus geometric tail proves exp(28/5)<271. Also exp(1/200000)−1<=1/199999. Hence the error is <271/199999, while free amplification is >=1+3/500. Their difference exceeds251/250. These are dimensionless computational units. **The condition v<=1/2000 has not been converted to a numerical epsilon interval.** It constrains the actual profile insertion, not a free fitted parameter.

## Verification and limits

[Exact probe](../../tests/program-focus/john_transfer_probe.py), [certificate](../../lab/process/john-transfer-certificates.json), [review](../../lab/process/hostile-reviews/john-transfer-2026-12-07.md). Native square/inverse, full lower harmonics, blade-norm bounds and rational exponential controls are checked. A point-resolvent negative control has a growing eigenvalue, preventing its reuse as a stability test. The proof of the infinite-dimensional Duhamel estimate is analytic, not claimed Lean-formalized.

ESTABLISHED conditional finite-time bounds; explicit epsilon radius, sharpness, physical state/current and all-time spectral transfer remain UNDETERMINED. Forecast .70/.10/.20 resolves ESTABLISHED, Brier .14, named bounds attempt1. Counter288→289, LB171→172. No SOURCE/ledger/pillar/priority/choice change.
