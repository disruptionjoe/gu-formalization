---
title: Actual D2 clock modes admit common-collar Gaussian Fourier synthesis
status: exploration
doc_type: structural-result
created: '2026-12-20'
basis_revision: d371f725921e7657c89e0494f76d6edaa26b8756
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Turn actual individual clock modes into an infinite-dimensional local trace-extension class.
actual_delta: ESTABLISHED Gaussian Fourier synthesis, exact trace graph and uniqueness in the declared class; unrestricted L1/L2 and exterior UNDETERMINED.
class_covered: Actual D2 affine-clock invariant imaginary tangent sector on the homogeneous zero-matter small-h branch, fixed nonzero h, local timelike clock locus and fibre-normal rho collar; Gaussian Fourier data in auxiliary base time.
premises:
- explorations/conditional-build/d2-clock-mode-2026-12-20.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/wedge-coupled-sector-2026-11-28.md
source_bridge:
  status: conditional
  reason: Sufficient analytical trace class for local linear tangent solutions, not physical admission or SOURCE identification.
kill_condition: An in-class failure of coefficient-degree, reality or dominated reconstruction invalidates this synthesis theorem only.
---

# Whole time profiles now extend, in the same restricted native sector

**ESTABLISHED:** Gaussian-decaying Fourier profiles synthesize actual local analytic D2 tangent fields on one common fibre-normal neighborhood, retaining the varying coefficients, kernel constraint and other linearized rows. This is an infinite-dimensional trace-extension class, rather than only individual modes or finite sums.

The prescribed trace is a **whole function of auxiliary base time on a fibre-normal face**. It is not data at one base-time instant. **UNDETERMINED:** arbitrary base-Cauchy evolution, the full real-metric coupled domain, physical positivity/admission, nonlinear solutions and E1. The Gaussian weight is sufficient, not proved necessary or native-selected. No U01 atomic obligation closes.

K95 held; K77 unused control. No SOURCE, grade, matrix-cell/intersection, ledger verdict, cap, bet, priority or physical-choice change. No new physical clock, norm, boundary realization or exterior prescription.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. The small descriptor below is a control, not the native symbol or another action.

program_target: LB-CLASS; tier: T2; expected_delta: actual common-collar synthesis; actual_delta: ESTABLISHED in declared class, general domain UNDETERMINED.

```gu-typed-objects
result: Gaussian Fourier trace graph and actual local analytic extension
carrier: full affine-clock invariant imaginary primary-minus connection sector with SO3-invariant values LAYER=ambient CHIRALITY=N/A
pairing: inherited indefinite trace/form pairing; auxiliary Gaussian Fourier norms only for estimates ON=connection-fields
real_structure: real coefficient coordinates in native imaginary-valued frames; Fourier conjugate symmetry
grading: normal kernel/image and coefficient conjugation, not physical frequency or gauge reduction
action_owner: repository-construction -- unchanged D2 own-wedge zero-matter homogeneous small-h branch
target: fibre-normal trace extension MAP-TYPE=intertwiner
```

## 1. Selection and reused native bridge

B426/LB275 follows [actual clock-mode realization](d2-clock-mode-2026-12-20.md). That owner proved exact G0 symmetry reduction, spatial analyticity, a nonnull fibre normal d rho with rho=-y^-1(dt,dt)>0, a nonzero invariant normal image, invertible algebraic kernel row at sufficiently small nonzero h, and actual local solutions for each fixed time eigenvalue. Those facts are reused, not recomputed as new results.

[Preregistration](../../lab/process/d2-clock-synthesis-preregistration-2026-12-20.json) published at `2d990cd5d` before controls: E/R/U=.85/.02/.13. One declared Gaussian Fourier class, at most40 exact grouped controls, no second symmetry sector. The missing delta was a neighborhood and majorant common to infinitely many frequencies. No physical matrix cell is decided by this analytical class. LC427 is next under the unchanged rule.

Fix rho0>0 and one permitted nonzero h. Use the actual analytic kernel/image frames from B425; these frames already include the imaginary scalar in the native carrier. All complexification and conjugation below concern their **real coefficient coordinates**, not an entrywise matrix reality or a new spinor structure.

## 2. Exact frequency degree, with all coefficient terms retained

The actual reduced rows are

    C(rho) q + (D0(rho)+lambda D1(rho)) r = 0,
    A(rho) r_rho + (B0(rho)+lambda B1(rho)) q
                      +(E0(rho)+lambda E1(rho)) r = 0.    (1)

All matrices depend on the fixed h. C and A are invertible on a sufficiently small real collar. Their inverses are independent of lambda: Pi P(dt) Pi=0 removes the kernel-to-kernel time symbol. Orbit transport, moving frames/projectors and background multiplication are included in the displayed matrices, as established in B425.

Consequently

    q = (R0+lambda R1)r,  Rj=-C^-1 Dj,
    r_rho = (F0+lambda F1+lambda² F2)r,                   (2)
    F0=-A^-1(E0-B0 C^-1 D0),
    F1=-A^-1(E1-B1 C^-1 D0-B0 C^-1 D1),
    F2= A^-1 B1 C^-1 D1.

Matrix order matters. This is an exact degree bound, not a mass-only approximation, a diagonalization, or a claim that the quadratic coefficient vanishes. Complexifying lambda to i omega is legitimate because the real linear equations complexify algebraically; reality is restored during synthesis.

Analyticity and invertibility give a complex disk |rho-rho0|<R on which all these coefficient matrices are holomorphic, bounded on a slightly smaller closed disk, and C,A remain invertible. Fix that smaller disk as the working R. For real omega choose a finite M>=1 satisfying

    ||F(rho,i omega)|| <= M(1+omega²),
    ||R0(rho)+i omega R1(rho)|| <= M(1+|omega|).           (3)

Such an M follows from the three bounded F coefficients and two bounded R coefficients, using |omega|<=1+omega². It depends on h, the chart, frames and collar. We have not numerically computed M, R or a valid h interval. No whole-fibre or uniform-h estimate follows.

## 3. The ordered propagator has one frequency majorant

Let U(rho,omega) solve U_rho=F(rho,i omega)U with U(rho0,omega)=I. The Picard/ordered-integral series along the straight complex segment satisfies

    ||U(rho,omega)|| <= exp(M |rho-rho0| (1+omega²)).      (4)

The j-th term is bounded by [M|rho-rho0|(1+omega²)]^j/j!. This proves convergence, holomorphic dependence on rho and the estimate without commuting different coefficient matrices. The naive exponential of the integrated matrix is generally wrong and is explicitly rejected by a control.

For real rho the matrices in(1) are real in the coefficient basis. Hence

    U(rho,-omega)=conjugate(U(rho,omega)),
    R(rho,-i omega)=conjugate(R(rho,i omega)).              (5)

No real-spectrum theorem or positive-frequency choice is used.

## 4. Infinite-dimensional trace data and actual synthesis

For a>0 define the auxiliary space

    X_a = {v0: integral_R exp(2a omega²) |vhat0(omega)|² d omega < infinity}.

Here Fourier transform is in the quotient time coordinate t, with inverse convention (2pi)^-1 integral exp(i omega t). The coefficient functions are constructed on that auxiliary real line and then restricted, together with orbit transport, to a native local chart. This does not claim a global native spacetime domain.

Given r0 in X_a, set

    rhat(rho,omega)=U(rho,omega) rhat0(omega),
    qhat(rho,omega)=(R0+i omega R1) rhat(rho,omega).         (6)

Choose 0<a'<a and 0<delta<R with a'+M delta<a. Equation(4) gives, throughout |rho-rho0|<=delta,

    ||r(rho)||_(X_a') <= exp(M delta) ||r0||_(X_a).        (7)

The strict Gaussian margin absorbs the polynomial factor in q and every fixed time derivative. It also absorbs exp(b|omega|) for every finite b, so inverse Fourier integrals converge absolutely and locally uniformly for complex t. Cauchy estimates on a slightly larger rho disk inside the available margin control all rho derivatives. Therefore (6) gives jointly analytic coefficient fields; every derivative required by the original rows passes through the Fourier integral. No derivative of C^-1 or moving frame is suppressed.

Explicitly the synthesized coefficients solve

    q=R0 r+R1 partial_t r,
    partial_rho r=F0 r+F1 partial_t r+F2 partial_t² r.     (8)

They reconstruct(1) identically. Analytic G0 transport gives actual local Y fields. The full residual vanishes by the owned equivariant reduction, and the remaining metric/real-connection/matter linear rows vanish by the exact imaginary-sector decoupling; the dependent epsilon row follows by the Noether identity. These are actual **linearized interior** solutions, not approximations or nonlinear fields.

For native-real fields require rhat0(-omega)=conjugate(rhat0(omega)). Equation(5) preserves this. The nonzero invariant normal image from B425 and any nonzero compactly supported conjugate-symmetric Fourier profile supply nonzero solutions. Such profiles form an infinite-dimensional family and belong to every X_a. More general Gaussian data give the stated radius-loss class.

Within this Fourier class the value traces are exactly

    r0 in X_a,     q0=R0(rho0)r0+R1(rho0)partial_t r0,    (9)

transported along the G0 orbit. q0 belongs to every smaller-weight X_b, b<a; identical endpoint weights are not silently asserted. The trace relation is necessary by the kernel row and sufficient by(6). Uniqueness holds among solutions with Fourier transforms satisfying these equations and local differentiability in a smaller-weight space: project first to |omega|<=N. Multiplication by F is then bounded on the finite-band L2 space, so the ordinary integral-equation uniqueness estimate applies there. Letting N tend to infinity proves equality of the Fourier fields. This does not classify all analytic local native germs outside that Fourier class.

Compact-frequency data are a useful corollary. For a fixed bandwidth they extend across any smaller collar inside the chosen coefficient disk, with a bound depending on the bandwidth. For unbounded Gaussian data, the decreasing weight in(7) is the declared cost. Neither statement supplies a physical conserved norm.

## 5. What this does and does not change

This upgrades single modes to whole time profiles on one actual varying-coefficient neighborhood. The initial object is a history profile on rho=rho0, not a pair of data at t=t0. It does not solve the base-time autonomy question. Square-integrability in the auxiliary whole time line also does not prove that real-exponential modes from B425 are unphysical or absent; they simply are not in this chosen Fourier class.

The Gaussian condition is sufficient. We have neither established that native solutions require it nor optimized the frequency bound. The heat-type control below demonstrates radius loss in an auxiliary descriptor, not native ill-posedness or the necessity of this weight for D2. No new physical state, observer, boundary realization or admission rule is adopted.

L1 now has an infinite-dimensional restricted actual trace family, but arbitrary base-normal traces and the real-metric coupled sector remain unresolved. General L1/L2 stay UNDETERMINED; the eight-obligation count is unchanged. E1 is unspent: a local clock-norm collar is not the finite-coupling exterior radial bound. No scientific matrix status moves.

After LC427 precedence, the next native question should compare this actual trace family with an owned current or boundary obligation, or extend its controlled domain. Do not repeat Fourier synthesis as if it supplied physical positivity. Full real-metric coupling and global boundary admission remain separate.

## 6. Verification and accounting

[Probe](../../tests/program-focus/d2_clock_synthesis_probe.py), [certificate](../../lab/process/d2-clock-synthesis-certificates.json):22 exact grouped controls. They check ordered frequency-degree expansion, coefficientwise Fourier reality, a noncommuting propagator whose cubic coefficient differs from exp(integral F), and an exact variable-coefficient Gaussian descriptor with width a+log((1+rho)/2)>0. Frozen inverse, omitted inverse derivative and inconsistent trace controls fail as intended. The first probe run needed simplification of two symbolically identical rational expressions; this was an assertion-normalization fix, not a changed criterion or model.

Native applicability and the general synthesis estimate are the invariant proof above and its cited owners, not an assembled native lower matrix. [T2 specialist review](../../lab/process/hostile-reviews/2026-12-20-d2-clock-synthesis-review.md) and process gates accompany deterministic replay. No Lean or external-expert certification is claimed.

Outcome ESTABLISHED in the declared class; forecast Brier .0398. Counter426→427, LB275→276. Both active bets9/24; LC427 is due next under the existing selection rule. No cap, SOURCE, grade, ledger verdict, scientific matrix-cell/intersection or priority change.
