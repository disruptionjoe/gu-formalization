---
title: The actual D2 normal-kernel row is locally algebraic at large coupling
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: c47e0bf5a93f7b6cc107214f8c4936810a6be624
program_target: LB-CLASS
tier: T2
expected_delta: Project the actual lower connection row, retaining geometric transport and background interactions.
actual_delta: ESTABLISHED all-covector kernel compression zero and locally invertible algebraic kernel coefficient on the small-h own-wedge background.
class_covered: D2 compatible geometry, smooth unit nonnull normal, full real connection carrier, linearization at the own-wedge zero-matter germ; local compact chart and sufficiently small h=1/kappa.
premises:
- explorations/conditional-build/d2-normal-kernel-2026-12-16.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Conditional D2 local equation reduction, not a completed canonical phase space or SOURCE system.
kill_condition: A nonzero compressed first-order symbol or failure of the retained lower-row formula invalidates this coefficient reduction.
missing_object: The coupled reduced metric/range equations and their constraint preservation on an admitted domain.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The kernel components have an algebraic equation, not yet a physical classification

**ESTABLISHED:** the normal-kernel projection annihilates every connection first-order symbol when both its input and output are restricted to that kernel. The actual projected linearized D2 connection equation therefore contains no derivatives of the kernel-component amplitudes. It retains derivatives tangential to the chosen nonnull normal of the complementary connection field, derivatives of the projector, background interactions and primitive metric forcing.

On the owned own-wedge zero-matter germ, the coefficient of those kernel amplitudes is invertible locally for sufficiently small |h|=|1/kappa|. They can then be solved algebraically in terms of the complementary field and metric/source jets.

**UNDETERMINED:** preservation in the full coupled evolution, first-/second-class classification, tilt/trace physical reduction and positivity. These are connection coefficient components, not the four negative differentiation directions. No fixed kappa12/1 or exterior-uniform result follows.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95, K77 existing control only and unused here. D2 is not W2 or the printed equation. No SOURCE, grade, ledger verdict, scientific matrix-cell/intersection, cap, bet, priority or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: actual projected lower row; actual_delta: local algebraic solvability at small h.

## 1. Inputs, selection and forecast

[Normal-kernel owner](d2-normal-kernel-2026-12-16.md) supplies the native Hodge-raised P_n, zero semisimplicity and ker(P_n) direct-sum im(P_n). [Boundary rank owner](boundary-admission-wave-2026-12-04.md) supplies constant rank122850 for all nonnull covectors and kernel dimension106526 including the normal one-form slot. These counts are reused without new rank credit.

The actual TT row is [primitive blocks](d2-primitive-blocks-2026-12-12.md), equation12. The background is the [own-wedge germ](wedge-shiab-dynamics-2026-11-27.md), Tstar(h)=O(h), with compatible B=A0[g] and D_B Theta=0. It is not a certified W2 sheet. The native metric variations p(x) remain basic; no arbitrary ambient metric variation is introduced.

This ordinary B389 continuation follows the completed finite memory audit. The projector now exists as an owned algebraic object, so the next question is its actual lower row rather than another rank census. Broad hosting and canonical evolution still need their missing domain bridges. [Preregistration](../../lab/process/d2-kernel-lower-preregistration-2026-12-16.json) d72375d44 preceded exact controls: E/R/U=.70/.10/.20, verification-informed by constant-rank differentiation and mass dominance, excluded from blind dynamics calibration. Outcome E, Brier .14.

```gu-typed-objects
result: actual projected connection row and local large-coupling kernel elimination
carrier: real u(H)-valued one-forms on K95 Y14, basic metric perturbations on X4 LAYER=ambient CHIRALITY=N/A
pairing: native Hodge W and real trace/top-form variational dual ON=connection-coefficients
real_structure: primary-minus real connection carrier; faithful complexification for Clifford checks
grading: normal-kernel versus image decomposition, not physical gauge or particle grading
action_owner: repository-construction -- same D2 Sw+SF, zero-matter own-wedge germ
target: local linearized connection-row reduction MAP-TYPE=projection
```

## 2. Constant rank forces all-covector compression zero

At a fixed geometric point write P_xi=W^-1[-{Theta,xi wedge (.)}], with the same native W as before. Choose a nonnull normal covector n. Let Pi project onto ker P_n along im P_n. For every real covector xi, n+z xi stays nonnull for sufficiently small real z. The rank is constant there and zero stays semisimple, so the kernel and image bundles, and their direct-sum projector Pi(z), vary smoothly. This is a local finite-dimensional matrix statement, not a PDE propagator.

Differentiate

    P_(n+z xi) Pi(z)=0

at z=0, multiply by Pi on the left and use Pi P_n=0. It follows that

    Pi P_xi Pi = 0                       for every xi.                 (1)

The factor on the right may be inserted because Pi is the identity on its range. In fact Pi P_xi annihilates all of ker P_n. This includes null and tangential xi even though n itself must be nonnull. No claim is made about a projector defined at a null n.

Equation(1) is the new structural step. It does not say P_xi Pi=0: kernel input can leave the kernel and enter the image. The exact native Clifford controls below retain that distinction. The proof uses the whole nonnull constant-rank class, not extrapolation from tested coordinate covectors.

## 3. Write the full fixed-metric connection linearization covariantly

Use the induced compatible covariant derivative nabla on End(S)-valued one-forms, including the Levi-Civita connection on the form index. Torsion freeness gives D_B t=Alt(nabla t). In any local orthonormal frame e_i with dual e^i, put P^i=P_(e^i). Because W and Theta are covariantly parallel,

    L_T t = sum_i P^i nabla_i t + kappa t + V_Tstar(t),                (2)

where the exact background multiplication is

    V_Tstar(t)=-(2/3) W^-1 [
       Theta(Tstar t+t Tstar)+(Tstar t+t Tstar)Theta
       -t Theta Tstar-Tstar Theta t].                                 (3)

All products are the owned ordered matrix wedges. The {D_B Theta,t}/2 term in the general owner vanishes on this compatible reference; its total metric variation also vanishes because the compatible identity holds throughout the primitive geometry family. Formula(2) has not dropped frame/connection coefficients: they live in nabla. V is algebraic and linear in Tstar, so V=O(h) in local compact coefficient norms.

Let t=q+r, q=Pi t and r=(I-Pi)t. Apply Pi to (2). The derivative of q obeys

    Pi sum_i P^i nabla_i q
       = Pi sum_i P^i (nabla_i Pi) q,                                 (4)

because q=Pi q and (1) annihilates the term Pi P^i Pi nabla_i q. Define endomorphisms of ker P_n,

    G_n = [Pi sum_i P^i (nabla_i Pi)] restricted to ker P_n,
    V_00(h) = [Pi V_Tstar Pi] restricted to ker P_n,
    C_h = kappa I_ker + G_n + V_00(h).                                (5)

For a source f and metric forcing M[p], the exact projected linearized row is

    C_h q = Pi f - Pi M[p]
            -Pi sum_i P^i nabla_i r -Pi V_Tstar r.                    (6)

There are no derivatives of the independent kernel amplitudes q on either side. Choosing e^0=n up to the fixed nonnull normalization, Pi P^0=0, so the r derivative term is tangential to the chosen normal. Derivatives of the varying r subbundle are retained in nabla_i r. This is not a constant-coefficient mass-only truncation.

The projector-transport term G_n may be nonzero. Dropping it because the symbol is frozen would change the lower row. No globally parallel time axis is assumed or adopted.

## 4. Primitive metric forcing is retained, not replaced by the top symbol

For p=delta g, hold T fixed in the declared adapted primitive trivialization and use the existing responses b_p=delta B, Theta_p and W_p. Put F=F_B, Y=D_B Tstar. At fixed Tstar the unraised metric forcing is

    M_raw[p] = -{Theta_p,F+Y}
               -{Theta,D_B b_p+b_p Tstar+Tstar b_p}
               +kappa W_p Tstar
               -(2/3)[Theta_p Tstar²+Tstar² Theta_p
                       -Tstar Theta_p Tstar].                        (7)

Here M[p]=W^-1 M_raw[p]. These are exactly the primitive blocks' geometric response recipes, including their derivatives and frame dependence. Differentiating the raised residual adds a variation of W^-1 times the unraised background residual; it vanishes on the owned connection solution, not by deleting W_p from(7). The connection equation is pointwise on Y; the separate metric Euler row still requires its native fibre integration.

At zero matter the boson/matter linear cross blocks vanish. At a later sourced order, the actual bilinear matter covector may be put into f after its prescribed native Hodge identification; no such source or state is selected here.

The previous highest pure-normal metric coefficient was P_n b2 and projects to zero. That does not delete(7). Mixed normal/tangential metric derivatives can remain at third total order; we make no blanket order<=2 claim for M[p].

## 5. Local inversion, and what it costs

Multiply(5) by h:

    h C_h = I_ker + h G_n + h V_00(h).

The geometry and chosen smooth normal field are independent of h; V_00(h)=O(h) on the own-wedge germ. On a fixed compact subchart with smooth nonnull normal and bounded coefficients, h C_h approaches the identity uniformly. Thus for sufficiently small nonzero |h| it is invertible. A sufficient coefficient estimate in any auxiliary finite-dimensional operator norm is

    ||h G_n+h V_00(h)|| < 1.

The auxiliary norm proves invertibility; it is not a physical state norm. No numerical h radius is certified. We obtain the exact local linear substitution

    q = h [I+h G_n+h V_00(h)]^-1
          [Pi f-Pi M[p]-Pi sum_i P^i nabla_i r-Pi V_Tstar r].          (8)

Consequently the projected connection equations have full algebraic rank106526 in q in this local small-h class. This is a reused kernel dimension plus an inversion result, not a physical degree-of-freedom count. Uniformity on a compact chart is not uniformity on the full noncompact fibre or exterior.

### Why transport and finite coupling cannot be ignored

A separate exact three-dimensional control uses P_xi(v)=xi cross v, whose nonzero-normal kernel is span(n). At a point take n=e1, a tangent-direction derivative of n equal to e2, and its symbol P_e3. Then Pi P_e3 Pi=0 but Pi P_e3(partial Pi)n=-n. The projected scalar coefficient is kappa-1, singular at kappa1. This is only a control for omission of projector derivatives and an unjustified all-coupling inference; it is not a D2 example or a new action candidate.

## 6. What is still required

The result converts a named part of the native connection row into an explicit algebraic substitution. It does not establish that all connection equations, the metric equations or the chosen boundary/interface conditions admit a common solution. Substituting(8) into the image equation can add tangential derivatives and couples it to the higher-derivative metric dynamics. A first-order normal operator on the image alone is not a well-posed reduced evolution theorem.

The remaining object is the **coupled reduced metric/image equations with constraint preservation on an admitted domain**. The next useful calculation is their actual reduced principal/derivative structure after this substitution, rather than another kernel-rank computation. A canonical first-/second-class claim additionally requires the full Legendre/Poisson construction and boundary charges.

In particular eliminating connection coefficient components is not eliminating the four negative differentiation directions of the frozen fermion form. Tilt/trace classification, physical positivity, requirements(i)-(iii), SOURCE and the capped exterior retain their existing scopes.

## 7. Verification and closeout

[Probe](../../tests/program-focus/d2_kernel_lower_probe.py), [certificate](../../lab/process/d2-kernel-lower-certificates.json), and [T2 specialist review](../../lab/process/hostile-reviews/2026-12-16-d2-kernel-lower-review.md) record64 grouped exact controls, including828 native kernel-vector/covector checks, lower-row free-word differentiation and varying-projector controls; deterministic replay passes. Native finite coverage is exhaustive over n4 subsets and representative n14 subset sizes with both normal signs, not a replacement for the general proof. The all-covector theorem is the constant-rank proof in section2; finite controls do not replace it.

Counter389->390, LB247->248; bets unchanged Joint Witness5/24 and Positive Merge4/24. Ordinary B390 precedes LC391. No scientific cells/intersections/shrinkage, grade, ledger verdict, SOURCE, cap, priority or physical-choice change.

Plain English: within the owned small-h D2 background, the connection's normal-kernel components are determined algebraically by the remaining fields and their derivatives tangential to the chosen nonnull normal. The actual lower terms supply that relation. We still have to show the coupled reduced equations preserve it and admit the required domain before calling any of these components gauge, physical or second-class.
