---
title: Actual D2 coefficients determine compatible formal normal jets
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: 73ba7d5c6581550e36527f95917f4f208c3be9ee
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide whether actual variable coefficients impose further finite-order normal compatibility constraints in the invariant imaginary connection sector.
actual_delta: ESTABLISHED unique formal normal extension from compatible value data; convergence and actual solution domain UNDETERMINED.
class_covered: Smooth local D2 zero-matter stationary own-wedge small-h germ, invariant imaginary connection tangent sector, nonnull base conormal, uniformly invertible normal kernel compression.
premises:
- explorations/conditional-build/d2-reduced-symbol-2026-12-16.md
- explorations/conditional-build/wedge-coupled-sector-2026-11-28.md
- explorations/conditional-build/d2-stationary-conjugation-2026-12-19.md
source_bridge:
  status: conditional
  reason: Same-action local formal tangent solutions only, not an admitted physical domain or SOURCE identification.
kill_condition: An in-class extra independent normal compatibility condition defeats formal free-image-value extension.
---

# No new finite-order normal obstruction in this sector

**ESTABLISHED:** on the declared actual D2 background, arbitrary smooth image-value data determine one compatible formal normal jet sequence in the invariant imaginary connection sector. The kernel value is reconstructed, not independently free. Moving projectors and inverse derivatives are retained. **UNDETERMINED:** convergence, an actual variable-coefficient solution for these data, well-posedness, and a physical admission domain.

Held K95; K77 unused control. No new action, state, density, norm, physical clock or boundary realization. Scientific matrix cells/intersections, SOURCE, grade, ledger verdict, caps, bets and priorities unchanged.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md).

program_target: LB-CLASS; tier: T2; expected_delta: formal variable-coefficient trace compatibility; actual_delta: ESTABLISHED formal extension, actual domain UNDETERMINED.

```gu-typed-objects
result: unique compatible formal normal jet sequence
carrier: native imaginary primary-minus connection one-forms; other tangent fields zero LAYER=ambient CHIRALITY=N/A
pairing: inherited indefinite real trace/form pairing ON=local-linearized-fields
real_structure: i times real Clifford grades 0,3 mod4, as a real vector space
grading: normal kernel/image amplitudes, not differentiation directions or physical gauge quotient
action_owner: repository-construction -- unchanged D2 zero-matter own-wedge stationary germ
target: formal trace reconstruction MAP-TYPE=intertwiner
```

## 1. Selection and owned premises

Ordinary B418/LB269 follows the [frozen analytic extension](d2-frozen-trace-2026-12-19.md). LC419 is next due. The uncovered question is whether varying the actual coefficients creates another normal constraint before convergence is even considered. This supplies a formal compatibility bridge for U01/ROR42; it cannot change a physical matrix cell. Full metric-domain hosting remains separate. No capped exterior is reopened.

[Preregistration](../../lab/process/d2-variable-jets-preregistration-2026-12-19.json) was published at `115183b53` before computation: E/R/U=.80/.03/.17, verification-informed. The bounded test is an invariant proof plus at most40 exact controls through normal order5. The completed probe has26 controls through order4, with no native finite-matrix substitution.

The [exact reduced-symbol owner](d2-reduced-symbol-2026-12-16.md), §§2–3, gives the differential kernel/image reduction, with smooth moving inclusions and projectors. [Coupled-sector §2](wedge-coupled-sector-2026-11-28.md) gives pointwise vanishing of the metric/imaginary-connection mixed Hessian before integration. [Stationary conjugation](d2-stationary-conjugation-2026-12-19.md) fixes the same real native branch, not the W2 sheets. Thus metric, real connection and matter/bar tangent fields may all be zero in this sector. The epsilon row follows by the owned Noether identity, not a new independent equation. The scoped stationary premises are those of [D2 §5](d2-common-functional-2026-12-08.md), including its fixed product regulator.

Fix a compact local chart, a smooth nonnull base normal coordinate t, and sufficiently small nonzero h with the full kernel compression invertible throughout the chart. This is not a numerical kappa12 assertion. Work in smooth transverse germs and formal Taylor series in t; analyticity in coupling h is not coordinate analyticity.

## 2. Exact reduction, not frozen coefficients

In smooth normal kernel/image frames write the independent homogeneous connection rows as

    C q + D r = 0,
    B q + E r = 0,       E = A partial_t + E_tan.

C and A are invertible order-zero maps; B,D have tangential order at most1. All frame/projector derivatives are included. Put

    K = -C^-1 D,
    H = -A^-1 (E_tan - B C^-1 D).

Then the exact local equations are

    q = K r,            partial_t r = H r.                 (1)

K has tangential order at most1 and H at most2. Products are differential compositions: B differentiates C^-1 and the moving inclusions. The full kernel compression C is retained, not its mass-only approximation. Pointwise sector decoupling makes the other independent coupled tangent rows zero. Equation(1) is an extraction from the owned reduction, not a claim that this whole-system reduction is new.

## 3. Formal compatibility theorem

Write ordinary Taylor coefficients (derivatives divided by factorials)

    H = sum_j t^j H_j,     K = sum_j t^j K_j,
    r = sum_n t^n r_n,     q = sum_n t^n q_n.

For arbitrary smooth transverse image germ r_0, coefficient comparison gives

    r_(n+1) = (1/(n+1)) sum_(j=0)^n H_j r_(n-j),
    q_n     = sum_(j=0)^n K_j r_(n-j).                       (2)

Induction defines every coefficient uniquely and verifies both rows coefficientwise. Conversely every formal solution satisfies(2). Therefore initial values (q_0,r_0) are compatible exactly when q_0=K_0 r_0; there is no further finite-order condition on the free smooth image germ. Prescribed higher jets are admissible formally exactly when they obey(2). The safe derivative bounds are at most2n transverse derivatives of r_0 for r_n and at most2n+1 for q_n. These are upper bounds, not physical degree counts.

This is a statement over smooth germs with formal normal Taylor coefficients. It neither asserts that the Taylor series converges nor that the background equals its Taylor series. The coefficients of all moving frames and inverses are differentiated in(2).

## 4. Finite-jet realization and gluing limit

For N>=1, let r^[N]=sum_(n=0)^N t^n r_n, using(2), and reconstruct q=K(t)r^[N] with the exact smooth K. The kernel row vanishes exactly. The independent image residual is O(t^N), and both fields have the prescribed compatible jets through degree N. The finite truncation is not an exact solution.

The dependent epsilon/Noether row can differentiate that residual and hence be only O(t^(N-1)). One additional coefficient is needed if that differentiated row must vanish to the same requested order. This distinction is checked explicitly in the control.

Across a single face, equal r_0 and identical coefficient germs imply equal formal jets for extensions satisfying the recurrence. If coefficient germs differ, equality of r_0 alone does not suffice. Nothing here treats corners, lateral data, global gluing, or convergence of either extension. The [current/trace pullback](d2-schur-current-2026-12-19.md) is reused without a positive-flux assertion. Eliminated coefficient amplitudes are not the fibre's negative derivative directions.

## 5. Exact controls and convergence countercontrol

[Probe](../../tests/program-focus/d2_variable_jets_probe.py) and [certificate](../../lab/process/d2-variable-jets-certificates.json) record26 exact checks, with source hashes. A small variable-coefficient descriptor tests recurrence, exact kernel reconstruction, every independent residual coefficient below degree4, and derivative bookkeeping. Planted omission of an inverse derivative, frozen normal coefficients, inconsistent first jet, and unequal coefficient germs all produce nonzero defects. These controls test the algebra; the native transfer is the invariant proof above, not an identification of this small descriptor with D2.

The heat equation u_t=u_xx with analytic initial datum 1/(1-x) has formal time coefficients at x=0

    a_n=(2n)!/n!,     a_(n+1)/a_n=4n+2.

The time series has zero radius. This control only rejects the inference formal recurrence implies convergence. It is not native D2 and does not satisfy the previous frozen constrained-pencil determinant hypotheses. The earlier frozen analytic theorem remains intact; transferring its estimates to actual varying coefficients remains the missing step.

## 6. Outcome and continuation

**ESTABLISHED:** actual variable-coefficient formal normal extension in the declared invariant sector; no new finite-order independent normal constraint beyond value reconstruction and recurrence. **UNDETERMINED:** a convergent extension and an admitted same-action domain. No unrestricted coupled metric statement follows.

The next scientific target after LC precedence is an actual variable-coefficient existence/estimate with reconstructed traces: determine whether the native constrained structure supplies an analytic or other declared function-space estimate. If that step is not typable, name its missing estimate rather than repeating a formal recurrence. The real metric sector additionally retains its integrated constraints. Counter419/LB270 after this run; LC419 due, no reprioritization.

Review: [independent T2 specialist acceptance](../../lab/process/hostile-reviews/2026-12-19-d2-variable-jets-review.md).
