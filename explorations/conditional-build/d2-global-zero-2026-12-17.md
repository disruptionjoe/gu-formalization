---
title: Global D2 residual zeros and positive-measure cancellation on the split-preserving class
status: exploration
doc_type: structural-result
created: '2026-12-17'
basis_revision: ce79a8259b7ba52d7ba57d3cfab30c35af387510
program_target: LB-CLASS
tier: T1
expected_delta: Classify all residual zeros on A without identifying them with full zeros.
actual_delta: ESTABLISHED residual zeros are exactly the rank-one family; full cancellation by positive measures in A requires null/conformal support.
class_covered: Same leading reconstructed D2 coefficient on real symmetric y with y00<0 and spatial block positive.
premises:
- explorations/conditional-build/d2-sign-closure-2026-12-17.md
- explorations/conditional-build/d2-zero-set-2026-12-17.md
- explorations/conditional-build/d2-regulator-class-2026-12-16.md
source_bridge:
  status: conditional
  reason: Leading reconstructed coefficient only; not finite-coupling positivity, a physical regulator or SOURCE.
kill_condition: Exact residual zero in A outside the rank-one family would refute the classification.
missing_object: Physical regulator and finite-coupling coupled domain remain separate.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Global zero sets, with the residual and full coefficient kept distinct

**ESTABLISHED on A={y:y00<0, spatial block positive definite}:**

1. ell-star(F(y))=0 exactly when y=s eta+rho w w^T, with s>0, rho real and w real, subject to y in A.
2. F(y)=0 exactly on the smaller subset rho*(w^T eta^-1 w)=0: null rank-one perturbations and conformal metrics.
3. For any nonnegative measure nu supported in A for which F is vector-integrable, integral F dnu=0 iff nu is carried, up to null sets, by that smaller subset.

The previous exact counterexample remains valid: residual zero alone does not imply full cancellation. No physical measure, state or boundary law is adopted.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 unused control. No SOURCE, grade, matrix-cell/intersection status, ledger verdict, cap, priority or physical choice changes.

program_target: LB-CLASS; tier: T1; expected_delta: global residual zero classification; actual_delta: ESTABLISHED. observer_readout_premise: not applicable to this coefficient calculation.

```gu-typed-objects
result: global leading D2 residual zero locus
carrier: real metric-fibre coefficient polynomial LAYER=ambient CHIRALITY=N/A
pairing: inherited real leading curvature-coefficient functional ON=coefficient-space
real_structure: real symmetric Lorentzian fibre metrics
grading: not used
action_owner: repository-construction -- existing D2 leading coefficient
target: global zero-locus classification MAP-TYPE=not-a-map
```

The token `LAYER=ambient` locates this coefficient test on the metric fibre, not the observed four-dimensional system; it does not promote D2 to the source theory. No spinor pairing is changed.

## Selection and preregistration

Ordinary B402 follows the completed zero-set distinction; LC is not due. The prior comparison kept global residual classification as the ready incumbent. What changed is the corrected full-coefficient criterion, not the scalar equality conjecture. It affects the cancellation consequence but leaves the same aligned-shift/face proof route available. Packet and matrix-cell hosting prerequisites remain unchanged, so this is LB-CLASS work with no cell/intersection status or shrinkage change.

[Preregistration](../../lab/process/d2-global-zero-preregistration-2026-12-17.json), published at b5b7a45fb before computing, fixes E/R/U=.75/.03/.22 for **global residual equality only**. This is proof-informed, not blind: the inherited sign and face results suggested the proof route. The repeated-block limit and transverse derivative were then verified in one symbolic wave. Primary outcome ESTABLISHED, Brier .1118. Full-zero and positive-measure statements were registered as secondary consequences. The previous run's RULED OUT forecast stays unchanged.

## 1. Inherited normal form and the equality question

A spatial rotation puts every y in A into

    y=[[-a,v1,v2,v3],[v1,b,0,0],[v2,0,c,0],[v3,0,0,d]], a,b,c,d>0,
    (V,W,Z)=(v1²,v2²,v3²), Delta=abcd+cdV+bdW+bcZ,
    ell-star(F(y))=(2/5) P(V,W,Z)/Delta²,
    P=C+l^T x+x^T Qx, x=(V,W,Z).

P>=0 on the whole nonnegative shift orthant is [already proved](d2-sign-closure-2026-12-17.md). The [copositivity owner](d2-copositivity-2026-12-16.md) supplies strict copositivity of Q, its positive diagonal entries, and

    det Q=-192(b-c)²(b-d)²(c-d)².

The full-sign owner additionally excludes a strictly positive stationary point on any two-shift face whose 2x2 Hessian block H has det H>0. All spatial permutations are included. These are inherited dependencies, not new native tensor derivations.

## 2. Aligned-shift zeros, including the repeated-block boundary

Take W=Z=0 and V>0. Put D0=ab+V, p=1/c, q=1/d. The two eigenvalues k0,k1 of the inverse relative time/shift block satisfy

    k0+k1=(a+b)/D0, k0*k1=1/D0,
    (k0-k1)²=((a-b)²-4V)/D0².

The owned aligned-shift spectral formula is ell=(2/5) Bspec/e4, e4=1/Delta, where

    Bspec=2 alpha*(alpha-theta)²
          + beta²*[2 alpha+8 theta*(6 zeta-1)],
    alpha=(k0+k1)(p+q)/2, theta=k0*k1+pq,
    beta²=-(k0-k1)²(p-q)²/4,
    zeta=V/(4V-(a-b)²).

**Distinct real block:** (a-b)²>4V. All four eigenvalues are positive and zeta<=0. The resolvent form is a sum of strictly positive weights times squared differences of its three roots theta_pi. It vanishes iff all three roots coincide, equivalently at least three of the four k eigenvalues coincide. The two block eigenvalues are distinct, so this forces p=q and their common value to equal one block eigenvalue. Hence c=d and V=(c-a)(b-c). Repeated transverse eigenvalues, including coincidences with a block eigenvalue, are covered by continuity of this block formula while the block discriminant stays nonzero.

**Complex block:** (a-b)²<4V. Then alpha,theta>0, beta²>=0 and zeta>=1/4. The bracket multiplying beta² is strictly positive. A zero would require beta²=0, hence p=q, and alpha=theta. But at p=q,

    alpha-theta=-(k0-p)(k1-p)=-|k0-p|²<0,

so no zero occurs.

**Repeated block/Jordan boundary:** V=(a-b)²/4>0. Put r=2/(a+b). Taking the combined rational limit, rather than separately setting beta²=0, gives

    Bspec=2r(p+q)*[r(p+q)-r²-pq]²
          +12(r²+pq)*V*(p-q)²/D0².

The second term survives because beta²*zeta=V(p-q)²/(4D0²). Both terms are nonnegative and V>0. Zero therefore requires p=q; the first term then becomes 4rp(r-p)^4, forcing p=q=r. Thus again c=d and V=(c-a)(b-c). The probe checks the exact identity P=Delta³*Bspec on this boundary, so no spectral projector is used at a Jordan point.

Conversely, with c=d the exact polynomial is

    P(V,0,0)=2c(a+b)*[V+(a-c)(b-c)]².

It vanishes exactly at V=(c-a)(b-c). Because V>0, c lies strictly between a and b. The matrix y-c eta has only its time/shift 2x2 block nonzero, with determinant (c-a)(b-c)-V=0; hence it has real rank one. For V=0, the inherited static equality theorem gives precisely three coincident positive relative eigenvalues, also a positive metric multiple plus rank at most one.

## 3. A zero cannot have two genuinely active shift coordinates

At a zero, P is at its global orthant minimum. If all three shifts are positive and b,c,d distinct, stationarity and a positive-semidefinite Hessian would be necessary, contradicting det Q<0. If spatial eigenvalues repeat, a rotation inside the repeated eigenspace, preserving the spatial diagonal block and ell, reduces the shift to at most two nonzero coordinates. Thus every zero is spatially equivalent to one with at most two active shifts.

Suppose exactly two, V,W>0, Z=0. Its active Hessian block H must be positive semidefinite. Its diagonal entries are strictly positive, so det H>=0. The det H>0 case is excluded by the inherited stationary-feasibility theorem. If det H=0, H has a one-dimensional nullspace with both coordinates nonzero. A null vector cannot have both coordinates of the same sign: strict copositivity of Q excludes a nonzero nonnegative null vector of H. Therefore it has opposite signs.

Starting from the interior stationary zero, move along this null line. The quadratic and its active gradient remain constant, so the value stays zero and the active gradient stays zero. The line reaches an axis at a finite point with **one remaining strictly positive coordinate**. It cannot reach the origin, because its direction has opposite signs while the starting point has both coordinates positive.

Relabel that endpoint as (V,0,0), V>0. Section 2 forces c=d and V=(c-a)(b-c). But exact differentiation gives

    partial_W P = partial_Z P = -6c(a-b)(a+b)(b-c).

This is strictly positive: if a<c<b both (a-b) and (b-c) have opposite signs; if b<c<a they again have opposite signs. It contradicts the zero active transverse gradient transported along the flat line. Thus two active shifts cannot occur at a zero after the indicated rotation. Every zero is static or aligned, and section 2 classifies it.

## 4. Global residual and full-coefficient zero sets

The preceding argument proves every residual zero lies in

    R={s eta+rho w w^T : s>0, rho real, w real} intersect A.

Conversely the spectral owner proves ell vanishes on this whole family; equivalently rotate the spatial part of w to one axis and use the aligned square. Real symmetric rank-one matrices are rho w w^T, with rho of either sign. This proves the primary global equality.

The [previous zero-set owner](d2-zero-set-2026-12-17.md), basis ce79a8259, proved on R that full vanishing holds iff rho*(w^T eta^-1 w)=0. Its non-null discriminator is

    mu(F(y))=2(r-t)²(5r+4t)/r>0,
    t=1/s, r=1/(s+rho w^T eta^-1 w)>0.

Full F=0 implies ell=0, so the new global residual equality makes that restricted full-zero classification global **within A**. Sufficiency on the null/conformal subset uses the inherited full tensor vanishing theorem, not a zero scalar or projection.

## 5. The owned local measure theorem extends to all A

The [null-support owner](d2-null-support-2026-12-15.md) already proves this sequential-functional argument on a certified near-section tube. The new result extends its support class to all A; the measure mechanism is reused, not a new local result.

Let nu>=0 be supported in A, with integral ||F|| dnu finite in the finite-dimensional coefficient space. If integral F=0, apply ell. Its global nonnegativity forces ell(F)=0 almost everywhere, hence nu is carried by R. Only **after** this support restriction apply mu: it is nonnegative on R and strictly positive away from the null/conformal subset. Therefore nu must be carried by the full zero locus. Conversely a measure carried there integrates F to zero.

Mu need not be nonnegative on all A; the complex-block control gives mu=-13. The two functionals are used in sequence, not as a global pair of positive functionals. Signed measures, supports outside A, non-absolutely-integrable prescriptions, subleading terms and full finite-coupling equations are outside the theorem. This supplies a coefficient-support necessity, not a physical regulator, invariant current, quantum state or positive-energy result.

## Validation and continuation

[Probe](../../tests/program-focus/d2_global_zero_probe.py), [certificate](../../lab/process/d2-global-zero-certificates.json), [limited Lean](../../Lean/GUFormalization/D2GlobalZero.lean), [T1 review](../../lab/process/hostile-reviews/2026-12-17-d2-global-zero-review.md). Twenty-eight exact checks include the Jordan limit, aligned square, both transverse derivatives and their positive factorizations, Hessian determinant, flat-line identity, five native rational controls and three planted errors. Reproduce with SymPy: `python tests/program-focus/d2_global_zero_probe.py`; `--write` regenerates. Native polynomial and spectral authentication remain inherited dependencies. The forecast validator caught a missing requirement-index entry after the preregistration had already been published; the index was added without changing the criterion, probabilities or registration timestamp. Lean checks only limited integer arithmetic, not the full proof.

The sign and zero-locus questions on A are now closed for this coefficient. Reuse the existing null-support and mixed-block owners before proposing another computation: concentrating a regulator on a pointwise-zero leading coefficient does not settle lower-order response or the same-action domain obligation. Ordinary selection advances to B403, where LC is due; no automatic packet revival or priority change.
