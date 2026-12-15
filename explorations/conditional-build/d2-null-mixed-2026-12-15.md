---
title: A Kerr-Schild zero of the quartic coefficient retains rank-six mixed coupling
status: exploration
doc_type: structural-result
created: '2026-12-15'
basis_revision: 7bdc56fe1f8595fe220297a8cda02458955ec9f8
program_target: LB-CLASS
tier: T1
expected_delta: Decide whether the surviving null coefficient point also annihilates the primitive mixed Euler symbol.
actual_delta: ESTABLISHED rank6 mixed degree3 symbol with kernel4 at the fixed Kerr-Schild metric; full leading metric4 coefficient remains zero there.
class_covered: Same local D2 primitive zero-matter system, fixed eta and Kerr-Schild y, base covector dt, all ten symmetric metric amplitudes, independent connection variation.
premises:
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-null-support-2026-12-15.md
- explorations/conditional-build/d2-metric-fourth-2026-12-13.md
source_bridge:
  status: conditional
  reason: Pointwise reconstructed D2 principal blocks only; no integrated closed realization or SOURCE identification.
kill_condition: Zero native mixed symbol at the predeclared null point refutes the nonvanishing target; invalid frame transfer stops the test as UNDETERMINED.
missing_object: The same-domain fibre-integrated coupled realization and its canonical reduction.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Zero quartic coefficient does not mean decoupling

**ESTABLISHED:** at y=eta+ww^T/16, w=(1,1,0,0), eta=diag(-1,1,1,1), xi=dt, the native degree3 metric-to-connection Euler symbol has rank6. Its kernel is exactly the four base-diffeomorphism symbol amplitudes. Meanwhile the **complete leading order-h metric4 coefficient** is zero at that same point for every curvature amplitude.

**RULED OUT:** inferring vanishing of the mixed coupling from that leading quartic zero. **UNDETERMINED:** fibre-integrated rank, finite-h metric4 coefficient, boundary-compatible evolution, canonical constraints and physical degrees of freedom. No state, measure or domain is adopted.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 only an existing control, not used here. No SOURCE, grade, ledger verdict, scientific matrix-cell status, cap, bet, priority or physical-choice change.

program_target: LB-CLASS; tier: T1; expected_delta: test a distinct primitive block on the surviving null locus; actual_delta: ESTABLISHED mixed rank6; observer_readout_premise: not applicable.

## 1. Selection and prerequisites

Fresh basis7bdc56fe1; ordinary B381, prior T1 accepted, LC383 remains due on cadence. The [local support classification](d2-null-support-2026-12-15.md) is complete; no regulator law has appeared. Rather than repeat that question, this test checks a different already-owned primitive block on one fixed survivor. It supplies a guard against promoting a leading gg cancellation into a coupled-order reduction. It does not settle a class-C matrix cell or the missing hosting bridge. The earlier port audit remains complete and awaiting its supply/domain realization; no exterior cap is reopened.

[Preregistration](../../lab/process/d2-null-mixed-preregistration-2026-12-15.json)78ee2f31b was published before computation. Fixed y, xi, ten amplitudes and controls were not changed after results. E/R/U=.65/.20/.15; outcome E, Brier .185. No metric family or optimizing search was run.

```gu-typed-objects
result: rank6 mixed primitive Euler symbol at a leading metric4 zero
carrier: real symmetric base metric amplitude10 into native Clifford connection covector LAYER=ambient CHIRALITY=N/A
pairing: native real full-Dirac trace coefficient ON=connection-form-and-Euler-covector
real_structure: primary-minus real grade1 test, unchanged independent D2 connection variable
grading: mixed derivative degree3; comparison with leading order-h metric degree4
action_owner: repository-construction, existing D2 Sw plus SF at zero matter
target: pointwise metric-to-connection Euler map MAP-TYPE=intertwiner
```

## 2. General rational frame without changing the operator

The [primitive owner](d2-principal-order-2026-12-13.md) supplies the coordinate reference symbol omega_I(p,xi), including the moving adapted-frame derivative. It works for any invertible Lorentz y. Its previous Clifford evaluator used diagonal y. Extend only that algebraic evaluator:

1. Rational indefinite Gram-Schmidt in fixed coordinate order gives L with D=L^T y L diagonal. All pivots at the fixed point are nonzero.
2. Take the same four trace/shape and six off-diagonal symmetric tensors H_a used by the diagonal evaluator, now for D. Their coordinate representatives are h_a=L^-T H_a L^-1. Let V be their ten coordinate columns and P=diag(L,V).
3. With G=diag(y,K_y), the adapted Gram matrix m=P^T G P is diagonal. Transform

       omega'_a=P^-1 (sum_I P_Ia omega_I) P,
       xi'=P^T(xi,0).

4. Lower the endomorphism with m, lift to Clifford bivectors with coefficients (m omega'_a)_ij/(2 m_i m_j), and use the unchanged inverse-metric Hodge insertion H. Compute the actual Euler anticommutator

       C(p)=-[H (xi' wedge b(p))+(xi' wedge b(p)) H].

The Riemann commutator is a different expression and cannot replace this row. The common nonzero frame volume is stripped as in the predecessor; signs and witness coefficients use the serialized frame, not a new norm.

For the chosen y the base part is L e0=e0, L e1=e1+e0/15, L e2=e2, L e3=e3. The full14 diagonal metric is

    (-15/16,16/15,1,1, 2,6,12,-4,-2,-32/15,-32/15,15/8,15/8,2).

The coordinate and Clifford real forms remain unchanged; rescaling this computational frame is not a physical choice. The generalized evaluator agrees exactly with the inherited implementation on all ten amplitudes for both eta and diag(-2,3,5,7). A second frame obtained by scaling its first leg by2 gives the same rank and obeys the exact component law R2[f,c]=(1/2) 2^(bit0(f)-bit0(c)) R1[f,c], including the stripped common-volume factor.

## 3. Exact rank, kernel and witness

Columns are amplitudes (00,01,02,03,11,12,13,22,23,33). Output rows are the sorted nonzero (13-form mask, Clifford mask) coordinates recorded in the [certificate](../../lab/process/d2-null-mixed-certificates.json). Columns4..9 and rows(0,2,3,4,6,16), zero-based, have determinant

    -4913/322486272000000000 != 0.

Thus rank>=6. For each v in R4, p=xi tensor v+v tensor xi maps to zero, and these four columns are independent. Thus rank<=6; rank=6 and the kernel is precisely this four-dimensional symbol subspace. This is a linearized diffeomorphism **symbol** identity, not first-class canonical reduction.

The predeclared amplitude p11=1 has nonzero output. In the serialized frame, the allowed real grade1 test t=e^8 gamma_0 has normalized real trace pairing

    ReTr(t C(p11))/(128 vol_G)=1/480.

The test was selected from the first nonzero output of that fixed amplitude solely to exhibit the already-established nonvanishing; it was not a predeclared preferred physical readout. Grade1 has the same primary-minus reality as in the inherited owner. Changing the frame may change this number, not its nonvanishing or the rank. Doubling xi multiplies the symbol by8, as required for degree3.

The exact zero-matter mixed top coefficient is independent of Tstar and kappa, which enter lower mixed orders in this primitive formulation. The **comparison** gg coefficient is only its leading order-h term. No assertion that the entire finite-h gg row vanishes is made.

## 4. Why this lies on the preceding zero set

Here w is eta-null. The inverse is X=y^-1 eta=I-(eta w)w^T/16, tau=1, and ||X-I||_F^2=1/64<1/16. Hence y belongs to the certified local tube and its conformal Kerr-Schild set.

The inherited curvature-action formula gives full F(y)=0; the probe checks all210 independent curvature bilinear entries, not merely ell-star or mu. The null leading gg coefficient and nonzero mixed map therefore coexist on exactly the same declared metric and construction.

An indefinite quadratic pairing may vanish on a nonzero image. It cannot certify disappearance of the underlying map. This result demonstrates that distinction natively, without a toy substitution. A singular measure supported on this point would cancel the leading gg coefficient but would not make this local mixed symbol zero. It does not prove that every positive measure over the null locus has a nonzero integrated mixed row; no fibre transport or integrated cancellation theorem is supplied.

## 5. Verification and next condition

[Exact probe](../../tests/program-focus/d2_null_mixed_probe.py):55 checks, rational algebra only; frame normalization, full coefficient zero, nonzero minor, gauge kernel, section control, inherited diagonal comparison, independent frame rescaling, cubic scaling and commutator/anticommutator distinction. [Lean](../../Lean/GUFormalization/D2NullMixed.lean) checks three exact arithmetic facts only, not the Clifford implementation or rank theorem. [T1 review](../../lab/process/hostile-reviews/2026-12-15-d2-null-mixed-review.md) covers two specialists and a hostile reviewer.

The useful next object remains a same-domain coupled realization or a supplied admission law: any proposal that uses the quartic zero set must also handle this retained mixed coupling. Do not infer a second-order system, stable evolution or physical mode removal from the gg zero. No further fixed-point or clock variants are needed to establish this counterexample. B381->382, LB241->242; bets and scientific cells/intersections/shrinkage unchanged.
