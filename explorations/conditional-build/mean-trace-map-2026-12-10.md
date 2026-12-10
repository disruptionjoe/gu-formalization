---
title: Complete consistent traces control the initial growing mean source
status: exploration
doc_type: structural-result
created: '2026-12-10'
program_target: LB-CLASS descriptor-to-state requirements
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Derive the finite-time mean-feedback map and distinguish automatic cancellation from preparation-dependent cancellation.
actual_delta: ESTABLISHED affine finite-time transfer and nonautomatic preparation dependence; the frozen bank cancels both initial growing-source jets with rank4 in60 equations. Full-time cancellation and physical stability remain UNDETERMINED.
class_covered: Frozen K95 low-Phi printed kappa12 equation; fixed-time epsilon expansion through order4; original signed p/m cubic traces and a declared sixteen-real-parameter source-generated bank. Initial mean-source jets, not long-time stability.
premises:
- lab/process/mean-trace-map-preregistration.json
- explorations/conditional-build/consistent-trace-2026-12-09.md
- explorations/conditional-build/mean-residual-2026-12-09.md
- explorations/conditional-build/error-trace-2026-12-09.md
source_bridge:
  status: conditional
  reason: Printed coefficient equation is not the own-wedge Euler equation or a supplied SOURCE physical state, current and boundary realization.
kill_condition: A failing exact descriptor or affine cancellation identity invalidates that statement; finite-bank failure would not exclude all preparations.
---

# Mean feedback with the compulsory cubic correction retained

program_target: LB-CLASS

tier: T2

expected_delta: compute the preparation dependence omitted by the frozen residual response.

actual_delta: ESTABLISHED affine finite-time transfer and nonautomatic preparation dependence; the frozen bank cancels both initial growing-source jets with rank4 in60 equations. Full-time cancellation and physical stability remain UNDETERMINED.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Basis `d91aafb725432fc4c32fbfb9ea2491e2bccb9da6`; criteria and forecast published in `c09e69147` before computation. Regular321, next LC323. The registered E/R/U=.65/.10/.25 concerns the affine diagnostic, not physical stability or GU's truth.

```gu-typed-objects
result: affine consistent-trace transfer to the order4 growing mean source
carrier: K95 printed E229376 at fixed original spatial Fourier labels and mean LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: exact coefficient coordinates and finite linear maps only; no positive physical pairing ON=coefficient_histories
real_structure: conjugate opposite Fourier coefficients, not an established physical u(H) reality law
grading: epsilon order and Fourier label; temporal growing-block index is not a particle grade
action_owner: source-print -- frozen low-Phi printed equation at kappa12, not own-wedge Euler or completed E1920 fermion operator
target: complete consistent cubic trace to finite-time quartic mean response MAP-TYPE=homomorphism
```

## 1. Geometry-versus-physics routing is load-bearing

Joe requested [GEOMETER-VS-PHYSICS-OBJECTS](../../GEOMETER-VS-PHYSICS-OBJECTS.md) before this run; it was read before selecting the operative construction. T09 distinguishes the printed equation from the action Euler and norm-square residual. The [source reinspection](../../lab/sources/gu-eddy-augmented-torsion-euler-functor-source-reinspection-2026-08-05.md) explicitly keeps that distinction. We compute the former only. T10–T12 prevent a finite descriptor/free-coordinate decomposition from becoming a global PDE domain or gauge quotient. T15–T17 prevent coefficient growth, a cancellation witness or a finite jet from becoming a physical instability, state law or conserved energy.

Thus this is native feedback **within the held printed equation**. It is not the coupled action backreaction required by Packet D, and supplies no SOURCE K77-to-K95 transfer. No state, norm, boundary or preparation is adopted.

## 2. Fixed physical time: which terms belong at order four

Write the owned equation and approximation as

    L A + H(A,A)=0,  L=12+P(d),  H(X,Y)=Phi(X wedge Y),
    B(X,Y)=H(X,Y)+H(Y,X),
    A_app=epsilon U(epsilon t)+epsilon^2 V(epsilon t).

The exact owned residual is epsilon^3 R3(epsilon t)+epsilon^4 R4(epsilon t), with fast Fourier phases retained. Expand the error at **fixed physical time**,

    e=epsilon^3 e3(t)+epsilon^4 e4(t)+... .

Then

    L e3 = -R3(0),
    L e4 = -t R3prime(0)-R4(0)-B(U(0),e3(t)).          (1)

These are formal fixed-time coefficient identities. Identifying e3,e4 with derivatives of an actual nonlinear family requires a common-domain, sufficiently epsilon-differentiable realization, not established here.

The slow derivative of e3 is not added again in (1): any epsilon dependence of that correction belongs to e4 in this single-time Taylor expansion. Only the four labels opposite the occupied U(0) contribute to the mean of B(U(0),e3). Other cubic labels are not declared zero; they simply cannot pair to this mean at this order. Free cubic mean data can itself grow at order3 and is not removed by this calculation.

## 3. Complete descriptor, not an arbitrary initial error

At an original label k, let omega_k be its temporal frequency, S_k the spatial symbol, A_k=12+S_k, and f_k=R3,k(0). The actual cubic equation is

    T e3,kprime + A_k e3,k = -exp(i omega_k t) f_k.

Use the resolvent at infinity

    (A_k+zT)^-1 = z C1,k + C0,k + z^-1 D0,k + O(z^-2).

The [consistent-trace owner](consistent-trace-2026-12-09.md) gives J_k=C0,k A_k, Pi_k=I-J_k and

    h_alg,k=-(C0,k+i omega_k C1,k)f_k,
    e3,k(0)=h_alg,k+eta_k,  eta_k in im Pi_k.             (2)

The finite dimension of im Pi_k is 114660 complex per label. It is not a gauge-space count.

Set e3,k=exp(i omega_k t)(h_alg,k+v_k). On im Pi_k,

    v_kprime=G_k v_k+b_k,
    G_k=-D0,k A_k-i omega_k I,  b_k=-D0,k f_k,
    v_k(t)=exp(G_k t)eta_k+integral_0^t exp(G_k(t-s))b_k ds. (3)

This gives an affine response for every consistent trace on the constant finite-dimensional descriptor. The probe checks both constant resolvent identities, forcing consistency, and the complete native equation on every declared direction. A separate nilpotent-plus-finite descriptor verifies the derivative-forcing signs.

### Computing D0 without a dense inverse

Let p(x)=product_a (x+4a)/(4a) for the owned nonzero squared-symbol factors. Expand the zero projector

    p((zT+S)^2/(z^2+r^2))=Z0+z^-1 Z1+z^-2 Z2+...,
    r^2=sum_spatial s_j k_j^2.

Noncommutative Horner evaluation uses input coefficients T^2, TS+ST, S^2-r^2T^2. The inverse on this zero sector is (12-P)/144. The nonzero-sector leading inverse is the Drazin inverse T^D. Therefore

    D0=Z1/12-(TZ2+SZ1)/144+T^D,
    T^D=sum_a T Pi_a/(-4a),                             (4)

where Pi_a is the squared-T spectral projector. No inversion of a 229376-square dense matrix or numerical cutoff is used.

## 4. Finite-time mean map and its two initial source jets

For a=-1,...,-12, let mathcalG_a project to T eigenvalue -2sqrt(-a), with rate lambda_a=6/sqrt(-a). Define

    F_a(t;eta)=mathcalG_a[t R31+R40+
      sum_k B(U_-k,h_alg,k+v_k(t))].                     (5)

The phases cancel in this mean contraction. With free order4 growing mean trace xi_a, the exact coefficient response is

    e4,a(t)=exp(lambda_a t)xi_a + (lambda_a/12)
      integral_0^t exp(lambda_a(t-s))F_a(s;eta) ds.        (6)

Equation(6) is the finite-time affine map, not an evaluated infinite-time preparation integral. It retains every free eta and xi; consistency alone selects neither. A terminal condition could solve for xi, but would be additional preparation, not a derived selection rule.

The computation evaluates

    F_a(0)=mathcalG_a[R40+sum_k B(U_-k,h_alg,k+eta_k)],
    F_aprime(0)=mathcalG_a[R31+sum_k B(U_-k,G_k eta_k+b_k)]. (7)

The old frozen coefficient mathcalG_a(R31+lambda_a R40) omitted cubic feedback. Even F_aprime(0)+lambda_a F_a(0) is only an initial acceleration contribution in (6). Once F_a(t) has its own exponential response, this expression is **not** its long-time exponential amplitude.

## 5. Frozen source-generated bank and exact result

The preregistered seeds at k=p,m are U_k, f_k, T f_k, S_k f_k. For each w take Pi_k w and i Pi_k w, with the opposite label the coefficient conjugate. There are 16 real coordinates before dependence. These are an existing input and zeroth/first source-symbol jets, not vectors fitted to a known cancellation. No seed is added after the result.

All 12 growing blocks and every coefficient of both quantities in (7) are stacked. The resulting affine system is M c+q=0. The [certificate](../../lab/process/mean-trace-map-certificates.json) records the entire matrix, constant, row labels and exact witness.

| Test | Three-state outcome | Exact scope |
|---|---|---|
| Finite-time affine transfer (2)–(6) | ESTABLISHED | Constant finite descriptor and fixed-time coefficient hierarchy |
| Automatic cancellation from consistency alone | RULED OUT in the stated class | A free-bank column changes F_-12(0), coefficient (form mask2, blade mask2), by -25344/13 |
| Simultaneous cancellation of both initial source jets | ESTABLISHED | 60 nontrivial stacked coordinate equations, 16 real parameters, rank M=rank[M q]=4 |
| Cancellation for all t | UNDETERMINED | Higher source derivatives/output-nulling not computed |
| Physical preparation, stability or action backreaction | UNDETERMINED | No common physical state/domain/current or nonlinear error bound supplied |

The solution set in the **parameter bank** is an affine 12-dimensional family. This is not a count of distinct histories: the map from 16 bank coordinates into traces may have dependencies. Four nonzero coordinates suffice for the certificate's row-reduction witness; the remaining twelve coordinates are set to zero only to print one solution. No coordinate is a physical choice adopted by the repo.

The displayed exact witness has large algebraic coefficients. No smallness, naturalness, bounded-condition-number or useful finite-epsilon regime is inferred from algebraic feasibility. It is a diagnostic that the initial two-jet obstruction is adjustable, not a preferred preparation. The arithmetic check reduces algebraically equal radicals before comparing to zero; the initial unreduced-expression equality check failed, and the corrected exact symbolic check and replay are recorded.

Only blocks a=-1 and a=-12 contribute nonzero rows in this bank; all 12 were checked. The source map's nonzero rank proves preparation dependence even without selecting the witness.

## 6. Limits and the next discriminating test

Canceling two source jets is weaker than canceling the complete time-dependent source, and much weaker than keeping the nonlinear error uniformly small. Conversely, an affine-bank incompatibility would bind only these 16 declared coordinates. The full consistent-trace space and free mean trace are larger.

The next informative test is finite-dimensional output-nulling on the **same** descriptor and frozen bank: use (3) to test whether F_a(t) vanishes identically, with the whole bank fixed in advance. Cayley–Hamilton/Krylov closure can turn that into exact finite linear conditions. If it fails, identify the first unavoidable source derivative; if it passes, still test the free mean trace and nonlinear remainder separately. No new bar, positive norm or fitted state is needed for that distinction.

## Verification and accounting

450 exact assertions pass on generation and replay; [internal T2 review](../../lab/process/hostile-reviews/mean-trace-map-2026-12-10.md) accepts at scope. These include repeated projector checks, not 450 independent scientific findings. Forecast ESTABLISHED, Brier 0.195, registered attempt 1 for this diagnostic. Regular321->322; LB196->197; all bets22/24 unchanged; LC next323. No ledger, pillar, SOURCE, priority or choice change. No physical preparation is adopted.

Native validation: focus, conditional-delta, kill-target, frontmatter, routing, public-path hygiene, roadmap links, new-note links and whitespace passed. The typed-carrier audit still reports the same four pre-existing defects at the basis; this run introduces none. Protected science, old forecasts/reuse entries, packet and bet budgets were compared against the basis.
