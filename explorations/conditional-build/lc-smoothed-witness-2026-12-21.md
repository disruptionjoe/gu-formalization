---
title: One fixed nonlocal interaction supplies an uncutoff scalar Hamiltonian
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 89a3b0ea64e124681e4e87dcc9f9d620eab1ce33
program_target: BET-JOINT-WITNESS
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Test a changed interaction premise behind the unchanged-model spectral escape.
actual_delta: ESTABLISHED closed semibounded uncutoff form, vacuum operator domain and tight cutoff vacuum measures for the fixed smoothed interaction; joint native realization UNDETERMINED.
class_covered: Supplied strict-cone scalar Fock space on normalized Haar T2, unchanged free generator, fixed multiplier (1+k²+l²)^(-1/2) in each quartic field factor, all occupation sectors.
premises:
- explorations/conditional-build/lc-full-cutoff-2026-12-19.md
- explorations/conditional-build/lc-spectral-escape-2026-12-21.md
- explorations/conditional-build/lc-interaction-domain-2026-12-14.md
source_bridge:
  status: conditional
  reason: One changed scalar comparator interaction; no native action, state, current or boundary bridge.
kill_condition: No original bet kill or native exclusion; this is a fixed modified interaction test.
---

# A Hamiltonian exists after a declared nonlocal change to the interaction

**ESTABLISHED, SPECULATIVE comparator:** replacing the quartic field by one fixed spatially smoothed field gives a densely defined closed semibounded form on the unchanged full Fock space. Its associated self-adjoint Hamiltonian has the vacuum in its operator domain. The corresponding finite-cutoff vacuum spectral probabilities are uniformly tight.

This changes the interaction, not the validity of [LC447's spectral escape](lc-spectral-escape-2026-12-21.md) for the original model. **UNDETERMINED:** strong-resolvent convergence of the new cutoff sequence, its complete current/endpoint realization, original-bet completion and all native K95 transfer. Tightness of one vector's spectral probabilities is not operator convergence. The original free field remains distributional; only the interaction field is smoothed.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `CONVENTIONAL_COMPARATOR`; SPECULATIVE lane C. K95 held, K77 unused control. One new comparator interaction ansatz; no native physical choice, SOURCE, grade, scientific matrix cell, ledger verdict, cap or priority change. No lane-B absorption.

```gu-typed-objects
result: uncutoff semibounded Hamiltonian for fixed smoothed interaction
carrier: entire supplied scalar bosonic Fock space over strict-cone modes LAYER=toy CHIRALITY=N/A
pairing: inherited positive Fock Hilbert form ON=Fock-sector-sum
real_structure: real scalar Gaussian coordinates with Fourier conjugation symmetry
grading: all particle-number sectors, no occupation truncation
action_owner: comparator -- one modified nonlocal quartic interaction
target: closed form and vacuum spectral probability MAP-TYPE=projection
```

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: changed-premise existence control; actual_delta: ESTABLISHED in the declared comparator only.

## 1. Fixed minimal pair and reuse

LC455 is due. Joint Witness has12 runs left versus Merge11. The unchanged interaction's full-cutoff form and same-Fock spectral escape are already owned. Repeating that sequence cannot supply a self-adjoint limit. This test changes exactly one specified interaction datum, retaining free frequencies, cone, Fock space, vacuum and quartic coefficient. Targeted reading/search of the LC field, interaction, Wick, full-cutoff and spectral-escape owners found no prior result for this fixed smoothing; no exhaustive novelty claim.

[Preregistration](../../lab/process/lc-smoothed-witness-preregistration-2026-12-21.json) published at `073be040a`: E/R/U=.85/.02/.13, readiness-informed including independent domain review, one attempt, one new ansatz, cap40 grouped controls. No smoothing-exponent scan or coefficient fitting.

On normalized Haar T2 let Lambda={(k,l): |k|>=1, |l|<|k|}, omega_n=sqrt(k²-l²), K=dGamma(omega), and set

    w_n=(1+k²+l²)^(-1/2),  S=(1-Delta_T2)^(-1/2),
    phi_M(x)=sum_(n in Lambda_M) w_n
        (a_n exp(in.x)+a_n† exp(-in.x))/sqrt(2omega_n),
    V_M=(1/4) integral :phi_M(x)^4: dx.                    (1)

Wick ordering uses each cutoff's own smoothed covariance C_M. The limit uses C, not the divergent unsmoothed covariance. This is the field Sq in the interaction, not a smoothing of K or a new representation. Its length convention is fixed by the already supplied unit torus, not a native physical scale.

## 2. Finite variance and a quantified limit

Use the countable real Gaussian coordinate realization of the supplied free Fock space, extending the real cosine/sine oscillator realization in [full-cutoff](lc-full-cutoff-2026-12-19.md). The equal-time fields are real multiplication variables. Their spatially constant variances are

    C_M=sum_(k=1)^M sum_(|l|<k) 1/[(1+k²+l²)sqrt(k²-l²)].

The prior shell bound sum_l 1/sqrt(k²-l²)<=4 gives

    C_M <=4 sum_(k=1)^M 1/(1+k²),
    0<C=lim C_M<=8,    0<=C-C_M<=4/M.                    (2)

Here sum k^-2<=2 and sum_(k>M) k^-2<=1/M follow by integral comparison. These bounds are deliberately loose. The covariance finite limit follows analytically for all modes, not from finite samples.

For N>=M the same-point Gaussian cross covariance is C_M. Wick orthogonality therefore gives

    ||:phi_N(x)^4:-:phi_M(x)^4:||_L2(Gaussian)^2
        =24(C_N^4-C_M^4).

Minkowski for normalized spatial integration implies

    ||V_N-V_M||_2² <=(3/2)(C_N^4-C_M^4),
    ||V_M||_2² <=(3/2)C_M^4<=6144.                       (3)

Thus V_M converges in L2 to a real fourth-chaos random variable V, with zero Gaussian mean. In particular ||V-V_M||_2²<=12288/M. Equivalently define phi as the L2(Gaussian times T2) limit of phi_M; Gaussian moment bounds give convergence in every fixed finite Lp, so V=(1/4)integral (phi^4-6C phi²+3C²). This does not claim spatial smoothness or pointwise normalization of the unsmoothed q.

## 3. Closed uncutoff form and actual vacuum domain

At every cutoff the square completion is exact:

    V_M=(1/4)integral (phi_M²-3C_M)² -(3/2)C_M².

Choose an almost-everywhere convergent subsequence from the L2 limit in(3). Since C_M->C, it follows that

    V>=-b,  b=(3/2)C²<=96,  W=V+b>=0.                    (4)

No new constant is added to the Hamiltonian: b is a proof shift and is subtracted back. V need not be positive.

Define on the unchanged full Fock space

    Q=D(K^(1/2)) intersect D(W^(1/2)),
    h[psi]=||K^(1/2)psi||²+||W^(1/2)psi||²-b||psi||².     (5)

Finite-mode Gaussian polynomials are dense in Fock space and belong to D(K^(1/2)). They lie in L4, and W lies in L2; Holder gives integral W|psi|²<infinity. Thus Q is dense. The sum of the two nonnegative forms is closed: a Cauchy sequence for their joint graph norm converges in Hilbert norm, and both closed square-root operators have the required limits on that same vector. Subtracting b preserves closedness and semiboundedness. The same closed-form representation theorem used by the finite-cutoff owner supplies a unique self-adjoint operator **associated with this specified form**, H>=-b. No claim of uniqueness among every conceivable realization or of an operator core is needed.

The Gaussian vacuum Omega is the constant1. K Omega=0, W Omega in L2, and for every form test psi,

    h(psi,Omega)=<psi,V Omega>.

Hence Omega belongs to D(H), H Omega=V Omega, and <Omega,H Omega>=0. This is operator-domain membership, stronger than just belonging to Q. No assertion Omega in D(H²) follows or is required. The same arguments hold at every finite cutoff on all occupation sectors.

The interaction is nonzero: the all-lowest-mode fourth-chaos coefficient equals its M=1 value for every larger M and in the limit. With normalized real oscillator coordinates X,Y and s=X²+Y², w_(1,0)=1/sqrt2 gives

    V_1=(3/32)s²-(3/8)s+3/16,
    ||V_1 Omega||²=9/256>0.                              (6)

Projection of V Omega onto that lowest-mode fourth chaos is V_1 Omega, so ||V Omega||²>=9/256. This does not estimate a mass gap or ground state.

## 4. Spectral tightness and what it does not imply

For the actual self-adjoint cutoff Hamiltonian H_M associated with K+V_M, (3) gives

    integral E² dmu_M(E)=||H_M Omega||²=||V_M||²<=6144.

Therefore mu_M({|E|>R})<=6144/R² uniformly in M. These fixed-vacuum spectral probabilities are tight; the positive escaping fraction from LC447 is absent for this changed model. The constructed H has the same bound on its vacuum measure. This is not a proof that the cutoff measures converge to that measure or that H_M converges to H in strong resolvent sense. Such convergence needs a form/domain comparison, not just one vector's moments.

Self-adjointness supplies unitary time evolution on the supplied Hilbert space and conservation of its norm; spectral energy expectations are conserved on their domains. It does not by itself supply the local field current or differentiable endpoint boundary law demanded by the original joint-witness question.

## 5. Price of the construction and next discriminator

The classical interaction is integral (Sq)^4/4. On the admitted cone its variational force is P S[(Sq)^3], because S is self-adjoint and commutes with the cone projector P. It is not P(q³), nor (Sq)³. The fixed inverse-square-root multiplier is nonlocal in space. This changes the nonlinear equations. No old local-current identity or endpoint primitive transfers automatically.

The result shows a sufficient altered-interaction route to a Hamiltonian in the same Fock space. It proves neither that this smoothing is necessary/optimal nor that native dynamics supplies it. The unmodified interaction's exclusions stand. No additional action variant is selected after the result.

Next Joint Witness work must test the actual cutoff-to-limit form/domain convergence or the current/endpoint law of this fixed interaction. Do not repeat variance or finite-cutoff domain checks. A full joint realization still needs those objects on the same construction; native transfer needs a separate lane-B bridge.

## 6. Verification and postflight

The [probe](../../tests/program-focus/lc_smoothed_witness_probe.py) and [certificate](../../lab/process/lc-smoothed-witness-certificates.json) check exact Wick moment identities, lowest-mode normalization, finite shell inequalities, constants and wrong-reading controls. Infinite sums, dense form domain and tightness are the analytic proofs above, not extrapolation from those controls. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-lc-smoothed-witness-review.md) checks that bridge. No Lean certification is claimed.

Outcome ESTABLISHED; Brier .0398. Counter455->456, Joint12->13/24 (11 remaining), Merge13/24 unchanged, LB297 unchanged. Cumulative guessed comparator variants5->6, with exactly one this run. No original-bet kill or completion. Eight full U01 obligations remain; U03 deferred, E1 unspent/not ready. **B456 resumes native L1/L2**, using the new rank-ten correction map toward common-domain frequency control or an actual nonlinear coupled existence theorem.
