---
title: Cubic resonance of the actual real John family and a formal phase continuation
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Decide the fundamental and third-harmonic cubic equations for the real John histories used in native current tests.
actual_delta: Nonzero fundamental residue excludes regular fixed-frequency continuation; a real radial phase correction and secular tempered completion solve through cubic order.
class_covered: K95 selected frozen printed low-Phi connection equation at kappa12, existing real single-frequency John seed and its forced quadratic correction; no additional first-order modes.
premises:
- explorations/conditional-build/native-graph-variation-2026-12-01.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
- explorations/conditional-build/cw-fullsystem-domain-2026-11-27.md
- explorations/conditional-build/john-packet-deformation-2026-11-30.md
source_bridge:
  status: conditional
  reason: SC-ACT-02 does not uniquely select this low-Phi operator, K95 realization, nonlinear domain or physical interpretation.
kill_condition: A nonzero full-carrier spectral projection of cubic forcing excludes a nonsecular fixed-frequency correction for the declared first-order family.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Result

program_target: LB-CLASS
tier: T1
expected_delta: Test the next nonlinear order of an existing admitted coefficient family.
actual_delta: Fixed-frequency cubic obstruction and explicit formal secular/phase survivor.

| Question | Three-state result | Scope |
|---|---|---|
| Nonzero real John family continued with constant harmonic coefficients at the original frequency | **FALSIFIED** | Through cubic, fixed first-order seed; ordinary finite harmonic coefficients |
| Secular completion in smooth tempered distributions | **SURVIVES** | Explicit through cubic; bounded on compact spacetime sets only |
| Real uniform phase rescaling | **SURVIVES** | Formal cubic diagnostic; coefficient determined within this chosen deformation direction |
| Convergent nonlinear family, nonlinear CW domain, physical frequency/current/positivity | **INCOMPLETE** | No selected completion, convergence estimate, or physical normalization supplied |

The source and pillar verdicts do not change. This is GU*, K95-specific
computational evidence. The projection obstruction as an algebraic principle
is signature-independent, but its coefficients and application are not transferred
to K77. No new physical choice is adopted.

```gu-typed-objects
result: cubic continuation of existing real John coefficient family
carrier: T*Y tensor Cl(9,5) on the frozen printed connection carrier LAYER=ambient BRIDGE=selected-low-Phi-printed-equation CHIRALITY=N/A
pairing: none required; exact complexified coefficient arithmetic with conjugate-real histories ON=ambient_connection_coefficients
real_structure: conjugation paired plus/minus Fourier characters, K95 working premise
grading: Fourier/amplitude order, not physical family or particle grading
action_owner: source-print -- conditional low-Phi endpoint, no new action
target: nonlinear coefficient solvability MAP-TYPE=intertwiner
```

## 1. Preflight and reuse

Basis `ddc0c80f2ba0036045d4dbf8ddd28dd147581be9`. Counter209 is an ordinary
B slot. The physical-domain/current packet remains gated; the bar search stays
stopped. A possible finite-local CW classification was dropped as already
covered by K1136/K2255, without scientific credit.

`observer_readout_premise`: none; this test imposes neither a positive ambient
norm nor a single globally self-sufficient view. `property_layer`: ambient
connection admission. `steering_origin`: Joe Go after the repair response test;
the next-order source-history prerequisite is selected internally.

The existing `real_john_admission()` in
[native_graph_variation_probe.py](../../tests/program-focus/native_graph_variation_probe.py)
constructs the actual real two-quadrature family through order two. The
[older cubic packet result](cubic-global-check-2026-11-28.md) proves a different
local-L2 estimate for isolated full-dimensional three-packet inputs, retaining
decays and boundary data. It does not settle a repeated exactly resonant plane
character. Neither result supersedes the other. Existing first- and
second-order current/graph identities keep their original scope.

## 2. Held equation and harmonic bookkeeping

Write the selected frozen equation as

    L A + Q(A,A) = 0,   L=12+Phi(d wedge),
    P_n=Phi(i n f wedge),   B(V,W)=Q(V,W)+Q(W,V),
    f=(1,1,0,0,6,0,...),   z=f.x,   q(f)=36.

Use the owned seed `S=theta6 gamma7-theta7 gamma6`,
`T=(12-P_1)S`, and `U` solving

    (12+P_2)U=-Q(T,T).

The exact probe rechecks `(12+P_1)T=0`, conjugate reality,
`B(T,bar T)=0`, the59-term U and its58475520 inverse denominator.
With an explicit small parameter epsilon and fixed complex amplitude c,

    A = epsilon A1 + epsilon² A2 + epsilon³ A3 + ...,
    A1 = c T exp(iz) + conjugate,
    A2 = c² U exp(2iz) + conjugate.

For the old real quadratures, `c=(a-i b)/2`. The positive cubic forcing is

    c |c|² F1 exp(iz) + c³ F3 exp(3iz),
    F1=B(bar T,U),    F3=B(T,U).                         (1)

B includes both ordered products; no extra factor2 is inserted. Each force
has11 nonzero form/Clifford entries. Both negative-frequency equations are
checked by conjugation.

## 3. Exact obstruction, including the full-carrier step

The actual force-generated minimal polynomials are

    m1(x)=x(x²-144),     m3(x)=x(x²-1296).

Their degrees are exactly3 by sparse rank tests. On the F1 cyclic block,

    R=(P_1²/288-P_1/24)F1 = (109248/235)T != 0.          (2)

An exact entry is `R[form_mask64, Clifford_blade128]=1310976/235`.
Also `(12+P_1)R=0`.

**The cyclic calculation alone is not a full-carrier no-go.** The owned
[full nonnull symbol decomposition](printed-equation-jets-and-symbol-2026-11-27.md)
has semisimple nonzero eigenvalues. Its full spectral projector onto -12
therefore annihilates `image(12+P_1)` and restricts to the displayed polynomial
on this cyclic block. Equation(2) excludes a full-carrier constant coefficient
V1 satisfying `(12+P_1)V1=-F1`. The probe includes an arbitrary-source negative
control: the cubic polynomial is not asserted to annihilate the entire carrier.

The full nineteen symbol factors have squares `-4 a q`, where

    a in {1,12,22,30,36,40,42,-1,-2,...,-12}.

At n f, a kernel of12+P_n requires `a=-1/n²`. Thus the second and third
harmonic operators are invertible on the full carrier, and the zero-frequency
operator is12I. The only order-two frequencies that can combine with ±f to
change cubic +f are0 and2f; their coefficients are uniquely fixed. Extra
homogeneous order-two modes at ±f produce0 and±2f, not±f. This disposes of
relevant ordinary finite-harmonic quadratic freedom. Polynomial/secular or
more general distributional coefficient freedoms are outside this fixed-
frequency nonsecular class and are not excluded.

## 4. Explicit survivor through cubic order

Let `mu=9104/235`. Define the regular complement V1 using the polynomial
inverse that takes values0,−1/12,−1/24 at x=−12,0,12 respectively. Then

    (12+P_1)V1=-(F1-R).

The third harmonic has an exact11-term V3 with
`(12+P_3)V3=-F3`; its cyclic inverse denominator is13824.
Since `Phi(f wedge)T=12iT`, an explicit third-order term is

    A3 = c |c|² [V1+i mu z T] exp(iz)
         + c³ V3 exp(3iz) + conjugate.                 (3)

The derivative of the secular term contributes `-12 mu T=-R`, so the
entire cubic residual vanishes. Every coefficient is checked exactly.
Polynomial times real plane wave is smooth and globally tempered. It is
bounded on each compact spacetime set, but this perturbation is not uniformly
bounded in z or globally spatial L2. Ordinary perturbation theory is not
uniform when `epsilon² |c|² |z|` becomes large.

Equivalently, replacing the leading phase by

    z -> [1+epsilon² mu |c|²]z                          (4)

and retaining V1,V3 reproduces(3) through cubic order. This is an equation-
determined real correction **within radial phase rescaling**, not a unique
selection among all covector deformations. It rescales the normal momentum6
as well as the time component. It is not preservation of the original exact
fixed John range, a nonlinear CW admission theorem, an all-order resummation,
or a physical clock/energy prediction. Its coefficient is dimensionless in
the held kappa12 fixture; physical units remain unselected.

## 5. Verification, linkage and next condition

- [Exact probe](../../tests/program-focus/john_cubic_continuation_probe.py):
  30 checks, deterministic [certificate](../../lab/process/john-cubic-continuation-certificates.json).
- [Finite Lean lemmas](../../Lean/GUFormalization/JohnCubicContinuation.lean):
  projected-forcing obstruction, nonzero residue, phase normalization,
  projection polynomial and third-harmonic denominator. These do not certify
  the Clifford assembly, source bridge or nonlinear PDE existence.
- [Two specialists and hostile review](../../lab/process/hostile-reviews/2026-12-03-john-cubic-continuation-review.md).

`linkage`: the same actual John seed and native nonlinear vertex used in
current/graph work now determine a cubic phase cost. The old quadratic
identities survive; exact fixed-frequency completion does not. No physical
positivity, record or matter-family item closes. `close_match`: secular
perturbation/phase correction, used only as an algebraic diagnostic.

Next decision-relevant input is a specified nonlinear completion class for
this phase-deformed family with a convergence or uniform remainder estimate.
If revisited, test its solvability conditions rather than assuming the cubic
phase correction extends to all orders. The present result does not reopen
bar variants or move this above source-required selection or the LC cadence.
One scientific increment209->210, LB-CLASS112->113; no source, matrix-cell,
ledger, pillar or physical-choice-budget change.
