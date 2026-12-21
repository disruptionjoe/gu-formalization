---
title: The fixed smoothed cutoff Hamiltonians converge to their uncutoff form realization
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: ce05d5cf4f98412f3db6399e75909e32bc714516
program_target: BET-JOINT-WITNESS
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Resolve cutoff-to-limit operator convergence for the already fixed smoothed interaction.
actual_delta: ESTABLISHED quantitative bounded-vector semigroup/resolvent convergence, norm-resolvent convergence by separate compactness, unitary and vacuum spectral convergence; native joint realization UNDETERMINED.
class_covered: Existing LC455 strict-cone scalar Fock comparator on normalized Haar T2, fixed inverse-square-root spatial smoothing in quartic only, all occupation sectors.
premises:
- explorations/conditional-build/lc-smoothed-witness-2026-12-21.md
- explorations/conditional-build/lc-full-cutoff-2026-12-19.md
- explorations/conditional-build/lc-spectral-escape-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same supplied nonlocal scalar comparator, not native K95 action, solution domain, current or boundary law.
kill_condition: No original-bet or native kill; current and endpoint obligations remain separate.
---

# Removing the cutoff gives the same Hamiltonian and convergent dynamics

**ESTABLISHED, SPECULATIVE comparator:** the fixed LC455 cutoff Hamiltonians H_M converge to its uncutoff form-sum Hamiltonian H in norm-resolvent sense. Imaginary-time evolution has a quantitative error on bounded Gaussian vectors; real-time unitary evolution converges strongly on every vector, uniformly over compact time intervals. Vacuum spectral probabilities and their second moments converge. All these Hamiltonians have compact resolvent, and each ordered eigenvalue converges with multiplicity.

The operator-norm conclusion uses a separate compactness argument, not an unjustified strengthening of the bounded-vector rate. No quantitative operator-norm or real-time rate is asserted. **UNDETERMINED:** the fixed model's full field-current/endpoint realization, original-bet completion and every native K95 transfer. The unmodified interaction's spectral-escape exclusion stands.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `CONVENTIONAL_COMPARATOR`; SPECULATIVE lane C. K95 held, K77 unused control. Zero new ansatz or guessed action variants; cumulative Joint Witness variants remain6. No native adoption, SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap or priority change. No lane-B absorption.

```gu-typed-objects
result: cutoff-to-limit dynamics for the fixed smoothed scalar comparator
carrier: full strict-cone bosonic Fock space, Gaussian realization LAYER=toy CHIRALITY=N/A
pairing: inherited positive Fock Hilbert form ON=all-occupation-sectors
real_structure: real Gaussian oscillator coordinates with Fourier conjugation
grading: momentum cutoff only, not an occupation or physical gauge truncation
action_owner: comparator -- unchanged LC455 nonlocal quartic
target: cutoff form realizations to their uncutoff Hamiltonian MAP-TYPE=limit
```

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: operator convergence; actual_delta: ESTABLISHED for the fixed comparator only.

## 1. Fixed model, selection and inherited bounds

LC459 is due. Joint Witness and Positive Merge both have11 runs remaining. The fixed-model convergence question is ready from [LC455](lc-smoothed-witness-2026-12-21.md), so it wins this readiness tie; no slot or native priority is changed. The Merge invariant-admission/current bridge remains separate. Targeted reuse of the smoothed, full-cutoff and spectral-escape owners found this operator-limit question explicitly open.

[Preregistration](../../lab/process/lc-smoothed-limit-preregistration-2026-12-21.json) published at `04f00b9a4`: E/R/U=.85/.01/.14, readiness-informed, one attempt, cap50 grouped controls. Outcome ESTABLISHED; Brier .0422. No coefficient, smoothing or state choice is changed.

Keep Lambda={(k,l): |k|>=1, |l|<|k|}, omega_n=sqrt(k²-l²), K=dGamma(omega), the fixed multiplier w_n=(1+k²+l²)^(-1/2) in the interaction field, and V_M=(1/4)integral :phi_M^4: with each cutoff's own smoothed covariance. The same Gaussian probability space (Q,gamma) realizes the full Fock space. The inherited proof gives

    V_M -> V in L2(gamma),
    ||V_M-V||_2 <= sqrt(12288/M),
    V_M,V >= -96,   ||V_M||_2,||V||_2 <= sqrt(6144).       (1)

H_M and H are the self-adjoint operators associated with the already-owned closed form sums K+V_M and K+V. The common lower bound96 is only a proof shift. The actual Hamiltonians are not shifted or renormalized anew. The Gaussian vacuum Omega=1 lies in every operator domain, with H_M Omega=V_M and H Omega=V.

## 2. Identify the same Gaussian process and the same form operators

Use the inherited real oscillator coordinates X_a of variance1/2. For each mode frequency omega_a take an independent stationary Ornstein--Uhlenbeck process

    dX_a=-omega_a X_a dt+sqrt(omega_a) dB_a,
    E[X_a(s)X_b(t)]=delta_ab exp(-omega_a|s-t|)/2.         (2)

The countable product process lives in R^N with its product sigma algebra/topology; no ell2-valued path is asserted. On a finite Hermite cylinder, its Markov generator is sum_a omega_a[(1/2)partial_a²-X_a partial_a]. Hermite degree n_a has eigenvalue -sum_a omega_a n_a. Those cylinders are dense, so its Mehler semigroup P_t is exactly e^(-tK), not a changed free evolution. P_t preserves gamma and contracts L2.

For any one of U=V_M or V set W=U+96>=0. First use bounded W_L=min(W,L). The Markov property identifies the time-ordered moments in

    E_x[exp(-integral_0^t W_L(X_s) ds) psi(X_t)]

with the bounded-perturbation Dyson expansion for e^(-t(K+W_L)). Absolute convergence follows from boundedness of W_L. This works for bounded measurable potentials; no pathwise Riemann-sum continuity assumption is needed.

Now increase L. The forms k+W_L increase to the closed dense form k+W with domain D(K^(1/2)) intersect D(W^(1/2)). Apply the monotone closed-form theorem to this **potential-height truncation**, not to the momentum sequence M. LITERATURE: B. Simon, [A canonical decomposition for quadratic forms, Theorem3.1](https://www.tu-chemnitz.de/mathematik/analysis/kalmes/DAAD_Tunesien_2014_Simon.pdf), with the owned dense limiting form as upper bound. It identifies the strong-resolvent limit with the already specified form operator.

Stationarity and U in L1(gamma) imply E integral_0^t |U(X_s)| ds=t||U||_1<infinity. Thus the time integral is finite almost surely under stationary law, and Gaussian-null changes to U do not affect it. Monotone/dominated convergence of the bounded weights, first for bounded psi, identifies the limiting semigroup:

    T_U(t)psi(x)=E_x[exp(-integral_0^t U(X_s) ds)psi(X_t)]
               =e^(-tH_U)psi(x).                        (3)

The equality holds gamma-almost everywhere; bounded-vector density and ||T_U(t)||<=e^(96t) extend it to all L2. This proves the needed common realization without claiming a polynomial operator core.

## 3. Quantitative semigroup and resolvent convergence

Let A_M=integral_0^t V_M(X_s)ds and A=integral_0^t V(X_s)ds. Both are at least -96t. The scalar mean-value estimate gives

    |exp(-A_M)-exp(-A)|<=e^(96t)|A_M-A|.

For bounded psi, conditional expectation, the Markov property and (3) imply

    |(T_M(t)-T(t))psi|
      <= e^(96t)||psi||_infinity integral_0^t P_s|V_M-V| ds.

Minkowski and L2 contraction yield

    ||(T_M(t)-T(t))psi||_2
      <= t e^(96t)||psi||_infinity sqrt(12288/M).         (4)

This is an L-infinity-to-L2 or bounded-vector estimate, not an L2 operator-norm estimate. Bounded functions are dense in L2(gamma); the uniform semigroup bound extends strong convergence to every vector, uniformly for t in each compact nonnegative interval.

For real z>96, the spectral Laplace formula and (4) give

    ||[(H_M+z)^-1-(H+z)^-1]psi||_2
      <= sqrt(12288)||psi||_infinity /
            [(z-96)^2 sqrt(M)].                          (5)

The integral used is integral_0^infinity t exp(-(z-96)t)dt=(z-96)^-2. Density and the common resolvent bound extend strong convergence to every L2 vector. The strictly positive distance z-96 matters; no limit at the lower spectral bound is inferred.

A useful control against overclaiming: multiplication potentials U_M=1_(0,M^-2) on L2([0,1]), K=0, converge to0 in L2 and satisfy a common lower bound, while their resolvent difference has L2 operator norm 1/[z(z+1)] for every M. Thus (1)--(5) alone do not imply norm-resolvent convergence.

## 4. The additional compactness that does give norm-resolvent convergence here

The present free K has a feature absent from that control. Strict-cone frequencies satisfy

    omega_(k,l)^2=k²-l² >=2|k|-1 >=1.

Only finitely many modes have omega<=E, and every occupation state of total energy<=E has particle number<=floor(E). There are therefore finitely many such occupation states. Thus K has compact resolvent and `P_Lambda=1_[0,Lambda](K)` has finite rank. Including the omitted cone boundary would introduce infinitely many zero-frequency modes and defeat this argument; the owned strict admission is load-bearing.

The original forms obey H_M,H >=K-96. Let R_M=(H_M+z)^-1, z>96, and similarly R. For every psi,

    ||K^(1/2)R_M psi||²
       <= <R_M psi,(H_M+96)R_M psi>
       <= ||psi||²/[4(z-96)],                            (6)

because max_(E>=-96)(E+96)/(E+z)^2=1/[4(z-96)]. The same bound holds for R. Consequently

    ||(I-P_Lambda)R_M||, ||(I-P_Lambda)R||
       <=1/[2sqrt(Lambda(z-96))].                        (7)

Self-adjointness gives the corresponding right tails. For D_M=R_M-R,

    ||D_M|| <= ||P_Lambda D_M P_Lambda||
                +2/sqrt(Lambda(z-96)).                  (8)

At fixed Lambda the first term tends to zero by strong convergence on a finite-dimensional space. Then let Lambda tend to infinity. This proves **norm-resolvent convergence**. Equation(7) also approximates every R_M and R in norm by finite-rank operators, so they are compact.

The ordered positive eigenvalues of these compact resolvents converge, with multiplicity, by the compact self-adjoint variational principle. Inverting them gives convergence of each ordered Hamiltonian eigenvalue. In particular a ground-state eigenvalue exists for H and for every H_M, lies in [-96,0] by the vacuum trial expectation, and the cutoff ground energies converge. No uniqueness, numerical gap, physical mass gap or infinite-volume limit is claimed. The finite-rank argument supplies no numerical norm-convergence rate; Hermite eigenvectors are unbounded Gaussian functions, so the bounded-vector rate(5) cannot simply be applied uniformly to that eigenbasis.

## 5. Real-time dynamics and vacuum spectral probabilities

Strong-resolvent convergence of densely defined self-adjoint operators gives strong convergence of bounded continuous functional calculus; see Simon's same paper, Theorem4.2. In particular

    exp(-it H_M)psi -> exp(-it H)psi                      (9)

for every fixed t and every psi. The convergence is uniform over compact real-time intervals: approximate psi by a compact spectral cutoff, control the uniformly small spectral tails using strong functional calculus, and use uniform continuity of exp(-itE) on a compact (t,E) rectangle plus a finite time mesh. This is qualitative; no real-time rate is obtained from(4) by substituting imaginary t.

The vacuum spectral probabilities mu_M therefore converge weakly to mu_H. Their second moments require a separate argument, since E² is unbounded. From the inherited operator-domain identity and (1), H_M Omega=V_M -> V=H Omega in L2, so second moments converge as well. Neither weak convergence alone nor Omega in D(H²) is used.

There is a sharper error here. If F_M is the sigma algebra of cutoff oscillator coordinates, Gaussian independence and Wick ordering give

    E[:(phi_M+tail)^4:_(C_M+C_tail) | F_M]
      = :phi_M^4:_(C_M).

Spatial integration and L2 passage to the limit yield E[V|F_M]=V_M. Orthogonal conditional projection then gives

    integral E² dmu_H - integral E² dmu_M
      =||V||²-||V_M||²=||V-V_M||²<=12288/M.              (10)

The increasing second moments do not make the potentials pointwise monotone. Both means remain0. No conclusion about higher moments or convergence of all operator domains is claimed.

## 6. What remains for the bet and the native program

The cutoff-limit seam of this fixed modified model is now closed. The next Joint Witness discriminator is its actual field-current and differentiable endpoint law on the same construction, including the supplied nonlocal force P S[(Sq)^3]. A Hilbert norm conserved by unitary dynamics is not automatically that field current or boundary realization. No further smoothing variant or repetition of covariance/domain existence is warranted by this result.

Native U01 is untouched: the scalar cone, interaction, Fock representation and Gaussian process are supplied comparator data, not derived from D2. B460 resumes the native time-dependent coupled existence question after B458. Eight full U01 obligations remain; U03 deferred and E1 unspent/not ready.

[Probe](../../tests/program-focus/lc_smoothed_limit_probe.py), [certificate](../../lab/process/lc-smoothed-limit-certificates.json) and [independent review](../../lab/process/hostile-reviews/2026-12-21-lc-smoothed-limit-review.md) distinguish finite exact checks from the process/form and infinite-mode proofs. No Lean or numerical infinite-mode simulation is claimed.

Counter459->460; Joint13->14/24 (10 remaining), Merge13/24 (11 remaining), LB300 unchanged. Zero new variants; cumulative Joint variants6. No original-bet completion or kill, scientific matrix movement or priority change.
