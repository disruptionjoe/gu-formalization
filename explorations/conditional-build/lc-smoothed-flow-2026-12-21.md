---
title: The fixed smoothed interaction has global classical energy-space flow and a determined endpoint correction
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 00a5d5018fde1272e4b9797ef807244602374c55
program_target: BET-JOINT-WITNESS
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Resolve the fixed smoothed interaction's classical domain, current and endpoint obligations.
actual_delta: ESTABLISHED global classical energy-space flow, conserved weak symplectic form and endpoint correction; interacting quantum field-current and native transfer UNDETERMINED.
class_covered: LC455 strict-cone real scalar on normalized Haar T2, unchanged inverse-square-root smoothing, covariance C and Wick potential, energy space D(Omega) times L2.
premises:
- explorations/conditional-build/lc-smoothed-witness-2026-12-21.md
- explorations/conditional-build/lc-smoothed-limit-2026-12-21.md
- explorations/conditional-build/lc-interaction-domain-2026-12-14.md
source_bridge:
  status: conditional
  reason: Supplied scalar comparator, not native K95 action, canonical domain or boundary realization.
kill_condition: No native or original-bet kill; quantum field-current/domain bridge remains open.
---

# The fixed smoothing closes a classical global-domain gap

**ESTABLISHED, SPECULATIVE comparator:** the unchanged LC455 smoothed Wick interaction has a global classical flow on its full free-energy space, C1 in initial data and strongly continuous in time. It preserves a bounded-below energy and the integrated linearized symplectic current. The actual flow graph has a determined endpoint correction. This strengthens the unsmoothed comparator's local higher-Sobolev flow; it is not another proof of the already-owned quantum Hamiltonian limit.

**UNDETERMINED:** the interacting quantum field-current/endpoint operator identities and every native K95 transfer. A positive Fock representation and a classical symplectic current do not establish those identities. The original bet remains active.

> GU-COMPARATOR-ROUTING — scope before inference. This conventional scalar comparator binds only its supplied action and admission domain. It is not evidence for or against Weinstein's source-native mechanism without a typed bridge. Read [source-native routing](../../lab/methods/source-native-comparator-routing.md) before reuse.

Classification: `CONVENTIONAL_COMPARATOR`. K95 held; K77 unused control. No new action variant, physical choice, SOURCE, grade, matrix cell/intersection, ledger, cap or priority change; no lane-B absorption.

```gu-typed-objects
result: global classical flow and endpoint law of the fixed smoothed Wick interaction
carrier: real strict-cone energy space on T2 LAYER=toy CHIRALITY=N/A
pairing: L2 duality and weak canonical symplectic form ON=full-admitted-classical-field
real_structure: real Fourier fields with conjugate coefficients
grading: strict frequency-cone restriction, no gauge or particle grading
action_owner: comparator -- unchanged LC455 Wick-polynomial interaction
target: actual classical flow and solution-trace graph MAP-TYPE=evolution
```

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: classical domain/current/endpoint bridge; actual_delta: ESTABLISHED in the fixed comparator.

## 1. Selection, reuse and fixed data

LC467 is due. Both active bets are14/24; Joint wins the readiness tie because LC455/459 explicitly leave this fixed interaction's current/endpoint realization open. The older [interaction owner](lc-interaction-domain-2026-12-14.md) proves local higher-Sobolev flow for the **unsmoothed** projected quartic, not this global energy-space result. No corpus-wide novelty claim. [Preregistration](../../lab/process/lc-smoothed-flow-preregistration-2026-12-21.json) was published at `7e5967ea8` before new controls: E/R/U=.85/.01/.14, one attempt, at most40 grouped controls.

On normalized Haar T2 let P select Lambda={(k,l): |k|>=1, |l|<|k|}. Set H=P L2_real, Omega_n=sqrt(k²-l²)>=1, S=(1-Delta)^(-1/2), and

    X=D(Omega) x H,   ||(q,p)||_X²=||Omega q||²+||p||²,
    phi=Sq,   U(q)=integral (phi^4-6C phi²+3C²)/4,
    C=the unchanged LC455 smoothed free covariance, 0<C<=8.

The ordinary classical function U is the same Wick polynomial used to define the multiplication potential in the Gaussian quantum representation. Calling it classical does not identify classical initial data with Gaussian sample fields: these are different domains, not a proved classical/quantum dynamics equivalence. LC455 section5 separately described the bare classical quartic integral(Sq)^4/4. The present equation is explicitly the c-number version of its fixed quantum Wick polynomial, including -3C(Sq)^2/2; it is not that bare classical equation. No covariance or finite subtraction is retuned.

## 2. The smoothing supplies the missing energy-space estimate

S maps L2 isometrically to H1 with the inhomogeneous Fourier norms. Sobolev embedding on the two-dimensional compact torus gives H1 into L6; write ||Sq||_6<=a||q||_2. For an explicit bound, Fourier Holder gives ||S qhat||_(ell^(6/5)) <= ||qhat||_2 (sum_n <n>^-3)^(1/3); Fourier synthesis (Hausdorff--Young) bounds the L6 norm by that sequence norm. The sum is finite: each max-norm shell has8r points and <n>^-3<=r^-3, so it is at most1+8 sum_(r>=1)r^-2<=17. Thus one may take a=17^(1/3). Also ||S||_2<=1. These are full-space estimates; P is used only as an L2 orthogonal contraction, so no unproved Lp cone-projector bound enters.

The restricted variational force and its derivative are

    F(q)=P S[(Sq)^3-3C Sq],
    DF(q)v=P S[(3(Sq)^2-3C)Sv].                         (1)

In particular

    ||F(q)||_2 <= a³||q||_2³+3C||q||_2,
    ||F(q)-F(r)||_2
       <= [a³(||q||_2²+||q||_2||r||_2+||r||_2²)+3C]||q-r||_2.

Holder uses L6 times L6 times L6 into L2. Thus F:H->H is a smooth cubic map, with bounded derivative on bounded sets. U is smooth on H, hence X, and for admitted a,b

    <a,DF(q)b>=integral (3phi²-3C)(Sa)(Sb)
              =<DF(q)a,b>.                              (2)

The extra S on the force is essential. Neither P(phi³-3Cphi) nor the unprojected S force is the prescribed equation.

## 3. Actual global flow, not a truncation extrapolation

The equation is

    q_t=p,   p_t=-Omega²q-F(q).                          (3)

The free wave group is strongly continuous and isometric on X, with generator domain D(Omega²) x D(Omega). The nonlinear vector (0,-F(q)) is locally Lipschitz and C1 on X by(1) and Omega>=1. The Duhamel contraction therefore gives a unique local mild flow, C1 in initial data, and the X-norm blow-up alternative.

The conserved energy is

    E(q,p)= (||p||²+||Omega q||²)/2+U(q).

Complete the square pointwise:

    U(q)= (1/4)integral (phi²-3C)²-(3/2)C²,
    E(q,p)+b >= ||(q,p)||_X²/2,   b=(3/2)C²<=96.         (4)

For strong solutions the chain rule and(1) give dE/dt=0. One explicit extension to all energy data uses symmetric finite Fourier projections P_M commuting with P,Omega,S, the projected equation with force P_M F(q_M), and **the fixed C**, not C_M. Finite-dimensional energy is exactly conserved. Local Lipschitz bounds on bounded X balls and strong convergence P_M->I give convergence in C([-T,T],X) on every compact interval of the limiting solution's lifespan, by the Duhamel estimate and Gronwall. U is continuous in L2, so energy conservation passes to the limit. These classical Galerkin approximations are not being identified with LC459's covariance-specific quantum cutoff operators.

Equation(4) now bounds the X norm for all times of existence by sqrt(2(E(q0,p0)+b)); the local continuation time depends only on that bound. The blow-up alternative gives existence for every real time. The global flow Phi_t is C1 in initial data, strongly continuous in time, invertible with inverse Phi_-t, and continuous on every bounded time interval. This does not assert uniform high-Sobolev bounds or infinite-volume existence.

The conserved E need not be positive. The shifted reference E+b is nonnegative and coercive; b is an energy-origin constant, not a new term in the dynamics or an adopted quantum-state rule.

## 4. Conserved integrated current and the nonlocal flux cost

On X the continuous weak symplectic form is

    omega((v,pi),(w,rho))=<v,rho>-<pi,w>.

It is nondegenerate: testing rho and pi on dense admitted domains forces v=pi=0. Linearized solutions obey v_t=pi, pi_t=-Omega²v-DF(q)v. On strong fields,

    d/dt omega((v,pi),(w,rho))=0

by self-adjointness of Omega² and(2). Differentiating the Galerkin Duhamel equations and using bounded DF on the conserved-energy ball gives convergence of first variations for each fixed initial tangent vector on bounded time intervals; operator-norm convergence of P_M is neither used nor claimed. This extends conservation to all tangent vectors in X. Thus Phi_t is a weak symplectomorphism. Its graph has maximal-isotropic tangent graph in -omega plus omega: orthogonality to all (v,D Phi_t v), invertibility and weak nondegeneracy force the same graph relation. This is a classical solution-trace statement.

For spatially smooth solutions the familiar density and flux instead satisfy

    e=(p²+q_x²-q_z²)/2+(phi^4-6Cphi²+3C²)/4,
    j=(-p q_x,+p q_z),
    partial_t e+div j=R,
    R=(phi³-3Cphi)Sp-p P S(phi³-3Cphi).                 (5)

Its integral vanishes because S and P are self-adjoint and Pp=p. R is not generally pointwise zero. For q=cos x and p=cos(3x), its Fourier coefficients at +/-2 and +/-4 are 3(sqrt(5)-5)(1-8C)/320, nonzero because the first covariance shell already gives C>=1/2. A declared nonlocal completion on the torus is

    j_corr=-grad Delta^-1 R,                            (6)

where Delta^-1 is the inverse on zero-mean functions. Then div j_corr=-R. This choice is not unique (divergence-free currents may be added), and e is not pointwise positive. No local-current identity is restored for free. For the weakest X data, q_x and q_z separately need not lie in L2; only the global spectral energy and integrated symplectic current are claimed there. Equations(5)-(6) are smooth-class identities, not a new regularity theorem.

## 5. The endpoint primitive is determined, with the Wick terms retained

Keep the inherited symmetric canonical one-form

    theta=(<p,dq>-<q,dp>)/2,  dtheta=-omega.

Write U=U4+U2+U0 with U4=integral phi^4/4, U2=-(3C/2)integral phi², U0=3C²/4. On strong data Euler homogeneity gives

    theta(X_E)-E=(1/2)<q,F(q)>-U=U4-U0,
    Lie_XE theta=d(U4-U0),
    Phi_t^*theta-theta=d G_t,
    G_t(z)=integral_0^t [U4(q(s;z))-U0] ds.             (7)

The quadratic Wick term cancels in this endpoint defect, but remains in the dynamics. Replacing the integrand by the full U would be wrong. The scalar U0 affects G_t but not dG_t. All terms in G_t and their first variations are continuous on bounded X sets; convergence of trajectories and each fixed first variation extends(7) to the full energy flow.

On the actual flow graph the endpoint potential difference equals dG_t. Subtracting this **determined on-shell primitive** cancels its variation. This is not a new arbitrary boundary datum, not a proof that every pair of prescribed endpoints can be joined, and not an operator-domain assertion for the quantum theory.

It is nontrivial: for q=cos x, p=0, phi=cos x/sqrt2, U4=3/128. Under the radial variation delta q=q, dU4=3/32. Consequently dG_t is nonzero for sufficiently small positive t at these data. Conservation of omega alone does not preserve theta; this exact countercontrol prevents that conflation.

## 6. Consequences and remaining bridge

The fixed comparator now has a global classical admitted domain, a conserved integrated symplectic current, and its solution-graph endpoint correction. Independently, LC459 supplies a self-adjoint quantum Hamiltonian with convergent cutoff dynamics on the supplied positive Fock space. **These two facts do not yet prove the quantum fields obey(3), or that the classical current and endpoint law have compatible quantum operator domains.** That is the remaining joint-witness discriminator; no original bet completion is claimed.

The native lesson is a proof requirement: energy estimates must control the same norm in which the nonlinear force is locally Lipschitz. Here the supplied S makes that possible. D2 has no proved equivalent estimate, so nothing transfers to U01. B468 returns to actual coupled L1/L2. Eight obligations remain; U03 follow-ups deferred, E1 unspent/not ready.

## Verification and accounting

[Exact probe](../../tests/program-focus/lc_smoothed_flow_probe.py), [certificate](../../lab/process/lc-smoothed-flow-certificates.json), [T2 review](../../lab/process/hostile-reviews/2026-12-21-lc-smoothed-flow-review.md). All28 exact controls passed and independent T2 review accepted the clarified result. The global existence and energy-domain limit are analytic arguments above; finite algebra checks do not certify the PDE theorem by sampling. No Lean or external certification claimed.

Outcome ESTABLISHED; Brier .0422. Counter467->468; Joint14->15/24, Merge14/24, LB306 unchanged. No guessed action added; cumulative Joint variants remain6. No scientific matrix cell, ledger, SOURCE, grade, cap or priority change.
