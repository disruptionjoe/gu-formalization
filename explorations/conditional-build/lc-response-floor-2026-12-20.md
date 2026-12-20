---
title: A uniform floor for the actual full excitation response
status: exploration
doc_type: structural-result
created: '2026-12-20'
basis_revision: 5be37b1183320e26ba075132d7953b25b4766c3b
program_target: BET-JOINT-WITNESS
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Bound actual all-channel excitation response uniformly away from zero.
actual_delta: ESTABLISHED explicit positive cutoff-uniform lower estimate; interacting limit UNDETERMINED.
class_covered: Existing SPECULATIVE scalar strict-cone Wick quartic on normalized Haar T2, full occupation-space form Hamiltonian at each finite momentum cutoff M>=1.
premises:
- explorations/conditional-build/lc-full-cutoff-2026-12-19.md
- explorations/conditional-build/lc-wick-form-2026-12-16.md
source_bridge:
  status: conditional
  reason: Supplied scalar Fock comparator, not native K95 action or physical domain.
kill_condition: Exact in-class failure of the response estimate; any kill needs Tier1. No original bet kill tested.
---

# The full excitation response has a uniform positive floor

**ESTABLISHED in the declared scalar comparator:** for the actual full excitation block A_M, source g_M and every integer M>=1,

    B_M = ||(A_M-i)^(-1)g_M||² >= beta = 1/16208678.

This retains every occupation channel. The small, unoptimized bound says that the excitation response cannot vanish as the momentum cutoff grows. It gives no cutoff-uniform upper bound, convergence or interacting-limit existence. Those remain **UNDETERMINED**, as does all native transfer.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE lane C. K95 held; K77 unused control. No adopted action variant, counterterm, physical state, norm, boundary rule, SOURCE/ledger/matrix verdict, cap or priority change. No lane-B absorption.

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: cutoff-uniform full-response estimate; actual_delta: ESTABLISHED within declared class.

```gu-typed-objects
result: explicit all-cutoff lower estimate for the full excitation resolvent response
carrier: supplied scalar bosonic Fock space, all active occupation channels plus free inactive modes LAYER=toy CHIRALITY=N/A
pairing: inherited positive free Fock Hilbert form ON=Fock-sector-sum
real_structure: real Gaussian oscillator coordinates for the active scalar field
grading: particle number, not truncated
action_owner: comparator -- unchanged projected scalar Wick quartic
target: full excitation block resolvent MAP-TYPE=projection
```

## 1. Selection, reuse and forecast

LC427 is due; both bets have15 runs remaining. Joint Witness is selected because its owned full-cutoff domain supplies a ready response estimate. Positive Merge still lacks a same-action on-shell domain/readout bridge. No unfinished Tier1 was identified on these chains. This run does not displace the queued ordinary native L1/L2 work.

[Full-cutoff](lc-full-cutoff-2026-12-19.md) already owns the full selfadjoint finite-cutoff Hamiltonian and Schur formula. [Wick-form](lc-wick-form-2026-12-16.md) already owns the interior-box source growth; [four-particle](lc-four-particle-2026-12-18.md) owns the exact source normalization. Those facts are reused. The new step is a dimension-independent fourth-chaos product estimate combined with an actual interacting-block variational estimate. No replacement of A_M by its free or number-preserving compression occurs.

[Preregistration](../../lab/process/lc-response-floor-preregistration-2026-12-20.json) published at aadb9a8c2 before exact execution: E/R/U=.80/.03/.17, verification-informed from the owned source formula and preliminary Gaussian-chaos proof sketch. This is not an infinite-limit forecast. Fixed test vector g_M; cap40 grouped controls; no new guessed action variant.

## 2. Owned operators and a domain detail

Use exactly the full-cutoff owner: Lambda_M={(k,l):1<=|k|<=M, |l|<|k|}, omega_n=sqrt(k²-l²), K=dGamma(omega), V_M=(1/4)integral :q_M(x)^4: dx, H_M the closed-form realization of K+V_M. Omega is the vacuum, Q=1-|Omega><Omega|, g_M=V_M Omega=H_M Omega, and A_M the selfadjoint excitation block in

    H_M = [[0,g_M*],[g_M,A_M]].

All normalization and domain choices are inherited, not adjustable here. Inner products are conjugate-linear in the first slot.

In addition to the owned vacuum domain statement, g_M belongs to D(H_M), hence to D(A_M) as an excitation vector. Indeed it is an active polynomial times the Gaussian, with inactive vacuum. Thus g_M is in D(K), V_M g_M is square-integrable, and g_M is in the form domain. Polarizing the closed form against any form-domain test vector gives its Hilbert pairing with K g_M+V_M g_M. This is precisely the operator-domain criterion for the associated form. Therefore

    A_M g_M = Q(K g_M+V_M g_M).

The displayed equality uses the actual full block; no operator-core assertion is needed.

## 3. Reused source estimates, made uniform for all M

Put s_M=||g_M||². The owned ordered source formula is

    s_M=(3/32) sum_(n1+...+n4=0; nj in Lambda_M) 1/(omega1 omega2 omega3 omega4).

All terms are positive. Hence s_M is nondecreasing and s_M>=s_1=9/16. The owned interior box chooses n1,n2,n3 independently with 2N<=k<=3N-1 and 0<=l<=N-1, and n4=-n1-n2-n3. Its N^6 terms lie in Lambda_(9N), with product omega<=243N^4. Thus s_(9N)>=N²/2592.

For M>=9, N=floor(M/9)>=M/18, so s_M>=M²/839808>=M²/10^6. For1<=M<=8, 9/16>=M²/10^6. Consequently

    s_M >= max(9/16, M²/10^6).                         (1)

This is a convenient weakening of an already-owned source estimate, not a new divergence theorem.

## 4. The fourth-chaos estimate includes all interaction channels

In the active real Gaussian representation, V_M is a real homogeneous Wick chaos of degree4. Its ordinary polynomial contains lower powers, but its Gaussian-chaos degree is exactly4. Write V_M=I_4(f), with f a real symmetric tensor and the convention E[I_n(f)^2]=n!||f||². Then s_M=4!||f||².

Expanding the Gaussian generating identity

    exp(t.X-||t||²/2) exp(u.X-||u||²/2)
      = exp(t.u) exp((t+u).X-||t+u||²/2)

and comparing fourth derivatives in t and u gives the Wick product formula

    I_4(f)^2 = sum_(r=0)^4 r! binom(4,r)^2
                       I_(8-2r)(Sym(f tensor_r f)).

Here tensor_r contracts r indices with the positive Gaussian covariance, and Sym is orthogonal symmetrization. Cauchy-Schwarz on contracted indices gives ||f tensor_r f||<=||f||²; orthogonal symmetrization cannot increase the norm. Different chaos degrees are orthogonal. It follows that

    ||V_M g_M||² = E[V_M^4]
      <= sum_(r=0)^4 (r! binom(4,r)^2)^2 (8-2r)! ||f||^4
       = 368064 ||f||^4 = 639 s_M².

Thus ||V_M g_M||<26s_M. This constant is independent of the number of active modes. All degrees0,2,4,6,8 produced by V_M g_M are included. The one-variable Hermite polynomial H4 saturates639; it is an algebraic normalization control, not a new physical model.

The pure four-particle source has free energy at most4M, so ||K g_M||<=4M sqrt(s_M). Using (1), sqrt(s_M)>=M/1000. Projection is contractive, hence

    ||A_M g_M|| <=4M sqrt(s_M)+sqrt(639)s_M
                <=4026 s_M.                            (2)

No positivity of A_M is used.

## 5. Variational estimate for the actual full resolvent

Set v=(A_M-i)^(-1)g_M. Selfadjointness and the domain statement in section2 give

    s_M = <g_M,(A_M-i)v> = <(A_M+i)g_M,v>.

Cauchy-Schwarz and ||(A_M+i)g_M||²=||A_Mg_M||²+s_M imply

    B_M >= s_M²/(||A_M g_M||²+s_M)
        >= 1/(4026²+1/s_M)
        >= 1/(4026²+16/9)
        >= 1/(4026²+2) = beta.                          (3)

This is the claimed actual all-channel lower estimate. In particular the inherited Schur estimate also yields

    ||(H_M-i)^(-1)Omega||² <=1/(1+B_M)<=1/(1+beta).

That is a quantitative consequence on the specified vacuum response, not a verdict on the original joint-witness criterion. A lower floor alone does not distinguish a finite nonzero response from divergence, and does not control the real part of the Schur self-energy.

## 6. Controls, acceptance and continuation

[Exact probe](../../tests/program-focus/lc_response_floor_probe.py) and [certificate](../../lab/process/lc-response-floor-certificates.json):19 grouped checks. They cover the Wick coefficients and fourth moment, orthogonality, rank-one contraction saturation, source constants, finite Hermitian resolvent inequalities and a planted nonselfadjoint failure of the adjoint norm identity. Finite matrices check the algebra only; the full-operator conclusion uses sections2–5.

Independent T2 review: [record](../../lab/process/hostile-reviews/2026-12-20-lc-response-floor-review.md). Acceptance requires that review and native gates; no external review is a resolution route.

**Remaining:** cutoff-uniform upper control and/or a convergent resolvent comparison for the actual A_M on a declared domain, including real self-energy control where needed. This bound supplies one side only. No repeat of finite-channel compressions or new vacuum-diagonal variants is justified by it. Native action/domain/current/readout bridges remain separate and UNDETERMINED.

Postflight: LC427, Joint Witness9->10/24 (14remaining), PositiveMerge9/24 unchanged; counter427->428, LB276 unchanged. Original bet winner/kill/reroute criteria unchanged; zero new action variants. No matrix cell, ledger verdict, class, SOURCE, physical choice, cap or priority change. Ordinary B428 resumes the native L1/L2 continuation; E1 unspent and eight U01 obligations unchanged.
