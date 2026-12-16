---
title: Full split-preserving residual reduces to a four-variable copositivity problem
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: ad4755ce5f7531c89918b9aad5fcc9abfeca9db3
program_target: LB-CLASS
tier: T2
expected_delta: Prove or refute nonnegativity of the leading residual on all split-preserving metrics A.
actual_delta: UNDETERMINED sign on A; ESTABLISHED exact quadratic-in-squared-shifts reduction and equivalent parametric4x4 copositivity obligation.
class_covered: Unchanged leading D2 residual ell-star at eta; real symmetric y with y00<0 and positive-definite spatial block. No regulator chosen.
premises:
- explorations/conditional-build/d2-spectral-form-2026-12-15.md
- explorations/conditional-build/d2-regulator-class-2026-12-16.md
source_bridge:
  status: conditional
  reason: Leading coefficient of the reconstructed D2 action only; no physical current or SOURCE transfer.
kill_condition: An exact negative value in A refutes universal nonnegativity there; failure of a coefficientwise proof is not a counterexample.
missing_object: Proof of copositivity for every positive a,b,c,d, or an exact negative quadratic witness.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# A compact exact remaining sign problem, not a sign verdict

**UNDETERMINED:** whether ell-star is nonnegative on all A. **ESTABLISHED:** the general problem reduces to a specified4x4 symmetric matrix K(a,b,c,d) being copositive for every positive a,b,c,d. Copositive here means x^T K x>=0 for every componentwise nonnegative real x; it does not mean positive semidefinite on all real x.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 unused control. No SOURCE, grade, scientific matrix status, ledger verdict, cap, priority or physical choice changes.

program_target: LB-CLASS; tier: T2; expected_delta: full-A sign; actual_delta: exact reduction with sign unresolved. observer_readout_premise: not applicable to this coefficient calculation.

## Selection, reuse and criteria

B396 follows LC395. No unvalidated Tier1 item was identified. Existing packet and cell hosting dependencies remain unchanged; no packet cap is reopened. The latest [conserved merge](lc-conserved-merge-2026-12-16.md) is a different frozen principal system and does not supply a D2 regulator or coupled domain. The [regulator-class owner](d2-regulator-class-2026-12-16.md), section9(a), names this general sign question and owns the inputs. It is ready as a regulator-independent coefficient question. The alternative general eliminated/fixed-form identity needs a different native tensor adapter; no extra action or boundary realization is constructed here.

This run could constrain cancellation by split-preserving fibre regions but cannot by itself move a P-row cell or intersection. It supplies a necessary coefficient diagnostic, not a physical hosting bridge. The common action/state/domain obligation in the empty-class tally remains open; no tally fraction is inferred.

[Preregistration](../../lab/process/d2-split-sign-preregistration-2026-12-16.json), commit6d4e50867, was published before computation. Forecast E/R/U=.45/.10/.45 was informed by prior aligned-shift positivity, not a new counterexample search. Criteria: full-A proof / exact negative witness / neither within the bounded symbolic method. Outcome UNDETERMINED, Brier .515. This new attempt does not rescore the predecessor.

```gu-typed-objects
result: exact parametric copositivity reduction of leading residual sign
carrier: real symmetric4x4 fibre metric and scalar leading coefficient LAYER=ambient CHIRALITY=N/A
pairing: scalar invariant coefficient evaluation, not energy ON=coefficient-space
real_structure: real symmetric metrics; positive a,b,c,d and nonnegative squared shifts
grading: leading order-h metric derivative-degree4 coefficient only
action_owner: repository-construction -- unchanged D2 own-wedge coefficient
target: structural split-preserving metric class MAP-TYPE=coefficient
```

## Exact reduction

Every metric in A can be rotated by a spatial SO3 transformation into

    y = [-a v1 v2 v3; v1 b 0 0; v2 0 c 0; v3 0 0 d],
    a,b,c,d>0.

The inherited residual is SO3 invariant with the clock fixed. The rotation diagonalizes the positive spatial block and does not remove or align its three shift components. Orientation can be retained by changing one eigenvector's sign. Thus this is a normal form for **all A**, not the earlier aligned-shift subfamily.

Set

    Delta = abcd + cd v1² + bd v2² + bc v3² >0,
    V=v1², W=v2², Z=v3².

Then det y=-Delta, X=y^-1 eta, e4=det(X)=1/Delta, and the inherited identity is ell=(2/5)(N0(e)-12N2(e,m))/e4, with e_j the elementary symmetric functions of X and m_j=(eta X^j)00. The polynomial definitions N0,N2 are reused without alteration from the spectral owner. They are not inferred from numeric samples.

The probe forms Xn=Delta X=-adj(y)eta, e_j=E_j/Delta from det(lambda y-eta), and m_j=M_j/Delta^j (m0=-1). Clearing Delta^6 in N0-12N2 gives1489 monomials. Exact polynomial division removes exactly Delta^3, leaving a158-term polynomial even in each shift. Consequently

    ell(y) = (2/5) P(a,b,c,d,V,W,Z) / Delta².                 (1)

P is homogeneous of degree6 in (a,b,c,d,v1,v2,v3), and degree at most2 in (V,W,Z). The complete rational polynomial and its ordered counterpart are in the [certificate](../../lab/process/d2-split-sign-certificates.json), with fixed variable order and monomial/exact-integer-coefficient pairs. This representation avoids an unreadable expansion in the note. The coefficient extraction below defines K uniquely, without a numerical fit:

    P = P0 + sum_i Li s_i + sum_i Qi s_i² + sum_{i<j} Rij s_i s_j,
    s=(V,W,Z),
    K00=P0, K0i=Ki0=Li/2, Kii=Qi, Kij=Rij/2 (i,j=1..3).

The certificate also prints every K entry as an exact expression. The probe verifies P=(1,V,W,Z) K (1,V,W,Z)^T. All six simultaneous permutations of(b,c,d) and(V,W,Z) preserve P.

For each fixed positive(a,b,c,d), P>=0 on nonnegative(V,W,Z) **iff K is copositive**. Forward: for x0>0, x^T Kx=x0² P(x1/x0,x2/x0,x3/x0)>=0; continuity gives the x0=0 face. Reverse: set x0=1. Squared shifts cover the whole nonnegative orthant. Therefore full-A nonnegativity is equivalent to this parametric copositivity statement. No assertion that K is copositive has been made.

## What the bounded attempt did and did not decide

The raw P has123 positive and35 negative monomial coefficients. Ordering spatial eigenvalues is without loss by permutation symmetry: c=b+p,d=b+p+q, with b>0 and p,q>=0. The ordered expansion has165 terms:135 positive,30 negative. It does not furnish the attempted coefficientwise nonnegative proof. Negative coefficients do not imply a negative value, and a failed proof strategy is not evidence against the sign conjecture.

The predecessor already proves nonnegativity when the shift is aligned with one spatial eigenvector, including zero shift. This controls the constant and each one-shift restriction of P. It does not decide simultaneous shifts, just as nonnegative coordinate restrictions do not generally imply copositivity. No further parameter search, norm fitting or action variation is performed after the fixed expansion budget.

The initial scratch calculation stopped on a SymPy Boolean summation error while counting coefficient signs; converting that diagnostic to integer counting fixed the tooling. The polynomial and scientific criteria were unchanged. This is disclosed as implementation correction, not a second scientific attempt.

## Verification and continuation

[Probe](../../tests/program-focus/d2_split_sign_probe.py):23 exact checks including determinant/inverse identities, exact denominator division, shift parity, quadratic degree, all spatial permutations, native coefficient equality on five rational controls, three rotated metric controls using the same rational SO3 matrix, normalization-error rejection and K reconstruction. Reproduce with `python3 tests/program-focus/d2_split_sign_probe.py --verify` in a Python environment containing SymPy, NumPy and SciPy, as used by the inherited native probes. The inherited N0/N2 identity is an explicit proof dependency, cross-checked against the older native curvature evaluator. [Specialist review](../../lab/process/hostile-reviews/2026-12-16-d2-split-sign-review.md) is internal T2 review; no Lean or external certification is claimed.

The single next discriminating step is a **uniform copositivity proof or exact witness for K(a,b,c,d)**, exploiting its inherited one-shift positivity. A positive result would constrain ordinary nonnegative integration supported in A; it would still not select a regulator, prove strict positivity on every support, or establish finite-h physical energy. The general eliminated-form identity and coupled domain remain separate obligations.

B396->397; LB-CLASS252->253. Bets remain Joint Witness5/24 and Positive Merge6/24. No scientific cells/intersections/shrinkage, ledger, SOURCE, cap or priority movement. Ordinary B selection continues. Plain English: the sign is still unresolved, but the full ten-parameter metric problem now has an exact four-variable quadratic test. The next useful work is its proof, not another sample grid.
