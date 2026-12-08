---
title: Full second-order tensor waveform remainder on the owned reduced interval
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: BET-COSMOLOGY
tier: T2
expected_delta: Close the Taylor-waveform remainder left open by approximate-background propagation.
actual_delta: Explicit cubic-plus-quartic uniform error on the fixed reduced interval.
class_covered: Same leading homogeneous K95 Einstein-frame model at g=1/2, fixed conformal-jet initial data, absolute epsilon at most .001, cosmic time 0 to .25.
premises:
- lab/process/work-packets/lc-measure-wave-2026-12-08.md
source_bridge:
  status: conditional
  reason: Leading reduced action and auxiliary norm; omitted14D terms and physical detector/current not supplied.
kill_condition: A failed residual or interval estimate invalidates this bound only, not the physical theory.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Full tensor Taylor remainder

program_target: BET-COSMOLOGY
tier: T2
expected_delta: Close the Taylor-waveform remainder left open by approximate-background propagation.
actual_delta: Explicit cubic-plus-quartic uniform error on the fixed reduced interval.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY; [routing](../../lab/methods/source-native-comparator-routing.md). No new action, physical norm, state, boundary or SOURCE claim. Target BET-COSMOLOGY, T2. `observer_readout_premise`: homogeneous metric-coefficient IVP, not calibrated detector; `property_layer`: leading observed-model histories.

## Frozen criteria and reuse

[Preregistration](../../lab/process/work-packets/lc-measure-wave-2026-12-08.md) published7140c45c2 before computation. DueLC at303; COSMOLOGY20/24 tied most remaining with existing preference. [Background validity](bet-cosmology-validity-2026-12-04.md) and [propagation error](bet-cosmology-tensor-error-2026-12-07.md) are reused, not rerun as new results. The latter compares two exact tensor IVPs and expressly does not bound their second-order Taylor truncation. This result supplies that missing term. No amplitude/domain/norm adjusted after computation.

```gu-typed-objects
result: full leading-model tensor Taylor error
carrier: homogeneous real conformal tensor jets on Einstein cosmic-time histories LAYER=observed BRIDGE=conditional CHIRALITY=N/A
pairing: S-scaled maximum norm ON=tensor_jets
real_structure: real expanding background and real linear tensor histories
grading: scalar epsilon order2, tensor linear amplitude
action_owner: repository-construction -- owned leading homogeneous wedge reduction
target: actual IVP to second-order variational waveform MAP-TYPE=intertwiner
```

## Same model, explicit variation

Let delta=epsilon², H_app=1+delta h2, ell_app=t+delta l2 with h2=−exp(t)/16, l2=−(exp(t)−1)/16. Keep q=153/4 and the full matrix M from the propagation owner: superdiagonal exp(−ell), M31=2q exp(2ell)H, M32=q exp(ell). S=diag(1,1/8,1/64,1/512), B(delta,t)=SMS^−1.

Write B0=B(0,t), B1=partial_delta B(0,t). Before scaling, the first variation is

- superdiagonal: −l2 exp(−t);
- row3,col1: 2q exp(2t)(h2+2l2);
- row3,col2: q exp(t)l2.

All other entries vanish. The Q_eta derivative is retained. Define w0'=B0w0 and w2'=B0w2+B1w0 with w2(0)=0, w0(0)=S y_initial. These uniquely specified variational IVPs, or their exact Volterra integrals, define the Taylor waveform; no numerical trajectory is substituted.

For the decaying seed y0=(exp(−3t),−3exp(−2t),6exp(−t),−6), the forcing M1 y0 is explicit in the certificate, and its fourth component at0 is3q/8. Initial conformal jets are fixed across epsilon. This is **cosmic-time** variation. The old retarded coefficient uses a conformal-tau parameter and its own fixed four-data convention; equality to that expression is not asserted without transforming both coordinates and data.

## Rigorous residual bound

Directed70-digit interval arithmetic over t∈[0,1/4], delta∈[0,10^−6] gives

    ||B|| <=9,  ||B1|| <=1,  ||partial_delta² B/2|| <=1,
    exp(9/4)<10.

Taylor with integral remainder gives B=B0+delta B1+delta² R, ||R||<=1. For unit initial norm, Gronwall gives ||w0(t)||<=exp(9t), ||w2(t)||<=t exp(9t). The residual of w_T=w0+delta w2 is exactly

    w_T'−B w_T = −delta²[R w0+B1 w2+delta R w2].

Duhamel against the same approximate-background propagator therefore gives

    ||w_app−w_T||(t)
      <=delta² exp(9t)[t+(1+delta)t²/2]
      <=(9000001/3200000) epsilon^4.

Multiply by ||S y_initial|| for general initial data. Combining with the **owned** exact-background error yields

    ||S y_exact−w_T|| <=
      [2275/8 |epsilon|³ + 9000001/3200000 epsilon^4] ||S y_initial||
      <=(910009000001/3200000000)|epsilon|³ ||S y_initial||.

The uniform numerical maximum for unit initial norm is below2.844e−7. This bound controls the full second-order tensor waveform in the stated leading model; it does not certify the sign of a tiny response or an asymptotic growth law. Constant tensor initial data remain exactly protected at every amplitude. Omitting Q_eta changes the nonconstant-seed forcing and is detected.

## Outcome, robustness and limits

ESTABLISHED: explicit full-waveform Taylor remainder. The original approximation interval, small-amplitude restriction, reduced action and initial-data class are load-bearing. No large-time extension, omitted14D estimate, coupled fermion backreaction, physical energy or cosmological fit follows. The probe could detect a residual/chain-rule/interval failure; it cannot detect terms absent from the reduction. No new physical choice or bet-wide verdict.

[Probe](../../tests/program-focus/cosmology_tensor_taylor_probe.py), [certificate](../../lab/process/cosmology-tensor-taylor-certificates.json), [review](../../lab/process/hostile-reviews/lc-measure-wave-2026-12-08.md). Fourteen exact/interval controls. Native background certificates are hash-bound reuse. Forecast .70/.05/.25; accepted E score .155; attempt1 for this exact Taylor question, historical related total unknown. Intended accounting303→304, COSMOLOGY20→21, no LB credit for this LC result.

**Plain English:** the second-order waveform now has an explicit error bound, rather than merely inheriting one for the approximate background. The new tensor truncation contributes only a quartic term; the older background estimate dominates. The next informative cosmology input is an omitted14D estimate or a justified longer-time domain, not another short-time coefficient census. This is a mathematical validity result in the leading model, not evidence that GU supplies the physical cosmology.
