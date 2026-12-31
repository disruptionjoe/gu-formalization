---
title: "An absolutely integrable Lorentz-invariant fibre measure reads only the conformal ray"
status: exploration
doc_type: structural-result
created: '2026-12-31'
basis_revision: 0b8f578e0d43a37b11226574c3fe251da0910618
program_target: LB-CLASS
tier: T2
expected_delta: Prove or refute that an absolutely integrable Lorentz-invariant measure on the fibre of metrics is carried by the conformal ray and the zero set of any equivariant integrand.
actual_delta: ESTABLISHED as registered. Applied to the owned leading D2 coefficient, every Lorentz-invariant measure with absolutely integrable coefficient is carried by its zero set and integrates to zero. Secondary, ESTABLISHED, positive rotation-invariant non-Lorentz-invariant measures exist whose integrated coefficient is exactly the Weyl-squared class, its negative, or the scalar-squared class.
class_covered: Fibre of signature-(3,1) metrics at a point with the identity component of the Lorentz group of the section metric; arbitrary Borel equivariant maps into finite-dimensional real representations; all invariant Borel measures, singular ones included, with the integrand absolutely integrable. Coefficient level only.
premises:
- explorations/conditional-build/d2-regulator-class-2026-12-16.md
- explorations/conditional-build/d2-cone-decision-2026-12-15.md
- explorations/conditional-build/d2-spectral-form-2026-12-15.md
- explorations/conditional-build/d2-global-zero-2026-12-17.md
source_bridge:
  status: conditional
  reason: Measure theory and finite-dimensional representation theory on the fibre of the reconstructed D2 setting. No source statement about a regulator or a measure is used or claimed.
kill_condition: A Lorentz-invariant Borel measure on the fibre with an absolutely integrable equivariant integrand that is nonzero on a set of positive measure off the conformal ray. Conditionally convergent, analytically continued or otherwise regularized prescriptions are excluded from this test; no native mechanism is killed.
missing_object: An independently specified physical regulator or admitted domain; a criterion for which non-invariant fibre measures, if any, are admissible, given that some have Lorentz-invariant integrated coefficients and others do not.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# An absolutely integrable Lorentz-invariant fibre measure reads only the conformal ray

**ESTABLISHED.** Let m be any measure on the fibre of metrics at a point that is invariant under the Lorentz group of the section metric η, and let F be any Lorentz-equivariant quantity on the fibre that is absolutely integrable against m. Then, up to a set of m-measure zero, F vanishes everywhere except on the conformal ray {cη : c > 0}. The integral of F is the integral over that ray alone.

**Applied to the owned leading D2 coefficient**, which vanishes on the ray: every Lorentz-invariant measure for which the coefficient is absolutely integrable is carried by the coefficient's zero set, and the integrated coefficient is exactly zero. So a fibre regulator at this order does one of three things: its coefficient integral diverges, it gives zero, or the regulator is not Lorentz-invariant.

**The constraint is on the measure, not on the value.** A non-invariant measure can still have a Lorentz-invariant integrated coefficient: explicit positive rotation-invariant measures give exactly the Weyl-squared class, its negative, and the scalar-squared class (§4, Proposition).

This completes [Theorem 1 of the regulator-class note](d2-regulator-class-2026-12-16.md), which covered weights with a density and explicitly left singular measures out. It is a statement at a point and at coefficient level. No regulator, measure, state or physical frame is adopted.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 control only. No SOURCE, grade, scientific matrix status, ledger verdict, cap, priority, state, norm, density, regulator or physical datum change.

program_target: LB-CLASS; tier: T2; expected_delta: prove or refute the registered statement; actual_delta: ESTABLISHED as registered. observer_readout_premise: not applicable.

```gu-typed-objects
result: support theorem for Lorentz-invariant measures on the fibre of metrics, with the owned leading D2 coefficient as application
carrier: fibre of signature-(3,1) metrics at a point, and the real coefficient space of quadratic forms on algebraic curvature tensors LAYER=ambient CHIRALITY=N/A
pairing: none; integration of a vector-valued function against a positive measure ON=coefficient-space
real_structure: real symmetric matrices and rational curvature coordinates
grading: order h, metric derivative degree4 for the application; none for the general statement
action_owner: repository-construction, unchanged D2 primitive metric coefficient S_w plus S_F
target: support of invariant measures and the integrated coefficient MAP-TYPE=quotient
```

## 1. Selection and disclosure

Joe asked on 2026-12-31 what could be learned from an outside video-reconstruction model, then to dig for insights, then directed "Do it" for the one run the agent had recommended. The candidate statement and a proof sketch were published in the [opportunity register](../../lab/process/research-opportunity-register.md#december31-capture--three-candidate-insights-from-an-outside-method-comparison) before registration. The [preregistration](../../lab/process/d2-invariant-measure-preregistration-2026-12-31.json) was pushed to main at `b0a69e4e` before any probe computation.

**The forecast was proof-informed** and is disclosed as such: ESTABLISHED .82, RULED OUT .08, UNDETERMINED .10. It measures the risk of a gap or missing hypothesis in a proof already sketched, not ignorance of the answer.

The run occupied counter 503, where the ordinary lane-C slot was due. That slot is carried, not consumed, and takes precedence at the next ordinary selection. No bet credit.

## 2. Setting

- **Fibre.** Y is the set of real symmetric 4×4 matrices of signature (3,1), an open subset of the 10-dimensional space Sym of symmetric matrices. η = diag(−1, 1, 1, 1) is the section metric at the point.
- **Group.** G₀ is the identity component of {L : LᵀηL = η}. Each L acts on Y by τ_L(y) = LᵀyL. This is the action of the regulator-class note. It is a right action: τ_{ML} = τ_L∘τ_M. "Lorentz-invariant" below means invariant under G₀; invariance under the full group O(η) implies it.
- **Integrand.** V is a finite-dimensional real vector space with a representation ρ of G₀, and F: Y → V is a Borel map that is equivariant: F(τ_L(y)) = σ_L(F(y)) with σ_L = ρ(L)⁻¹, for all L in G₀ and y in Y.
- **Measure.** m is a Borel measure on Y with values in [0, ∞], invariant under every τ_L, L in G₀. No density, finiteness, σ-finiteness or regularity is assumed.
- **Integrability.** ∫ ‖F‖ dm is finite for one norm on V, hence for every norm.

**Continuity costs nothing.** The registered statement says "a finite-dimensional real representation" without the word continuous, and the proof below uses continuity. This is not an added hypothesis:

*Lemma 0.* Let V′ be the span of F(Y). Then V′ is invariant under every σ_L, and L ↦ σ_L restricted to V′ is continuous.

Proof. σ_L F(y) = F(τ_L y) lies in F(Y), so V′ is invariant. Choose y₁, …, y_d with F(y_j) a basis of V′. The columns of σ_L on V′ in this basis are F(Lᵀ y_j L), a continuous map of L followed by the Borel map F, hence Borel in L. So L ↦ σ_L|V′ is a Borel anti-homomorphism from G₀ to GL(V′), equivalently L ↦ σ_{L⁻¹} is a Borel homomorphism. A Borel homomorphism between Polish groups is continuous (Pettis; Kechris, *Classical Descriptive Set Theory*, Theorem 9.10). ∎

So replace V by V′: F, equivariance and integrability are unchanged, and the representation is continuous, hence smooth, so the generators used below exist.

**The owned leading coefficient fits this setting.** Let W be the space of quadratic forms on the 20-dimensional space of algebraic curvature tensors, B_y the owned form, and let L act on curvature tensors by (L·R)(u, v, w, z) = R(Lu, Lv, Lw, Lz). Then B_{LᵀyL}(L·R₁, L·R₂) = B_y(R₁, R₂) for every L in O(η). By hand: with X_P the endomorphisms of the owned definition, η⁻¹Lᵀ = L⁻¹η⁻¹ gives X′_P = L⁻¹(Σ_Q X_Q (Λ²L)_{QP})L and y′⁻¹X′ᵀy′ = L⁻¹(y⁻¹Xᵀy)L; the factor y′⁻¹∧y′⁻¹ contracts the two Λ²L factors; and the trace is conjugation-invariant. The probe confirms this on 30 pairs. The owned notes work in the 189-dimensional quotient V₁₈₉ of W by the forms vanishing on all symbols. That kernel is preserved by every invertible L, so V₁₈₉ is a representation of G₀ and the class of B_y is an equivariant map into it; the theorem applies to that map directly.

## 3. The theorem

**Theorem.** In the setting of §2, for m-almost every y in Y, either y = cη for some c > 0 or F(y) = 0.

Three finite-dimensional facts are used. The [probe](../../tests/program-focus/d2_invariant_measure_probe.py) checks each exactly for the spaces of the application.

- **(A) Boosts are real-diagonalizable.** Let K₁, K₂, K₃ be the boost generators along the three spatial axes and L_t = exp(tK_i). On Sym the map τ_{L_t} is exp(tA_i) with A_i real-diagonalizable. On V, σ_{L_t} = exp(tB_i) with B_i real-diagonalizable. For Sym and for the curvature space the probe verifies that X(X² − 1)(X² − 4) annihilates the generator; quadratic forms on the curvature space inherit this, with weights −4 to 4. For a general V: with J₃ the rotation generator about the third axis, H = 2K₁, e = K₂ − J₃ and f = K₂ + J₃ satisfy [H, e] = 2e, [H, f] = −2f, [e, f] = H (probe), so they span a copy of sl(2, ℝ), and in a finite-dimensional representation of sl(2, ℝ) the element H acts diagonalizably with integer eigenvalues. The same holds for K₂ and K₃ by relabelling axes.
- **(B) Three boosts generate.** K₁, K₂, K₃ and their commutators span the 6-dimensional Lorentz algebra. So a vector of V killed by B₁, B₂, B₃ is killed by the whole algebra and, G₀ being connected, is fixed by G₀. The same holds in Sym.
- **(C) Fixed points.** The symmetric matrices killed by A₁, A₂, A₃ are exactly the multiples of η. Within Y these are the cη with c > 0.

**Proof.**

*Step 1: F takes values fixed by each boost, almost everywhere.* Fix i and write B = B_i, L_t = exp(tK_i). By (A), V is the direct sum of the eigenspaces V_k of B, k real, with projections p_k. Fix a norm |·| on V. Since ‖F‖ is integrable and |p_k F| ≤ C‖F‖, the number c_k = ∫ |p_k F| dm is finite. For a nonnegative Borel function φ, invariance of m gives ∫ φ∘τ_{L_t} dm = ∫ φ dm. Take φ = |p_k F|. Equivariance gives p_k F(τ_{L_t} y) = p_k exp(tB) F(y) = e^{kt} p_k F(y). Hence

    e^{kt} c_k = c_k    for every real t.

For k ≠ 0 this forces c_k = 0, so p_k F = 0 almost everywhere. So F(y) lies in the kernel of B_i for almost every y. Doing this for i = 1, 2, 3 and using (B): there is an m-null set outside which F(y) is fixed by G₀.

*Step 2: where F is a nonzero fixed vector, the measure is finite and invariant.* Let P be the set of y with F(y) nonzero and fixed by G₀. If y is in P and L in G₀ then F(τ_L y) = σ_L F(y) = F(y), so τ_L maps P onto P and ‖F‖ is τ-invariant on P. For ε > 0 let P_ε be the part of P where ‖F‖ ≥ ε. It is an invariant Borel set, and m(P_ε) ≤ ε⁻¹ ∫ ‖F‖ dm is finite. So the restriction μ of m to P_ε is a finite measure invariant under every τ_L.

*Step 3: a finite invariant measure sits on the ray.* Fix i, write A = A_i, and let π_k be the projection of Sym onto the eigenspace of A for an eigenvalue k ≠ 0. Put n(y) = |π_k y|, so n(τ_{L_t} y) = e^{kt} n(y). For each integer j let

    S_j = { y in P_ε : e^{|k| j} ≤ n(y) < e^{|k| (j+1)} }.

The S_j are disjoint and their union is the part of P_ε where π_k y ≠ 0. The map τ_{L_1} (or τ_{L_{−1}}, if k < 0) is a μ-preserving bijection of P_ε taking S_j onto S_{j+1}. So all μ(S_j) are equal. Their sum is at most μ(P_ε), which is finite. So every μ(S_j) is zero and π_k y = 0 for μ-almost every y. Running over the finitely many nonzero eigenvalues and over i = 1, 2, 3, μ-almost every y is killed by A₁, A₂, A₃, and by (C) is a multiple of η.

*Conclusion.* P is the union of the P_{1/n}, so m-almost every point of P lies on the ray. By Step 1, almost every y with F(y) ≠ 0 lies in P. So for almost every y, F(y) = 0 or y is on the ray. ∎

The proof uses no property of F beyond measurability and equivariance, and no structure theory beyond (A)–(C). Only invariance of m and the change of variables for nonnegative Borel functions are used, so no σ-finiteness is needed. Steps 2 and 3 are the elementary core of a standard fact: a finite measure invariant under a noncompact simple group acting algebraically is carried by the fixed points (Zimmer, *Ergodic Theory and Semisimple Groups*, §3.2; Borel density). Step 1, which handles infinite measures, is not that fact.

## 4. Consequences

**Corollary 1 (integral formula).** Under the hypotheses of the theorem,

    ∫_Y F dm = ∫_{ray} F(cη) dm(c),

and each F(cη) is fixed by G₀, because cη is. So the integral is an invariant vector determined by the values of F on the ray.

**Corollary 2 (the scalar case).** Take V = ℝ with the trivial representation. An invariant function that is integrable against an invariant measure vanishes almost everywhere off the ray. In particular every finite invariant measure on Y is carried by the ray.

**Corollary 3 (the leading D2 coefficient).** Let F be the owned leading coefficient y ↦ B_y, or its class in V₁₈₉. It vanishes on the conformal ray: at η the owned endomorphisms satisfy η⁻¹Xᵀη = −X, so A = 0, and B_{cy} = c⁻²B_y ([cone-decision note](d2-cone-decision-2026-12-15.md); the probe rechecks η, 2η and η/3). Therefore, for every G₀-invariant Borel measure m with ∫ ‖F‖ dm finite:

1. F = 0 almost everywhere: m is carried by the zero set of F;
2. ∫ F dm = 0;
3. in particular the Weyl-squared and scalar-squared couplings ∫ aW(F) dm and ∫ aR(F) dm of the regulator-class note both vanish.

For an invariant functional λ alone, apply Corollary 2 to λ∘F: if ∫ |λ(F)| dm is finite then λ(F) = 0 almost everywhere, with no assumption on the rest of F.

**Corollary 4 (signed weights).** Let m⁺ and m⁻ be Borel measures with m⁺ + m⁻ invariant under G₀ and ∫ ‖F‖ d(m⁺ + m⁻) finite. The theorem applies to m⁺ + m⁻, so ∫ F dm⁺ − ∫ F dm⁻ is again an integral over the ray. This covers an invariant signed measure, whose total variation is invariant by uniqueness of the Jordan decomposition.

**Proposition (an invariant value does not need an invariant measure).** There are positive, compactly supported, rotation-invariant measures on Y whose integrated coefficient is exactly the class of Weyl-squared, exactly its negative, and exactly the class of scalar-squared. By Corollary 3 none of them is Lorentz-invariant.

Proof. The [cone-decision certificate](../../lab/process/d2-cone-decision-certificates.json) owns eight rotation-orbit averages of F that balance with strictly positive weights and span the 7-dimensional rotation-fixed part of the coefficient space. Vectors that span a space and satisfy a positive linear relation have that whole space as their positive cone. The probe exhibits strictly positive weights for the three targets exactly. ∎ (Found by the reviewer; reproduced by the probe with an independent solve.)

**Relation to owned results.**

| Owned statement | Hypothesis | What this note adds |
|---|---|---|
| [Regulator-class Theorem 1](d2-regulator-class-2026-12-16.md): an invariant density has a divergent coefficient integral | measure of the form w ρ dy | Recovered: F is a nonzero rational function, so it vanishes on a Lebesgue-null set only, and a density carried by that set is zero. Extended to all invariant Borel measures. |
| [Global zero sets](d2-global-zero-2026-12-17.md): on the class A, a nonnegative measure cancels the coefficient exactly when it is carried by the zero set | cancellation, measure supported in A | Invariance together with absolute integrability forces support in the zero set, with no restriction to A. So invariant and integrable implies cancelling. |
| [Null support](d2-null-support-2026-12-15.md): the same inside the certified local tube | cancellation, local | As above, globally. |

The converse fails: a point mass at one null rank-one perturbation of η cancels the coefficient and is not invariant.

**Sharpness.**

- *Noncompactness is essential.* The 24 rotations of the cube preserve η. The uniform measure on the six-point orbit of diag(−1, 2, 3, 5) is invariant under them, and its integrated coefficient is nonzero (probe). The same holds for the full rotation group and for any compact group of Lorentz maps: the owned Lorentz-invariant functional μ is positive at that metric, hence on its average. So a rotation-invariant regulator is unconstrained by this theorem.
- *"Ray or zero" cannot be improved to "ray" for this F.* F vanishes on η + c·kkᵀ for k null ([spectral-form note](d2-spectral-form-2026-12-15.md); rechecked). The G₀-orbit of such a metric is one nappe of a null cone, the quotient of G₀ by a unimodular subgroup. It is noncompact, stays in Y, and carries an infinite invariant measure against which F is trivially integrable.
- *Integrability cannot be dropped.* Constant densities are invariant and their coefficient integrals diverge (Theorem 1 of the regulator-class note).

## 5. Reading

These are documentary remarks, not results.

- **Question 1 of the December 16 list** asked what a regulator is allowed to be. Within Lorentz-invariant, absolutely convergent fibre measures the answer is now complete: only the values along the section's conformal ray contribute, weighted by an arbitrary measure in the scale c. An invariant measure may also charge the zero set off the ray, where it contributes nothing.
- **Corollary 1 of the regulator-class note** found that an open region near the section gives a coefficient outside the Lorentz-invariant plane. This note shows the non-invariance of the *measure* is unavoidable: any absolutely convergent nonzero value at this order comes from a non-invariant measure. The *value* is a separate matter. It is non-invariant for open regions near the section, and exactly invariant for the measures of the Proposition.
- **What the next question is.** Not "which invariant regulator", since there is none. If a fibre measure is used at all it is frame-dependent, and the open question is what, if anything, selects one: the Proposition shows that asking for an invariant value does not, since both signs of the Weyl-squared coupling are attainable. Whether the fibre integral is the right object at this order is equally open. Neither is addressed here.
- **Method.** The outside model that prompted this keeps one scene representation and puts the camera into the query. The analogy is close: a noncompact symmetry cannot be averaged over with a convergent weight, only evaluated at.

## 6. Limits

- At a point of the base, at coefficient level. Nothing here concerns the full finite-h operator, evolution, a state or an energy.
- Absolutely integrable measures only. Conditionally convergent, principal-value, analytically continued or otherwise regularized prescriptions are outside the theorem.
- The theorem does not say a physical regulator must be Lorentz-invariant, that F is the right physical integrand, or that a Lorentz-invariant theory cannot exist.
- A non-invariant measure is a mathematical object on the fibre. No physical preferred frame is asserted.
- The measures of the Proposition are finite sums of rotation-orbit measures built from owned sample metrics. They are existence examples, not proposed regulators.
- Corollary 3 uses the owned vanishing of F on the ray. For another equivariant coefficient the ray values may be nonzero, and then Corollary 1 is the statement. Whether higher-order D2 coefficients are equivariant functions on the fibre is not checked here.
- The probe certifies the finite-dimensional ingredients on the spaces of the application. It does not and cannot certify a statement about all measures; that is the written proof.
- No Lean check.

## 7. Verification

[Exact probe](../../tests/program-focus/d2_invariant_measure_probe.py) and [certificate](../../lab/process/d2-invariant-measure-certificates.json): 21 exact rational checks with deterministic replay.

- Equivariance of B_y on 30 pairs (five metrics, six Lorentz maps including products of boosts and rotations); a non-Lorentz shear breaks it.
- X(X² − 1)(X² − 4) annihilates each boost generator on symmetric matrices and on the curvature space; no four of the five factors suffice on the curvature space; the finite boost of rapidity log 2 equals the sum of 2^k times the weight projectors.
- The sl(2, ℝ) brackets of ingredient (A).
- The three boosts and their commutators span a 6-dimensional algebra of η-skew matrices.
- The symmetric matrices killed by the three boosts are exactly the multiples of η.
- The quadratic forms on curvature killed by the three boosts form a space of dimension 4 (reported as structure; the theorem does not use the number).
- F vanishes at η, 2η, η/3 and on a null rank-one perturbation and its boost image; it is not boost-fixed at a diagonal metric off the ray.
- Compact-group controls as in §4.
- The Proposition: balance and rank of the owned orbit averages, and explicit positive weights for the three invariant targets.

The probe checks samples and finite-dimensional identities. Equivariance for all (y, L), vanishing on the whole ray, and the theorem itself are the hand arguments of §2 to §4.

## 8. Acceptance and closeout

[T2 specialist review](../../lab/process/hostile-reviews/2026-12-31-d2-invariant-measure-review.md): the reviewer tried to break the theorem and could not, checked each step and corollary, and recomputed the ingredients with its own code. It required two amendments before the registered statement could be scored, both made: Lemma 0, because the draft had silently added "continuous" to the registered hypotheses; and a probe check of the sl(2, ℝ) brackets. It also found a false sentence in the draft's reading, that a nonzero convergent value must itself be frame-dependent, and supplied the counterexample that is now the Proposition.

**Outcome: ESTABLISHED** as registered. Forecast ESTABLISHED at .82, proof-informed; Brier .0488, one attempt. A proof-informed forecast that comes true is weak evidence of calibration and should be read that way.

Counter 503→504, LB 333→334. The ordinary lane-C slot due at 503 is carried and takes precedence at the next ordinary selection. Positive Merge 19/24 and Joint Witness 18/24 unchanged; no bet credit. No matrix cell, SOURCE, grade, cap, priority or physical choice changes. Native U01's eight obligations and E1's unspent status are untouched.

**In plain English.** Earlier notes tried many ways of averaging a certain quantity over all possible metrics at a point, hoping for a way of averaging that does not single out a direction in spacetime. This note proves that no such averaging weight gives a finite nonzero answer. The symmetry in question includes boosts, which can be pushed without limit, and a weight that respects them and gives a finite answer must sit where boosts do nothing. The only such place is the metric you started from, up to overall scale, and there the quantity is zero. So an ordinary averaging weight either makes the average blow up, makes it zero, or itself picks a direction. A weight that picks a direction can still produce an answer that does not; examples are given. This is a statement about one mathematical object at one point; it does not say what a physical theory must do.
