---
title: Spatially varying native coupled packets on one unchanged regulator
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: a35841e8d3415dee2150070aa13d906275680b65
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Extend actual coupled histories to an open four-dimensional frequency region with genuine spatial dependence.
actual_delta: ESTABLISHED spatially varying real coupled packets on fixed regulator; full L1/L2 UNDETERMINED.
class_covered: Native D2 zero-matter real small-h branch, transported finite response families, one fixed local fibre ball, small timelike direction cone and sufficient Fourier decay.
premises:
- explorations/conditional-build/d2-clock-mode-2026-12-20.md
- explorations/conditional-build/d2-clock-source-2026-12-21.md
- explorations/conditional-build/d2-clock-feedback-2026-12-21.md
- explorations/conditional-build/d2-clock-profiles-2026-12-21.md
source_bridge:
  status: conditional
  reason: Actual native regulated linearized construction only; no physical domain, nonlinear or SOURCE identification.
kill_condition: Failure of native transport, common domain or fixed-regulator metric compatibility defeats this construction only.
---

# The coupled fields need not be spatially homogeneous

**ESTABLISHED:** the same native D2 linearized system admits actual real analytic metric-and-connection packets with genuine spatial dependence on one fixed local product regulator. Their base Fourier momenta fill an open timelike region rather than a single temporal line. At least six independent metric-profile channels and two curvature-profile channels survive in suitable spectral regions.

The spectral region is restricted, the input amplitudes satisfy a sufficient decay condition, and the connection fields remain in transported finite response families. This is not arbitrary spatial/tangential Cauchy data, an unrestricted domain, nonlinear realization, physical degrees of freedom, or E1 control. K95 held; K77 unused control. Eight full U01 obligations remain open; U03 deferred and E1 unspent.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. Native covariance is reused at the pointwise connection equation only. Integrated metric compatibility is imposed afresh on the unchanged regulator.

program_target: LB-CLASS; tier: T2; expected_delta: actual spatially varying coupled packets; actual_delta: ESTABLISHED actual spatial packet family.

```gu-typed-objects
result: real coupled spatial packet realization on one fixed regulated domain
carrier: basic metric perturbations and real primary-minus connection fields LAYER=ambient CHIRALITY=N/A
pairing: original D2 weak Hessian with all fibre-face content ON=basic-metric-and-connection-tests
real_structure: native real coefficient sector; opposite-frequency conjugation
grading: transported tensor labels and normal kernel/image, not physical modes
action_owner: repository-construction -- unchanged D2 homogeneous zero-matter branch
target: actual coupled linearized packet family MAP-TYPE=kernel
```

## 1. Selection and reuse

B441 follows [B440](d2-clock-profiles-2026-12-21.md), which solved both coupled tangent rows for whole-time profiles independent of the three base spatial coordinates. A mere boost of one such solution would not prove compatibility on the same regulator. The new test enlarges the parameterized pointwise connection responses, recomputes their actual metric moments on fixed V, and superposes compatible responses over three direction parameters as well as temporal frequency.

[Preregistration](../../lab/process/d2-clock-spatial-preregistration-2026-12-21.json) published at521b070ce before execution: E/R/U=.75/.04/.21, verification-informed by the owners and independent readiness review. One direction-family construction, cap45 grouped controls. Targeted reuse inspected B425/B436/B438/B440 and the atlas. U03 still lacks evaluated common residual dictionary/closure; no newly ready comparison is supplied and it cannot displace this ready L1/L2 step.

## 2. Native transport with a declared convention

Use eta=diag(-1,1,1,1), fixed permitted small positive h, the real homogeneous stationary Tstar(h), zero matter and independent bars. [B425 §2](d2-clock-mode-2026-12-20.md) and the own-wedge owner establish actual affine invariance of this stationary field, not merely covariance of a family of backgrounds.

For real beta in a small ball around0, |beta|<1, put gamma=(1-|beta|²)^(-1/2), n_beta=dt+beta.dx. Choose the symmetric proper Lorentz matrix

    A_beta = [[gamma, gamma beta^T],
              [gamma beta, I+gamma² beta beta^T/(gamma+1)]]. (1)

It is analytic at beta0, satisfies A^T eta A=eta, det A=1, and dt A=gamma n_beta. Use the owner's affine map Phi_A:(x,y)->(Ax,A^-T y A^-1). Pull a reference field back along Phi_A with the corresponding native frame/spin transport; its original factor exp(mu t) becomes exp(mu gamma(t+beta.x)). Taking mu=lambda/gamma therefore gives phase exp(lambda(t+beta.x)). Basic metric amplitudes transform by the invertible tensor map p_ref->A^T p_ref A, so all ten original metric coordinates remain available.

A local analytic spin lift exists near A=I and is fixed by continuity; no global spin choice is introduced. Proper Lorentz transport preserves eta, the native real structure, the background and h. The full pointwise connection equation, including all lower terms and metric forcing, therefore transports. All relevant direction/tensor transformations depend analytically on beta and are independent of lambda apart from the explicit eigenvalue substitution and metric-source polynomial powers.

For the old normal coordinate rho=-y^-1(dt,dt), its pullback is

    rho o Phi_A = -y^-1(dt A,dt A)
                = gamma²[-y^-1(n_beta,n_beta)].          (2)

The normal foliation changes with beta. We do not pretend that all initial normal faces coincide.

## 3. A common chart while the regulator stays fixed

Start with a sufficiently small B438 ball V at which Q(lambda0,0) has rank6. Choose it with a strict analytic buffer: its closure, the required normal integration paths and a slightly larger complex neighborhood lie inside the reference solution chart. Shrink the beta neighborhood until every Phi_A image of this buffered set lies in that chart. This is possible by continuity and compactness, as A0=I. Invertibility of the original normal/kernel blocks and the parameterized solution formula is then uniform on a smaller compact complex beta neighborhood.

The fixed pointwise response map comprises the transported ten particular metric responses and six homogeneous responses. They solve the connection row for phase exp(lambda n_beta.x). B440's homogeneous degree-two entire bounds survive mu=lambda/gamma because 1/gamma is bounded holomorphic on this parameter neighborhood. Polynomial degree-four forcing, frame derivatives and transported label factors affect polynomial prefactors and constants only. For all required finite derivatives,

    ||response(lambda,beta)|| <= C(1+|lambda|)^m
                                  exp(B(1+|lambda|²))    (3)

uniformly on the chosen common chart and compact beta set.

**V itself is never rotated.** Define the metric moment matrix on V from the original weak Hessian, performing base integration by parts only. Time and spatial integration by parts now produce -lambda(n_beta)_a, rather than time factors alone. Retain H_gg second-chain terms and all fibre-face content. The metric row is

    exp(lambda n_beta.x) M(lambda,beta)(p,a),
    M=[R Q]: C16->C10.                                  (4)

This is not inferred from a transformed integrated equation. The integrand estimates(3) on compact V prove that M is holomorphic in beta, entire in lambda, real-type, and has a uniform polynomial-times-Gaussian bound. No moving-domain Jacobian or moving-face variation is used.

## 4. Compatible amplitudes in the direction family

Let r be the maximal analytic rank of M on a connected complex parameter product. Since rank Q(lambda0,0)=6, 6<=r<=10. A nonzero maximal minor cannot vanish on a real parameter open set. Hence choose a real witness (lambda*,beta*) arbitrarily within the initial Q-rank neighborhood with rank M=r and rank Q=6. Choose r pivot columns including the six Q columns and r rows giving minor B and Delta=det B. Shrink to a compact real beta box K with nonempty interior around beta* such that Delta(lambda*,beta)!=0 for every beta in K, and retain a complex neighborhood of K.

For each of the k=16-r free columns j, all metric columns, use the B440 adjugate construction

    Z_j=Delta e_j-sum_pivot (adj(B)b_j)_i e_i.           (5)

The selected rows vanish identically. On Delta!=0 maximal rank makes every other row vanish. Holomorphic continuation gives MZ=0 throughout the connected parameter domain. No denominator or pole prescription is present. Wherever Delta!=0, Z has rank k>=6 and its metric block Z_p is injective, since Q has rank6.

Exceptional sets in several parameters are **not** claimed discrete. For each fixed real beta in K, Delta(lambda,beta) is a nonzero entire function because Delta(lambda*,beta)!=0. Its zeros on lambda=i xi are therefore discrete. Fubini's theorem gives a measure-zero exceptional set in the real (xi,beta) integration region. This explicit slice argument suffices; no several-variable zero-set classification is needed.

## 5. Four-dimensional packets and reality

Combine(3) and(5) into the complete phase-stripped metric-and-connection multiplier W(lambda,beta). In the inherited base-independent frames it depends on y,lambda,beta, not on base x; its metric block is exactly Z_p(lambda,beta). All base dependence is in the explicit phase. For finite constants C,m,B_total, uniform in beta in K and the buffered geometry, it obeys

    ||W(i xi,beta)|| <= C(1+|xi|)^m
                                  exp(B_total(1+xi²)).  (6)

Take a k-component integrable profile f(xi,beta), supported in beta in K, with

    integral_K integral_R exp(a xi²)||f(xi,beta)|| dxi dbeta < infinity,
    a>B_total.                                         (7)

Integrate exp(i xi(t+beta.x)) W(i xi,beta)f over dxi dbeta, with any one fixed Fourier normalization. Gaussian margin and compact beta support absorb every base derivative and complex-base factor; common complex charts supply fibre derivative bounds. The result is jointly analytic on the native local chart. Its connection equation vanishes by the pointwise response construction and its metric equation by MZ=0, including the original compact-fibre integral. Matter rows vanish at zero matter and epsilon is the owned dependent row. Thus these are actual solutions of all declared coupled linearized rows.

For real fields require f(-xi,beta)=conj f(xi,beta). Beta does **not** reverse: the opposite Fourier momentum is obtained by reversing xi alone. Native reality and the real-type multipliers then give real metric and connection coefficients.

The base Fourier map is

    (xi,beta)->k=(xi,xi beta),   |Jacobian|=|xi|³.        (8)

It is injective away from xi=0 and maps an open direction box and nonzero frequency interval to an open four-dimensional timelike region. Its Fourier density is Wf/|xi|³ there. This does not create a new integrability condition at zero: the integral of its absolute norm against dk equals the original integral of |Wf| against dxi dbeta, which is finite. The xi=0 set has zero measure and contributes no atom for ordinary L1 profiles.

Consequently four-dimensional Fourier uniqueness and injectivity of Z_p almost everywhere give k>=6 independent metric-profile channels. If a synthesized profile vanishes on an open base chart, analytic continuation on the auxiliary real base extends that zero and Fourier uniqueness applies. This is independence of the auxiliary whole-profile parameterization restricted to the native chart, not a claimed global native spacetime theorem.

Nonzero such ordinary integrable spectral profiles have genuine spatial dependence: a spatially constant field has Fourier support on the time axis, a measure-zero subset of four-momentum space, whereas the present nonzero metric Fourier density is absolutely continuous. One can additionally choose smooth compactly supported spectral profiles away from xi=0; their base coefficient fields are Schwartz on the auxiliary base and then restricted to the local native chart. No compact spatial support or physical localization rule follows.

## 6. Curvature channels and remaining gap

At any nonzero timelike n_beta the linearized Riemann symbol on symmetric four-tensors has kernel exactly the four-dimensional pure-coordinate space p=n_beta tensor v+v tensor n_beta. To verify, apply the inverse boost, followed by a nonzero scalar normalization, to carry n_beta to dt. In that frame the only independent curvature amplitudes are R_0i0j proportional to lambda² p_ij; kernel is p_ij=0, dimension4, precisely dt symtensor v. Tensor transport preserves the statement. This is linearized base curvature, not a native gauge-admission assertion.

Since the compatible metric subspace has dimension k>=6, its curvature image has dimension at least2 at every nonexceptional nonzero imaginary frequency. Choose two fixed generator columns and a fixed curvature two-minor nonzero at one real spectral point. Such a point exists by the rank statement. By continuity it remains nonzero on a smaller compact real spectral box and its xi-reflection. Arbitrary conjugate-symmetric profiles on those boxes give two independent infinite-dimensional curvature channels. No physical graviton count is inferred.

[Exact probe](../../tests/program-focus/d2_clock_spatial_probe.py) and [certificate](../../lab/process/d2-clock-spatial-certificates.json) pass31 grouped controls. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-clock-spatial-review.md) accepts the scoped analytic proof and independently replays all31 controls. No external or Lean certification is claimed. Native coefficients of M, r, the selected minor and Gaussian constants are not numerically evaluated; the controls certify transport/synthesis algebra and the proof uses the inherited full native reductions.

This enlarges the homogeneous clock family to a genuine open base-frequency region. It still does not supply arbitrary fibre-tangential dependence, all base frequencies, an initial-value theorem or nonlinear integration. Those are the next substantive discriminators. Eight full U01 obligations stay open; E1 unspent, U03 deferred. No SOURCE, scientific matrix/intersection, ledger verdict, grade, cap, bet, priority or physical choice changes.

Forecast ESTABLISHED, Brier .1082, one attempt. Counter441→442, LB286→287, bets unchanged. B442 ordinary then LC443; active U01/U03 goal incomplete.
