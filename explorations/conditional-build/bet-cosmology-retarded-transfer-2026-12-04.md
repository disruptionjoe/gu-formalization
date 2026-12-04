---
title: Retarded tensor transfer under homogeneous scalaron roll
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: BET-COSMOLOGY
tier: T2
expected_delta: Compute the retarded tensor growing-mode transfer coefficient with
  fixed initial data and regular logarithmic limit.
actual_delta: Pending preregistered response computation.
class_covered: "Leading K95 positive-reference four-dimensional action, F>0 Einstein-frame\
  \ flat FLRW; homogeneous scalar growing at order epsilon, linear homogeneous traceless\
  \ tensor, scalar backreaction through epsilon\xB2 on compact conformal-time intervals."
premises:
- explorations/conditional-build/bet-cosmology-admission-roll-2026-12-03.md
- explorations/conditional-build/bet-cosmology-clock-constraint-2026-12-03.md
- explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md
source_bridge:
  status: conditional
  reason: Owned leading reduced action; no selected SOURCE one-form cosmology, native14D
    domain or physical detector transfer.
kill_condition: A cancellation or failed exact mapping rules out the proposed nonzero
  transfer in this declared initial-value class; no bet-wide or SOURCE kill is inferred.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: LC nonabsorbed result and counters only.
---

# Fixed retarded-response test

program_target: BET-COSMOLOGY
tier: T2
expected_delta: Quantitative retarded tensor mixing beyond the consumed exact-factor obstruction.
actual_delta: Pending.

GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY. This is the owned leading four-dimensional wedge reduction, not the source adjoint-one-form dark-energy mechanism. No new action, selected measure, norm or boundary rule. [Routing](../../lab/methods/source-native-comparator-routing.md).

```gu-typed-objects
result: retarded tensor coefficient on the rolling reduced background
carrier: homogeneous traceless metric waveform and scalaron background LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: no physical norm or energy asserted; scalar canonical background only ON=reduced_background
real_structure: real conformal-time background and tensor amplitudes
grading: scalar amplitude order2 and tensor amplitude order1
action_owner: repository-construction -- existing leading K95 positive-reference metric action
target: inhomogeneous tensor initial-value evolution MAP-TYPE=intertwiner
```

## Preflight and fixed criteria

GU21f1b0525, counter259 dueLC; COSMOLOGY8remaining vs7/7. Axiom packet2/5 stays gated. Prior factor and clock results reused, not repeated for credit. Earlier scalaron-to-mean-tensor source involved a spatial scalar wave on exact de Sitter; here a homogeneous rolling scalar modifies the operator acting on a pre-existing tensor seed. No scalar anisotropic stress is inserted.

Use x=−eta>0, tau=−log x and initial x=1. Native g(g+3)=(13068/3995)z,0<z<=1, q=68−17g(g+3),0<g<6/7. Scalar psi=epsilon P x^-g, P nonzero; a_E=(Hx)^-1(1+epsilon²u+...). Fix u(1)=0 using the owned conformal-origin integration constant. This coordinate/data normalization is declared before computing, not a physical reference choice. Retain the complete Q=a_E²F0/alpha and complete fourth-order tensor row L_Q at k=0. The seed h0=x³ is the de Sitter decaying massless tensor. Require h2 and its first three tau derivatives to vanish at tau=0 for h=h0+epsilon²h2+... . No future cancellation imposed. The constant tensor h0=1 and P=0 are controls.

Derive the order-epsilon² forcing directly from L_Q, solve its zero-data retarded response, extract the growing exponential coefficient, and include the g=1/2 logarithmic case rather than divide through it. ESTABLISHED if the exact source, initial data and residue calculation agree with nonzero transfer; RULED OUT if cancellation invalidates the proposed transfer in this class; UNDETERMINED if the native map fails. Only coefficient-level asymptotics: the background perturbation grows, so no uniform infinite-time or nonlinear breakdown claim follows. Quantitative comparison of growth rates is not a physical timescale or energy measurement.

Forecast .85/.10/.05 E/R/U, after analytic setup before exact execution; not blind. Attempt count is recorded by the existing ledger, historical totals incomplete.
