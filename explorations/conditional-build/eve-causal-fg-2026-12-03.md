---
title: Observed-cone propagation and the tilt/boost distinction
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: BET-2PLUS1
tier: T2
expected_delta: Separate finite propagation of the completed base equation from nonlocal ambient admission and the physical fermion-domain gap.
actual_delta: The completed base-only toy has speed-one domain of dependence with bounded local lower terms without CW; no native CW-to-fermion causal domain is derived. Tilt metric variations and normal rotations are not uniformly Lorentz boosts.
class_covered: Constant principal completed 9D toy with base dependence and locally bounded zeroth-order insertions; algebraic K95 base Clifford control; scalar fixed-normal-frequency spectral comparator.
premises:
- explorations/conditional-build/fermion-instability-origin-2026-11-29.md
- explorations/conditional-build/cw-fullsystem-domain-2026-11-27.md
- explorations/conditional-build/tilt-block-annotation-2026-12-01.md
- explorations/conditional-build/physical-state-constraints-2026-12-03.md
source_bridge:
  status: conditional
  reason: No physical-state or coupled CW admission map, action-derived energy or causal physical current is selected.
kill_condition: A non-positive base symmetrizer or super-cone principal characteristic would defeat the base propagation assertion; absent native joint admission makes the ambient comparison UNDETERMINED.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# F/G result

program_target: BET-2PLUS1
tier: T2
expected_delta: Determine what actually enforces observed-cone propagation on the held fermion coefficient equation.
actual_delta: Base principal Clifford algebra supplies finite propagation; CW is not needed for that restricted equation. The ambient physical-domain question remains open.

| Test | Three-state result | Scope |
|---|---|---|
|F completed base-only coefficient evolution|**ESTABLISHED**, propagation speed at most 1|Full toy coefficient carrier, constant principal part and bounded local lower/John insertions; no CW imposed|
|F unrestricted ambient Cauchy problem|**RULED OUT** as a general well-posed base-time problem in the held principal class|Negative normal squares retain arbitrarily fast Fourier growth; reuse existing result|
|F native CW-admitted matter has observed-cone propagation|**UNDETERMINED**|Connection admission is not a specified coupled fermion domain|
|F stable scalar spectral projection is local|**RULED OUT**|Explicit projector tails; not a signalling claim|
|G genuine observed Lorentz boost rapidity|**ESTABLISHED**, v=tanh(rho), abs(v)<1|Standard exact Lorentz-matrix identity|
|G metric tilts, or all normal pairs touching T, are those boosts|**RULED OUT**|Metric tangents have the wrong type; the 24 normal generators include 6 compact rotations|

```gu-typed-objects
result: observed-cone coefficient propagation triage
carrier: completed toy form-spinor carrier with base dependence; full K95 base Clifford algebra control LAYER=ambient+observed BRIDGE=held-base-dependent-coefficient-equation CHIRALITY=S-FULL-DIRAC
pairing: auxiliary positive matrix G for estimates, not action-derived physical bar ON=coefficient_carrier
real_structure: complex coefficient equation with ordinary auxiliary adjoint
grading: base versus normal principal derivatives, not physical gauge sectors
action_owner: repository-construction -- completed held operator, no physical quotient selected
target: finite propagation and missing coupled admission MAP-TYPE=intertwiner
```

**GU-COMPARATOR-ROUTING — scope before inference.** `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). Neither ordinary chiral-family counting nor a physical particle spectrum is tested. EVE, rapidity and stable spectral restriction remain comparators; no physical rule is imported.

## Preflight and owner boundary

Basis d9a19f49e, due counter215 LC slot, BET-2PLUS1 (all three bets tied at13/24 before this run). One specialist review, exact coefficient checks, no scientific matrix absorption. The scientific target is the missing **physical fermion admission/readout bridge**, not a new cosmology task. `observer_readout_premise`: local coefficient F/M readouts and J embedding, not a global positive physical observer. `property_layer`: base PDE domain of dependence versus ambient state admission versus physical-current causality.

Reuse [instability origin](fermion-instability-origin-2026-11-29.md), [full connection CW domain](cw-fullsystem-domain-2026-11-27.md), [physical-state constraints](physical-state-constraints-2026-12-03.md), and [A/B](eve-causal-ab-2026-12-03.md). No new stationary seed, lower completion, positive ruler or quantum state is proposed. Criteria fixed before computation: base finite propagation requires a common positive symmetrizer and speed bound; a native CW comparison requires an actual coupled domain map. Nonlocal projector tails and group velocity alone do not establish faster-than-light communication.

## F — the base equation already has a light cone

In the owned 9D toy, keep all coefficient slots and write the completed base-dependent equation

    partial_t u + N1 partial_1 u + N2 partial_2 u = B(t,x)u.

B includes the owned nonzero shape lower term and any actual John coefficient insertion insofar as it acts as a locally bounded zeroth-order multiplier. This statement holds on bounded spacetime regions where those coefficients are bounded. It is a statement about that coefficient PDE, **not proof that base dependence is invariant under the full interacting ambient equations**. No normal derivatives are retained in this restricted equation.

The exact principal identities are Ni²=I and N1N2+N2N1=0. Use a faithful auxiliary Hermitian Clifford realization: positive normalized generators are Hermitian, negative ones skew-Hermitian. The probe implements that adjoint on the rational Clifford coefficients (and transposes coefficient slots); no physical bar is asserted. Define

    G = (I + N1†N1 + N2†N2 + (N1 N2)†(N1 N2))/4.

Thus G >= I/4 and Ni†G=GNi. For a unit observed spatial covector n, N(n)²=I and N(n) is G-self-adjoint, giving eigenvalues ±1 and flux bound

    abs(u†G N(n)u) <= u†G u.

Writing e=u†Gu and f_i=u†GNi u gives

    partial_t e + div f = u†(B†G+GB)u <= C e

on each bounded region. Fix a bounded backward speed-one cone and integrate over its shrinking spatial balls. The boundary contribution is nonpositive by the flux bound; one finite C bounds B on this compact cone. Gronwall shows that zero data on its base give zero solution in its interior. Applying this to cones whose bases miss the initial support proves that compactly supported initial data remain inside their observed speed-one causal development. No bound on B over an unbounded exterior is assumed. The native shape lower term is explicitly nonzero and **not G-skew**, so this estimate permits local exponential amplitude growth. Finite propagation is not stability or a conserved physical energy.

The same argument applies algebraically to the owned K95 base principal identities with three spatial Ni: average over the eight ordered products, giving G>=I/8 and N(n)²=|n|²I. This confirms the dimension-independent base statement without a new full-carrier spectrum. The toy's normal N6²=-I/2 remains; no ambient positivity result follows. Algebraic local F/M readouts cannot enlarge support, but history-dependent graph maps, spatially nonlocal readouts and the physical current need separate analysis.

**Result:** lower-order growth does not imply superluminal propagation. CW is unnecessary for this restricted base equation. Full ambient well-posedness and the physical domain remain different questions.

## F — what a spectral admission control does and does not show

The owned unrestricted ambient principal symbol has negative normal squares and unbounded growing packets. The connection all19 CW core is a specifically defined chosen-time domain, not automatically the domain of the completed fermion equation. The transfer to matter remains unbuilt; no native admitted signal cone can be declared.

As a scalar principal-symbol comparator only, fix one negative normal Fourier frequency b>0. Then omega²=k²-b². Retaining the real-frequency region abs(k)>b gives the spatial projector kernel

    P_b(x) = delta(x) - sin(bx)/(pi x).

This kernel is nonlocal. In this fixed-normal-frequency fiber, nonzero compactly supported base data cannot already have that spectral gap: their Fourier transform is entire and would vanish on an interval. A projection of localized data generally has tails **at the preparation time**. Also (d omega/dk)²-1=b²/(k²-b²)>0; that is a group-velocity identity, not a front-velocity experiment. Neither fact proves that a localized admissible intervention sends a signal outside the observed cone. This is not the nineteen-shell bosonic CW rule and is not adopted as a fermion rule.

The missing test input is an interaction-compatible joint connection/fermion domain, its admissible localized interventions and a physical causal readout. Without it, the requested unrestricted-versus-native-CW matter comparison is UNDETERMINED.

## G — rapidity belongs to a typed boost

For the observed Lorentz 2-plane,

    L(rho) = [[cosh rho, sinh rho], [sinh rho, cosh rho]],
    L^T diag(-1,1) L = diag(-1,1),  v=tanh rho,
    1-v²=sech² rho>0.

These identities establish the usual speed bound at finite real rapidity. As A/B shows, the metric tangent h01 is not this mixed-index generator: the boost has zero metric variation, while h01 changes fixed null vectors.

For a normal orthogonal generator on a pair with diagonal weights si,sj, R_ij²=-si sj I on that pair. Opposite signs give hyperbolic generators; same signs give compact rotations. Consistent normalization does not change that distinction.

| Normal signature / set | Hyperbolic pairs | Compact pairs |
|---|---:|---:|
|Toy (3,3), touching the two-dimensional tilt block|6|3|
|Toy, not touching tilt block|3|3|
|K95 fibre (6,4), touching T|18|6|
|K95, not touching T (the owned A1 kernel)|6|15|

The inherited kernel identification comes from the [tilt-block annotation](tilt-block-annotation-2026-12-01.md), sections 1–3; pair counting alone does not establish it. The 24/21 split is therefore **not** a boost/rotation split. Rotations between two tilt directions or between a tilt and the trace are compact. Trace-positive boosts occur inside the 21-dimensional kernel. These are normal-metric algebra counts, not claims that their flows act as observed spacetime boosts or gauge transformations. The toy pair labels are a counting analogue, not a recomputed toy A1 kernel.

## Postflight

72 exact checks in [probe](../../tests/program-focus/eve_causal_triage_probe.py), [certificate](../../lab/process/eve-causal-fg-certificates.json), plus the written energy argument. An assertion initially compared equivalent rational expressions syntactically; it was corrected to simplify their difference to zero. A/B was rerun and its provenance hashes refreshed; its scientific result is unchanged.

`linkage`: the base principal Clifford algebra serves coefficient positivity estimates and causal propagation, but supplies neither the missing physical bar nor the ambient admissible domain. `close_match`: symmetric-hyperbolic energy estimates and nonlocal spectral projection, not EVE reconciliation. Priority unchanged: full Dirac analysis, then the derived physical-state/current test. Choice-budget0; no source, ledger, pillar or matrix-cell verdict. [Specialist review](../../lab/process/hostile-reviews/2026-12-03-eve-causality-review.md).
