---
title: Finite-time amplification survives exact nonlinear John coupling
status: exploration
doc_type: structural-result
created: '2026-12-07'
program_target: LB-CLASS
tier: T2
expected_delta: Test the preregistered full finite-time transfer statement without truncation or physical
  adoption.
actual_delta: ESTABLISHED fixed-finite-time coefficient amplification along sufficiently small exact nonlinear
  John histories; all-time spectral instability and second-order damping transfer remain UNDETERMINED.
class_covered: K95 frozen printed nonlinear John connection prescribed into the full completed fermion
  coefficient operator; single-phase Bloch/Wiener class.
premises:
- lab/process/work-packets/john-transfer-2026-12-07.md
- explorations/conditional-build/john-nonlinear-family-2026-12-03.md
- explorations/conditional-build/john-finite-coupling-2026-12-05.md
- explorations/conditional-build/john-transfer-bounds-2026-12-07.md
- explorations/conditional-build/john-feedback-certification-2026-12-05.md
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

# Finite-time amplification survives exact nonlinear John coupling

program_target: LB-CLASS
tier: T2
expected_delta: Full finite-time transfer on the declared class.
actual_delta: ESTABLISHED fixed-finite-time coefficient amplification along sufficiently small exact nonlinear John histories; all-time spectral instability and second-order damping transfer remain UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). SOURCE adjudication separate. No physical state, norm, boundary law or action is adopted.

## Theorem with its quantifiers

Use the exact coefficient class, domain and computational norm of [stage1](john-transfer-domain-2026-12-07.md) and the native estimates of [stage2](john-transfer-bounds-2026-12-07.md). The owned certified free A eigenvalue has real part in[.6096825125,.6096825127]; use gamma=3/5. Normalize its eigenvector w so |w|_*=1 and take constant-phase initial data u_in(theta)=w.

**For every fixed T>0 there exists delta(T)>0 such that for every real amplitude 0<|epsilon|<delta(T), the exact full phase evolution driven by the existing nonlinear periodic John connection satisfies**

    ||u_e(T)||_X >= (1+exp((3/5)T))/2 >1.            (1)

This is a theorem about finite-time amplification in a declared coefficient norm. It does not assert one delta valid for all T, an unstable Floquet multiplier, a positive spectral abscissa of the full generator, or physical instability.

```gu-typed-objects
result: john-transfer-growth
carrier: exact E1920 phase evolution with constant-mode growing input LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: computational projector/Wiener norm ON=coefficient_profiles
real_structure: owned real nonlinear connection, complex fermion eigenvector; physical reality law open
grading: exact amplitude family, all Fourier harmonics retained
action_owner: repository-construction -- prescribed nonlinear connection coupled to completed fermion coefficients
target: fixed-time amplification existence MAP-TYPE=intertwiner
```

`observer_readout_premise`: no physical detector or calibrated readout. `property_layer`: restricted ambient coefficient histories. No branch/metric response or physical energy is inferred.

## Proof

1. The exact analytic periodic family vanishes at epsilon0. The uniform-strip/Fourier estimate in stage1 gives v(epsilon)=||V_e||_W→0.
2. At each fixed T, d=exp(−560T)(exp((3/5)T)−1)>0. Therefore some amplitude neighborhood satisfies v(epsilon)<=d/(4T); also omega remains real and near1.
3. With V removed but omega retained, the constant mode evolves exactly as exp(At)w. Its norm is exp(Re(lambda)t)>=exp((3/5)t).
4. Stage2 bounds the difference from the full solution by at most(exp((3/5)T)−1)/2. The reverse triangle inequality proves(1).

The nonlinear connection is exact, and the fermion evolution retains all harmonics and lower terms. No omitted-order coefficient is assigned a convenient value. The equation is nevertheless prescribed-connection linear fermion evolution, not a simultaneous backreacted metric/connection/fermion solution.

## What changed

The previous reduced-generator calculations alone did not control full harmonic evolution. A direct phase-domain argument now transfers **finite-time amplification** to exact nonlinear connection histories. It bypasses an unnecessary all-harmonic matrix diagonalization and does not require certifying every graph coefficient H_n.

The numerical sufficient condition from stage2 gives amplification>251/250 at T1/100 if the actual insertion norm is<=1/2000. The analytic family guarantees a nonzero amplitude neighborhood satisfying that condition, but its numerical epsilon endpoint is UNDETERMINED. This distinction is load-bearing.

The sign of the second-order eigenvalue correction, its continued branch at epsilon .01/.1, and full asymptotic instability remain UNDETERMINED. A stable nonnormal system can show finite-time amplification. Thus this result neither proves nor disproves eventual stabilization. It also does not say all initial data amplify; the chosen free growing eigenvector is a witness.

## Packet closeout and next discriminator

| Question | Three-state outcome |
|---|---|
| Exact full harmonic domain on the owned single-phase class | ESTABLISHED |
| Native computational norm and conditional finite-time error bound | ESTABLISHED |
| Nonzero small-amplitude neighborhood retaining fixed-time amplification | ESTABLISHED, delta depends on T |
| Explicit numerical amplitude radius for the nonlinear profile | UNDETERMINED |
| Second-order G2 spectral/damping statement transferred to full evolution | UNDETERMINED |
| Physical state, positive current, metric response or SOURCE claim | UNDETERMINED |

The three John stages are complete; no old packet is reset. A useful next discriminator is a **validated amplitude-to-profile enclosure** for the existing8D periodic family at a declared amplitude, paired with the already-derived insertion inequality. It would convert the existential delta(T) into an explicit interval. It must also be compared with the stronger but costlier full-period Floquet/resolvent test; more fixed-frequency Taylor coefficients would not answer either question. The common physical metric/current/state bridge remains the more consequential gated alternative, with its missing variational realization unchanged.

[Certificate](../../lab/process/john-transfer-certificates.json), [specialist review](../../lab/process/hostile-reviews/john-transfer-2026-12-07.md), [packet evidence](../../lab/process/john-transfer.json). Reuse the already-accepted free eigenvalue enclosure from [growth certification](john-feedback-certification-2026-12-05.md); no new spectral computation is claimed. No novelty claim for bounded-perturbation theory; the new content is this full native restricted-class application and its exact operator constants.

Forecast .60/.10/.30 resolves ESTABLISHED, Brier .26, named growth attempt1. Counter289→290, LB172→173. Stage1/domain and stage2/bounds are separate proof obligations, not counted as reruns of this witness. No SOURCE/ledger/pillar/priority/physical-choice change.
