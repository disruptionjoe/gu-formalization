---
title: Smooth compact regulators can cancel the fixed-clock leading D2 matrix
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T1
expected_delta: Decide smooth-domain whole-matrix realization from the owned sign-changing cone
actual_delta: RULED OUT universal noncancellation in the finite-union smooth compact regulator class
class_covered: Fixed-clock leading order-h D2 metric4 coefficient over the full Lorentz fibre; finite unions of relatively compact smooth balls
premises:
- explorations/conditional-build/d2-matrix-cone-2026-12-13.md
- explorations/conditional-build/d2-fibre-moment-2026-12-13.md
source_bridge:
  status: conditional
  reason: Existing D2 reconstructed coefficient, no physical regulator or SOURCE identification
kill_condition: Universal noncancellation of this leading fixed-clock matrix only
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# A whole-matrix moment proof, without adopting a regulator

program_target: LB-CLASS

tier: T1

expected_delta: replace the unproved smooth-domain realization step by a theorem.

actual_delta: ESTABLISHED existence of nonempty smooth compact regulator regions cancelling the complete leading fixed-clock matrix; RULED OUT universal noncancellation in this precise class. Actual physical regulator and finite-coupling cancellation remain UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Coefficient mathematics only, not positive energy, state selection, physical boundary realization or SOURCE.

Basis `3983f62006d460c9dde7e162b2598402e7180361`. [Criteria](../../lab/process/d2-moment-realization-preregistration-2026-12-13.json) published at `e92c5e706` before verification. Ordinary B360/LB225. The proof strategy was developed before registration: the forecast is verification confidence, not blind discovery or GU odds. The [previous comparison](../../lab/process/drift-followup-2026-12-11.md) still lacks the broad hosting maps. The changed fact is the [matrix-cone theorem](d2-matrix-cone-2026-12-13.md), which supplies the sign hypothesis and expressly leaves a whole-matrix moment proof open. This run supplies that bridge. It changes no matrix cell or intersection; it limits a universal noncancellation argument in the LB-CLASS derivative-order work.

## 1. Typed object and exact target

```gu-typed-objects
result: existence of zero whole-matrix moments over smooth compact regulator regions
carrier: same conditional D2 K95, g0 eta, zero matter, independent T and bars; spatial Sym3 amplitudes at xi=e0 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: original real trace divided by128 and native density 8|det y|^-2; coordinate balls are auxiliary proof regions ON=leading-local-coefficient
real_structure: same epsilon1 real own-wedge construction
grading: base derivative order4, leading h coefficient; not physical spectrum or mode count
action_owner: repository-construction -- unchanged D2 Sw+SF with fibre-boundary primitive retained
target: integral of the 21 independent entries of B_y,e0 MAP-TYPE=intertwiner
```

The full Lorentz-signature fibre U is open in its ten real symmetric-matrix coordinates. It is not restricted to metrics where the fixed clock is timelike: the preceding cone proof uses a metric where that clock is null. Let B_y be the symmetric6×6 coefficient matrix on spatial Sym3. Set f(y)=8|det y|^-2 vec(B_y), using the 21 independent matrix entries. B and this positive density are smooth on U. The fixed-clock p0mu symbol kernel is inherited; it is not a classification of first-class constraints.

Target: whether **every** nonempty finite union V of disjoint open balls with closure compact in U has a nonzero integral of f. Each closure has smooth boundary and boundary measure zero. We use 'regulator region' for this possibly disconnected set, not 'connected domain'. A counterexample to that universal assertion is a mathematical existence statement, not a selected physical regulator.

## 2. General smooth moment realization theorem — ESTABLISHED

**Theorem.** Let n,m≥1, U⊂R^n open, and f:U→R^m smooth. Suppose every nonzero real linear functional ell takes both positive and negative values on f(U). There is a nonempty finite union V of disjoint open Euclidean balls, with closure compact in U, for which integral_V f(y)dy=0.

**Step 1: a finite balanced spanning set.** Identify the dual unit sphere using an auxiliary coordinate norm. For each unit ell choose y with ell(f(y))<0. These strict inequalities give an open cover of the compact dual sphere. Choose a finite subcover, with distinct centers y_1,...,y_N and vectors v_i=f(y_i); merge repeated centers. No nonzero functional is nonnegative on all v_i. Finite-dimensional separation therefore puts 0 in the ordinary interior of conv{v_i}. Indeed, if 0 is outside that compact convex set, strict separation supplies such a functional; if it is on the boundary, supporting separation supplies one. A lower-dimensional convex hull also has a nonzero annihilator. Thus the v_i span R^m.

To get strictly positive balance weights for **all** selected centers, choose δ>0 small enough that −δ sum_i v_i lies in their convex hull. Write it as sum_i c_i v_i, with c_i≥0 and sum c_i=1. Then a_i^0=c_i+δ>0 and sum_i a_i^0 v_i=0. Select m independent columns among the v_i. These are mathematical proof choices, not physical data.

**Step 2: replace point weights by full-dimensional regions.** For positive weights a near a^0 and ε>0 small, use balls B(y_i, ε a_i^(1/n)). Because the centers are distinct and inside U, a common sufficiently small ε makes all closed balls disjoint and contained in U. Define the normalized moment by its fixed-domain expression

```
F(ε,a) = sum_i a_i integral_(|z|<1) f(y_i+ε a_i^(1/n)z) dz.
```

This is smooth in (ε,a) for ε in a neighborhood of zero and a positive near a^0; differentiating under the integral is justified on a fixed compact neighborhood of the finitely many centers. For ε>0 it equals ε^(-n) times the sum of the actual ball integrals. The fixed-domain formula, not a singular quotient, defines F at ε=0. If v_n is the unit ball volume,

```
F(0,a) = v_n sum_i a_i v_i,
partial F / partial a_i (0,a^0) = v_n v_i.
```

Hold N−m weights fixed. The m selected derivative columns are invertible. The finite-dimensional implicit function theorem supplies the other weights a_i(ε), all still strictly positive, with F(ε,a(ε))=0 for sufficiently small ε. Their balls are the required V. This proves exact cancellation with the original f and Lebesgue integration, not only point-mass or orbit balance. No bound on the number of balls or quantitative ε is claimed.

The theorem uses elementary convexity and IFT; no claim of new general mathematics is made. The new repository consequence is the previously unproved native matrix realization.

## 3. Native transfer — ESTABLISHED; universal noncancellation RULED OUT

The [cone owner](d2-matrix-cone-2026-12-13.md) proves every nonzero ell on Sym6 takes both signs on B_y over the full Lorentz fibre. Its positive SO3-average relation and exact continuous-orbit span21 supply this, not the finite rotation sample of rank13. Multiplication by the positive native density preserves each pointwise sign. Thus the theorem applies with n=10,m=21.

There exists V in the declared class with

```
integral_V 8|det y|^-2 B_y,e0 d^10y = 0,
integral_V 8|det y|^-2 q1_y,e0 d^10y = 0,  q1=−(39/2)B.
```

The [fibre-moment owner](d2-fibre-moment-2026-12-13.md) permits bounded measurable regions compactly contained in the signature component and multiple radial intervals, so the integration identity applies to these regions. The finite union is a valid coefficient-integration test class; no completed moving boundary phase space is asserted. The primitive boundary term remains retained, with its existing lower base-derivative order.

No native center, radius or physical region is numerically fitted or adopted. The proof **does** existentially select centers and adjust volumes; that is exactly why this is an exceptional counterexample to a universal assertion, not an automatic cancellation mechanism. The earlier generic noncancellation on positive ray profiles is unchanged. An existential exceptional set and a generic survival theorem are compatible.

## 4. Controls, limits and continuation

The [exact probe](../../tests/program-focus/d2_moment_realization_probe.py) authenticates the inherited hashes, positive orbit relation and full21-dimensional derivative-word determinant. It does not rerun a native sample census. A finite nonlinear control f(x)=(x,x²−1) illustrates the actual IFT step: centers −2,0,2 and positive point weights1,6,1 balance, but intervals of radii ε(1,6,1) have a nonzero second moment. Let I2 be the raw second-component integral over the three intervals. With middle weight b the exact normalized moment is

```
I2/(2ε)=6−b+(ε²/3)(2+b³).
```

At (ε,b)=(0,6), the b derivative is −1. At ε=1/100 an exact real root lies uniquely in (6,601/100), and the three intervals are disjoint. This is a toy control only. Further controls distinguish scalar from vector cancellation, a one-sided component from two-sided signs, and a vanishing leading coefficient from a nonzero higher-order term. The proof above, not these finite tests, establishes the general theorem.

| Question | Outcome and scope |
|---|---|
| Is a whole-matrix zero moment realizable by genuine smooth compact regions? | ESTABLISHED in the possibly disconnected finite-union class, at one clock and leading h order. |
| Must every region preserve a nonzero leading matrix at that clock? | RULED OUT in that class. |
| Does the actual physical regulator cancel it? | UNDETERMINED: no independently specified physical regulator and its matrix moment. |
| Does the full order4 symbol vanish, for all clocks, or at finite coupling? | UNDETERMINED: simultaneous symbol/finite-h moment identities not supplied. |
| Does this settle eliminated order, class-C membership, state positivity, or the exterior? | UNDETERMINED: their separate operator, domain and hosting bridges remain unproved. |

A fixed-clock zero leading matrix neither eliminates the four negative differentiation directions nor supplies a physical-state rule. No first-class constraint or gauge quotient follows. No connected, star-shaped, prescribed-symmetry or physical-admissibility class is covered by the existence conclusion unless separately proved. No new action, density, norm, datum or boundary realization is adopted; no capped work is reopened.

**Next useful test:** at ordinary B selection, compare the eligible class-level questions with the simultaneous all-clock leading symbol moment: does it have a separating identity that the single-clock projection loses? First type its independent coefficient space and native covariance; do not fit a region or assume this theorem transfers. Finite-coupling and physical-domain questions remain distinct.

## 5. Acceptance, status reconciliation and closeout

[Certificate](../../lab/process/d2-moment-realization-certificates.json), [limited Lean](../../Lean/GUFormalization/D2MomentRealization.lean), [review](../../lab/process/hostile-reviews/2026-12-13-d2-moment-realization-review.md).21 exact checks with fresh replay; two independent specialists and one hostile reviewer. Lean checks finite identities and logical restriction only; separation, IFT and native geometry remain reviewed prose and exact inherited computation, not a fully formalized theorem.

Forecast E/R/U .05/.85/.10; actual RULED OUT, Brier .035. Counter360→361, LB225→226. No matrix cell/intersection, physics ledger, SOURCE, grade, bet, cap, priority or physical-choice change. The inherited owners remain historical; current result pointers and reuse index carry this narrower resolution of their open smooth-domain realization question.

**Plain English.** Smooth compact fibre regions can cancel the entire leading matrix at one fixed clock, so the claim that every regulator preserves that matrix is false in this broad class. This does not tell us which region physics admits, and generic survival remains true in its earlier scope. What changed is that integration can no longer be dismissed as incapable of exact matrix cancellation. The next informative test is the simultaneous all-clock symbol, before any claim about removing the full operator or finding a physical rule.
