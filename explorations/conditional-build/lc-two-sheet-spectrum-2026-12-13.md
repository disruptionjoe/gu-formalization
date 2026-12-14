---
title: Certified growing spectral clusters on both frozen W2 sheets
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: BET-TWO-SHEET-FERMION
tier: T1
expected_delta: Certify growth on both full frozen generators across the original stationary root boxes
actual_delta: ESTABLISHED positive-real clusters on both full root boxes; RULED OUT frozen background-switch growth removal
class_covered: SPECULATIVE W2 SE-minus-one-half frozen Nomizu-frame ODE, full1920 complex carrier, original two h1/12 boxes and xi3-minus-one
premises:
- explorations/conditional-build/lc-two-sheet-trace-2026-12-13.md
- explorations/conditional-build/returning-sheet-2026-12-11.md
source_bridge:
  status: conditional
  reason: Frozen W2 ODE is not an authenticated invariant coupled PDE sector, D2 or SOURCE
kill_condition: Positive-real eigenvalues throughout both root boxes exclude switching these backgrounds as a frozen-growth removal mechanism only
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# Both frozen sheets retain exponential growth

program_target: BET-TWO-SHEET-FERMION

tier: T1

expected_delta: validated spectral clusters of the already assembled full matrices.

actual_delta: **ESTABLISHED** positive-real clusters throughout both root boxes; **RULED OUT** the frozen background-switch growth-removal mechanism.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). **SPECULATIVE lane C**, no matrix or physics-ledger absorption without lane-B re-derivation. No physical state, norm, boundary, action or clock is adopted.

Basis `a8984caac53fc3c99ab8bef97590635ac53a59d1`; [preregistration](../../lab/process/lc-two-sheet-spectrum-preregistration-2026-12-13.json) published at `331862e73` before computation. Native counter359 is due LC. All three active bets had23 remaining. The other two finite benchmark subtests are complete and need new native adapters; this bet has authenticated full matrices and root boxes. No unfinished Tier1 or cap reopening. This is the existing bet's second run, not a replacement background or new action variant.

```gu-typed-objects
result: certified spectral-cluster existence for full frozen generators on both stationary boxes
carrier: fourteen covector-spinor slots plus scalar-spinor, full complex128 per slot, dimension1920 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: original W2 independent dual; computational complex row bounds are auxiliary, not physical energy ON=frozen-coefficient-ODE
real_structure: inherited K95 rational Clifford coefficients, complex faithful spin representation, independent bars unchanged
grading: none selected; all1920 components retained
action_owner: repository-construction -- W2 SE=-1/2, not D2 or printed system
target: positive-real spectral clusters over two fixed root boxes MAP-TYPE=intertwiner
```

## 1. Same objects, stronger question

The [trace owner](lc-two-sheet-trace-2026-12-13.md) supplies the full original-variable generator `L=-A_time^-1 C`, including the spin-reference, anholonomic one-form connection, all59 displacement coefficients and scalar completion. Both sparse Clifford hashes and all inherited dependency hashes are checked. The two root centers and radii are unchanged; their accepted exact contraction certificates are reused, not recounted as new root proofs. The time covector is still xi3=-1, with other derivatives zero. No raw unequal left/right operator equivalence is used for a spectral claim.

Its negative squared traces left growth UNDETERMINED. We do not retry that test. A numerical eigensystem proposes candidate coordinates for an exact certificate. Approximate counts of positive real parts are deliberately not reported as results.

For the faithful complex128 representation, gamma_(2k) is Z_0...Z_(k-1) X_k and gamma_(2k+1) is Z_0...Z_(k-1) Y_k, multiplied by sqrt(abs(d_i)) and by i when d_i<0. The inherited rational Gram is unchanged. Exact monomial phase controls check all14 squares and91 anticommutators. Ascending blade products have exact permutation/phase and magnitude sqrt(product abs(d_i)). Complex Cl14 acts faithfully here; every original slot is retained.

## 2. Certificate independent of eigensolver accuracy

Use complex entry norm |Re z|+|Im z|, and row-sum matrix bound. It bounds ordinary complex modulus and is submultiplicative. This is a finite computational bound, not a physical norm or state law.

First orthonormalize numerically coincident eigenvector clusters by QR while retaining every column; average their proposed diagonal centers. This improves candidate conditioning but proves no exact degeneracy or invariant sector. Round candidate matrix Ahat, eigenbasis V, approximate inverse Y and diagonal D to exact dyadics with denominator s=2^48. The floating eigensolver, inverse and square roots only propose these dyadics. Their accuracy is not assumed. Compute

    R = Ahat V - V D,
    S = I - Y V

by FLINT integer matrix products with denominator s², then sum absolute real/imaginary integer entries exactly. Certify

    rho=||S|| < 1/100000,
    ||R|| < 1/10^9, ||V||<128, ||Y||<16384.

Because rho<1, YV and hence V are invertible, with

    ||V^-1|| <= ||Y||/(1-rho).

Separately rebuild every entry of the exact root-center L using Arb128 outward balls, exact rational Clifford coefficients and exact monomial phases. Compare against the dyadic Ahat, summing outward entry errors, and certify

    ||L_center-Ahat|| < e0 = 2^-35.

Thus roundoff in assembly and in the proposed basis cannot silently become evidence. The inherited construction of delta bounds the maximum block-row sum of the Euclidean operator bounds of the128-by-128 blocks. For each such block E_ij, its maximum row sum of |Re|+|Im| is at most sqrt(2*128)||E_ij||2 =16||E_ij||2. Summing the block bounds therefore gives the present matrix row bound at most16 delta. This uses the stronger block-sum bound actually constructed by the prior producer, not merely an unspecified induced norm.

For **every** matrix L in the root box,

    ||V^-1 L V-D||
      <= ||Y||/(1-rho) [||R||+(e0+16 delta)||V||]
      < epsilon = 1/1000.                                (1)

All inequalities are exact rational or certified Arb comparisons. No BLAS error model, eigenvector condition-number estimate or normality assumption is used for acceptance.

## 3. Count a positive cluster without resolving degeneracy

For each diagonal dyadic center D_j, use the disk of radius epsilon. It contains the corresponding Gershgorin disk of D+t(V^-1LV-D), for every t in[0,1]. The verifier checks all1920 disk bounding squares: each lies strictly inside the displayed rectangle or is strictly disjoint from it. Exactly four centers lie inside.

No eigenvalue crosses the rectangle boundary throughout this homotopy. At t=0 the count is four; at t=1 it remains four, counted with algebraic multiplicity. Repeated eigenvalues inside are allowed. This argument does not require diagonalizability of L, a simple eigenvalue, or identifying the four as distinct modes.

| Sheet | Real-part interval | Imaginary-part interval | Count inside, throughout root box |
|---|---|---|---|
| First | (1.09,1.10) | (0.78,0.80) | 4, algebraic multiplicity |
| Returning | (4.50,4.51) | (4.30,4.31) | 4, algebraic multiplicity |

The rectangles were selected from the numerical scout and then validated against **every** disk of the full matrix; this is selection of proof contours, not selection of a physical sector, clock, background or domain. The registered outcome required positive-real existence, not a preregistered eigenvalue location. These are certified clusters, not certified largest rates or complete positive-real counts. The full growth-index comparison and imaginary-axis Jordan structure remain **UNDETERMINED**.

Each nonempty cluster lies strictly in Re>0, so each root box has an exponentially growing solution of its declared frozen ODE. A Jordan block cannot remove the underlying exponential eigenvector solution. This suffices to **RULE OUT** switching between these two backgrounds as a way to eliminate frozen exponential growth. It does not establish nonlinear growth, a coupled PDE instability, or a physical vacuum count.

## 4. Controls, limits and next object

A residual-only countercontrol uses A=[[0,M],[0,0]], candidate lambda1 and v=(1,1/M). Its residual is (0,-1/M), arbitrarily small, but the only eigenvalue is0. The validated inverse-basis step is therefore essential. An exact2-by-2 characteristic polynomial verifies the nonnormal control. An exact zero inverse candidate computes residual1 and fails the inverse acceptance predicate. Further interval/partition controls reject a boundary-straddling disk and an omitted input coefficient; a scalar safeguard distinguishes a nonpositive rectangle. Full inherited operator hashes prevent omission of form/reference terms. Exact scalar [Lean safeguards](../../Lean/GUFormalization/TwoSheetSpectrum.lean) cover positivity inside disks and the inverse denominator only; no claim that the full spectral proof is Lean formalized.

The [verifier](../../tests/program-focus/lc_two_sheet_spectrum_probe.py) regenerates numerical proposals and accepts only the exact inequalities and rectangle partition. Alternative library versions may require different proposal precision; a failure then reports no certificate, not stability. The stored [certificate](../../lab/process/lc-two-sheet-spectrum-certificates.json) records conservative proof bounds, dependency hashes and accepted cluster counts, not fragile eigensolver decimals. Verification rebuilds rather than trusting a cached candidate.

The compared backgrounds are W2 roots, not the own-wedge germ used by D2. The frozen ODE has no proved invariant embedding into the curved coupled PDE. Physical domain/admission, adjoint/current and nonlinear backreaction remain separate obligations. No local feedback, four-negative-direction reduction or native readout follows from these spectral clusters.

T1 acceptance and tests are recorded in the [review](../../lab/process/hostile-reviews/2026-12-13-lc-two-sheet-spectrum-review.md). Forecast E/R/U=.15/.55/.30, scoped RULED OUT scores0.315. Native counter359->360, bet1->2/24; no LB credit. Close only the frozen background-switch mechanism under its registered kill criterion. No matrix cell, physics ledger verdict, grade, SOURCE, packet cap, priority or physical-choice change. Other active bets remain unchanged; ordinary B resumes.

Plain English: both certified backgrounds retain growing frozen fermion solutions, so changing between these two stationary sheets does not remove growth in this comparison. The proof covers the full root uncertainty and does not rely on trusting numerical eigenvalues. What remains scientifically important is a same-construction coupled evolution/admission bridge; more eigenvalue counting on these frozen matrices cannot by itself supply that bridge.
