---
title: Positive local cancelling measures are carried by the Kerr-Schild zero set
status: exploration
doc_type: structural-result
created: '2026-12-15'
basis_revision: 87c2b636fdcc1f75ae9024b5366a92b0964f825f
program_target: LB-CLASS
tier: T1
expected_delta: Classify the singular positive measures left open by the local D2 separator.
actual_delta: ESTABLISHED local cancellation iff the measure is carried by conformal Kerr-Schild metrics; nonnull rank-one support cannot evade the leading obstruction.
class_covered: Same D2 leading order-h all-clock metric coefficient, fixed eta and clock, certified inverse-normalized tube, positive Borel measures with integrable coefficient.
premises:
- explorations/conditional-build/d2-explicit-radius-2026-12-15.md
- explorations/conditional-build/d2-spectral-form-2026-12-15.md
source_bridge:
  status: conditional
  reason: Reconstructed D2 coefficient geometry only; no physical regulator or full finite-coupling transfer.
kill_condition: Exact failure of the claimed necessity or sufficiency within the fixed positive-measure class.
missing_object: An independently specified physical regulator and full finite-coupling/current/domain realization.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The exceptional rank-one family is too large: only its null part cancels

**ESTABLISHED:** within the certified local tube, a positive measure cancels the complete leading all-clock D2 coefficient if and only if it is carried by the conformal Kerr-Schild zero set. This includes singular measures; no smooth density or probability normalization is assumed.

**RULED OUT in this class:** cancellation by a positive measure assigning positive measure to the complement of that zero set. **UNDETERMINED:** physical admission of any such singular measure, global support classification, finite-h cancellation, conserved current and a physical state. No measure is adopted.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held, K77 only an existing control. No SOURCE, grade, ledger verdict, scientific matrix-cell status, cap, bet, priority or physical-choice change.

program_target: LB-CLASS; tier: T1; expected_delta: residual positive-measure support classification; actual_delta: ESTABLISHED iff theorem; observer_readout_premise: not applicable.

## 1. Selection and frozen class

Basis87c2b636f: prior T1 acceptance completed and LC379 consumed; ordinary B380 is due. No newly supplied prerequisite makes a blocked P-row packet or class-C hosting bridge ready. The [prior local theorem](d2-explicit-radius-2026-12-15.md) excluded open supports but explicitly retained measures on its exceptional rank-one family. This run resolves that survivor rather than optimizing a radius without a regulator. The [port audit](../../lab/process/passivity-assessment-2026-12-15.md) already completed documentary dispatch and still lacks a same-action power-port realization. It is not repeated. No capped exterior work is reopened.

[Preregistration](../../lab/process/d2-null-support-preregistration-2026-12-15.json) was published at132657fba before exact computation, including the corrected forecast index; E/R/U=.70/.10/.20. The target is the iff support theorem, not a physical rule. This could restrict the leading-order support obligation feeding U01, but cannot change a scientific matrix cell: class membership, hosting and full-system bridges remain open. No numerical distance-to-solution is inferred.

Let eta=diag(-1,1,1,1), X=y^-1 eta, tau=tr X/4 and

    N={Lorentzian y: tau>0, ||X/tau-I||_F<1/4}.

The norm and clock are the same fixed auxiliary coordinates as the predecessor. Let F(y) be the unchanged189-dimensional all-clock leading coefficient. Let nu be a positive Borel measure on N with integral_N ||F(y)|| dnu<infinity. In finite-dimensional coefficient space any fixed norm defines the same integrability condition.

Define

    K={y in N: y=a eta+c ww^T, a>0, w^T eta w=0}.

Conformal metrics are included by c=0 or w=0. “Carried by K” means exactly nu(N minus K)=0, not a choice of density or an assertion that nu is finite.

```gu-typed-objects
result: exact local positive-measure cancellation classification
carrier: native189-dimensional D2 leading coefficient space, Lorentz metric fibre LAYER=ambient CHIRALITY=N/A
pairing: fixed dual functionals ell-star and mu ON=coefficient-space
real_structure: real Lorentz metrics and positive Borel measures
grading: leading order h; metric derivative degree4
action_owner: repository-construction, unchanged D2 primitive functional
target: vanishing of integrated all-clock coefficient MAP-TYPE=not-a-map
```

## 2. Residual invariant on the exceptional family

The [spectral owner](d2-spectral-form-2026-12-15.md) supplies two facts: ell-star(F)>=0 on N with zero set Z={a eta+c ww^T}, and the global rational invariant

    mu(F)=(e1^2 e4+e1 e2 e3-16 e2 e4-e3^2)/e4,

where e_j are the elementary symmetric functions of X. On Z put q=w^T eta w. The eigenvalues of X are

    r=1/(a+cq),  b=1/a (multiplicity3).

For q=0 this describes the characteristic polynomial, including a nontrivial null Jordan block; diagonalizability is not assumed. Sherman-Morrison, or the rank-one determinant identity, gives this polynomial. The rank-one representation has a nonzero repeated eigenvalue; invertibility rules out a=0 and a+cq=0.

Exact substitution e1=r+3b, e2=3rb+3b², e3=3rb²+b³, e4=rb³ yields

    mu(F)=2(r-b)^2(4b+5r)/r
         =2c²q²(9a+4cq)/(a³(a+cq)²).

On Z intersect N the real eigenvalues obey |r/tau-1|<1/4 and |b/tau-1|<1/4, because spectral radius is bounded by operator norm and then Frobenius norm. Thus r,b>0, a>0 and

    mu(F)>=0, with equality iff cq=0.

This positivity is used **only after restriction to Z**; mu is not claimed nonnegative throughout N. If c=0 the metric is conformal; if q=0 the rank-one deformation is null. Therefore its zero locus on Z intersect N is exactly K. Non-null rank-one metrics have ell-star(F)=0 but mu(F)>0, so they do not annihilate the full coefficient.

## 3. The measure theorem

**Theorem.** Integral_N F dnu=0 iff nu(N minus K)=0.

Necessity: integrability of F makes both bounded linear evaluations integrable. Zero vector integral implies integral ell-star(F)=0. A nonnegative measurable function has zero integral only if zero almost everywhere (apply to its sets of values at least1/n); hence nu(N minus Z)=0. On this full-measure set mu(F)>=0. Its integral is also zero, so nu(Z minus K)=0. Combine the two statements.

Sufficiency: the inherited commutator calculation proves **full F(y)=0** for every conformal Kerr-Schild metric, not just its two scalar evaluations. Thus any positive measure carried by K has zero coefficient integral. This also implies the pointwise statement F(y)=0 iff y lies in K for y in N, by taking a Dirac measure.

No finite-total-mass, sigma-finiteness, connected-support or atomicity assumption is needed. The zero measure is included. An infinite measure carried by K still integrates the identically zero coefficient. This is a two-stage support argument, not a newly constructed globally positive single functional. Outside N the existing global positive balances remain untouched.

## 4. Exact checks and limits

The [probe](../../tests/program-focus/d2_null_support_probe.py) verifies the symbolic invariant and rank-one formulas, then replays12 rational timelike/spacelike/null deformations with both signs of c against the native coefficient implementation. Each checks the tube, ell and mu, and all210 curvature bilinear entries. These include tilted timelike/spacelike and two distinct null directions. [Certificate](../../lab/process/d2-null-support-certificates.json):66 exact checks. [Lean](../../Lean/GUFormalization/D2NullSupport.lean) checks three arithmetic margins only, not the measure theorem. [Reviews](../../lab/process/hostile-reviews/2026-12-15-d2-null-support-review.md) independently check the algebra, positive-measure argument and scope.

A preliminary negative control mistakenly used r=-1,b=1, where the formula is positive; that control failed and was corrected to r=-1/2,b=1. This purely algebraic example is outside the positive-eigenvalue hypothesis, not a new Lorentzian metric counterexample. The theorem and its registered class were unchanged. No sample proves the universal assertion: its proof is sections2–3 plus the two inherited theorems.

A singular measure on K is not established as a permissible action measure, solution domain, state or boundary law. Pointwise vanishing of this leading coefficient does not annul lower coefficients, the full finite-h equations, mixed blocks or evolution. Nothing here removes negative differentiation directions or provides quantum positivity.

## 5. Closeout

The local survivor is now exact: cancelling positive measures must sit on metrics that already make the whole leading coefficient vanish pointwise. Non-null rank-one concentrations do not provide cancellation by averaging. This closes the local support question without selecting a measure. The next useful test requires an independently supplied physical admission/regulator law to compare against K; another local radius or support variant would repeat the resolved question. Ordinary B selection resumes at381; LB240->241, bets unchanged. Scientific cells/intersections/shrinkage and all physical verdicts remain unchanged.
