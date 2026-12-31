---
title: "A Lorentz-invariant fibre measure reads only the section"
status: exploration
doc_type: structural-result
created: '2026-12-31'
basis_revision: 0b8f578e0d43a37b11226574c3fe251da0910618
program_target: LB-CLASS
tier: T2
expected_delta: Prove or refute that an absolutely integrable Lorentz-invariant measure on the fibre of metrics is carried by the conformal ray and the zero set of any equivariant integrand.
actual_delta: ESTABLISHED as registered. Applied to the owned leading D2 coefficient, every Lorentz-invariant measure with absolutely integrable coefficient is carried by its zero set and integrates to zero.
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
missing_object: An independently specified physical regulator or admitted domain; a decision on whether the frame-labelled coefficient of a non-invariant region drops out of frame-independent quantities.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# A Lorentz-invariant fibre measure reads only the section

**ESTABLISHED.** Let m be any measure on the fibre of metrics at a point that is invariant under the Lorentz group of the section metric η, and let F be any Lorentz-equivariant quantity on the fibre that is absolutely integrable against m. Then, up to a set of m-measure zero, F vanishes everywhere except on the conformal ray {cη : c > 0}. The integral of F is the integral over that ray alone.

**Applied to the owned leading D2 coefficient**, which vanishes on the ray: every Lorentz-invariant measure for which the coefficient is absolutely integrable is carried by the coefficient's zero set, and the integrated coefficient is exactly zero. So a fibre regulator at this order does one of three things: its coefficient integral diverges, it gives zero, or it is not Lorentz-invariant.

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
- **Group.** G₀ is the identity component of {L : LᵀηL = η}. Each L acts on Y by τ_L(y) = LᵀyL. This is the action of the regulator-class note.
- **Integrand.** V is a finite-dimensional real vector space with a continuous representation σ of G₀, and F: Y → V is a Borel map with F(τ_L(y)) = σ_L(F(y)) for all L in G₀ and y in Y. (Whether τ and σ are written as left or right actions is immaterial; the proof only uses one-parameter subgroups and the identity just displayed.)
- **Measure.** m is a Borel measure on Y with values in [0, ∞], invariant under every τ_L, L in G₀. No density, finiteness, σ-finiteness or regularity is assumed.
- **Integrability.** ∫ ‖F‖ dm is finite for one norm on V, hence for every norm.

The owned leading coefficient fits this setting: V is the space of quadratic forms on the 20-dimensional space of algebraic curvature tensors, F(y) = B_y, and σ_L is pull-back of the form by L. The owned notes work in a quotient of this space; a statement about B_y passes to any quotient.

## 3. The theorem

**Theorem.** In the setting of §2, for m-almost every y in Y, either y = cη for some c > 0 or F(y) = 0.

Three finite-dimensional facts are used. The [probe](../../tests/program-focus/d2_invariant_measure_probe.py) checks each exactly for the spaces of the application.

- **(A) Boosts are real-diagonalizable.** Let K₁, K₂, K₃ be the boost generators along the three spatial axes and L_t = exp(tK_i). On Sym the map τ_{L_t} is exp(tA_i) with A_i real-diagonalizable. On V, σ_{L_t} = exp(tB_i) with B_i real-diagonalizable. For Sym and for the curvature space the probe verifies that X(X² − 1)(X² − 4) annihilates the generator. For a general V: with J₃ the rotation generator about the third axis, K₁ and K₂ ± J₃ span a copy of sl(2, ℝ) in which K₁ is half the standard diagonal element, and in a finite-dimensional representation of sl(2, ℝ) that element acts diagonalizably with integer eigenvalues.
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

The proof uses no property of F beyond measurability and equivariance, and no structure theory beyond (A)–(C). The argument is the elementary core of a standard fact: a finite measure invariant under a noncompact simple group acting algebraically is carried by the fixed points.

## 4. Consequences

**Corollary 1 (integral formula).** Under the hypotheses of the theorem,

    ∫_Y F dm = ∫_{ray} F(cη) dm(c),

and each F(cη) is fixed by G₀, because cη is. So the integral is an invariant vector determined by the values of F on the ray.

**Corollary 2 (the scalar case).** Take V = ℝ with the trivial representation. An invariant function that is integrable against an invariant measure vanishes almost everywhere off the ray. In particular every finite invariant measure on Y is carried by the ray.

**Corollary 3 (the leading D2 coefficient).** Let F be the owned leading coefficient y ↦ B_y. It vanishes on the conformal ray ([cone-decision note](d2-cone-decision-2026-12-15.md); rechecked by the probe at η, 2η and η/3). Therefore, for every G₀-invariant Borel measure m with ∫ ‖F‖ dm finite:

1. F = 0 almost everywhere: m is carried by the zero set of F;
2. ∫ F dm = 0;
3. in particular the Weyl-squared and scalar-squared couplings ∫ aW(F) dm and ∫ aR(F) dm of the regulator-class note both vanish.

For an invariant functional λ alone, apply Corollary 2 to λ∘F: if ∫ |λ(F)| dm is finite then λ(F) = 0 almost everywhere, with no assumption on the rest of F.

**Corollary 4 (signed measures).** If m is a signed measure whose total variation |m| is G₀-invariant with ∫ ‖F‖ d|m| finite, the theorem applies to |m|, and ∫ F dm is again the integral over the ray.

**Relation to owned results.**

| Owned statement | Hypothesis | What this note adds |
|---|---|---|
| [Regulator-class Theorem 1](d2-regulator-class-2026-12-16.md): an invariant density has a divergent coefficient integral | measure of the form w ρ dy | Recovered: F is a nonzero rational function, so it vanishes on a Lebesgue-null set only, and a density carried by that set is zero. Extended to all invariant Borel measures. |
| [Global zero sets](d2-global-zero-2026-12-17.md): on the class A, a nonnegative measure cancels the coefficient exactly when it is carried by the zero set | cancellation, measure supported in A | Invariance alone forces support in the zero set, with no restriction to A. So invariant and integrable implies cancelling. |
| [Null support](d2-null-support-2026-12-15.md): the same inside the certified local tube | cancellation, local | As above, globally. |

The converse fails: a point mass at one null rank-one perturbation of η cancels the coefficient and is not invariant.

**Sharpness.**

- *Noncompactness is essential.* The 24 rotations of the cube preserve η. The uniform measure on the six-point orbit of diag(−1, 2, 3, 5) is invariant under them, and its integrated coefficient is nonzero (probe). So nothing of the kind holds for a compact group of symmetries; a rotation-invariant regulator is unconstrained by this theorem.
- *"Ray or zero" cannot be improved to "ray" for this F.* F vanishes on η + c·kkᵀ for k null ([spectral-form note](d2-spectral-form-2026-12-15.md); rechecked). The G₀-orbit of such a metric is a copy of a null cone, noncompact, and carries an infinite invariant measure against which F is trivially integrable.
- *Integrability cannot be dropped.* Constant densities are invariant and their coefficient integrals diverge (Theorem 1 of the regulator-class note).

## 5. Reading

These are documentary remarks, not results.

- **Question 1 of the December 16 list** asked what a regulator is allowed to be. Within Lorentz-invariant, absolutely convergent fibre measures the answer is now complete: only evaluation along the section's conformal ray contributes. That is the pull-back along the section.
- **Corollary 1 of the regulator-class note** found that a compact region near the section gives a coefficient outside the Lorentz-invariant plane. This note shows that is not a defect of the regions tried: any convergent, nonzero value at this order comes from a non-invariant measure. Such a coefficient is frame-labelled and transforms covariantly when the region is moved by a Lorentz map.
- **What the next question is.** Not "which regulator class", but whether the frame-labelled part of the coefficient drops out of frame-independent quantities, or whether the fibre integral is the wrong object at this order. Neither is addressed here.
- **Method.** The outside model that prompted this keeps one scene representation and puts the camera into the query. The analogue here is exact: a noncompact symmetry cannot be averaged over, only evaluated at.

## 6. Limits

- At a point of the base, at coefficient level. Nothing here concerns the full finite-h operator, evolution, a state or an energy.
- Absolutely integrable measures only. Conditionally convergent, principal-value, analytically continued or otherwise regularized prescriptions are outside the theorem.
- The theorem does not say a physical regulator must be Lorentz-invariant, that F is the right physical integrand, or that a Lorentz-invariant theory cannot exist.
- "Frame-labelled" means: not fixed by the Lorentz group of the section. No physical preferred frame is asserted.
- Corollary 3 uses the owned vanishing of F on the ray. For another equivariant coefficient the ray values may be nonzero, and then Corollary 1 is the statement. Whether higher-order D2 coefficients are equivariant functions on the fibre is not checked here.
- The probe certifies the finite-dimensional ingredients on the spaces of the application. It does not and cannot certify a statement about all measures; that is the written proof.
- No Lean check.

## 7. Verification

[Exact probe](../../tests/program-focus/d2_invariant_measure_probe.py) and [certificate](../../lab/process/d2-invariant-measure-certificates.json): 17 exact rational checks with deterministic replay.

- Equivariance of B_y on 30 pairs (five metrics, six Lorentz maps including products of boosts and rotations); a non-Lorentz shear breaks it.
- X(X² − 1)(X² − 4) annihilates each boost generator on symmetric matrices and on the curvature space; no four of the five factors suffice on the curvature space.
- The three boosts and their commutators span a 6-dimensional algebra of η-skew matrices.
- The symmetric matrices killed by the three boosts are exactly the multiples of η.
- The quadratic forms on curvature killed by the three boosts form a space of dimension 4 (reported as structure; the theorem does not use the number).
- F vanishes at η, 2η, η/3 and on a null rank-one perturbation and its boost image; it is not boost-fixed at a diagonal metric off the ray.
- Compact-group control as in §4.

## 8. Acceptance and closeout

Pending specialist review.

**In plain English.** Earlier notes tried many ways of averaging a certain quantity over all possible metrics at a point, hoping for an average that does not single out a direction in spacetime. This note proves that no such average exists in the ordinary sense. The symmetry in question includes boosts, which can be pushed without limit, and an average that respects them must put all its weight where boosts do nothing. The only such place is the metric you started from, up to overall scale, and there the quantity is zero. So an ordinary average either blows up, gives zero, or picks a direction. This is a statement about one mathematical object at one point; it does not say what a physical theory must do.
