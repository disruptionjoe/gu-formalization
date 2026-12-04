---
title: Integrated tensor waves and pointwise metric tangent stationarity
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Test the integrated-to-pointwise tangent implication on actual linearized solutions of
  the leading fixed-moment curvature-linear metric sector.
actual_delta: ESTABLISHED full ten-row integrated tensor-wave solutions with nonzero pointwise metric
  Euler density in the declared leading sector; pointwise tangent lifting is RULED OUT there. Full native
  current exactness remains UNDETERMINED.
class_covered: Flat Lorentzian base; fixed constant diagonal fibre moment; isolated leading inverse-kappa
  two-base-derivative density Pi^ab Ric_ab. Nonzero real tensor-wave frequencies in the stated open moment
  class. No full native coupled or complete same-order derivative expansion.
premises:
- explorations/conditional-build/dilation-metric-concomitant-2026-12-03.md
- explorations/conditional-build/dilation-local-identity-2026-12-03.md
- explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md
source_bridge:
  status: conditional
  reason: Own-wedge leading metric sector is a repository construction; no equivalence to SOURCE dynamics
    or full coupled stationary ideal.
kill_condition: A nonzero pointwise Euler row on a solution of all ten integrated linearized rows kills
  the lifting implication only in this declared sector; it does not kill a physical or SOURCE claim.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Counter and evidence only.
---

# Integrated tensor waves and pointwise metric tangent stationarity

program_target: LB-CLASS
tier: T1
expected_delta: Test the integrated-to-pointwise tangent implication on actual linearized solutions of the leading fixed-moment curvature-linear metric sector.
actual_delta: ESTABLISHED full ten-row integrated tensor-wave solutions with nonzero pointwise metric Euler density in the declared leading sector; pointwise tangent lifting is RULED OUT there. Full native current exactness remains UNDETERMINED.

**GU-COMPARATOR-ROUTING.** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). Fixed-moment gravity is the declared mathematical control, not GR or a SOURCE identification. No conventional-model failure is transferred to GU without a bridge.

```gu-typed-objects
result: integrated versus pointwise tangent stationarity
carrier: ten symmetric base-metric perturbations and constant fibre-moment tensors LAYER=ambient+observed BRIDGE=declared-leading-metric-sector CHIRALITY=N/A
pairing: fixed contravariant density contracted with Ricci, not positive energy ON=base_metric_jets
real_structure: real Lorentzian metric; complex Fourier waves are shorthand for real sinusoidal solutions
grading: inverse-kappa and base-derivative order separately retained
action_owner: repository-construction -- isolated curvature-linear own-wedge effective sector
target: pointwise-to-integrated Euler map and kernel containment MAP-TYPE=intertwiner
```

## Preflight, reuse and bounded continuation

Basis717736e8b; forecast4d2efff2d preceded computation. Counter253 is ordinary B, no LC due. This is one regular LB-CLASS continuation of a named discriminator; all exhausted packets remain exhausted. Prior dilation-local obtained a background superpotential and off-shell symplectic coefficients. Its signed basic-field toy showed that integrated stationarity need not imply pointwise stationarity in general. **New delta:** use the owned leading metric density and a solution of *all ten* of its linearized metric rows, not arbitrary jet directions or the earlier cancellation toy.

Observer-readout premise: not applicable; no F/M/J physical map. Property layer: local action versus fibre-integrated metric equation. The physical state, current and boundary requirements stay separate and unresolved. No new regulator, norm, constraint or physical state rule is adopted.

## 1. Declare exactly the sector

The owner supplies the two-base-derivative term

    L2=Pi^{ab} Ric_ab(g),
    Pi^{ab}=integral_V pi^{ab}(y)dy,
    pi^{ab}(y)=−99 h mu(y) y^{ab}/4,  h=1/kappa.

Here y^{ab} denotes the **inverse fibre metric**, not the raw covariant metric coordinate. Pi is fixed in the primitive metric variation, as in the owner. It is not replaced by sqrt(−g)g^{ab}. Native scalar density and coupling factors are common and nonzero in the witness neighborhood; the displayed pointwise formulas below suppress that common factor.

This calculation isolates L2, not the whole order-h action: O(h,base-derivative-order4) is present at the **same inverse-coupling order**, and O(h³) and coupled connection/epsilon terms also remain. There is no claimed solution of the full native branch. The constant leading term has no metric derivative contribution in the owner's flat fixed-reference representative; no assertion is made about its full nonlinear variation or current.

Take g=eta+u, eta=diag(−1,1,1,1), and constant diagonal Pi=diag(m0,m1,m2,m3). This is a declared conditional moment class; the current held regulator has not been proved to give this moment. Diagonality could follow from appropriate reference reflections, but no such reference is selected here. We do not need the special Pi=eta control for the general result.

## 2. Full metric Hessian before restriction

For constant Pi the derivative-Christoffel pieces in Pi Ric are a total base divergence exactly. The quadratic bulk density is therefore

    L2^(2)=Pi^{ab}(Gamma1^c_cd Gamma1^d_ab−Gamma1^c_bd Gamma1^d_ac),
    Gamma1^a_bc=eta^{ad}(partial_b u_dc+partial_c u_db−partial_d u_bc)/2.

The derivative term is removed only for the bulk equations; it can change a potential by a boundary variation and cannot settle a charge law. This is distinct from dropping a missing lower term.

Compute the Hessian in all ten independent symmetric coordinates u_ab (a<=b), then apply a wave

    u23=u32=Re[alpha exp(i(omega t+k x1))], all other components zero.

Euler row23 uses that independent coordinate, so it is twice an ordered-index tensor covector component under a sum over all a,b. Nonzero/kernel statements are unaffected. The probe substitutes real k_mu into Gamma1: the two Fourier i factors and Euler derivative minus cancel, giving the Fourier Euler symbol stated below.

For diagonal Pi, all nine other rows vanish. The sole coefficient is

    Q_Pi(omega,k)=A k²−B omega²,
    A=m2+m3−m1, B=m0+m2+m3.

An independent parity proof checks the decoupling: separate x2 and x3 reflections preserve diagonal Pi and the wave covector; u23 is the only component odd under both. The Hessian cannot couple it to another metric coordinate. The exact harness still checks all ten rows, rather than varying a restricted ansatz and assuming consistency.

For B!=0 and A/B>0, the real nonzero waves omega²=(A/B)k² solve **all ten integrated linearized equations**. This is an open class of moments, not a coefficient fit. Choosing the characteristic frequency of a given Pi solves its equation; it is not selecting a measure. The other tensor polarization u22=−u33 is independently checked when m2=m3.

## 3. Evaluate the same solution before fibre integration

Write Y^{ab}=y^{ab}. The independent pointwise row23 is, up to the common native scalar factor,

    Q_Y=−Y00 omega²−2Y01 omega k−Y11 k²
          +(Y22+Y33)(k²−omega²).

By linearity, integrating the full pointwise Euler vector returns the integrated Euler vector. But Q_Y is a **nonzero linear functional of inverse-metric coordinates** for any nonzero k or omega: its Y00 and Y11 coefficients are −omega² and −k². Its zero set cannot contain an open nondegenerate metric-fibre region. Multiplication by a nonzero smooth native density does not change that fact. Thus the integrated solution generically fails pointwise tangent stationarity somewhere in every open fibre region, even though its weighted integral vanishes.

This argument requires no new statistical measure and does not claim an almost-sure probability theorem. It does not require a tuned reference or signed-weight cancellation. It is conditional on the declared diagonal moment and real-wave class. Whether the *specific* native regulator lies in that class is UNDETERMINED.

### Transparent null-wave control

Pi=eta gives Q_Pi=k²−omega². At omega=k all other pointwise rows vanish and

    Q_Y=−k²(Y00+2Y01+Y11).

At the arbitrarily nearby Lorentzian inverse metric

    Y=diag(−1−delta,1,1,1), delta>0,

this is delta k², nonzero for k!=0; detY=−1−delta. Pi=eta is an algebraic control, **not a selected or proved native reference moment**. The general open-moment result above does not depend on realizing that exact value.

For a separate non-null diagonal control Pi=diag(−7/4,1,1,1), omega=2,k=1 solves the integrated symbol. The local lapse row is −3Y23/2. This tracks a lapse-sensitive residual but does not identify it with a dilation charge. These named controls were chosen to display the general formulas, not to install a physical reference.

## 4. What the test decides—and what it does not

| Question | Three-state finding |
|---|---|
| Actual integrated linearized metric solutions in the declared L2 class? | ESTABLISHED, with all ten rows checked. |
| Does integrated tangent stationarity imply pointwise tangent stationarity there? | RULED OUT by the explicit tensor waves. |
| Is the pointwise remainder nontrivial in local Noether cohomology? | UNDETERMINED. A nonzero Euler row is not proof that a current improvement/local-divergence construction is impossible. |
| Do these waves extend to actual coupled solutions of the untruncated native action? | UNDETERMINED; same-order base4 terms and higher completion must be solved. |
| Does dilation carry a physical bulk charge, or is it gauge/boundary-physical? | UNDETERMINED; H-G/H-P/H-B not updated. |

The lesson is a precise requirement: a local current proof must use the **fibre-integrated stationary ideal**, or supply a valid bridge to pointwise equations. It cannot replace the integrated equation by independent pointwise equations as an algebraic convenience. Requiring those extra pointwise equations would discard the displayed metric waves in this sector; that is a changed system, not a derived gauge quotient.

**Next discriminating input:** derive the full linearized effective symbol at the actual reference moment with its base4 terms, reconstruct the coupled connection tangent to the owned order, and test the local current improvement on those solutions. A pointwise Euler-density mismatch alone will still not settle the improvement. No further boundary-choice search is authorized by this result. No consumed packet is reopened; further work is selected by the existing queue/cadence.

## Verification and postflight

[Probe](../../tests/program-focus/metric_tangent_probe.py):49 exact checks. [Certificates](../../lab/process/metric-tangent-certificates.json) pin the probe and three owner files. [Lean](../../Lean/GUFormalization/MetricTangent.lean):five limited polynomial/nonzero lemmas, not the full Hessian or PDE proof. Two specialist reviewers independently recomputed the symbol using rational-polynomial/polarization routines; hostile review supplied the parity decoupling argument. [Review](../../lab/process/hostile-reviews/2026-12-03-metric-tangent-review.md), [evidence](../../lab/process/metric-tangent.json).

Forecast attempt12 for dilation-status; historical census incomplete. Operational forecast concerns existence of the scoped countercontrol, not GU truth. Counter253->254, LB145->146. No bet, scientific matrix cell, SOURCE ledger, pillar, physical-choice or priority change. Signature: base Lorentzian sign used; algebra extends dimensionally, but native coefficient and geometric provenance are K95-scoped. `linkage`: the same fixed-moment map defines the integrated metric equation and its noninjective pointwise pushforward; it supplies neither a physical adjoint nor a boundary law.
