---
status: exploration
created: 2026-12-14
updated: 2026-12-14
doc_type: structural-result
program_target: LB-CLASS
tier: T1
expected_delta: A finite complete all-clock leading-symbol test and an inherited-balance discriminator.
actual_delta: ESTABLISHED a 735-value sufficient and necessary test; RULED OUT the inherited three-seed balance as all-clock cancellation.
class_covered: D2 leading order-h metric fourth-order coefficient at eta, compact Lorentz-fibre regulators and the fixed proof-only SO3 orbit mixture.
premises:
  - d2-fibre-moment-2026-12-13.md
  - d2-matrix-cone-2026-12-13.md
  - d2-moment-realization-2026-12-13.md
source_bridge:
  status: conditional
  reason: Repository D2 coefficient only; no SOURCE or class-C hosting bridge.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
kill_condition: An exact nonzero inherited-balance channel excludes that balance only.
---

# All-clock leading D2 moment test

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md).

## Result and selection

**ESTABLISHED:** 35 fixed timelike clocks and 21 spatial amplitude-pair entries at each give a complete test for simultaneous cancellation of the leading metric symbol by one fixed compact regulator. **RULED OUT:** the existing three-seed SO3 orbit balance as an all-clock balance. **UNDETERMINED:** existence of another full-dimensional smooth compact region cancelling all clocks; the missing object is a positive balanced spanning relation for the simultaneous native coefficient map, or a separating functional excluding it.

program_target: LB-CLASS; tier: T1. expected_delta: finite complete test and inherited-balance diagnostic. actual_delta: those two objects supplied; no matrix-cell or intersection status change. The prior [moment realization](d2-moment-realization-2026-12-13.md) and [quick connections](quick-connections-2026-12-13.md) name this exact next condition. The changed fact is the new nonzero cross-clock coefficient, not a new regulator choice. Existing broad class-C hosting tasks remain untyped; this is an eligible derivative-order prerequisite. Next slot is LC367 under existing rules; no capped exterior reopened.

Basis: `d4bc749e0f3fc58314c2ec9f536d8499ab60f401`; criteria and E/R/U forecast .10/.80/.10 published in `df6d6a0a1` before calculation. [Preregistration](../../lab/process/d2-all-clock-test-preregistration-2026-12-14.json), [exact probe](../../tests/program-focus/d2_all_clock_test_probe.py), [certificate](../../lab/process/d2-all-clock-test-certificates.json). Forecast outcome RULED OUT, Brier .06, binds the inherited balance only.

## Typed objects and inherited grammar

```gu-typed-objects
result: finite polynomial cancellation criterion and inherited orbit-mixture defect
carrier: real symmetric metric amplitudes on K95 Lorentz fibre; spinor-derived coefficient LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: real symmetric principal coefficient B, not energy or physical state ON=metric-amplitudes
real_structure: real metrics and covectors, independent complex fermion bars unchanged
grading: derivative degree four and leading order h
action_owner: repository-construction -- D2 primitive metric coefficient S_w plus S_F
target: integrated simultaneous coefficient test MAP-TYPE=intertwiner
```

Use eta=diag(-1,1,1,1). The [fibre-moment owner](d2-fibre-moment-2026-12-13.md) supplies

\[
 B_{y,\xi}(p,r)=\tfrac12 y^{\mu\rho}y^{\nu\sigma}
 K_y(\Omega_{\mu\nu}(p),\Omega_{\rho\sigma}(r)),\qquad
 K_y(U,V)=\operatorname{tr}(y^{-1}Uy^{-1}V)-\tfrac12\operatorname{tr}(y^{-1}U)\operatorname{tr}(y^{-1}V).
\]

Here Omega=R^T y+yR and R is the flat linearized Levi-Civita curvature symbol, quadratic in xi. The native leading coefficient is q1=−39B/2, density rho=8|det y|^−2. No action, density, norm, state law or physical region is selected. Compactness is within the nondegenerate Lorentz fibre, so coefficient integration is finite.

## A finite complete criterion

Let F(xi;p,r)=integral_V rho B_y,xi(p,r) dy with the **same V at every clock**. It is homogeneous quartic in xi and bilinear symmetric in the two constant metric amplitudes. Its curvature-symbol kernel includes p=xi tensor v+v tensor xi: substituting into linearized curvature gives zero identically. This is a symbol identity, **not a proved first-class gauge reduction**.

On xi0=1 choose v0=p00/2 and vi=p0i−xi p00/2. Subtracting xi tensor v+v tensor xi yields a unique representative with p0mu=0. Thus testing the six spatial symmetric amplitudes, including their 21 polarized pairs, suffices at each such xi. Each of those entries is a polynomial of total degree at most four in the three spatial xi coordinates.

Freeze the 35 nodes xi=(1,a/8,b/8,c/8), with nonnegative integer a+b+c<=4. All are eta-timelike because a²+b²+c²<=16<64. The Newton basis products binomial(8xi1,i) binomial(8xi2,j) binomial(8xi3,k), i+j+k<=4, have evaluation matrix triangular by total degree with identity diagonal blocks: a componentwise larger multi-index has at least as large total degree, with equality only for identical indices. Its exact determinant is 1. Therefore evaluation at these nodes is unisolvent.

If all 735 values vanish, each of the 21 polynomials vanishes identically. The symbol-kernel representative establishes vanishing for arbitrary amplitudes on xi0=1. Homogeneity extends this to xi0 nonzero, and polynomial continuity extends it to xi0=0. Conversely all-clock vanishing implies all test values vanish. This proves necessity and sufficiency. **735 bounds the number of scalar tests; the independent dimension of the native image has not been computed.** Nor does the theorem by itself construct a cancelling V.

## The inherited mixture fails

Reuse exactly the [matrix-cone owner's](d2-matrix-cone-2026-12-13.md) metrics

\[
 y_0=\operatorname{diag}(-2,1,1,1),\quad y_1=\operatorname{diag}(-4,1/4,1,1),\quad
 y_2=\begin{pmatrix}0&1&0&0\\1&0&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix}
\]

and SO3 Haar orbit weights 16/21,128/567,1. These are **proof-only lower-dimensional orbit mixtures**, not the smooth region built by the earlier existence proof and not an adopted physical measure. Density is constant on each orbit; if the integral notation includes rho, inverse seed densities must explicitly be absorbed into the mixture's positive masses to recover these same B weights. Here rho=(2,8,8), so those density-absorbed masses are (8/21,16/567,1/8).

For p=diag(0,1,1,1), spatial rotation leaves p invariant. Covariance of the tensor contractions converts the orbit average at fixed xi into the sphere average of spatial xi for the fixed seed. Write xi=(t,z), r²=|z|². Odd moments vanish, E[z_i²]=r²/3, E[z_i⁴]=r⁴/5, E[z_i²z_j²]=r⁴/15. The exact averages are:

| Seed | Average B(p,p) |
|---|---|
| y0 | 3t⁴/8 − r²t²/2 |
| y1 | 243t⁴/32 − 375r²t²/16 + 111r⁴/20 |
| y2 | −2t⁴ + 4r²t²/3 − 2r⁴/15 |

Their weighted sum is

\[
 -\frac{820}{189}r^2t^2+\frac{1058}{945}r^4.
\]

At e0 it is zero, as already owned. At the preregistered timelike clock (1,1/8,0,0) it is **−14519/215040**, hence the corresponding q1 value is **188747/143360**. The inherited balance does not extend across clocks. No metric, weight or test clock was retuned. This does not exclude another orbit mixture or a full-dimensional region, and does not evaluate the prior nonconstructively obtained regions at a second clock.

## Validation and continuation

Exact probe: 16 checks, including native fixed-clock inheritance in the scalar p=diag(0,1,1,1) channel for all three seeds, quartic degree, curvature kernel, representative identity, interpolation determinant and nonzero witness. Limited [Lean controls](../../Lean/GUFormalization/D2AllClockTest.lean) check scalar arithmetic only; they do not formalize the native tensor derivation or the interpolation theorem. General quarticity and completeness use the written tensor-degree and interpolation arguments, not an exhaustive tensor check. T1 independent review is recorded in the [review note](../../lab/process/hostile-reviews/2026-12-14-d2-all-clock-test-review.md).

The operational dependency is an **owned coefficient map uncomputed**: determine its independent all-clock span and, relative to that span rather than the redundant 735-coordinate space, whether its image admits a positive balanced spanning combination or a fixed separating functional. That is the next scientific discriminator, subject to ordinary selection and LC precedence; no run is authorized merely by this continuation. A common action/state/domain/boundary/evolution/readout realization remains UNDETERMINED and is not supplied by coefficient cancellation.

## Plain-English closeout

The known balance cancels one clock but fails another, so it cannot supply the all-clock rule. We now have a finite exact checklist for that stronger question. The most informative next test is whether the simultaneous coefficient map admits a positive balance at all, or has a separating obstruction. This result concerns only the leading D2 coefficient and leaves finite coupling, physical positivity and other regions open.
