---
title: The D2 seven-invariant cone is decided - all-clock balance exists, and its shape is forced
status: exploration
doc_type: structural-result
created: '2026-12-15'
basis_revision: 93135c1fa5fa020f3b95f2df6cb06c419bbd00e3
program_target: LB-CLASS
tier: T1
expected_delta: Exact decision of global weak separation versus positive balance for the seven rotation invariants of the D2 all-clock leading coefficient.
actual_delta: RULED OUT every nonzero weakly one-signed linear functional on the full Lorentz fibre; ESTABLISHED exact eight-metric positive balance, all-clock smooth compact cancelling regions, a Lorentz-invariant sign theorem on co-diagonal metrics, and the unique candidate near-section obstruction; the sign of that one candidate near the section stays UNDETERMINED.
class_covered: Leading order-h D2 metric4 coefficient at eta on the full Lorentz fibre, all clocks and amplitudes; finite unions of relatively compact open balls; coefficient convexity only.
premises:
- explorations/conditional-build/d2-invariant-cone-2026-12-14.md
- explorations/conditional-build/d2-symbol-span-2026-12-14.md
- explorations/conditional-build/d2-moment-realization-2026-12-13.md
source_bridge:
  status: conditional
  reason: Native leading coefficient geometry of the reconstructed D2 action, not a physical regulator, state or SOURCE identification.
kill_condition: Universal all-clock noncancellation of this leading coefficient only; no native mechanism killed.
missing_object: Sign of the single residual functional ell-star on a neighbourhood of the section, and an independently specified physical regulator region.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The seven-coordinate cone problem has an exact answer

**RULED OUT:** a global sign obstruction. No nonzero linear functional on the 189-dimensional native all-clock coefficient space is weakly one-signed over the full Lorentz fibre. Eight integer metrics with positive integer weights balance exactly, with zero in the interior of their hull.

**ESTABLISHED:**

1. *All-clock cancelling regions exist.* The owned smooth moment theorem now applies at all clocks: there is a nonempty finite union of disjoint open balls, compactly inside the Lorentz fibre, on which the density-weighted leading coefficient integrates to zero for every clock and every pair of amplitudes simultaneously.
2. *Cancellation is impossible on co-diagonal metrics.* One explicit Lorentz-invariant functional mu is strictly positive on every fibre metric that shares an orthonormal frame with the section metric and is not proportional to it. Every balanced measure therefore needs metrics that are not co-diagonal with the section.
3. *Near the section only one obstruction can exist.* Any functional that is nonnegative on a rotation-stable neighbourhood of the section averages to a nonnegative multiple of a single explicit functional ell-star. It lies in the spin-(2,2) sector of the Lorentz group.

**UNDETERMINED:** whether ell-star is nonnegative on a neighbourhood of the section. If yes, no cancelling region lies near the section; if no, such regions exist arbitrarily close to it. Also UNDETERMINED: the physical regulator, finite-h cancellation, the full order-4 operator, class-C membership, state positivity.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95. No SOURCE, grade, scientific matrix status, ledger verdict, cap, priority, state, norm, density, regulator or physical datum change.

program_target: LB-CLASS; tier: T1; expected_delta: exact decision of the seven-invariant cone; actual_delta: RULED OUT global weak separator, with the three ESTABLISHED structure statements above.

## 1. Selection, disclosure and typed object

Joe directed this run in chat on 2026-12-15 with freedom to choose the target. Inspection of the ledgers, the [object routing](../../GEOMETER-VS-PHYSICS-OBJECTS.md) and the [atlas](../../docs/construction-atlas.md) put the D2 all-clock coefficient on the live LB-CLASS frontier: the [span owner](d2-symbol-span-2026-12-14.md) typed its 189 dimensions, the [positive-balance owner](d2-positive-balance-2026-12-14.md) found a finite-bank separator, the [rotation owner](d2-rotation-separator-2026-12-14.md) showed that separator is not global, and the [invariant-cone owner](d2-invariant-cone-2026-12-14.md) reduced the question to seven functions and named their sign geometry as the missing object. That last reduction landed from a concurrent run while this one was in progress; this run had derived the same reduction independently and now builds on the owned coordinates W instead of duplicating them.

**Post-scout disclosure.** A floating-point search preceded registration and already indicated the answer. The [preregistration](../../lab/process/d2-cone-decision-preregistration-2026-12-15.json), published at `363f1ff4` before the exact probe and certificate existed, therefore records the forecast E/R/U = .03/.87/.10 as verification confidence, not blind discovery or GU odds. Statements 2 and 3 were registered as unscored secondary items. Scout observations that did not become theorems are listed in section 7.

```gu-typed-objects
result: exact decision of the seven-invariant cone, with one global and one local sign theorem
carrier: real189-dimensional D2 principal coefficient space and its seven-dimensional SO3-fixed quotient LAYER=ambient CHIRALITY=N/A
pairing: invariant dual evaluations, not a physical inner product ON=coefficient-space
real_structure: rational curvature coordinates and real Lorentz fibre metrics
grading: order h, metric derivative degree4
action_owner: unchanged D2 primitive metric coefficient S_w plus S_F
target: all-clock coefficient convex feasibility and its sign structure MAP-TYPE=quotient
```

## 2. Setup and independent coordinates

Inherited. eta = diag(-1,1,1,1). For a fibre metric y of signature (3,1) and an algebraic curvature tensor R, write R_P for the endomorphism with lower components R_{ab,P} and first index raised by eta, P one of the six index pairs. The owned leading coefficient is the quadratic form

    B_y(R) = sum_{P,Q} (y^-1 wedge y^-1)_{PQ} tr(A_P A_Q),   A_P = R_P + y^-1 R_P^T y,

evaluated on flat linearized curvature symbols R = R(xi,p). The native coefficient is q1 = -(39/2) B with density rho = 8 |det y|^-2. The coefficient space V is quadratic forms on the 20-dimensional algebraic curvature space modulo those vanishing on all symbol pairs; dim V = 189, the kernel being the 21 wedge quadratics. F(y) in V denotes the class of B_y. F is rational, hence real-analytic, on the open connected fibre Y, equivariant under the Lorentz group of eta, and F(Y) spans V. K = SO(3) is the spatial rotation subgroup; the invariant functionals on V form a 7-dimensional space with owned coordinates f(y) = W^T h(y).

New and independent. Split curvature into three 3x3 blocks,

    R_{0i0j} = E_ij,   R_{0ijk} = eps_{jkl} H_il,   R_{ijkl} = eps_{ijm} eps_{kln} S_mn,

E and S symmetric, H traceless. The rotation-invariant quadratics are spanned by ten: (trE)^2, trE trS, (trS)^2, |Ha|^2, |E0|^2, |S0|^2, |Hs|^2, E0.S0, E0.Hs, S0.Hs, with 0 the trace-free part and Ha, Hs the antisymmetric and symmetric parts of H. Exactly three combinations vanish on all symbols: tr(ES) + tr(H^2), E0.Hs and S0.Hs. The quotient has the seven block coordinates

    q = ( (trE)^2, trE trS - E0.S0/3, (trS)^2, |Ha|^2 + E0.S0, |E0|^2, |S0|^2, |Hs|^2 - E0.S0 ).

The probe computes q(y) from a second implementation of B_y, checks it against the inherited integer form on all 210 monomials for five metrics, and exhibits an invertible rational 7x7 matrix with f = M q on every tested metric. All later statements are checked in both coordinate systems or transported by M.

## 3. Global decision - RULED OUT

**Lemma (weak separators average).** Let ell be a nonzero functional on V with ell(F(y)) >= 0 for all y in a K-stable open set N of Y. Then its Haar average ell_bar is K-invariant, nonnegative on F(N) and nonzero.

Proof. Nonnegativity and invariance are immediate from equivariance and K-stability. If ell vanished on F(N) it would vanish on F(Y) by analyticity and connectedness, hence on V because F(Y) spans; so ell(F(y0)) > 0 for some y0 in N. The integrand k -> ell(F(k.y0)) is continuous, nonnegative, and positive at the identity, so ell_bar(F(y0)) > 0.

**Certificate.** Eight symmetric integer matrices with entries of absolute value at most 2 and signature (3,1), and the positive integer weights

    246796295, 1990432384, 118663027, 82488114, 294627348, 44664246, 275978560, 304851052,

satisfy sum_i w_i f(y_i) = 0 exactly, in the owned coordinates and independently in the block coordinates. The eight vectors have rank 7 and every seven of them are independent, so zero is interior to their simplex. The matrices are in the [certificate](../../lab/process/d2-cone-decision-certificates.json).

**Theorem 1.** No nonzero linear functional on V is weakly one-signed on F(Y).

Proof. If ell >= 0 on F(Y), the lemma with N = Y gives a nonzero invariant ell_bar >= 0, that is a nonzero c in R^7 with c.f(y) >= 0 everywhere. Then sum_i w_i c.f(y_i) = 0 with positive weights and nonnegative terms forces c.f(y_i) = 0 for all i, and rank 7 forces c = 0. Contradiction.

**Corollary (all-clock realization).** The [moment theorem](d2-moment-realization-2026-12-13.md) applies to the smooth map rho F on the open fibre with n = 10 and m = 189, since multiplication by a positive density preserves pointwise signs. There is a nonempty finite union Omega of disjoint open balls with compact closure in Y such that

    integral_Omega 8 |det y|^-2 B_{y,xi}(p,r) d^10 y = 0   for all xi, p, r.

The universal statement "every such region leaves a nonzero all-clock leading coefficient" is RULED OUT. This removes the gap that the single-clock result left open: the simultaneous all-clock identity does **not** carry a separating identity that the fixed-clock projection loses. As before the existence is non-constructive in the number of balls and their radii, the regions are proof objects, and generic survival on other profiles is untouched.

## 4. A global sign theorem on co-diagonal metrics - ESTABLISHED

The Lorentz group acts on algebraic curvature with three irreducible pieces (scalar, trace-free Ricci, Weyl). Let lambda_S, lambda_R, lambda_W be the three block traces of a quadratic form taken with the eta-induced metric on curvature. A combination a_S lambda_S + a_R lambda_R + a_W lambda_W annihilates the 21 wedge quadratics, and so descends to V, exactly when a_S - 9 a_R + 10 a_W = 0. Fix

    mu = lambda_Ricci + lambda_Weyl - lambda_Scalar,   mu = (0, 3, 0, -3/2, 5, 5, -5/2) in block coordinates.

The probe verifies exactly that mu annihilates all 21 wedge quadratics, is annihilated by all six Lorentz generators, and is killed by the Casimir.

**Theorem 2.** Let y = L^T diag(-d0, d1, d2, d3) L with L a Lorentz transformation of eta and all d_a > 0. Then

    mu(F(y)) = sum_{P=(a,b), Q=(m,n)} c_PQ * 2 (d_a - d_b)^2 / (d_a d_b d_m d_n),

with c_PQ = 2/3 if P = Q, 1/3 if Q is the complementary pair of P, and 1/2 otherwise. In particular mu(F(y)) > 0 unless y is proportional to eta, where F vanishes.

Proof. By invariance take L = 1. With y_a = eta_a d_a, the entries of A_P are R_ab + (y_b/y_a) R_ba, so tr(A_P A_P) = sum_{a,b} [2 R_ab R_ba + 2 (y_a/y_b) R_ab^2] in mixed components. Lowering the index gives R_ab R_ba = -eta_a eta_b R_{ab}^2 and y_a/y_b = eta_a eta_b d_a/d_b, and (y^-1 wedge y^-1) is diagonal with entries eta_m eta_n/(d_m d_n). Hence

    B_D(R) = 2 sum_{P,Q} eps_P eps_Q (d_a - d_b)^2 / (d_a d_b d_m d_n) R_{ab,mn}^2,   eps_(a,b) = eta_a eta_b.

The value of mu on each squared entry is eps_P eps_Q c_PQ: 36 exact evaluations. The signs cancel and every coefficient is positive. Independently of this derivation the probe confirms the identity on a complete 5x5x5 interpolation grid; both sides times (d0 d1 d2 d3)^2 are polynomials of degree at most 3 in each variable and homogeneous, so the grid is a proof of the polynomial identity.

**Consequence.** If a positive measure on Y balances the all-clock coefficient, then integrating mu shows it cannot be supported on co-diagonal metrics other than multiples of eta. The cancelling regions of section 3 must contain metrics whose eta-self-adjoint endomorphism eta^-1 y is not diagonalizable in an eta-orthonormal frame: complex eigenvalue pairs or null Jordan structure. mu itself is not globally one-signed; it takes both signs on the certificate metrics (values 32, -947/64, 36, 228, 97/18, 72, 8, -28), as Theorem 1 requires. This is the first owned statement that says *where* in the fibre cancellation has to come from.

## 5. Near-section classification - ESTABLISHED, one sign UNDETERMINED

Expand at y = eta + t s. Since A vanishes at y = eta, orders 0 and 1 of q vanish identically. Decompose s into sigma = s_00 + (spatial trace)/3, the mixed vector v_i = s_0i, and the trace-free spatial tensor T. The probe verifies on a spanning set of directions and cross terms that

    q_2(s) = a_S sigma^2 + a_V |v|^2 + a_T |T|^2,
    a_S = (2/3, 0, 0, -2, 2, 0, -2),
    a_V = (-4/3, 0, -4/9, 16/3, -4, -4/3, 16/3),
    a_T = (2/9, 0, 2/3, -8/3, 2/3, 2, -8/3),
    16 a_S + 9 a_V + 6 a_T = 0.

The second-order image is a plane and its three generators satisfy a positive relation, so there is no second-order obstruction. Orders 2 and 3 together span exactly six of the seven dimensions. The annihilator of that span is one line, spanned by

    ell-star = (-6, -6, -6, -3, 2, 2, 3) in block coordinates.

**Theorem 3.** Let N be a K-stable open neighbourhood of eta in Y and ell a nonzero functional on V with ell >= 0 on F(N). Then ell_bar = c ell-star with c > 0, and ell-star(q(y)) >= 0 on N.

Proof. By the lemma ell_bar is nonzero, invariant and nonnegative on F(N); write it as lambda on R^7. Order 2 gives lambda(a_S), lambda(a_V), lambda(a_T) >= 0 because sigma, v, T are independent, and the positive relation forces all three to vanish. Then t^3 lambda(q_3(s)) + O(t^4) >= 0 for both signs of t gives lambda(q_3(s)) = 0 for every s. So lambda annihilates a six-dimensional space and equals c ell-star. The fourth-order coefficient of ell-star is positive on some directions, so c >= 0, and c is nonzero.

**Corollary (exact reduction of the local question).** For such N the following are equivalent: (i) some nonzero functional is weakly one-signed on F(N); (ii) ell-star o q >= 0 on N. If they hold, no open region inside N has zero all-clock moment, because ell-star o q is a nonzero analytic function and would have to vanish on the region. If they fail, the moment theorem applies inside N and cancelling regions exist there.

What is known about the sign of ell-star, all exact:

| Fact | Status |
|---|---|
| ell-star is rotation-invariant but not boost-invariant; it is a Casimir eigenvector with eigenvalue 24, the spin-(2,2) sector | ESTABLISHED |
| its fourth-order coefficient is positive on ten mixed directions and equals 8/5 on pure vector and pure tensor directions | ESTABLISHED on the listed directions |
| it vanishes to fourth order on single-eigenvalue directions, and ell-star o q vanishes exactly on the tested metrics eta + one rank-one eigen-direction, boosted or not | ESTABLISHED on the listed metrics |
| ell-star o q >= 0 on 48 deterministic rational perturbations of eta at scales 1/2 to 1/100 and on sampled boosted co-diagonal metrics | finite evidence only |
| ell-star takes both signs far from the section (certificate values from -368/5 to 444/5) | ESTABLISHED |
| ell-star o q >= 0 on a full neighbourhood of eta | UNDETERMINED |

The eigenvalue 24 places ell-star in the same Lorentz representation as Bel-Robinson-type superenergy quadratics. This is a representation-theoretic location only. No positivity theorem for superenergy tensors has been transferred, and no physical energy is asserted.

## 6. Controls and what is machine-checked

[Probe](../../tests/program-focus/d2_cone_decision_probe.py): 159 exact rational checks with certificate write and independent replay. They include agreement of the two implementations of B_y, reproduction of the owned seed coordinates, the 10-dimensional invariant space and its rank 7 on symbols, Lorentz signature of all eight metrics, exact zero balance in both coordinate systems, rank and interiority, rejection of a corrupted weight, a corrupted metric and a sign-flipped weight, invariance of mu under all six generators, the 36 entry values and the interpolation grid for Theorem 2, boosted co-diagonal instances, and every Taylor statement of section 5.

[Lean](../../Lean/GUFormalization/D2ConeDecision.lean): 88 kernel-checked integer statements in core Lean without Mathlib - the zero balance in both coordinate systems, positivity of the weights, a determinant-and-adjugate certificate of rank 7, the positive second-order relation, the values of mu on the second-order generators and the annihilation properties of ell-star. Lean certifies this arithmetic only. The averaging lemma, the convexity argument, the Taylor argument and the transfer through the moment theorem are reviewed prose plus exact computation, not a formalized theorem.

## 7. Limits and unpromoted scout observations

- Leading order in h only. Cancellation of the leading coefficient is neither finite-h cancellation nor removal of the order-4 operator.
- The balls, the eight metrics and their weights are proof objects. No regulator, region, norm, state or datum is adopted, and nothing here says which region physics admits.
- Theorem 2 constrains supports; it does not make mu a physical energy or a positivity principle.
- "Near the section" is with respect to K-stable neighbourhoods. A neighbourhood that is not rotation-stable can be shrunk to one that is, so the corollary covers all sufficiently small neighbourhoods; it says nothing quantitative about their size.
- Scout only, not claimed: floating-point linear programs suggested that pools of near-diagonal metrics and of metrics with entries in {-1,0,1} admit separators, that the ten sampled fourth-order values are typical, and that ell-star is negative on a majority of far metrics. None of these is used above.
- No class-C membership, first-class constraint, gauge quotient, state positivity or exterior statement follows.

## 8. Next object

One scalar question now carries the local problem: **is ell-star o q nonnegative near eta?** It is a rotation-invariant analytic function of ten variables that vanishes to fourth order, with an explicit degenerate set containing the rank-one eigen-direction metrics. A bounded attack is (a) the exact fourth-order form on all directions, then (b) the transverse expansion along its zero set. Either answer is informative: nonnegativity would be the first positivity statement of the D2 leading coefficient that survives all clocks, localized at the section; a negative value would put exact all-clock cancellation arbitrarily close to it. Separately, Theorem 2 suggests typing the non-co-diagonal stratum of the fibre before any regulator comparison.

## 9. Acceptance and closeout

T1: two independent specialists and one hostile reviewer, [review](../../lab/process/hostile-reviews/2026-12-15-d2-cone-decision-review.md); exact probe with replay; limited Lean. Forecast RULED OUT, Brier .0278. Counter and bookkeeping are in the review note and the matrix entry `d2_cone_decision_2026_12_15`. No scientific matrix cell or intersection, ledger verdict, SOURCE, grade, bet, cap, priority or physical choice changed.

**Plain English.** The open question was whether some hidden sign rule stops the leading D2 coefficient from averaging to zero once every clock direction is demanded at the same time. It does not: eight explicit metrics balance exactly, so genuine smooth regions of the fibre cancel it for all clocks together. But the cancellation is not free-form. It cannot be built from metrics that line up with the section metric, where one invariant quantity is strictly positive, and close to the section there is exactly one quantity that could still forbid it. Whether that last quantity really is positive near the section is the sharp question left over. None of this picks a physical regulator or says anything yet about the full theory beyond this leading coefficient.
