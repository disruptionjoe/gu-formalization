---
title: The owned John kernel survives quadratic vertices but not unrestricted ambient propagation
status: exploration
doc_type: structural-result
created: '2026-12-09'
program_target: LB-CLASS physical-state requirements
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Determine full ambient and actual quadratic preservation of the already owned 128-dimensional first-John-vertex kernel without fitting a new polarization.
actual_delta: RULED OUT unrestricted ambient K preservation and nonzero ambient L2 persistence; ESTABLISHED preservation by the three owned quadratic vertices with nonzero internal action. Tilt/trace negative squares remain.
class_covered: Fixed polarization imK of frozen K95 E1920, Kslot6=-gamma6 and Kslot7=gamma7, full lower L retained; ambient spatial R13 Lebesgue L2 versus functions independent of coordinates6,7 and the owned base-space model. Prescribed native John corrections through quadratic order, not a common backreacted solution.
premises:
- lab/process/kernel-preservation-preregistration.json
- explorations/conditional-build/selection-rule-2026-12-04.md
- explorations/conditional-build/native-graph-preservation-2026-12-01.md
- explorations/conditional-build/john-support-orbits-2026-12-08.md
source_bridge:
  status: conditional
  reason: This fixed coefficient polarization and ambient Lebesgue L2 domain are repository candidates, not a SOURCE-derived physical state space. No common action, boundary and physical current is identified.
kill_condition: Any exact native generator or interaction leakage rules out full unrestricted preservation of this fixed K only. This does not exhaust moving or frequency-dependent polarizations or different domain measures.
---

# An interaction-preserved polarization still needs a domain

program_target: LB-CLASS
tier: T1
expected_delta: Test the existing polarization left open by the support-orbit theorem.
actual_delta: Exact ambient leakage and quadratic preservation; physical realization remains UNDETERMINED.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). No new action, polarization, norm, background or physical datum is adopted. F/M/J are coefficient task maps, not physical detectors.

```gu-typed-objects
result: exact preservation and ambient leakage of the owned John vertex kernel
carrier: imK isomorphic to S128 inside completed E1920, ambient spatial R13 or explicitly base-only model LAYER=ambient BRIDGE=owned-coefficient-embedding CHIRALITY=S-FULL-DIRAC
pairing: auxiliary Fourier L2 uses spatial Lebesgue measure; no physical positive form supplied ON=coefficient_fields
real_structure: complex spinor coefficients, real spatial covectors, owned primary-minus John connection grammar
grading: raw Clifford indices and connection perturbation order; no gauge grading inferred
action_owner: repository-construction -- frozen completed operator and printed John adapter; no simultaneously backreacted solution
target: fixed K tangency under full lower propagation and actual quadratic multipliers MAP-TYPE=intertwiner
```

## 1. Frozen candidate and decision

[Preregistration](../../lab/process/kernel-preservation-preregistration.json) at `a6d122a5d` preceded computation. E/R/U=.15/.70/.15 targets **unrestricted ambient preservation of this fixed K and the named interactions**. Counter314 selects regular LB-CLASS; LC is next at315. No D/E cap is reopened. The previous [support-orbit theorem](john-support-orbits-2026-12-08.md) left polarized spaces open, rather than claiming every state follows its support orbit.

The [selection-rule owner](selection-rule-2026-12-04.md) supplies

    (Ku)6=-gamma6 u, (Ku)7=gamma7 u, other slots=0,
    J_K z=gamma7 z7/2, J_K K=I128.

It already owns annihilation by the original first-order John pair and invariance at k4=-6,k10=5 with a reduced generator squaring to -11I. That single momentum is a control, not evidence of ambient-domain preservation. We do not retune K or choose a stable polarization. The [native graph owner](native-graph-preservation-2026-12-01.md) supplies three actual quadratic connection corrections, whose inhomogeneous printed-equation residuals are freshly verified.

## 2. Exact ambient leakage and its class consequence

Let P=KJ_K (an algebraic projection, not an orthogonal projection), raw Clifford weights d6=d7=2, and N_a the held time-normalized principal matrices. Write

    W_a=(I-P)N_aK,  W_L=(I-P)LK.

Exact full-carrier calculation gives

    LK=0; W_a=0 for every spatial a except 6 and 7.

Using orthonormal spatial covector coordinates, the leakage of the principal symbol is W(k)=sqrt(2)(k6 W6+k7 W7). Its output slot0 is the 128 by128 operator

    W(k)_0 = sqrt(2)/24 (k6 gamma6-k7 gamma7),
    W(k)_0^2 = (k6^2+k7^2)/144 I128.                 (1)

The Fourier generator can carry an additional common factor +/-i, depending on convention; this leaves the kernel unchanged. Equation(1) is verified directly with the native Clifford product and independently from gamma6^2=gamma7^2=2 and anticommutation. For real k, W(k)_0 is invertible whenever (k6,k7)!=(0,0). Therefore there are **no exceptional spinor polarizations** that cancel leakage at such a frequency. If k6=k7=0, every W_a contribution vanishes, and K is preserved.

**ESTABLISHED:** for the free frozen full-lower ambient equation, a coefficient history constrained to K at every time can only have Fourier support on

    Z={k in R13: k6=k7=0}.                           (2)

For strong solutions this follows by differentiating the constraint and Fourier transforming; the same support conclusion holds for tempered spatial distributions when the evolution and K constraint are defined. Arbitrary non-tempered distributions have no assumed global Fourier transform and are not covered. Because Z has ambient Lebesgue measure zero, a spatial L2 field supported there is zero. Thus **RULED OUT in class:** any nonzero persistent imK-valued ambient Lebesgue-L2 history. This does not use an instability estimate or treat slot labels as gauge directions.

All named John vertices below map K into K pointwise, so their multiplication terms contribute zero to (I-P) evolution. They cannot cancel W(k) for a history that remains in K. Thus this necessary condition also holds for the truncated prescribed generator built from these actual vertices through quadratic order. This is not a nonperturbative coupled-solution theorem or an exclusion of amplitude-dependent deformations of K.

**Survivors:** fields independent of coordinates6,7, suitable distributions supported in Z that also satisfy W(k) uhat=0 (for example order-zero delta support), periodic-normal zero modes, or base-only fields are different domain classes. Support in Z alone is not sufficient for arbitrary distributions: k6 times a k6-derivative of delta is nonzero. They can be nonzero. We do not adopt one or infer that its measure/boundary law is native. With the named connection profiles independent of coordinates6,7, their multiplication also preserves that independence. A compact-normal interpretation needs its own geometry and boundary realization.

## 3. Quadratic interactions preserve the polarization but do not vanish

All three corrections constructed by `native_graph_preservation_probe.john_vertices` retain the native kappa12 inverse and full lower connection equation. The baseline phase is f=(1,1,6) on legs0,1,4. Its three fixed partners on legs0,1,2,10,4 are (1,-1,1,1,6), (-1,1,1,1,6), and (1,-1,-1,-1,6). No partner was chosen after this computation.

| Native map | Annihilates K? | Preserves K? | Three-state result |
|---|---|---|---|
| Original first-order real/imaginary quadratures | Yes | Yes | ESTABLISHED, exact reuse check |
| Both signed modes from john-support-orbits | Yes | Yes | ESTABLISHED, fresh full-vertex calculation |
| Quadratic correction0, real/imaginary | No / No | Yes / Yes | ESTABLISHED, exact native residual and tangency |
| Quadratic correction1, real/imaginary | No / No | Yes / Yes | ESTABLISHED, same scope |
| Quadratic correction2, real/imaginary | No / No | Yes / Yes | ESTABLISHED, same scope |

For example, let Q0R be the real quadrature of correction0. Its reduced action is

    J_K Q0R K = -87640/411 gamma0 != 0,
    Q0R K = K (J_K Q0R K).                            (3)

The complete six reduced quadrature matrices are in the certificate. Checking real and imaginary parts separately ensures preservation for their actual oscillating combination. It does not claim that these isolated corrections constitute an exact finite-strength nonlinear solution. The new support-orbit pair's own quadratic cross-correction is **not** one of these three and is not tested here. Likewise, the previous selection-rule identity G2K=0 concerns feedback from its original first-order pair at its fixed momentum; the present nonzero quadratic actions concern different cross-pair connection corrections. Neither identity replaces the other or supplies a coupled finite-strength spectrum.

The named readout satisfies FK=0; accordingly FQK=0 for all checked quadratic Q. This is **F invisibility**, not invisibility to all owned covers or a physical gauge proof. A coefficient polarization can remain hidden to F while having nontrivial internal dynamics at the next order. First-order annihilation must not be extrapolated to zero interaction at every order.

## 4. Surviving principal obstruction and base-space control

For a not in {6,7}, write R_a=J_K N_a K. The exact formula is

    N_a K=K R_a, R_a=gamma0 gamma_a/d_a, R_a^2=1/d_a I128.     (4)

In particular R10^2=-I/2 and R13^2=-I/4. Thus removing the two positive-direction frequencies6,7 leaves the tilt and trace negative squares intact. The preserved polarization has **not** derived positivity. If a positive Hermitian G made one such R self-adjoint, then

    <Ru,Ru>_G=<u,R^2u>_G=-c <u,u>_G <0 (u!=0,c>0),

a contradiction. **RULED OUT:** a common pointwise positive Friedrichs symmetrizer for the remaining unrestricted ambient principal directions on K. Nonlocal norms or further derived frequency restrictions are not excluded.

On the already owned base-space equation there are no normal derivatives, so the new leakage is not an obstruction to K preservation. Its three base R_i square positively. This does **not** establish a conserved positive energy for the lower/interacting problem, a current descent, or a physical state. The exact owned k4=-6,k10=5 control still has D^2=-11I; it is correctly located on Z. One oscillatory control is compatible with the unrestricted obstruction.

## 5. Outcome, limits and next discriminator

| Question | Result |
|---|---|
| Fixed K under unrestricted full ambient propagation | RULED OUT; exact leakage in directions6,7 |
| Nonzero persistent K histories in ambient spatial Lebesgue L2 | RULED OUT in the declared strong L2 / tempered Fourier solution class |
| Original first vertices and three owned quadratic corrections preserve K | ESTABLISHED through the owned order |
| Quadratic interactions are invisible/zero inside K | RULED OUT for zero internal action; FK remains zero |
| Positive local symmetrizer on K with remaining unrestricted normal derivatives | RULED OUT by surviving tilt/trace squares |
| Common physical domain, conserved pairing, boundary/current and backreaction | UNDETERMINED; no same-construction realization supplied |

This binds one already-owned constant polarization, not every polarized or moving class, and it is signature-specific through the K95 Clifford weights. The measure-zero consequence needs ambient Lebesgue L2; it is not a SOURCE-required normal-normalizability claim. No ledger cell, SOURCE verdict, grade, physical choice, priority or packet/bet budget changes.

The most informative successor is the **ambient-to-observed domain bridge**: whether a source-supported pullback or derived constraint supplies the non-L2/base class and its current/boundary law together. Another static K or arbitrary norm search would miss the result. The scheduled LC slot remains next under existing cadence.

Plain English: the concrete polarization survives the interactions we could actually test, including nonlinear corrections. Those corrections change its internal state even though F cannot see it. But arbitrary variation in two other fibre directions immediately pushes it out of the polarization. Keeping it there requires a domain restriction that ordinary ambient square-integrability cannot accommodate except at zero. Even the surviving domain retains the original tilt/trace sign problem. We have separated interaction preservation from domain legitimacy and positivity; none implies the other.

## Verification and accounting

[Exact certificate](../../lab/process/kernel-preservation-certificates.json), [probe](../../tests/program-focus/kernel_preservation_probe.py), [limited Lean](../../Lean/GUFormalization/KernelPreservation.lean), [internal review](../../lab/process/hostile-reviews/kernel-preservation-2026-12-09.md). Native checks pass generation and replay. Five Lean cores establish elementary scalar, injectivity, range-preservation and positivity-contradiction implications; the full Fourier/distribution theorem remains a written argument, not a Lean-certified PDE. No novelty claim for these standard implications.

The two specialists and hostile reviewer inspect concrete proofs, not vote on GU. Distribution scope was corrected to tempered/Fourier-transformable spatial distributions before acceptance. Forecast RULED OUT has multiclass Brier .135, attempt1 for this new preservation question; no historical attempt total imputed. Counter314→315, LB191→192; LC due next, all bets and packet caps unchanged. No source-required L2 bridge, physical detector, current or positive-state adoption is supplied.
