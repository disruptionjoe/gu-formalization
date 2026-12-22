---
title: The complete conserved predictive merge family has 32768 real parameters
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 16d9a7fd63ff7f66814250059a03891c4dae5852
program_target: BET-POSITIVE-MERGE
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Classify every conserved positive covariance with both fixed original view costs on the rank-512 predictive quotient.
actual_delta: ESTABLISHED complete affine parameterization, exact positive cone and real dimension32768; native transport UNDETERMINED.
class_covered: SPECULATIVE complex S128^4, fixed principal-only M, auxiliary dagger, qpm=(f,a+-b) with unit minimum-quotient costs; arbitrary complex Hermitian covariances.
premises:
- explorations/conditional-build/lc-conserved-merge-2026-12-16.md
- explorations/conditional-build/lc-quotient-merge-2026-12-14.md
- lab/process/positive-merge-selection-assessment-2026-12-19.md
source_bridge:
  status: conditional
  reason: Fixed coefficient quotient and supplied costs, not a native physical solution domain, action-derived current or star.
kill_condition: No bet-wide, native or physical kill; no lower-term continuation inferred.
---

# Conservation leaves a full family, not just the previously exhibited line

**ESTABLISHED:** every positive conserved covariance on the owned rank-512 principal predictive quotient with the two original unit minimum-quotient costs has the block form below. Its strictly positive locus is a nonempty relatively open convex set of **32768 real dimensions**. The earlier one-parameter line is a small subset.

This completes the expressly retained rank-512 classification. It does not repair the rank-768 lower-term obstructions, select a physical norm, or advance native U01. Native positive transport remains **UNDETERMINED**, pending the same-action solution/domain/current adapter. K95 held; K77 unused control; no SOURCE, grade, scientific matrix cell, ledger verdict, cap, priority or physical-choice change.

GU-COMPARATOR-ROUTING: Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE lane C only; no lane-B absorption.

```gu-typed-objects
result: complete conserved fixed-view covariance family
carrier: four complex S128 predictive coordinates LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: auxiliary positive-coordinate dagger and minimum-quotient view costs ON=frozen-principal-quotient
real_structure: ordinary complex Hermitian matrices; no restriction to real or Clifford-valued parameters
grading: predictive coordinates, not physical particles or gauge
action_owner: repository-construction -- owned principal-only N6 quotient, no lower terms
target: fixed readout covariance and conserved positive form MAP-TYPE=quotient
```

program_target: BET-POSITIVE-MERGE; tier: T2; expected_delta: full conserved family; actual_delta: ESTABLISHED exact classification and dimension.

## 1. Selection and nonduplication

LC479 is due, Merge15/24 versus Joint16/24. [Dec13](lc-positive-merge-2026-12-13.md) and [Dec14](lc-quotient-merge-2026-12-14.md) already classify instantaneous completion and staged/direct feasible-set agreement. Those results are reused, not repeated. [LC395](lc-conserved-merge-2026-12-16.md) constructs only an affine line of conserved positive forms and expressly disclaims classification. The [Dec19 assessment §1](../../lab/process/positive-merge-selection-assessment-2026-12-19.md) retains the full rank-512 family as a bounded classification fallback. That exact gap is tested here, with no extra norm or view variant.

[Preregistration](../../lab/process/lc-merge-family-preregistration-2026-12-21.json) published at `48869ee6d` before computation. E/R/U=.75/.01/.24, readiness-informed; one attempt, at most60 grouped controls, zero guessed action variants. Latest native [B478](d2-regulator-balance-2026-12-21.md) supplies a boundary-source identity but not a positive transport adapter; no bet-wide kill is inferred from that missing object. This is a targeted lineage check, not a corpus-wide novelty claim.

## 2. Fixed operator and costs

On z=(f,a,b,c) in S^4, dim_C S=n=128, reuse

    D=-gamma0 gamma6/2, Uj=gamma0 gammaj/2,
    Vj=Uj D=-D Uj, j=4,5.

Here D and Uj are Hermitian, D²=Uj²=I/2, and Vj is skew-Hermitian. The owned operator is

    M = [ 0    0  0  I
          V4   D  0  U4
          V5   0  D  U5
          I/2  0  0  0 ],        zdot=-iMz.

For G>0, set Sigma=G^-1. Conservation is M Sigma=Sigma M†. The fixed views q±z=(f,a±b) have their original unit minimum-quotient norms exactly when q± Sigma q±†=I_(2n). These are covariance compressions, not restrictions to arbitrary state embeddings.

## 3. Complete block solution

Choose parameters

    X=X† arbitrary on S,
    A=A†, [D,A]=0,
    K†=-K, [D,K]=0.

Set Y=V4+U4 X and Z=V5+U5 X. Then every Hermitian solution of the conservation and fixed-cost equations, before positivity, is exactly

    Sigma(A,K,X) = [ I   0    0     X
                     0   A    K     Y
                     0  -K   I-A    Z
                     X   Y†   Z†   I/2 ].                 (1)

**Necessity.** The two cost equations fix Sigma_ff=I and Sigma_fa=Sigma_fb=0. They give Sigma_aa+Sigma_bb=I and Sigma_ab+Sigma_ab†=0; write these blocks A,I-A,K. The remaining f-c, a-c, b-c and c-c blocks are initially arbitrary. The f-f conservation block gives X†=X, f-c gives Sigma_cc=I/2, and a-f/b-f give Y=V4+U4X and Z=V5+U5X. The a-a and b-b equations give [D,A]=0, since UjVj+VjUj=0. The a-b equation gives [D,K]=0, since U4V5+V4U5=0.

**Sufficiency.** These equations also exhaust conservation. The a-c block is

    V4 X + D(V4+U4X) + U4/2 =0,

using DV4=-U4/2 and DU4=-V4; the b-c block is identical with4 replaced by5. The remaining equations are adjoints or the already-used f/c equations. Therefore substitution proves (1) for arbitrary complex matrix parameters satisfying the displayed adjoint/commutant conditions. No requirement [D,X]=0 appears. No scalar or Clifford-block ansatz is used in this proof.

Parameter recovery is literal from the f-c, a-a and a-b blocks, so (1) is injective as a real affine parameterization.

## 4. Exact positivity criterion

Eliminate the first diagonal block I by Schur congruence. Equation(1) is strictly positive exactly when

    H(A,K,X) = [ A    K        V4+U4X
                -K   I-A      V5+U5X
                (V4+U4X)† (V5+U5X)† I/2-X² ] >0.        (2)

This is a necessary and sufficient matrix inequality, not a claim that every affine parameter is positive. In particular it implies I/2-X²>0. Equivalently, put B=I/2-X²; require B>0 and

    [A K; -K I-A] - [Y;Z] B^-1 [Y† Z†] >0.             (3)

The full covariance is affine in(A,K,X), so the positive set is convex even though the Schur descriptions contain quadratic terms. Singular boundaries are excluded: no inverse metric or physical quotient is assigned there.

The inherited line is A=I/2, K=0, X=-tD. It is positive exactly for1/3<t<1, and t=1/2 is a strictly positive point. Thus the full positive locus is nonempty and relatively open in the affine solution space. Every homogeneous parameter direction admits a sufficiently small positive perturbation about that point; this is finite-dimensional openness, not a uniform bound in spinor dimension or a new physical choice.

## 5. Dimension on the full owned carrier

D is Hermitian with D²=I/2. The invertible U4 anticommutes with D, giving an isomorphism between the two eigenspaces. Each consequently has dimension64, without choosing a spinor basis or extrapolating from a small representation.

- X arbitrary Hermitian: n²=16384 real parameters.
- A Hermitian commuting with D:64²+64²=8192 real parameters.
- K skew-Hermitian commuting with D:64²+64²=8192 real parameters.

The total is **32768**, also the real dimension of the nonempty positive locus. Inversion Sigma↦G is a smooth bijection on the positive cone, so the metric family has the same dimension. Fixed unit view costs already fix overall normalization; this count is not a residual global scalar and has no identified relation to the fibre scale direction.

The existing line kept the joint old covariance diag(I,I/2,I/2) fixed. The complete family allows A and K to change it while preserving both q± costs. It also permits X not commuting with D. Thus conservation does not reduce the admissible family to that line or to functions of D. This is an exact description of remaining ambiguity, not a newly discovered nonuniqueness claim: LC395 already proved nonuniqueness.

## 6. Verification and continuation

[Probe](../../tests/program-focus/lc_merge_family_probe.py), [certificate](../../lab/process/lc-merge-family-certificates.json):27 exact grouped controls authenticate the native M coefficients and inherited hashes, reproduce the old positive witness, test noncommuting X, unequal A and skew K, and check Schur congruence. An independent n=2 complex representation uses **all64 real Hermitian variables** on its eight-dimensional state space: its constraint matrix has rank56, nullity8, and the parameterization has eight independent directions. The full n=128 dimension follows from the block proof above, not extrapolation from that control. Planted invalid A/K and identity choices detect dropped equations and wrong adjoints.

Initial probe execution stopped on a SymPy immutable-matrix assignment in a negative control; converting that test matrix to mutable form repaired the harness only. Criteria, fixed inputs and mathematics were unchanged. [T2 specialist review](../../lab/process/hostile-reviews/2026-12-21-lc-merge-family-review.md) is internal review, not external or Lean certification.

Outcome ESTABLISHED, Brier .1202. Counter479→480; Merge15→16/24, Joint16/24 unchanged, LB315 unchanged. Eight U01 obligations remain; U03 follow-ups deferred and E1 unspent/not ready. Ordinary B480 returns to actual native solution/trace control for the B478 boundary source or full nonlinear all-ten-row realization.

**Stop this finite classification here.** No further scalar/Clifford norm variants are needed. Additional tomography requires genuinely specified extra view maps and their costs; full lower-term/native transfer needs the already-named solution/domain/current adapter. No changed native premise, physical state or bet-wide kill is supplied by this family.
