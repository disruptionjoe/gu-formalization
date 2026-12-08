---
title: Finite-time transfer of background error to the tensor waveform
status: exploration
doc_type: structural-result
created: '2026-12-07'
program_target: BET-COSMOLOGY
tier: T2
expected_delta: Test the preregistered full finite-time transfer statement without truncation or physical
  adoption.
actual_delta: "ESTABLISHED a2275/8 |epsilon|\xB3 bound for tensor propagation on exact versus approximate\
  \ backgrounds in the same leading reduced model."
class_covered: Owned leading homogeneous Einstein-frame background and linear homogeneous tensor IVP,
  fixed g1/2 reference.
premises:
- lab/process/work-packets/john-transfer-2026-12-07.md
- explorations/conditional-build/bet-cosmology-validity-2026-12-04.md
- explorations/conditional-build/bet-cosmology-retarded-transfer-2026-12-04.md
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

# Finite-time transfer of background error to the tensor waveform

program_target: BET-COSMOLOGY
tier: T2
expected_delta: Full finite-time transfer on the declared class.
actual_delta: ESTABLISHED a2275/8 |epsilon|³ bound for tensor propagation on exact versus approximate backgrounds in the same leading reduced model.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). SOURCE adjudication separate. No physical state, norm, boundary law or action is adopted.

## Declared problem and reuse

Due LC at counter287. All three bets had19/24 runs used; the existing tie preference favors the uncovered cosmology validity question. The [background owner](bet-cosmology-validity-2026-12-04.md) already proves ||z−z_app||_infinity<=35|epsilon|³/4 for0<=t<=1/4, |epsilon|<=1/1000, g1/2, F0=H0=P=1. Reuse it; do not count its proof again. The new question is propagation of that error into the homogeneous tensor IVP. No action variant is introduced.

```gu-typed-objects
result: cosmology-tensor-error
carrier: leading homogeneous background plus linear tensor conformal jets LAYER=observed BRIDGE=conditional CHIRALITY=N/A
pairing: fixed diagonally scaled coordinate maximum norm ON=tensor_jets
real_structure: real expanding background and real tensor jets
grading: background amplitude epsilon, linear tensor amplitude
action_owner: repository-construction -- existing leading wedge Einstein-frame reduction
target: background-error to waveform-error map MAP-TYPE=intertwiner
```

`observer_readout_premise`: leading-model metric coefficient, not a calibrated detector. `property_layer`: observed-model histories. Fixed controls and forecasts are in [packet](../../lab/process/work-packets/john-transfer-2026-12-07.md).

## Exact tensor row and coordinate conversion

The owned homogeneous conformal row is h_etaetaetaeta−Q h_etaeta−Q_eta h_eta=0. In the same Einstein-frame model Q=q exp(2ell), q=153/4, d/dt=exp(−ell)d/deta and ell_dot=H. For y=(h,h_eta,h_etaeta,h_etaetaeta),

    y_dot=M(H,ell)y,
    M_(j,j+1)=exp(−ell), j=0,1,2,
    M_(3,1)=2q exp(2ell)H, M_(3,2)=q exp(ell).

All other entries vanish. The Q_eta contribution is retained. This uses the owned conformal-invariance dictionary Q=a_E²F0/alpha; it is not substitution of an unrelated cosmic-time model.

Compare y and y_app with identical initial conformal jets, using respectively z and the existing z_app. **y_app solves its approximate-background tensor IVP exactly in this statement. It is not the Taylor polynomial h0+epsilon²h2.** That polynomial requires a separate tensor residual estimate.

Use fixed computational S=diag(1,1/8,1/64,1/512). Existing background control places both trajectories and their joining segments in H∈[.9,1.1], ell∈[−.01,.26]. Directed70-digit interval arithmetic certifies

    ||SMS^−1||_infinity <=9,
    max_i sum_j (|d_H SMS^−1|+|d_ell SMS^−1|) <=13,
    exp(9/4)<10.

The norm is not physical energy. The bounds include both exact and approximate backgrounds and require no numerical tensor trajectory.

## Duhamel bound

Matrix difference is at most(455/4)|epsilon|³. Both propagators have norm at most exp(9t). Variation of constants gives

    ||S(y−y_app)(t)||_infinity
      <=(455/4)t exp(9t)|epsilon|³ ||S y(0)||_infinity
      <=(2275/8)|epsilon|³ ||S y(0)||_infinity.

For the prior decaying conformal seed y(0)=(1,−3,6,−6), the initial scaled norm is1; the bound is at most91/320000000. The constant tensor is an exact zero-response control for arbitrary background. Omitting Q_eta is detected on the nonconstant initial seed.

**ESTABLISHED:** an error bound for the entire leading homogeneous tensor propagator on the fixed interval. **UNDETERMINED:** sign of the tiny induced response from this conservative bound alone; error of h0+epsilon²h2; long-time validity; omitted14D terms; physical or calibrated cosmological prediction. No claim of a new vacuum or stable model.

[Probe](../../tests/program-focus/cosmology_tensor_error_probe.py), [certificate](../../lab/process/cosmology-tensor-error-certificates.json), [review](../../lab/process/hostile-reviews/john-transfer-2026-12-07.md). Thirteen assertions include exact chain-rule and two independent limiting/failure controls; interval bounds are computational, Duhamel is the written analytic proof. Forecast .65/.10/.25 resolves ESTABLISHED, Brier .195, named attempt1. COSMOLOGY19→20/24; counter287→288; LB171 unchanged. No SOURCE/ledger/pillar/priority/physical-choice change.
