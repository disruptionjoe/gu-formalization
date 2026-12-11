---
title: Connected real continuation of the W2 stationary germ
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS
tier: T2
expected_delta: Validate a connected stationary branch segment toward its first event without confusing a failed enclosure with a singularity
actual_delta: Connected regular59 branch through h=1/12 to16570257/131072000; first event UNDETERMINED at minimum-step enclosure stop
class_covered: Existing W2 K95 homogeneous stationary symmetry59 germ inside invariant216; real parameter continuation of the unchanged polynomial, no physical boundary realization
premises:
- explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md
- explorations/conditional-build/source-action-dynamics-and-continuation-2026-11-25.md
- lab/process/source-action-deep-coefficients.json
source_bridge:
  status: conditional
  reason: Reconstructed W2 action and stated product variation class; printed-endpoint mismatch remains, no SOURCE transfer
kill_condition: A failed tube bound cannot exclude native continuation; no singularity or physical no-go inferred
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# A connected branch certificate, with a bounded first-event attempt

program_target: LB-CLASS
tier: T2
expected_delta: Connected real continuation and separate constraint-factor bounds.
actual_delta: Connected regular59 branch through h=1/12 to16570257/131072000; first event UNDETERMINED at minimum-step enclosure stop.

## Why this calculation

Joe selected tilt/trace generators first, with an express fallback if their class could not be typed. The [dispatch](../../lab/process/tilt-trace-dispatch-2026-12-11.md) names the differentiable boundary phase-space realization that the complete generator test still requires. Local equations are not declared unavailable. The fallback uses the existing stationary family; it adopts no action, boundary, state, norm as energy or datum. [Preregistration](../../lab/process/stationary-continuation-preregistration.json) and forecast were published at `174ca4ec7`, before computation, on basis `8d037f7e4c8fb9bdd280afb616121bced76fc8dd`.

```gu-typed-objects
result: parameter-uniform root and invertible-Jacobian certificate, not dynamics or physical reduction
carrier: existing real59 symmetry-fixed W2 displacements inside invariant216 LAYER=ambient CHIRALITY=N/A
pairing: dyadically scaled coordinate sup norm for exact numerical enclosure only ON=stationary_displacement_coefficients
real_structure: unchanged real/reflection-fixed basis; real h path, not a complex Taylor disk
grading: owned Clifford grades and parameter polynomial degree, not particle count
action_owner: repository-construction -- unchanged W2 K95 fullU stationary action and declared product variations
target: stationary analytic germ and its Jacobian MAP-TYPE=not-a-map
```

## Fixed object and exact tube argument

The [owner](source-action-dynamics-and-continuation-2026-11-25.md) exports the complete polynomial

    F(h,t) = t + hS + hKt + hN(t,t),  t(0)=0.

K is stored by input column, N by unordered input pair with factor2 off diagonal. No operator is truncated. The fixed basis supplies absolute Clifford/form Gram lengths. Before computing, we fixed s_i as the smallest positive power of2 whose square bounds that length squared and y_i=s_i t_i. This invertible coordinate preconditioner is derived by a deterministic rule, not selected to remove a mode, fit positivity or change the action. It does not define a physical pairing.

On a slab h=h_m+u*d_h, |u|<=1, the rational predictor is p=m+u*d. Substitution yields exact coefficients F_0..F_3 and J_0..J_2 of the residual and D_yF. Choose R=J_0^{-1} exactly over Q (an exact instance of the preregistered rational preconditioner). Bound

    e = max_i sum_q |(R F_q)_i|,
    a = max_i sum_j sum_q |(I-RJ)_q,ij|,
    b = max|h| max_i sum_k |R_ik| ||N_k||_bilinear.

For ||z||_infinity<=r, T_h(p+z)=p+z-RF(h,p+z) has displacement at most e+a*r+b*r^2 and Lipschitz constant at most a+2*b*r. The certificate checks

    e+a*r+b*r^2 <= r,    a+2*b*r < 1.

Thus every h in the slab has one root in that ball. The same strict bound makes R D_yF invertible at the root by the Neumann argument; the stationary59 Jacobian is nonsingular there. It does not certify the full216 Jacobian or the full canonical constraint matrix.

The first slab contains the exact h=0 zero. Adjacent slabs share **the same rational endpoint center**. Their endpoint balls are concentric; the smaller ball's root lies in the larger ball, and uniqueness identifies the roots. The analytic implicit-function theorem and uniform estimates connect these roots into the continuation of the owned germ. We do not identify disconnected isolated roots by visual proximity.

Numerical Newton endpoints are scouts rounded to20 decimal places. The exact verifier uses only the resulting rational strings, frozen source hashes and rational arithmetic. Numerical convergence or a small residual never substitutes for the inequalities.

## Separate objects tracked

| Object | What this check can establish | What it cannot establish |
|---|---|---|
| D_tF of stationary59 | Invertibility throughout each accepted tube | Fold or nearest singularity from a failed tube; full216 invertibility |
| Two isolated scalar factors of the existing closed-time spin7 block | Interval enclosures of 1+h*c.t, using the existing factor coefficients | Invertibility of the entire M_N, all constraints or physical degrees of freedom |
| Fixed-frequency forced John resolvent | No new computation; separate owner's pole at h=1/12 | A pole of this stationary branch |
| Printed endpoint | Existing receiver 183h^3/8+O(h^4) remains separate | Transfer of the action branch to the printed zero locus |

For each known factor and each accepted tube, the certificate bounds 1+h*c.p(u) by its degree2 polynomial coefficients and adds max|h|*r*sum|c_i/s_i| for the root displacement. An interval containing zero is UNDETERMINED, not a rank-loss proof. The full M_N has not been substituted by these two controls.

## Outcome, validation and continuation

**ESTABLISHED — connected regular segment:** all149 exact rational tubes certify the real stationary59 germ on

    0 <= h <= 16570257/131072000 = 0.12642102813720703125 .

The decimal is display only. This reaches **beyond h=1/12** on the real path. The stationary59 Jacobian is invertible throughout this segment. Both tracked isolated normalized constraint factors are strictly positive on every tube (global lower bounds exceed0.5791 and0.4581 respectively). These decimal lower comparisons are conservative displays of the rational certificates. Neither full M_N regularity nor full216 Jacobian invertibility follows.

**UNDETERMINED — first event:** the bounded attempt did not certify a fold, bifurcation, constraint transition or regular continuation past the earlier numerical turn0.1317056. It stopped at the preregistered minimum step after316 trials (149 accepted), in about247 seconds. The last rejected slab was [16570257/131072000, 530248229/4194304000]. Its certified *upper bound* on the contraction constant was approximately 1.037348302, greater than1, and its image bound divided by the proposed radius was approximately 1.018674151, greater than1. These are failures of this enclosure, not lower bounds on the native derivative and not a singularity proof. The exact gap is a uniform continuation or singular-event enclosure beyond the last certified endpoint; it is an uncomputed certificate for owned equations, not an unowned action.

The full constant ledger and successful enclosures are replayable. Failed-trial summaries describe the search and are not accepted native certificates. No isolated numerical roots were used to jump over a rejected slab.

**Method disclosure:** the implementation, written before native trials, uses the componentwise bound max_i sum_q |(R F_q)_i|, whereas the preregistration's shorthand says sum_q ||R F_q||_infinity. Both are valid upper bounds; the implemented one is no larger. This is an enclosure refinement, not a changed class, norm, physical domain or success criterion. No later bound was tuned to make a failed slab pass. Exact midpoint inversion is the exact special case of the declared rational approximate inverse. An initial decimal-string conversion error was fixed before the first native trial.

**Forecast:** attempt1 on the explicitly separate real-continuation target, E/R/U=.25/0/.75; actual **UNDETERMINED** under the fixed first-event/beyond-turn criterion, multiclass Brier score0.125. The useful regular-segment subresult does not retroactively change the forecast target to an easier success.

**What this changes:** a tiny complex-disk lower bound has been supplemented by a substantial *connected real path* certificate. Real continuation through1/12 is now established in this stationary class; the complex Taylor radius, nearest complex singularity and continuation to h=1 remain UNDETERMINED. The separate John-forcing pole at1/12 cannot be used as a stationary-branch obstruction. The already-owned printed receiver183h^3/8 remains a failed transfer diagnostic; this continuation does not repair it.

**Single next informative mathematical test:** validate an augmented stationary-Jacobian singular-event system, or a sharper certified continuation enclosure, connected to this endpoint. It must distinguish a genuine event from the failed bound before assigning a fold or constraint transition. No such extension is run here; the ordinary selection route and LC cadence remain in force.


The [probe](../../tests/program-focus/stationary_continuation_probe.py) regenerates the bounded search; `--verify` replays every accepted tube with exact arithmetic. [Certificate](../../lab/process/stationary-continuation-certificates.json) retains endpoint strings, all bounds, source hashes, failed trial summaries and the precise stop. The [internal review](../../lab/process/hostile-reviews/stationary-continuation-2026-12-11.md) is T2 mathematical review, not external or Lean certification. No class-C kill or grade move is made.

The generator task remains UNDETERMINED at dispatch; its reduced signature is not computed. Requirements (i)-(iii), SOURCE adjudication and all packet budgets remain separate and unchanged. One fallback scientific wave advances regular329->330 and LB202->203; LC is due when the existing counter reaches331. No generator packet wave or discovery-bet slot is consumed.
