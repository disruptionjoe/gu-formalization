---
title: The half-defect correction changes the named observed response
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Decide fixed-observable equivalence of the existing canonical half-defect
  correction, rather than graph identity alone.
actual_delta: F deltaG J has coefficient -3/64 on gamma09, so the fixed observed response
  changes at first time derivative. Actual first John source responses differ under
  both frozen and recomputed correction conventions.
class_covered: K95 completed base-space E1920 member at the held section geometry,
  primary-minus B0, density and principal symbols. Same F/M readouts, initial embedding
  J, actual first John quadrature labels; smooth common differentiation core. Delta/2
  is the already-owned unselected control.
premises:
- explorations/conditional-build/positivity-gate-2026-12-03.md
- explorations/conditional-build/native-graph-preservation-2026-12-01.md
- explorations/conditional-build/native-graph-variation-2026-12-01.md
- explorations/conditional-build/native-boundary-current-2026-12-01.md
source_bridge:
  status: conditional
  reason: Source does not select this completed K95 member, physical domain, bar or
    readout. No K77 or source-GU transfer.
kill_condition: A nonzero named output jet excludes equivalence for the same input/readout/intervention
  dictionary; not every possible physical quotient.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
matrix_or_ledger_effect: One conditional class result; no source, cell, ledger, pillar
  or choice-budget change.
---

program_target: LB-CLASS
tier: T1
expected_delta: Decide fixed-observable equivalence of the existing canonical half-defect correction, rather than graph identity alone.
actual_delta: F deltaG J has coefficient -3/64 on gamma09, so the fixed observed response changes at first time derivative. Actual first John source responses differ under both frozen and recomputed correction conventions.

# Graph change is observable in this control

**FALSIFIED in the declared class:** the existing half-defect lower correction is not equivalent to the native generator with unchanged F/M readouts and initial J. **SURVIVES:** its fixed-bar algebraic cancellation of the Green defect. **INCOMPLETE:** a source-selected physical domain/readout/current, positivity, and any alternative simultaneous geometry/bar repair.

> GU-COMPARATOR-ROUTING: `INTERNAL_STRUCTURAL_ONLY`. [Routing method](../../lab/methods/source-native-comparator-routing.md). A coefficient readout is not an established physical detector; no empirical or SOURCE falsification follows.

```gu-typed-objects
result: fixed-observable response obstruction
carrier: completed K95 E1920 and shared S128^12 LAYER=observed BRIDGE=owned-adapted-frame-vertex CHIRALITY=S-FULL-DIRAC
pairing: held primary-minus B0 for raw sharp; independent row/column for boundary response ON=coefficient-task
real_structure: real Clifford coefficients in tested quadratures; physical adjoint unselected
grading: no physical family grading selected
action_owner: repository-construction -- existing first-order independent-bar grammar
target: named readout transfer MAP-TYPE=intertwiner
```

## 1. Frozen test and reuse

Counter208 ordinary B, approved packet step1, T1. Reuse the exact native Clifford, graph and defect harness. No new bar, action, stationary seed, norm or physical rule. Fix F,M,J, actual first John quadrature labels, and the held symbol/density/geometry. Compare the existing K=Delta/2 control, not arbitrary self-adjoint additions. Step1 kill means this control's fixed-observable equivalence fails; it does not kill all possible domains or authorize new ruler variants.

Observer premise: initial shared data can vary over the owned coefficient space; no global positive observer is imposed. Property layer: shared coefficient response, separately from physical current and detector. Common smooth base-space data inside the owned H1-to-L2 setting provide differentiation; no uniform operator-norm Taylor expansion is used.

## 2. First response jet

Let D=A0 partial_t+Ai partial_i+C, native normalized evolution G, and

    Delta=Csharp−C, K=Delta/2,
    V=deltaG=−A0^-1 K, Ghat=G+V.

The minus sign is fixed by solving the raw equation for partial_t. C+K is sharp-self at the held first jets. Positivity-gate already proved XVJ nonzero; that alone was a graph-coordinate test.

The correction V is a bounded smooth lower multiplier in the held base-space member. The owned bounded-perturbation argument therefore supplies the corrected propagator too, on a suitable common short interval.

With identical u(0)=Ja, fixed F and propagators normalized at0,

    partial_t [F Uhat(t,0)J−F U(t,0)J]|0 = F V J.       (1)

Exact raw Clifford arithmetic gives in shared input block0 and output block0:

    coeff_gamma_(0,9)(F V J)_(0,0) = −3/64.             (2)

Blade mask513 is gamma0 gamma9 in the raw rational basis. Other coefficients need not vanish. Linear independence of the faithful complex Cl14 basis makes this a nonzero block. The same coefficient occurs in M V J. The old graph control is reproduced as coeff_gamma_(0,2,4)(X V J)_(0,0)=+1/24.

A spinor component and smooth compactly supported initial shared packet localized near the event detect (2). The coefficient remains nonzero on a neighborhood for a smooth held realization. The common principal differential part cancels in (1). No inference that a selected physical domain contains this witness is made.

An invertible state change S(t) with Ghat S−S G=S', F S=F and S(0)J=J would require equality of the output transfer maps. At0, differentiating F S=F gives F S'=0; multiplying the intertwining equation by F and J forces F(Ghat−G)J=0, contradicting (2). Thus changing graph coordinates cannot absorb this discrepancy while keeping the named inputs and outputs fixed. This does not forbid a newly authenticated different input/readout dictionary or a smaller domain.

## 3. Actual John source variations

Use the owned first real and imaginary quadrature histories of the actual John mode, with their time/spatial dependence; W_R and W_I denote their normalized generator insertions at the event. These are not off-shell constant C4 controls. The source is varied at fixed initial state and readout.

### A. Freeze the background correction

Keep V independent of the source parameter epsilon. The mixed first-time response difference vanishes, but

    partial_epsilon partial_t² [F Uhat_epsilon J−F U_epsilon J]|0
       = F(VW+WV)J.                                   (3)

In the full time-dependent PDE, the W_t terms and common principal/history derivative terms cancel in this difference. V and W are lower multiplication operators. The exact witnesses in block(0,0) are

| Actual tangent | Blade | Coefficient in (3) |
|---|---|---:|
| first real | gamma_(6,7,9), mask704 | −3/8 |
| first imaginary | gamma_(0,6,7,9), mask705 | −1/16 |

### B. Recompute the same algebraic correction

Hold A0, B0, density and geometry fixed, and extend the same formula K(C)=(Csharp−C)/2 over the connection coefficients. Then

    dC=−A0 W,
    dV=−A0^-1(dCsharp−dC)/2,
    partial_epsilon partial_t [F Uhat_epsilon J−F U_epsilon J]|0
       = F dV J.                                      (4)

The first real tangent has coefficient3 on gamma_(0,6,7), mask193; the imaginary tangent has1/2 on gamma_(6,7), mask192, both in block(0,0). Recomputing the correction therefore changes even the first-time source response. This is a declared fixed-geometry algebraic extension of the existing control, not a native coupled geometry/current law. The tested Clifford coefficients are real (including radicals), so the reused sharp helper's coefficient-conjugation shortcut is valid here only.

All three owned quadratic John residuals are checked. Their real/imaginary coefficient insertions are included as perturbative-order diagnostics in the certificate, not promoted to independent first-order on-shell tangents. The first two true tangent histories suffice. The certificate's separate L-only second derivative is a frozen homogeneous control, not the full PDE second derivative.

## 4. What this says about a current

The owned mixed endpoint functional is

    W_A(a,b)=−b M U_A(T,0)J a,
    u(0)=Ja, p(T)=bM.

The M versions of (3) and (4) are nonzero too. For suitable fixed independent a,b, the integrated source derivative of this functional therefore differs for the native and corrected controls, at the displayed short-time order. This retains the endpoint term and is stronger than comparing bare insertion similarities. It is a conditional independent-bar variational response, not a real/positive physical current or causal record. Initial-dual and fixed literal terminal-bar laws remain distinct; the earlier incompatibility is not removed.

No full physical current equality can rescue equivalence while this same named output requirement already fails. Other action-derived simultaneous domain/dual/readout changes require their own supplied tuple; none is selected here.

## 5. Disposition, linkage and next gate

Packet step1 is complete: canonical half-repair cancels the held Green defect but changes the named response and actual source sensitivity. It is **not** a free physical-equivalence repair of the same admitted/readout system. Step2 has no surviving Delta/2 equivalence candidate; its broader simultaneous physical-domain/current question remains **INCOMPLETE**, requiring the separately authenticated common domain, dual/current, variation/endpoint and observable maps. Step3 still lacks a physical family grading and scale/observable bridge. Do not reopen arbitrary bars or silently change the detector.

Linkage: shared Delta, A0, F/M/J and actual John vertices connect Green repair, graph change, output and mixed-boundary response. Green cancellation SURVIVES; unchanged response FALSIFIED in this control; physical positivity, causal current,2+1 family prediction and action-C width INCOMPLETE. No commit mechanism or physical observer activation inferred. Close match: input/output equivalence and initial response jets; a comparator, not a new physical principle.

Verification:25 exact symbolic checks, finite Lean map/jet algebra, two specialist reviews and hostile review. Lean does not certify the complete Clifford assembly, PDE, source action or physical interpretation. One scientific wave208->209, LB-CLASS111->112; no source/cell/ledger/pillar/choice-budget change. Budget1of3 for this packet; unavailable physical inputs gate the remaining steps rather than consuming empty waves. Ordinary supplied-input source-required selection resumes; this packet revives only with its named tuple.
