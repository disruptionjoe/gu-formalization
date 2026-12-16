---
title: "D2 regulator-class assessment: six questions about the leading coefficient"
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: 7cdb3387
program_target: LB-CLASS
tier: T2
expected_delta: Decide whether the residual functional ell-star is nonnegative on the class A of fibre metrics that keep the section's 3+1 split, and answer five registered secondary questions about regulator class, signature, the inherited constant, the Lorentz-invariant part and decision relevance.
actual_delta: UNDETERMINED sign of ell-star on all of A (no negative value found; proved on the aligned-shift subfamily). ESTABLISHED no nonnegative measurable Lorentz-invariant density nonzero on a set of positive native measure has an ordinarily absolutely integrable coefficient; near-section residual is Lorentz-violating; positive-definite-signature analogue admits no cancellation; invariant part is Weyl-squared plus scalar-squared with the Euler form in the kernel; connection-eliminated leading Gram equals -1/8 of the fixed-connection form on the tested diagonal set. RULED OUT two-negative co-diagonal metrics inside A.
class_covered: Leading order-h D2 metric4 coefficient at eta on the full Lorentz fibre; positive weights on the fibre; the convex class A of metrics with y_00 < 0 and positive-definite spatial block; coefficient level only.
premises:
- explorations/conditional-build/d2-spectral-form-2026-12-15.md
- explorations/conditional-build/d2-cone-decision-2026-12-15.md
- explorations/conditional-build/d2-metric-fourth-2026-12-13.md
- explorations/conditional-build/d2-fourth-normal-2026-12-16.md
- explorations/conditional-build/d2-moment-realization-2026-12-13.md
source_bridge:
  status: conditional
  reason: Native leading coefficient geometry of the reconstructed D2 action. Quadratic-gravity and bimetric vocabulary is used only to name internal structures; no source statement about a regulator is used or claimed.
kill_condition: Ordinary absolute coefficient integrability for a nonnegative measurable Lorentz-invariant density nonzero on a set of positive native measure; two-negative co-diagonal metrics inside A. Singular or signed measures and regularized prescriptions excluded from this test; no native mechanism killed.
missing_object: A proof or counterexample for ell-star >= 0 on all of A; the general (non-diagonal, oblique-normal) identity between the eliminated and fixed-connection forms; an independently specified physical regulator or admitted domain.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# What a D2 regulator is allowed to be

The D2 chain of 2026-12-12 to 2026-12-16 proves statements about "regions" and "positive measures" on the fibre of metrics at a point. This note assesses six questions about that setting in one bounded run; it makes no corpus-wide novelty claim. Notation is that of the [spectral-form note](d2-spectral-form-2026-12-15.md): S = eta^-1 y, X = S^-1 with eigenvalues k_a, B_y the leading form, F(y) its class in the 189-dimensional coefficient space V, rho = 8 |det y|^-2, q(y) the seven rotation-invariant coordinates, mu and ell-star the two distinguished functionals, u = e_0 the section's time axis.

| # | Question | Answer |
|---|---|---|
| 1 | Can a regulator be Lorentz-invariant? | **ESTABLISHED in the stated density class:** no nonzero, nonnegative, almost-everywhere nontrivial Lorentz-invariant weight has an absolutely integrable coefficient (Theorem 1). Every nonempty open region compactly inside the certified neighbourhood of the section leaves a coefficient that is not Lorentz-invariant (Corollary 1). |
| 2 | Is cancellation a Lorentzian effect? | **ESTABLISHED** for the same algebraic form in positive-definite signature: it is a sum of squares, zero only on the conformal ray, and no positive measure off the ray cancels it (Theorem 2). |
| 3 | Has this chain changed any decision? | **Documentary:** 31 notes, 29 matrix entries, no scientific cell or intersection changed (section 5). |
| 4 | Is the inherited coefficient right? | **ESTABLISHED on a diagonal test set:** all 12 owner Clifford-contraction matrices are reproduced (8 nontrivial), and the independently derived connection-eliminated leading Gram is exactly -1/8 of the same form in 24 diagonal cases (22 nontrivial) (section 4). The general identity is **UNDETERMINED**. |
| 5 | What is the Lorentz-invariant part? | **ESTABLISHED:** the classes of Weyl-squared and scalar-squared, the Euler (Gauss-Bonnet) form being in the kernel; two explicit coupling functions aW, aR with mu = 40 aW - 24 aR (Theorem 3). |
| 6 | Which fibre metrics are admissible? | Registered primary question, for the class A that keeps the section's 3+1 split: **UNDETERMINED.** No negative value of ell-star found in A; proved on an eight-parameter subfamily (Theorem 4); the two-negative class is **RULED OUT** from A (Lemma 5). |

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95. No SOURCE, grade, scientific matrix status, ledger verdict, cap, priority, state, norm, density, regulator or physical datum change.

program_target: LB-CLASS; tier: T2; expected_delta: decide the sign of ell-star on A and answer five secondary questions; actual_delta: primary UNDETERMINED, secondary results as tabulated. observer_readout_premise: not applicable.

## 1. Selection and disclosure

Joe asked in chat on 2026-12-16 which questions the program was not asking, received six, and directed: "Answer the questions in a run". The [preregistration](../../lab/process/d2-regulator-class-preregistration-2026-12-16.json) was pushed to main at `7cdb3387` before any computation. The scored question is number 6 for the class A; forecast E/R/U = .20/.45/.35, with RULED OUT predicted. The five others were registered as unscored secondary questions.

**The prediction was wrong in direction.** A negative value of ell-star in A was the predicted outcome. None was found, the search converged onto the known zero family, and a subfamily was proved nonnegative. The registered criterion for ESTABLISHED is a proof on all of A, which was not obtained, so the outcome is UNDETERMINED. Brier .665.

**One working expectation was wrong and is corrected in the probe.** The scalar-squared coupling was expected to stay positive on the tilted ray inside A. Both couplings are negative there (section 3).

```gu-typed-objects
result: regulator-class constraints on the D2 leading coefficient; invariant part; residual sign on the split-preserving class
carrier: real189-dimensional D2 principal coefficient space and its seven-dimensional SO3-fixed quotient LAYER=ambient CHIRALITY=N/A
pairing: invariant dual evaluations, not a physical inner product ON=coefficient-space
real_structure: rational curvature coordinates and real fibre metrics; complex eigenvalues only through rational symmetric functions
grading: order h, metric derivative degree4
action_owner: repository-construction, unchanged D2 primitive metric coefficient S_w plus S_F
target: admissible weight classes and the sign of the residual functional on the class A MAP-TYPE=quotient
```

## 2. No nontrivial integrable Lorentz-invariant density in the stated class - ESTABLISHED

Invariant weights such as constants certainly exist; this section excludes their coefficient integrability under its hypotheses. Singular measures supported on lower-dimensional strata, signed prescriptions and regularized integrals are outside this theorem.

Let G = O(eta) act on the fibre Y by y -> L^T y L. Lebesgue measure on symmetric matrices and det y are G-invariant, so rho dy is a G-invariant measure, and F is G-equivariant.

**Theorem 1.** Let f >= 0 be a measurable function on Y, invariant under G at every point, that is not zero almost everywhere. Then the integral of f rho dy over Y is infinite. In particular, for every measurable G-invariant weight w >= 0 not almost everywhere zero,

    int_Y w rho |mu(F(y))| dy = infinity,    hence    int_Y w rho ||F(y)|| dy = infinity.

Proof. Call y regular if S has four distinct eigenvalues; the regular set is open with null complement.

(a) *Finite stabilizers.* If g in G fixes a regular y then g commutes with S (from g^T eta = eta g^-1), so g = p(S) for a polynomial p. S is eta-self-adjoint because eta S = y is symmetric, so g is eta-self-adjoint and eta-orthogonal, g^2 = 1, and g is diagonal with entries +-1 in the complex eigenbasis of S: at most 16 elements. The same computation for the Lie algebra, omega^T y + y omega = eta [S, omega], gives a trivial stabilizer algebra, so orbits of regular points have dimension 6.

(b) *Slices.* At a regular y_0 the four coefficients of the characteristic polynomial of S have independent differentials (move the eigenvalues along S + t p(S)) and are constant on orbits. Choose a four-dimensional affine slice U through y_0 transverse to the orbit. Shrinking U, the characteristic polynomial is injective on U, so each orbit meets U at most once, and Pi: G x U -> Y, (g, s) -> g.s, is a local diffeomorphism whose fibres have at most 16 points.

(c) *Factorization.* Pi intertwines translation on G with the action on Y, so the pull-back of rho dy is translation-invariant in the first factor and equals dg x nu(s) ds with dg Haar measure (G is unimodular, so the side is immaterial) and nu > 0 continuous. For G-invariant f, f(Pi(g, s)) = f(s), hence

    int_Y f rho dy >= (1/16) vol(G) int_U f nu ds.

(d) Countably many images Pi(W x U), W a neighbourhood of the identity, cover the regular set. If f is not almost everywhere zero, some chart has int_U f nu ds > 0 by Tonelli, which also gives measurability of f on almost every slice. G is not compact, so vol(G) is infinite. The argument is unchanged for the identity component of G.

For the displayed consequence take f = w |mu o F|: mu o F is a nonzero rational function, so its zero set is null, and |mu(F)| <= ||mu|| ||F||. QED

The probe checks the ingredients exactly: unit Jacobian of congruence by Lorentz maps, orbit rank 6 at regular points of all three spectral classes with a drop at eta and at a repeated eigenvalue, and the slice density prod |d_a - d_b| on the positively co-diagonal class, with a planted wrong density rejected. The theorem is the general statement behind a familiar fact: the orbit of a boost has infinite volume.

**Corollary 1 (the residual is Lorentz-violating).** For the ordinary absolutely convergent coefficient integral with a nonnegative measurable weight nonzero almost everywhere on some set of positive measure, Theorem 1 excludes an invariant weight. Moreover, let c = int_Omega rho F dy be the integrated coefficient of a nonempty open region Omega compactly inside the [explicit neighbourhood](d2-explicit-radius-2026-12-15.md) of the section. Then c is not a Lorentz-invariant element of V.

Proof. [Weyl^2] and [R^2] are independent Lorentz-invariant vectors of V (probe: independence). Finite-dimensional real representations of so(3,1) are completely reducible, and the finite component group is handled by averaging, so invariant vectors and invariant functionals have the same dimension, at least 2. The probe bounds the rotation-invariant functionals fixed by boosts by 2 (rank 5 of the boost differences on seven coordinates). Both spaces therefore have dimension exactly 2 and the two classes span the invariant vectors. ell-star annihilates both (probe: it annihilates Riem^2, Ric^2, R^2 and Weyl^2). On the neighbourhood ell-star(F) >= 0 with a null zero set, so ell-star(c) > 0. QED

So near the section the obstruction of the spectral-form note is sharper than "nonzero": the leading coefficient that survives has a component outside the Lorentz-invariant plane (in the spin-(2,2) sector, by the decomposition recorded in the spectral-form note and not re-verified here). Whether a full, non-leading, finite-h operator inherits this is not addressed.

## 3. Signature, and the invariant part - ESTABLISHED

**Theorem 2 (positive-definite signature).** Replace eta by a positive-definite delta and let y be positive definite, in the same algebraic formula B_y(R) = sum_{P,Q} (y^-1 wedge y^-1)_{PQ} tr(A_P A_Q), A_P = S^-1 [S, R_P]. Then B_y is a positive-semidefinite quadratic form on the 20-dimensional curvature space; B_y(R) = 0 exactly when every curvature endomorphism R_P commutes with S; B_y is the zero form exactly on the ray y = c delta; at a metric with four distinct relative eigenvalues it is positive definite. Consequently, for measures with integrable coefficient, every positive measure not carried by the ray has an integrated form that is nonzero; a measure with positive density on a nonempty open set gives an integrated form positive on every nonzero curvature symbol. Merely assigning positive total mass to an open set does not guarantee this last assertion for a singular measure.

Proof. A_P is y-self-adjoint: y A_P is symmetric (probe, both signatures). For y positive definite the trace pairing of y-self-adjoint operators is positive definite, and so is y^-1 wedge y^-1 on two-forms. B_y(R) is therefore the squared norm of (A_P) in the tensor product, zero exactly when all A_P vanish. The R_P span so(4) as R varies, and only scalars commute with so(4). At a regular metric the commutant of S in so(4) is zero. A positive-semidefinite form that vanishes on all curvature symbols vanishes identically, because the symbols span the curvature space (probe), so a nonzero semidefinite form has a nonzero class modulo the kernel quadratics. QED

The probe confirms inertia (20, 0, 0) at a regular metric, (19, 0, 1) at a double eigenvalue, (0, 0, 20) at delta, and in Lorentzian signature inertia (11, 9, 0) and (12, 8, 0) at two regular metrics.

*Meaning and limit.* Every cancellation result of this chain uses the indefiniteness that Lorentzian signature gives the two pairings in the proof. The theorem concerns the same algebraic formula. The Clifford contraction and its constant -39/2 were not re-derived in positive-definite signature, so this is a formal analogue of the coefficient, not a Euclidean D2 theorem.

**Theorem 3 (invariant part).**

1. The Euler form Riem^2 - 4 Ric^2 + R^2 is nonzero as a quadratic form and maps to zero in V. It lies in the 21-dimensional kernel.
2. The Lorentz-invariant plane of V is spanned by [Weyl^2] and [R^2], with seven-coordinate vectors (0, 4/3, 0, -4, 2, 2, -4) and (4, -8, 4, 0, 0, 0, 0).
3. The dual invariant functionals are

       aW = (1/24, 1/24, 1/24, -1/24, 19/144, 19/144, -1/16),
       aR = (5/72, -1/18, 5/72, -1/144, 5/432, 5/432, 0),

   so the invariant projection of F(y) is aW(y) [Weyl^2] + aR(y) [R^2], and mu = 40 aW - 24 aR.
4. On a squared curvature entry in an eigenframe the two functionals take the values eps_P eps_Q times (1/45, 1/120, 19/1440) and (1/108, 0, 1/864) for equal, dual and adjacent index pairs.
5. On the positively co-diagonal class off the conformal ray both couplings are positive: by item 4 and the eigenframe form of Theorem A of the spectral-form note each is a sum over index pairs of a nonnegative constant times 2 (d_a - d_b)^2 / (d_a d_b d_m d_n), and Lorentz invariance carries this from diagonal to co-diagonal metrics (closed form checked on six boosted metrics). On the tilted ray eta + tau (e_0 e_1^T + e_1 e_0^T), which lies in A, both are negative at tau = 1/50.
6. To second order at the section, with T = tr(a_0^2) the traceless norm of a = eta^-1 (y - eta),

       aW = (2/3) T + O(3),    aR = (1/9) T + O(3),    mu = 24 T + O(3).

   T is indefinite of signature (6, 3) on traceless directions.

The exact probe checks all six items. For the global invariant-dual claim, use the inherited two-dimensional invariant dual space: the rank-five boost-difference bank bounds its seven-coordinate realization by a two-dimensional nullspace. The displayed duals span that nullspace and are normalized on the invariant plane. Thus global invariance is not inferred from sampled boosts alone.

For item 6 the proof uses the full SO3-invariant quadratic decomposition in cone-decision section5: q2 = aS sigma^2 + aV |v|^2 + aT ||T_spatial||^2. The displayed aW evaluates these three coefficients as (1/2,-4/3,2/3), and aR as (1/12,-2/9,1/9). Since tr(a0^2)=(3/4)sigma^2-2|v|^2+||T_spatial||^2, the full quadratic identities follow. The eight directional checks are controls; they also reproduce mu=-48 tau^2 on the tilted ray.

*Reading.* Among the three parity-even Lorentz-invariant quadratic forms Riem^2, Ric^2, R^2 the kernel is exactly the Euler line. (Corrected after the second review: the [cone-decision note](d2-cone-decision-2026-12-15.md) lists three rotation-invariant kernel quadratics, the Euler form is a multiple of the first only, and the reviewer identified the other two as parity-odd; so annihilating the Euler form is not the whole descent condition on rotation-invariant functionals.) The invariant part of the leading coefficient is the pair of quadratic-gravity couplings, with no third one. To second order near the section the two couplings are locked in the fixed ratio 6 : 1 and share one indefinite factor, so along a fixed perturbation ray with T nonzero the quadratic terms control the signs sufficiently close to the section. No sign follows on T=0 directions from this expansion, and no uniform neighbourhood claim follows from the quadratic term alone. The sign theorems of quadratic gravity are not transferred: these are coefficients of the reconstructed D2 form at leading order, and naming them is a comparator, not a claim.

## 4. Is the inherited coefficient right? - ESTABLISHED on the tested set

Every result since 2026-12-13 inherits Q = -(39/2) h B from the [metric-fourth owner](d2-metric-fourth-2026-12-13.md). Two independent comparisons:

- The form B implemented in this chain's probes, multiplied by -39/2, equals all 12 Clifford-contraction control matrices stored by that owner (section, two off-section diagonal metrics, four normals each), entry by entry. A second implementation written for either signature agrees with the inherited one on all 210 curvature pairs at one Lorentzian metric. The four section matrices are zero, so 8 of the 12 comparisons are informative.
- The [fourth-normal owner](d2-fourth-normal-2026-12-16.md) derives a different object by a different route: the leading large-coupling Gram after eliminating the connection. Its six published control matrices equal **-B/8** entry by entry, and so do 20 runs of the owner's code on five diagonal metrics with all four axis normals, 18 of them new cases: 24 distinct cases, of which the 2 at the section are zero and the 22 others have at most 6 nonzero entries each. Both comparisons use diagonal metrics only; the form B at non-diagonal metrics, on which section 6 rests, is covered by Theorem A of the spectral-form note and its probe, not by a cross-check against either owner. Its published value -1/576 is -(1/8)(1/72). A planted constant -1/4 is rejected.

Thus the normalized leading matrices differ by 1/156 on the tested set. The full asymptotic terms are -B/(8h) and -(39/2)h B, whose ratio is 1/(156 h^2), not 1/156. If the algebraic identity holds generally, sign and cancellation statements transfer between these normalized leading forms with their stated factors; this does not exchange the high-frequency and small-h limits, control subleading terms or prove integrability of the full operator. **UNDETERMINED:** the identity for non-diagonal metrics and oblique normals; the owner's code is diagonal-frame only and no proof was attempted. The registered expectation (probability .6, constant 1/156) is confirmed on the tested set only.

## 5. Decision relevance - documentary

A count over the repository, not a judgment. Dated 2026-12-08 to 2026-12-16 there are 31 earlier D2 notes under `explorations/conditional-build/` (12 at tier T1, 19 at T2) and 29 D2 entries in the [action-constraint matrix](../../lab/process/action-constraint-matrix.json). Every one of the 28 entries that state an effect states that no scientific cell, intersection, ledger verdict, SOURCE, grade, cap or priority changed; the remaining entry states none. The `missing_object` field names an admitted domain in 10 of the notes, a regulator in 4 and a positivity structure in 5. LB-CLASS stood at 251 runs before this one.

The chain has produced exact structure and has not moved a matrix cell, and the present chain has not supplied a proved hosting/decision bridge. Missing-object counts alone do not prove that a source-supplied or Joe-chosen regulator is the only way to move a cell: a class-level necessity or coverage theorem remains an allowed route. Theorem 1 and Corollary 1 narrow what such a specification can be. Whether to continue is a priority decision and is not made here.

## 6. The class A - primary question, UNDETERMINED

**Definition.** A = { y in Y : y_00 < 0 and the spatial block (y_ij) positive definite }. Equivalently y(u, u) < 0 and y^-1(u^flat, u^flat) < 0: the section's time axis is timelike for y and the section's constant-time slices are spacelike for y. A is open, convex, rotation-stable, contains eta, and is not boost-stable.

**Reduction (from owned theorems).** By the corollary to Theorem 3 of the cone-decision note, applied to the rotation-stable open neighbourhood A of eta: all-clock cancelling regions inside A exist if and only if ell-star(F(y)) < 0 for some y in A.

**Theorem 4 (aligned shift).** Let y in A have shift vector v = (y_0i) equal to zero or to an eigenvector of the spatial block. Then ell-star(F(y)) >= 0. In a rotated frame y = [[-a, v], [v, h1]] + diag(h2, h3) with a, h_i > 0, and with w = v^2,

    ell-star(F(y)) = (2/5) N / (h2^2 h3^2 (a h1 + w)^2),    N = N_0 + N_1 w + N_2 w^2,
    N_2 = (a + h1)(h2 + h3) + 4 (h2 - h3)^2,

N_0 the static value and N_1 the polynomial recorded in the probe; N >= 0 for all a, h_i > 0 and w >= 0.

Proof. The time axis lies in the invariant plane of the 2 x 2 block, so its spectral weights are z_2 = z_3 = 0 and z_0 + z_1 = -1. In Theorem C of the spectral-form note only the pairing {01|23} has a nonzero weight, zeta = z_0 z_1 = w / (4w - (a - h1)^2). With theta = k_0 k_1 + k_2 k_3 > 0, alpha = (k_0 + k_1)(k_2 + k_3)/2 > 0 and beta^2 = -(k_0 - k_1)^2 (k_2 - k_3)^2 / 4, the bracket of Theorem C is

    Q = 2 alpha (alpha - theta)^2 + beta^2 [ 2 alpha + 8 theta (6 zeta - 1) ].

*Complex block,* 4w > (a - h1)^2: k_1 is the conjugate of k_0, so beta^2 >= 0; zeta >= 1/4, so 6 zeta - 1 > 0; Q >= 0. *Real block,* 4w < (a - h1)^2: all k_a are real and positive, y is positively co-diagonal, zeta <= 0, and Theorem C reads Q = sum_pi (1 - 12 t_pi) theta_pi (theta_pi' - theta_pi'')^2 with every factor nonnegative. *Repeated eigenvalues and the boundary 4w = (a - h1)^2:* N is a polynomial and both cases hold on open sets whose union is dense, so N >= 0 by continuity. QED

The family has eight parameters in the ten-dimensional fibre. It contains all static metrics (Corollary C1 of the spectral-form note is the case w = 0) and all metrics with isotropic spatial block and arbitrary shift. The probe verifies the three displayed identities symbolically and the closed form against the native value on seven exact samples of both block types.

**Lemma 5 (RULED OUT: two-negative metrics in A).** A co-diagonal metric with two negative relative eigenvalues does not lie in A, in any Lorentz frame.

Proof. In its co-diagonal frame y = diag(D_0, D_1, D_2, D_3) with D_0 > 0 > D_1 and D_2, D_3 > 0, and the time axis has components u' with u'_0^2 = 1 + |u'|^2. y(u,u) < 0 forces |D_1| u'_1^2 > D_0 (1 + u'_1^2), so |D_1| > D_0. y^-1(u^flat, u^flat) < 0 forces u'_1^2 / |D_1| > (1 + u'_1^2)/D_0, so D_0 > |D_1|. QED

All sixteen metrics of the two exact balances of the cone-decision note lie outside A (probe), the second set by Lemma 5.

**Evidence without proof.** ell-star >= 0 on all 720 metrics of a deterministic rational grid in A (exact; 12 exact zeros, smallest positive value about 3.8e-3). Uncertified floating-point scouting, not part of the probe, ran 150 local minimizations and 60,000 random samples in A, found no negative value, and saw the minima converge to the zero family a eta + c w w^T, which meets A (probe: an exact zero in A with a time component of w).

**The class matters.** Outside A the sign is lost even in the positively co-diagonal class: an exact rational metric with four positive relative eigenvalues and y_00 > 0 has ell-star = -51145215623/27433728 and mu > 0 (probe; a planted control that drops the condition y_00 < 0 admits it).

**Why this stays UNDETERMINED.** The claim is a polynomial inequality in six essential variables (ell-star is homogeneous) whose zero set passes through the interior of A, so no margin is available and a sum-of-squares certificate was not found within the cap. Symbolic expansion of the general numerator did not terminate in ten minutes. The registered criterion requires a proof on all of A.

*If the inequality holds,* every nonempty relatively compact open-region regulator inside A, with the stated positive native density, leaves a nonzero and Lorentz-noninvariant leading coefficient, and cancellation requires metrics for which the section's time axis is not timelike or its time slices are not spacelike. That sentence is conditional. Measures carried by the zero set of ell-star o F are outside it: Kerr-Schild metrics with small coefficient lie in A and have F = 0.

**Disposition of the other registered class items** (added after the second review). *Lorentz saturation of A:* answered. Every positively co-diagonal metric is Lorentz-congruent to a static one, so the positively co-diagonal class lies in G.A, and the exact negative metric above belongs to it. ell-star is therefore not one-signed on the saturation G.A, and A cannot be enlarged to a boost-stable class with the same conclusion. *Nested-cone class:* not done. *Spectral density (question 1):* the slice density 8 prod d_a^-2 prod |d_a - d_b| is verified; with mu > 0 on the positively co-diagonal class (Theorem 2 of the cone-decision note) the reduced spectral integral of the mu channel is strictly positive for nonnegative densities supported there. This is a derived remark, not a separate probe check.

## 7. Verification

[Probe](../../tests/program-focus/d2_regulator_class_probe.py): 91 exact assertion evaluations under 47 distinct names, rational arithmetic and computer algebra only, with [certificate](../../lab/process/d2-regulator-class-certificates.json) write and deterministic replay; a fast replay mode skips the slow owner-code comparison. Planted controls: wrong dual functional, wrong slice density, wrong constant -1/4, dropped class condition.

[Lean](../../Lean/GUFormalization/D2RegulatorClass.lean): 29 kernel-checked integer statements in core Lean without Mathlib, covering the dual-functional identities, the vanishing of ell-star on the invariant plane, mu = 40 aW - 24 aR, the aligned-shift numerator and its leading coefficient at six integer points, and bookkeeping constants. Lean certifies sample arithmetic only. Theorems 1 to 4 and Lemma 5 are reviewed prose with exact computer-algebra support.

Erratum to the spectral-form note, applied in the same commit: its examples diag(1,-1,4,4) and the tilted ray have a repeated relative eigenvalue and lie on the boundary of the open classes they illustrate; the regular examples are in its certificate.

## 8. Limits

- Leading order in h, coefficient level, at the section point. Nothing here concerns the full operator, a state, an energy or evolution.
- Theorem 1 is about weights on the fibre at a point with the density rho. It does not say a Lorentz-invariant theory cannot exist; it says such a theory cannot obtain this coefficient as a convergent fibre integral with an invariant weight.
- "Lorentz-violating" in Corollary 1 means: not in the invariant plane of the coefficient space. No physical preferred frame is asserted.
- Theorem 2 is a formal positive-definite analogue, not a derived Euclidean action.
- The -1/8 relation is established on 22 nontrivial diagonal cases, not in general, and the owner cross-checks do not reach non-diagonal metrics.
- A is one natural class, chosen in the preregistration. No claim is made that a physical regulator lies in A.
- Section 5 counts file fields; it does not evaluate the scientific worth of the chain.

## 9. Next objects

(a) Prove or refute ell-star >= 0 on A. The zero family and the aligned-shift form suggest a completed-square identity in the variables (alpha, theta, beta, zeta) extended by the two transverse shift components. (b) Prove the -1/8 identity for general metrics and normals from the two owners' definitions. (c) Decide whether the two invariant couplings can both be cancelled by a region near the section; item 6 of Theorem 3 reduces the leading order to the single condition that T integrates to zero. For (a) the second reviewer proposed an unverified route: A is linear in the clock weights (sum z_a k_a < 0 and sum z_a / k_a < 0); on the real-spectrum part the claim reduces to copositivity of an explicit 3 x 3 form on the positive orthant; on the complex part numerics suggest the sharper N0 - 8 N2 >= 0. None of this is proved. These are recorded here and not added to the opportunity register.

## 10. Acceptance and closeout

Acceptance basis: candidate8ed4e9771 integrated with mainadccac6d0; independent review corrected density scope, asymptotic normalization, quadratic-order signs, Euclidean measure support and decision relevance before acceptance. The full --verify replay (including extended owner-code comparison) passed91 checks and core Lean passed29 sample arithmetic statements. No formal proof of the general theorems is claimed.

A second read-only specialist review, commissioned by the drafting session in parallel and returned after acceptance, found no mathematical error and no counterexample; its residual wording, count and disposition corrections are integrated here and recorded as an addendum to the review note. No result changed status and no run was booked for the integration.

T2: one specialist review, [review note](../../lab/process/hostile-reviews/2026-12-16-d2-regulator-class-review.md); exact probe with replay; limited Lean. Forecast outcome UNDETERMINED, Brier .665 (pre-execution, three-way; predicted RULED OUT). Matrix entry `d2_regulator_class_2026_12_16`. The previously registered attempt is booked once: counter394->395, LB251->252; both bets remain5/24 and LC395 is next. No scientific matrix cell or intersection, ledger verdict, SOURCE, grade, bet, cap, priority or physical choice changed.

**Plain English.** Six questions the D2 work had skipped, answered in one pass. First: a nontrivial nonnegative measurable Lorentz-invariant weight cannot make this ordinary coefficient integral absolutely convergent; this does not exclude singular measures or regularized prescriptions; and close to the section what survives is not just nonzero but direction-dependent. Second: the same formula written for four space-like directions is a sum of squares and nothing can cancel it, so cancellation is a feature of having a time direction (a formal comparison; the full derivation was not redone in that setting). Third: thirty-one notes in nine days have not changed any entry in the decision matrix. Fourth: the starting formula was cross-checked against two independent derivations and agrees exactly on the diagonal test set. Fifth: the part of the coefficient that all observers agree on is a combination of two classical curvature terms, with a third classical term dropping out. Sixth: for metrics that keep the section's split into time and space, the candidate obstruction was never found negative and is proved nonnegative on a large subfamily, but a full proof is missing, so that question stays open.
