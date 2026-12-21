---
title: Native quadratic coupling survives the integrated metric constraints
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 6ce899e2ae50cfbe3e90ce1f50908d87c6f224d3
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Native quadratic source forced on actual compatible tangent modes.
actual_delta: ESTABLISHED rank30 native coupling and nonzero quadratic source on actual compatible tangent modes; full L1/L2 UNDETERMINED.
class_covered: D2 zero-matter small-h branch, fixed basic metric, B437 initial image family and nearby transported clock modes on one fixed local regulator.
premises:
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/d2-clock-compatibility-2026-12-21.md
- explorations/conditional-build/d2-clock-source-2026-12-21.md
- explorations/conditional-build/d2-clock-spatial-2026-12-21.md
source_bridge:
  status: conditional
  reason: Actual native quadratic source on local coupled tangents; no nonlinear solution, physical domain or SOURCE result.
kill_condition: No domain is killed here; insufficient rank or invalid transfer leaves the compatible-source claim UNDETERMINED.
---

# The first nonlinear source cannot be removed by the ten metric moments

**ESTABLISHED:** a coordinate component of the exact D2 quadratic connection term has rank30 on the33 independent B437 normal-image seeds. After sufficiently small finite-h reconstruction, its restriction to any two metric-compatible initial subspaces has rank at least10. Consequently actual coupled tangents generate a nonzero quadratic connection source. With two nearby clock directions and opposite oscillatory frequencies, that source has a nonzero purely spatial frequency.

This identifies a real inhomogeneous term for the second-order problem. It does **not** solve the correction equation, close a candidate domain, or establish a nonlinear obstruction. Full L1/L2 remain UNDETERMINED, eight U01 obligations remain open, E1 unspent and U03 deferred. K95 held; K77 only the unchanged control.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. Native D2 algebra and original weak metric moments only. Finite matrix controls are not a substitute for the native equation.

```gu-typed-objects
result: quadratic native source on coupled tangent modes
carrier: primary-minus real connection one-forms, complexified for oscillatory modes LAYER=ambient CHIRALITY=N/A
pairing: algebraic polarization and original fibre-integrated weak metric compatibility ON=connection-fields-and-basic-metric
real_structure: real Clifford coefficients; conjugate modes restore real fields
grading: normal image/kernel; no gauge quotient
action_owner: repository-construction -- same D2 own-wedge zero-matter branch
target: coefficient of second-order connection equation MAP-TYPE=bilinear
```

program_target: LB-CLASS; tier: T2; expected_delta: forced native quadratic coupling; actual_delta: ESTABLISHED forced native quadratic source.

## 1. Selection and fixed test

B442 follows B441 at counter442; LC443 remains next. [Preregistration](../../lab/process/d2-quadratic-source-preregistration-2026-12-21.json) was published at `aa6cdd55d` before computation. Forecast E/R/U=.40/.00/.60, readiness-informed rather than blind. The deterministic test covers **every coordinate component** of the polarized tensor on the frozen33 seeds; it does not optimize an unregistered output combination. A rank at most20 would be inconclusive.

Reuse inspection: B437 owns the33 seeds, actual homogeneous solutions and ten integrated moments. B438/B440/B441 own metric-bearing response families and parameter-dependent spatial synthesis, but not this nonlinear source evaluation. The current test uses the **B437 p=0 family**, transported by B441's pointwise affine construction. It is not a member of B441's particular16-column family: the latter has injective metric projection and hence no nonzero p=0 tangent. No exhaustive corpus novelty claim.

The test targets U01 nonlinear compatibility, not a matrix-cell verdict. A successful source calculation supplies data for the next forced solve. No claim of physical instability, positivity, Cauchy well-posedness, or full-domain constraint preservation is made.

## 2. Exact native tensor

At fixed basic g, [wedge dynamics §2](wedge-shiab-dynamics-2026-11-27.md) gives

    E_w(T) = kappa T + J + P T + N(T,T),
    N(T,T) = -(2/3) *^-1 (Theta T T + T T Theta - T Theta T).

Products are exterior/Clifford products, not commutative coefficient products. P is first-order and N is algebraic. Define the polarization with no hidden half:

    B(U,V) = N(U+V,U+V) - N(U,U) - N(V,V)
           = -(2/3) *^-1 [Theta(UV+VU)+(UV+VU)Theta-U Theta V-V Theta U].

Use exactly the B437 adapted pseudo-orthonormal frame, signature
`(-,+,-,+,+,+,-,-,-,+,+,+,+,+)` and its33 certified independent image columns. The [probe](../../tests/program-focus/d2_quadratic_source_probe.py) computes the complete symmetric bilinear tensor, stored as **3B** to keep integer coefficients. A common nonzero frame-volume normalization is set to1. Neither normalization changes a component rank.

The [certificate](../../lab/process/d2-quadratic-source-certificates.json) has456 nonzero output coordinates. Their component-rank census is:

| Rank | Coordinate components |
|---:|---:|
|8|4|
|12|21|
|14|97|
|16|222|
|18|68|
|20|30|
|30|14|

The lexicographically first maximal-rank coordinate is `(a,M)=(0,1)`: coefficient of the connection one-form `e^0 gamma_0`, where Clifford bitmask1 is gamma0. A nonzero30-square minor and exact row/column elimination certify rank30; all sparse entries, minor row/column choices and determinant are retained. This output component is a frame-dependent algebraic diagnostic, not an observer observable or positive form.

## 3. Why compatibility cannot erase it

Let V1,V2 be finite-dimensional vector spaces and B:V1×V2→C a bilinear form. For subspaces K1,K2 of codimensions c1,c2,

    rank(B restricted to K1×K2) >= rank B - c1 - c2.      (1)

Restricting the domain of the associated map V2→V1* loses at most c2 ranks; restricting covectors to K1 then loses at most dim(K1-annihilator)=c1. This proves (1), without a positivity assumption and over either R or C. Thus rank30 and c1,c2≤10 leave rank≥10.

The **native transfer**, not just this general inequality, is essential. Choose the common fibre point y0=eta and reference normal value rho=1. Every proper Lorentz A_beta fixes eta, and the pulled-back normal value there is gamma²[-eta^-1(n_beta,n_beta)]=gamma²(1-|beta|²)=1. Thus every transported initial normal face passes through this same point; no displaced-face limit is used. In B436/B437's full finite invariant carrier the actual initial field is

    v_i(y0) = r_i + q_i,
    q_i = -C_i^-1 D_i r_i,
    C_i = h^-1 I + G_i + O(h).

For fixed finite frequency, q_i=O(h); all actual lower terms remain in C_i,D_i. Nearby direction transport is analytic and invertible. At h=0 and coincident clocks the paired scalar tensor is exactly §2. Its nonzero minor therefore persists for sufficiently small h and sufficiently close directions. Do **not** transport initial faces away from y0 and assume this limit still holds there; evolving away from the initial face can introduce singular h-dependence.

Choose these parameters, a common analytic collar, and one sufficiently small ordinary compact fibre regulator V, held fixed for both modes. Solve the full connection response for each initial seed as in B437. Recompute the **original weak metric moments on this same V** for each direction, retaining fibre-face terms. Each map

    Q_i : C^33 -> Sym²(C^4)*

has rank at most10. Its kernel K_i gives actual coupled p=0 tangent solutions, hence codim K_i≤10. No numerical entries of Q_i or basis of K_i need to be assumed or substituted. Apply (1) to the actual finite-h initial-value tensor: its rank is at least30, so the compatible restriction has rank at least10. A nonzero quadratic source follows at y0 and hence is not identically zero as a local field.

This is existential: it does not yet exhibit compatible amplitudes explicitly. The small-h threshold and regulator are not numerically certified at h=1/12. The argument does not require the33-seed span to be invariant under evolution; the full receiver is used.

## 4. A source channel the next correction must address

The real analytic construction complexifies for finite lambda=i omega. Choose omega≠0 and nearby distinct spatial clock parameters beta1,beta2. The two modes have base covectors

    k1=(omega, omega beta1),
    k2=(-omega, -omega beta2).

For |beta_i|<1, both are timelike in the basic Lorentz metric. Their sum is

    q=(0, omega(beta1-beta2)),

which is nonzero and spacelike. By §3 some compatible amplitudes have B(v1,v2)(y0)≠0. Restoring the conjugate modes makes a real coupled tangent. The cross term at q and its conjugate at -q is nonzero; distinct nearby directions prevent cancellation with the self-interaction frequencies ±2k_i or the other cross frequencies ±(k1-k2).

The statement is about actual local exponential modes and their exact quadratic product. No transfer to ordinary integrable wave packets or physical spectral admission is asserted. In particular it is not a closure theorem about B441's separate16-column metric family.

For an expansion T=Tstar+epsilon v+epsilon² w and g=g0+epsilon² p2, the connection row at second order is

    H_TT w + H_Tg p2 = -N(v,v).                          (2)

There are no first-order metric variations in this family, so no missing first-order geometric cross terms alter the right-hand side. Equation(2) is only the connection row; the full original weak metric row also has its own quadratic forcing. The new result identifies a nonzero source component at q. It does **not** determine whether the combined forced system at q is solvable.

## 5. Consequence for the next scientific step

The next ordinary L1/L2 test should examine the **forced spacelike-frequency system**, including normal kernel solvability and the original integrated metric cokernel. B437's rank-nullity supplies homogeneous tangents, not surjectivity onto quadratic forcing. B438's six-dimensional coupling minor likewise does not prove the ten-row forced system surjective.

First type the actual product-source family: the product of two clock-equivariant responses is not known to lie in a finite receiver for the spacelike sum direction. The one-clock ODE reduction cannot simply be reused. Keep the same action, primitive variables and regulator. A useful continuation either solves this forced response in a declared finite family or identifies its actual obstruction. Repeating a linear timelike packet construction will not answer it. Enlarged frequency support, other tangent families and nonlinear solutions remain open; none is killed here. E1 remains unjustified by these local second-order data. U03 remains deferred under the existing readiness condition.

## 6. Verification and limits

[Exact probe](../../tests/program-focus/d2_quadratic_source_probe.py) and [certificate](../../lab/process/d2-quadratic-source-certificates.json) pass21 grouped controls. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-quadratic-source-review.md) includes a separate algebra/probe replay and a proof-transfer review. A JSON integer-key replay defect was corrected before acceptance; it did not change any tensor or rank. No external or Lean certification claimed. Observer/readout premise: auxiliary clock and regulator only, no physical state, positive norm or autonomous observed readout assumed. No matrix/intersection, shrinkage, SOURCE, grade, ledger verdict, cap, bet or priority change. Eight full U01 obligations remain; this is evidence toward L1/L2, not their closure.

Forecast ESTABLISHED, Brier .72, one attempt. Counter442→443, LB287→288; bets unchanged. LC443 due. Active U01/U03 goal remains incomplete.
