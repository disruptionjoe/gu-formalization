---
title: Spectral form of the D2 leading coefficient - near the section it cannot be cancelled
status: exploration
doc_type: structural-result
created: '2026-12-15'
basis_revision: 363f1ff4ba7f1d25f44de89812a046469775a657
program_target: LB-CLASS
tier: T1
expected_delta: Decide the sign of the residual near-section functional ell-star, using real-group spectral structure of the fibre as method.
actual_delta: ESTABLISHED ell-star o q >= 0 on a neighbourhood of the section with zero set there the family eta-multiple plus rank one, hence RULED OUT all-clock cancelling regions near the section; ESTABLISHED commutator and spectral forms of the coefficient and global closed forms of mu and ell-star. Size of the neighbourhood and the global sign region stay UNDETERMINED.
class_covered: Leading order-h D2 metric4 coefficient at eta on the full Lorentz fibre, all clocks; open regions and positive measures in a neighbourhood of the section ray; coefficient level only.
premises:
- explorations/conditional-build/d2-cone-decision-2026-12-15.md
- explorations/conditional-build/d2-invariant-cone-2026-12-14.md
- explorations/conditional-build/d2-moment-realization-2026-12-13.md
source_bridge:
  status: conditional
  reason: Native leading coefficient geometry of the reconstructed D2 action; representation theory is used as method only, not as a claim about GU.
kill_condition: All-clock cancellation of this leading coefficient by regions near the section only; no native mechanism killed.
missing_object: A quantitative radius for the positivity neighbourhood, the exact sign region of ell-star on the fibre, and an independently specified physical regulator region.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The leading coefficient is a commutator, and near the section it has a sign

**ESTABLISHED.** Write S = eta^-1 y for the relative operator of a fibre metric y and X = S^-1.

1. *Commutator form.* A_P = S^-1 [S, R_P]. The whole coefficient B_y measures the failure of the curvature endomorphisms to commute with S, and in an eigenframe of S it is diagonal with an explicit kernel.
2. *Global closed forms.* The Lorentz-invariant functional mu and the residual functional ell-star of the [predecessor](d2-cone-decision-2026-12-15.md) are explicit rational functions on the whole fibre: mu of the spectrum of X alone, ell-star of the spectrum and the moments of the section's time axis. ell-star is governed by the resolvent cubic of the characteristic quartic.
3. *Fourth-order form.* ell-star o q vanishes to order four at eta. Its quartic leading form is nonnegative, with an elementary proof, and vanishes exactly on the directions eta-multiple plus rank one.
4. *Local positivity.* There is a neighbourhood N of the section ray on which ell-star o q >= 0, with equality exactly on metrics a eta + c w w^T.

**RULED OUT:** all-clock cancellation near the section. Every nonempty open region with compact closure inside N, and every finite positive measure on N with integrable coefficient that is not carried by the zero family, has a nonzero leading all-clock coefficient. The question left UNDETERMINED by the predecessor is decided.

**UNDETERMINED:** any radius for N; the exact region of the fibre where ell-star o q >= 0; the physical regulator; finite h; the full order-4 operator; class-C membership; state positivity.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95. No SOURCE, grade, scientific matrix status, ledger verdict, cap, priority, state, norm, density, regulator or physical datum change.

program_target: LB-CLASS; tier: T1; expected_delta: decide the near-section sign; actual_delta: ESTABLISHED local positivity and RULED OUT near-section cancellation, with the closed forms above. observer_readout_premise: not applicable.

## 1. Selection, scope of the import and disclosure

Joe directed in chat on 2026-12-15: dig into the Langlands program, find insights that could be impactful and use them. The repository's [intake](../intake-frenkel-langlands-2026-07-20.md) already types "GU should exhibit Langlands duality" as an import with no native anchor, and this run respects that. What is used is the part of that program that is ordinary structure theory of real reductive groups, applied as method to a native object that already has the right shape: the fibre is the symmetric space GL(4,R)/O(3,1), and the coefficient map F is equivariant for the Lorentz group of eta. Section 7 lists exactly which structures were used and what was not.

The [preregistration](../../lab/process/d2-spectral-form-preregistration-2026-12-15.json) was pushed on the session branch at `f98cf29d` before any computation of the spectral form, the continued invariant or the clock polynomial. Forecast E/R/U = .45/.15/.40 for "ell-star o q >= 0 near the section". It was informed by the finite evidence of the predecessor draft and is not GU odds.

**One registered secondary expectation was wrong.** The registration expected negative values of mu "only off the real class" and that every cancelling region "must meet the complex-pair class". Both fail: real-diagonalizable metrics with two negative relative eigenvalues carry negative mu and an exact balance (section 3). The predecessor note is corrected in the same commit.

**Independent convergence.** The specialist who reviewed the predecessor, without access to this run, reached the same quartic form, the same nonnegativity decomposition and the same local conclusion by a different route (exact fit on 66 directions and a grid identity). That report is recorded in the [review](../../lab/process/hostile-reviews/2026-12-15-d2-spectral-form-review.md). It is a replication of sections 4 and 5, not of the closed forms of section 3.

```gu-typed-objects
result: commutator and spectral form of the D2 leading coefficient; local sign theorem at the section
carrier: real189-dimensional D2 principal coefficient space and its seven-dimensional SO3-fixed quotient LAYER=ambient CHIRALITY=N/A
pairing: invariant dual evaluations, not a physical inner product ON=coefficient-space
real_structure: rational curvature coordinates and real Lorentz fibre metrics; complex eigenframes only as analytic continuation of rational identities
grading: order h, metric derivative degree4
action_owner: repository-construction, unchanged D2 primitive metric coefficient S_w plus S_F
target: sign of the residual invariant functional near the section MAP-TYPE=quotient
```

## 2. Commutator form - ESTABLISHED

Inherited: B_y(R) = sum_{P,Q} (y^-1 wedge y^-1)_{PQ} tr(A_P A_Q), A_P = R_P + y^-1 R_P^T y, where R_P is the eta-antisymmetric endomorphism of the curvature tensor for the two-form pair P.

**Theorem A.** A_P = S^-1 [S, R_P].

Proof. eta-antisymmetry gives R_P^T = -eta R_P eta^-1, so y^-1 R_P^T y = -S^-1 R_P S and A_P = R_P - S^-1 R_P S.

Consequences, each checked exactly by the probe.

- *Centralizer.* B_y(R) = 0 whenever every R_P commutes with S, that is, whenever the curvature takes values in the common isometry algebra of eta and y.
- *Kerr-Schild metrics.* If y = a(eta + c k k^T) with k null, then S = a(1 + cK) with K^2 = 0 and K R_P K = 0 by antisymmetry. Then A_P = c[K, R_P] exactly, and every term of tr(A_P A_Q), after a cyclic rotation of the trace, contains K R K or K^2 and vanishes. So **F(y) = 0 on all Kerr-Schild metrics**; the zero set of F is larger than the multiples of eta. (This exact fact was first reported by the hostile reviewer of the predecessor.)
- *Eigenframe form.* If S is diagonalizable in an eta-orthonormal frame e_a with eigenvalues lambda_a, then with eps_(a,b) = eta_a eta_b,

      B_y(R) = 2 sum_{(a,b),(m,n)} eps_(a,b) eps_(m,n) (lambda_a - lambda_b)^2 / (lambda_a lambda_b lambda_m lambda_n) R(e_a,e_b,e_m,e_n)^2,

  (a,b) the endomorphism pair and (m,n) the two-form pair; by the pair symmetry of R the two roles can be exchanged without changing the total. The kernel is the eigenvalue of (Ad_S + Ad_S^-1 - 2) on the endomorphism pair times that of the exterior square of S^-1 on the form pair.

## 3. Global closed forms - ESTABLISHED

Let e_1..e_4 be the elementary symmetric functions of the eigenvalues k_a of X = y^-1 eta, u = e_0 the time axis of the section (the vector fixed by the rotation group K; not the symbol covector xi that the premises call the clock), and m_j = eta(u, X^j u), so m_0 = -1.

**Theorem B (mu).** On the whole fibre

    mu(F(y)) = (e_1^2 e_4 + e_1 e_2 e_3 - 16 e_2 e_4 - e_3^2) / e_4.

Proof. On the open class of metrics diagonal in an eta-orthonormal frame the predecessor's Theorem 2 gives mu as a symmetric rational function of the spectrum, and the probe verifies symbolically that it equals the right-hand side. Both sides are rational functions of y whose denominators are powers of det y, so equality on a nonempty open set is a polynomial identity and holds on the whole fibre.

So mu sees only the spectrum. It is blind to the time axis and to Jordan structure: mu(F(y)) = 0 whenever S has a single eigenvalue, although F(y) need not vanish there (bank value ell-star = 16/135 on an order-3 nilpotent perturbation).

**Three open classes.** For Lorentzian y the regular semisimple spectra of S are of three kinds: four positive real eigenvalues (class P+, the one containing eta); four real with exactly two negative, one of them on the timelike eigenvector; one complex-conjugate pair and two positive real. Nothing else occurs: with four distinct real eigenvalues the eigenvectors form an eta-orthogonal non-null frame in which y = diag(-lambda_0, lambda_1, lambda_2, lambda_3), and signature (3,1) leaves only those two sign patterns; a complex pair lives on a plane of signature (1,1), which forces the other two eigenvalues to be positive. The remaining metrics have repeated eigenvalues or Jordan blocks. Theorem 2 of the predecessor covers P+ only.

- On the two-negative class mu takes both signs: 305/36 and -3/2 on the two regular bank metrics of that class. The predecessor's probe certifies an exact positive balance supported entirely in that class. The simplest negative example, diag(1,-1,4,4) with mu = -25/16, has repeated eigenvalues and lies in the closure of the class.
- On the complex-pair class mu also takes both signs, and it is negative arbitrarily close to eta: three of the six regular bank metrics within entrywise distance 1/10 of eta have mu < 0. On the boundary ray eta + tau(e_0 e_1^T + e_1 e_0^T), which has a complex pair and a double eigenvalue, mu = -48 tau^2 + 92 tau^4 + O(tau^5), with exact negative value at tau = 1/50, while ell-star = 8 tau^4 / (5 (1 + tau^2)^2) > 0 there.

**Theorem C (ell-star).** On the whole fibre

    ell-star(F(y)) = (2/5) (N0 - 12 N2) / e_4,
    N0 = -9 e_1^2 e_4 + e_1 e_2 e_3 + 32 e_2 e_4 - 9 e_3^2,

with N2 the explicit polynomial in e_j and m_j recorded in the [certificate](../../lab/process/d2-spectral-form-certificates.json), quadratic in the moments. If S is diagonalizable with distinct eigenvalues, real or complex, let z_a = eta(u, P_a u) be the spectral weights of the time axis (sum z_a = -1) and, for each of the three pairings pi = {ab|cd} of the four eigenvalues,

    theta_pi = k_a k_b + k_c k_d,    t_pi = z_a z_b + z_c z_d.

Then

    ell-star(F(y)) = 2/(5 k_0 k_1 k_2 k_3) * sum_pi (1 - 12 t_pi) theta_pi (theta_pi' - theta_pi'')^2,

pi', pi'' the other two pairings. The theta_pi are the roots of the resolvent cubic of the characteristic quartic, and theta_1 - theta_2 = (k_0 - k_3)(k_1 - k_2) and cyclically.

Proof. (a) By Theorem A's eigenframe form and linearity, on P+ one has ell-star(F(y)) = sum g_PQ(lambda) M_PQ, where M_PQ is 2 eps_P eps_Q times ell-star evaluated on the form R -> R(e_a,e_b,e_m,e_n)^2. (b) For a fixed quadratic form Phi on curvature, each of the seven coordinates of its K-average is a homogeneous quartic in u and depends on the frame only through u. Reason: the ten K-invariant quadratics I_j(u) are contractions of R x R with u in which the electric, magnetic and spatial parts are each quadratic in u, so each I_j is quartic in u; and with the Lorentz-invariant pairing on quadratic forms the coordinates are c_k(Phi; u) = sum_j (G^-1)_kj <Phi, I_j(u)>, where the Gram matrix G of the invariants does not depend on u and is nondegenerate on the K-fixed subspace. Equivalently, the Casimir spectrum of section 7 bounds the degree by 4. A reviewer also verified the conclusion without it, under the naive bound of degree 8: 40 frames, design rank 35 of 35, no mismatch. (c) The form in (a) is unchanged under each reflection e_c -> -e_c of the eigenframe. The coordinate functionals are covariant under the full orthogonal group of eta, reflections included, because the only parity-odd invariants, E0.Hs and S0.Hs, lie in the discarded kernel. So M_PQ is even in each component of u, and with 1 = (sum z_a)^2 it is on the hyperboloid a homogeneous quadratic in the four squares: a 10-dimensional space, which restricts injectively to the hyperboloid. (d) The probe evaluates all 36 M_PQ exactly on fourteen rational Lorentz frames whose design matrix has rank 10, and they equal the stated pairing formula; that is an identity. (e) The sum over the 36 pairs collapses symbolically to the resolvent form and to (2/5)(N0 - 12 N2)/e_4. (f) Rational continuation as in Theorem B. The probe replays the global form on 23 metrics of every class, including Jordan types and the eight certificate metrics.

**Corollary C1 (static metrics).** If y_0i = 0 and y_00 < 0 (the spatial block is then positive definite), the time axis is an eigenvector, all t_pi vanish and ell-star(F(y)) = 2/(5 e_4) sum_pi theta_pi (theta_pi' - theta_pi'')^2 >= 0, with equality exactly when at least three eigenvalues coincide. The condition y_00 < 0 is needed.

Away from the section ell-star is not one-signed, as the predecessor's Theorem 1 requires: it is negative on certificate metrics and on both bank metrics of the two-negative class.

## 4. The fourth-order form - ESTABLISHED

Along a ray y = eta + t s the eigenprojectors of sigma = eta^-1 s are fixed, theta_pi -> 2 and e_4 -> 1. Theorem C gives ell-star(q(eta + t s)) = t^4 P4(s) + O(t^5) with, first for diagonalizable sigma with distinct eigenvalues delta_a and then for all s as a polynomial identity,

    P4(s) = (4/5) (Delta - 12 Psi),
    Delta = 2 e_2^2 - 6 e_1 e_3 + 24 e_4 = sum_pi (delta_a - delta_b)^2 (delta_c - delta_d)^2,

Psi the explicit polynomial in e_j(sigma) and m_j = eta(u, sigma^j u) in the probe. P4(s + c eta) = P4(s). For eta-traceless s write a = s_00, v_i = s_0i, T the trace-free spatial part, q2 = tr T^2, q3 = tr T^3. Then

    P4 = (64/15) a^2 q2 - (32/5) a q3 - (32/5) a vTv + (8/5)|v|^4 + 8|v|^2 q2 + (2/5) q2^2 - (48/5) vT^2v.

The probe checks P4 against the direct Taylor coefficient on 13 directions, including a null rank-one and an order-3 nilpotent direction, and the invariant expression symbolically on all nine traceless coordinates.

**Theorem D.** P4(s) >= 0 for every s, with equality exactly when s = c eta + c' w w^T.

Proof. Let t_i be the eigenvalues of T, w_i >= 0 the squared components of v in its eigenbasis, W = sum w_i. The identity

    q2 * (15/2) P4 = 2 (4 q2 a - 3 (q3 + vTv))^2
                     + 6 prod_{i<j} (t_i - t_j)^2
                     + sum_i w_i * 6 (2 q2 - 3 t_i^2)(5 q2 + 6 t_i^2)
                     + [12 q2 W^2 - 18 (sum_i w_i t_i)^2]

is checked symbolically. For traceless T the other two eigenvalues are real, which gives t_i^2 <= (2/3) q2. So the third line is nonnegative, and (sum w_i t_i)^2 <= W^2 max t_i^2 <= (2/3) q2 W^2 makes the last bracket nonnegative. If q2 = 0 then P4 = (8/5)|v|^4. Equality forces T uniaxial, v along its axis and a fixed, which is exactly the trace-free part of c' w w^T; the case T = 0, v = 0 is w along the time axis.

## 5. Local positivity - ESTABLISHED

**Lemma E.** Let g be real-analytic near 0 in R^n with g = g_4 + O(|x|^5), g_4 a quartic form. Let Z be a closed cone with Z minus the origin a smooth submanifold of codimension r. Suppose g and dg vanish on Z near 0, g_4 >= 0 with zero set Z, and the Hessian of g_4 has rank r at every point of Z minus the origin. Then g >= 0 on a neighbourhood of 0, with zero set Z there.

Proof. Only five continuous derivatives are used. Write d(x) for the distance to Z. Since g_4 >= 0 vanishes on Z, its Hessian at a point p of Z minus the origin is positive semidefinite with kernel containing the tangent space T_pZ; rank r makes the kernel equal to T_pZ and the Hessian positive definite on the normal space. For d(x) <= eps |x| with eps small, a nearest point p of Z is a nonzero smooth point with x - p normal to Z at p and |p| <= |x|. Homogeneity and compactness of the link of Z then give a uniform bound

    g_4(p + n) >= (lambda/2) |p|^2 |n|^2 - C |p| |n|^3 - C |n|^4    for n normal at p,

hence eps, c > 0 with g_4(x) >= c |x|^2 d(x)^2 whenever d(x) <= eps |x|, and c' > 0 with g_4(x) >= c' |x|^4 otherwise. The remainder R = g - g_4 vanishes on Z with its differential, because dg vanishes there by hypothesis and dg_4 vanishes at zeros of a nonnegative function. Its second derivatives are bounded by C |x|^3. Taylor's formula along the segment from p to x gives R(x) >= -4C |x|^3 d(x)^2. Hence g(x) >= (c - 4C|x|) |x|^2 d(x)^2 in the conical region and g(x) >= c'|x|^4 - C'|x|^5 outside it.

**Theorem F.** There is an open neighbourhood N of the ray R_+ eta in the fibre such that h = ell-star o q satisfies h >= 0 on N and h(y) = 0 exactly for y = a eta + c w w^T.

Proof. h(c y) = c^-2 h(y), so it suffices to treat y = eta + s with s eta-traceless and small; apply Lemma E on that 9-dimensional slice with g(s) = h(eta + s), g_4 = P4 and Z the cone of trace-free parts of c' w w^T. The map w -> w w^T - (eta(w,w)/4) eta is a proper immersion away from 0, injective up to sign, and its two sheets (the two signs of c') are disjoint because w w^T + w' w'^T is never a multiple of eta. So Z minus the origin is a smooth 4-dimensional cone and r = 5. N is the open cone R_+ (eta + small traceless ball), a neighbourhood of the whole ray.

- *g vanishes on Z.* For non-null w the metric a eta + c w w^T is diagonalizable with a triple eigenvalue, and every difference theta_pi' - theta_pi'' contains a factor k_i - k_j inside the triple, so Theorem C gives h = 0 on a eta + c w w^T for non-null w, and for null w by continuity.
- *dg vanishes on Z.* At such a point with w timelike, nearby metrics have a simple real eigenvalue with timelike eigenvector, and S is self-adjoint for the positive-definite restriction of eta to its orthogonal complement, so the spectrum is real, the three clustered weights z_i are nonnegative with bounded sum, and |h| <= C sum_pi (theta_pi' - theta_pi'')^2, first where the eigenvalues are distinct and then everywhere nearby by continuity. That sum is the polynomial 2 e_2^2 - 6 e_1 e_3 + 24 e_4 in X, nonnegative near the point and zero at it, hence O(distance^2). So dh = 0 there. Each directional derivative of h along the family (a, w) -> a eta + c w w^T is a rational function on the set {a > 0, a + c eta(w,w) > 0}, which is star-shaped in w, and it vanishes on the open timelike part; so dh = 0 on the whole family. A reviewer confirmed this symbolically: all ten directional derivatives of N0 - 12 N2 vanish identically in c and w. The probe confirms the full gradient is exactly zero at six points with timelike, spacelike and null w, by exact dual numbers in all ten directions.
- *g_4 and its Hessian.* Theorem D gives g_4 >= 0 with zero set Z. By rotation invariance and evenness it suffices to take w = (c, s, 0, 0). There the characteristic polynomial of the Hessian has its four lowest coefficients zero and the next one equal to

      -(2359296/3125) (c^2 + s^2)^4 (c^4 + 6 c^2 s^2 + s^4)^2 (81 c^4 + 126 c^2 s^2 + 89 s^4),

  which never vanishes. The rank is exactly 5.

**Corollary G (near-section noncancellation).** Let nu be a finite positive Borel measure on N for which F is integrable and which is not carried by the family {a eta + c w w^T}, that is, nu(N minus the family) > 0. Then the integral of ell-star(F) is strictly positive, so the integral of F is a nonzero element of the coefficient space V. Since V is by definition quadratic forms modulo those vanishing on all symbol pairs, this means: for every nonempty open region Omega with compact closure in N and the native density,

    integral_Omega 8 |det y|^-2 B_{y,xi}(p,r) d^10 y  is nonzero for some symbol covector xi and amplitudes p, r.

Compact closure is needed for the statement to make sense: over all of N the integral diverges logarithmically at both ends of the cone.

By Theorem 3 of the predecessor, every functional that is nonnegative on a rotation-stable neighbourhood of the section rotation-averages to a positive multiple of ell-star. The cone of such functionals need not be a ray (boosted copies of ell-star are candidates), but each of them has ell-star as its average, so the sign of ell-star is the whole local question, and it is now answered.

Together with the predecessor: all-clock cancelling regions exist (its Theorem 1), but every one of them leaves N, and none is contained in the class P+.

## 6. Controls and what is machine-checked

[Probe](../../tests/program-focus/d2_spectral_form_probe.py): 92 exact assertion evaluations under 30 distinct names, rational arithmetic and computer algebra only, with certificate write and deterministic replay. It covers Theorem A on all basis curvatures for three metrics including a complex-pair one; the eigenframe form on boosted metrics; the fourteen-frame interpolation with its rank; the symbolic collapse to the resolvent form and to the invariant polynomials; the global replay on 23 metrics of all classes; Kerr-Schild vanishing on all 210 basis pairs; every identity of section 4; the Hessian coefficients; exact gradients on the zero family; both signs of mu on regular metrics of the two non-positive classes; and two planted-error controls (the constant 12 replaced by 11 is rejected by the frame check and by the global replay).

[Lean](../../Lean/GUFormalization/D2SpectralForm.lean): 36 kernel-checked integer statements in core Lean without Mathlib: both closed forms on the eight certificate metrics with denominators cleared, the completed-square identity and the sign of its pieces at six integer points, positivity of the Hessian coefficient at five cone points, and the resolvent identity at three integer spectra. Lean certifies sample arithmetic only. Theorems A to F, Lemma E and the inequalities are reviewed prose and exact computer algebra, not formalized theorems.

## 7. What the Langlands program supplied, and what it did not

| Structure used | Where it enters |
|---|---|
| The fibre as the symmetric space GL(4,R)/O(3,1), and conjugacy classes of Cartan subspaces for a real symmetric pair | The three open spectral classes of section 3. Real groups have several classes where a complex group has one; the sign of mu and the possibility of balance differ between them. |
| Chevalley restriction: invariants are symmetric functions of the spectrum, the same algebraic function on every real class (the "stable" invariants) | Theorem B, and the fact that mu cannot see the class or Jordan structure. |
| The exterior square of the standard representation of GL(4) and the passage S_4 -> S_3 by the resolvent cubic | Curvature lives in two-forms tensor two-forms, so the natural parameters are the exterior-square eigenvalues k_a k_b; their sums over complementary pairs are the theta_pi of Theorem C. |
| Spherical vectors in finite-dimensional representations (Cartan-Helgason) and the associated polynomial spherical functions on hyperbolic 3-space | The seven invariants split as 2 + 3 + 2 under the Lorentz group (scalar, spin (1,1), spin (2,2); Casimir values 0, 8, 24, computed independently by two reviewers). A spin-(j,j) component depends on the clock as a polynomial of degree 2j, which is the degree bound in step (b) of Theorem C; ell-star is the degree-4 case, 24 = 4(4+2). Consistently, the time-axis quartics (sum z)^2 - 12 t_pi of Theorem C are annihilated by the wave operator. |

Not used and not claimed: any correspondence between automorphic and Galois objects, any dual group or duality of GU, any arithmetic or categorical statement. The exterior-square and resolvent structure is plain linear algebra here; naming its place in that program asserts nothing about GU beyond the formulas above.

## 8. Limits

- Leading order in h only. A sign for the leading coefficient near the section is not a statement about the full operator, a physical energy, or a state.
- N is not quantified. Outside it ell-star takes both signs; an exact rational metric at Frobenius distance about 1.5 from eta with negative value was exhibited in review.
- "Near the section" refers to the fibre coordinate at a point. No regulator, region, norm or datum is adopted, and whether a physical regulator is supported near the section is not addressed.
- The zero family a eta + c w w^T has measure zero, so it does not weaken Corollary G for open regions; measures carried by it are outside the corollary.
- The spin-(2,2) location of ell-star is representation theory only. It is one vector in a two-dimensional (2,2) sector that mixes the Ricci-Ricci and Weyl-Weyl copies; no superenergy positivity theorem has been transferred.

## 9. Next object

The closed form reduces the global sign region of ell-star to a three-term expression in the resolvent roots and time-axis weights. Two bounded questions follow. (a) A radius: an explicit neighbourhood on which Theorem F holds, from Theorem C rather than from compactness. (b) Where the first negative values appear, by class: the review example suggests distance of order one. Either would turn "near" into a statement that a regulator comparison could use. Typing the two-negative class, which alone carries a balance, is the natural companion.

## 10. Acceptance and closeout

T1: independent derivation by the predecessor's specialist, one further specialist and one hostile reviewer, [review](../../lab/process/hostile-reviews/2026-12-15-d2-spectral-form-review.md); exact probe with replay; limited Lean. Forecast ESTABLISHED, Brier .485 (pre-execution, three-way). Bookkeeping is in the review note and the matrix entry `d2_spectral_form_2026_12_15`. No scientific matrix cell or intersection, ledger verdict, SOURCE, grade, bet, cap, priority or physical choice changed.

**Plain English.** The leading D2 coefficient turns out to be a commutator: it measures how far the curvature fails to commute with the operator that compares a fibre metric to the section metric. That gives exact formulas, and they settle yesterday's open question. Close to the section metric there is one quantity that could block cancellation, and it really is positive there, except on a thin special family where it is zero. So no region of fibre metrics close to the section can make the leading coefficient average to zero for all clocks. Cancellation is still possible, as shown before, but only with metrics a finite distance away, and never using only metrics that share axes and time direction with the section. The Langlands program contributed method, not content: the classification of real spectral types, invariants as symmetric functions, and the exterior-square structure that makes the formulas short. None of this selects a physical regulator or speaks beyond the leading coefficient.
