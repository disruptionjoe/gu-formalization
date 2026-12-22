---
title: Spatially smeared energy does not extend continuously to the full quantum energy domain
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 12b88e93ecec62b85da6ff019dae1fa1b02a6649
program_target: BET-JOINT-WITNESS
tier: T1
classification: CONVENTIONAL_COMPARATOR
expected_delta: Decide the fixed spatial energy composite on the existing full quantum form domain.
actual_delta: RULED OUT continuous full-Q extension of the specified equal-time spatial energy composite; total Hamiltonian and stronger domains unaffected.
class_covered: Fixed LC455/475 strict-cone torus scalar, standard free-vacuum Wick ordering, unchanged smoothing and interaction, spatial test cos z and existing Q.
premises:
- explorations/conditional-build/lc-smoothed-witness-2026-12-21.md
- explorations/conditional-build/lc-smoothed-flow-2026-12-21.md
- explorations/conditional-build/lc-quantum-fields-2026-12-21.md
source_bridge:
  status: conditional
  reason: Supplied scalar comparator; no native K95 action/domain/current identification.
kill_condition: Only the prescribed continuous Q-form extension is excluded; no original-bet or native kill.
---

# Total energy exists; this spatial energy composite needs a different domain

**RULED OUT in the stated class:** the natural equal-time Wick energy density, smeared by `f=cos z`, has no continuous sesquilinear-form extension to the existing full Hamiltonian energy domain Q that agrees with its finite-occupation matrix elements. The same obstruction holds for the nonnegative test `1+cos z`.

This does **not** contradict the self-adjoint Hamiltonian, the bounded total-energy form, unitary dynamics, the weak smeared field equations, or the classical current. It is not a claim that every quantum current is impossible. Stronger state domains, spacetime smearing and differently specified nonlocal densities remain separate questions. Native K95 transfer remains **UNDETERMINED**.

> GU-COMPARATOR-ROUTING — scope before inference. Classification: `CONVENTIONAL_COMPARATOR`. This fixed scalar comparator binds only its supplied action and admission domain; it is not evidence for or against Weinstein's source-native mechanism without a typed bridge. Read [source-native routing](../../lab/methods/source-native-comparator-routing.md).

K95 held, K77 unused control. Zero new action variants, physical choices, SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap or priority changes. No lane-B absorption.

```gu-typed-objects
result: obstruction to a continuous equal-time spatial energy form
carrier: LC455 strict-cone scalar Fock space and its fixed Hamiltonian form domain LAYER=toy CHIRALITY=N/A
pairing: positive Fock inner product and Q graph norm ON=full-admitted-quantum-field
real_structure: real scalar Fourier field with complex plane-wave oscillator basis
grading: particle-number chaos, not a GU index or gauge reduction
action_owner: comparator -- fixed smoothed Wick quartic
target: prescribed spatial energy composite MAP-TYPE=domain-extension
```

program_target: BET-JOINT-WITNESS; tier: T1; expected_delta: same-model current/domain test; actual_delta: scoped continuous-form exclusion.

## 1. Selection, reuse and the boundary-object correction

LC483 is due; both bets are16/24. Joint wins the readiness tie after Merge479. [Preregistration](../../lab/process/lc-quantum-current-preregistration-2026-12-21.json), published at `fe4959e03`, fixes the test, cutoff, domain, matrix elements and controls. E/R/U=.15/.70/.15 is a **verification** forecast: hand preflight suggested the mechanism before registration; it is not blind discovery credit. One attempt, at most40 grouped controls.

The history audit is targeted to the field-witness, interaction-domain, smoothed-witness, smoothed-limit, smoothed-flow and quantum-fields owners. They already establish the Hamiltonian and weak field equations; none supplies this spatial energy form on Q. LC467 explicitly warns that its classical energy norm need not control the two spatial derivatives separately. That warning is consistent with, but not a proof of, the quantum result below. NO_PRIOR_CLEARANCE_FOUND on that declared search surface; no exhaustive repository-history claim.

A readiness review also corrected a tempting false identification. The classical `theta=(<p,dq>-<q,dp>)/2` is a **one-form on variations**, not the scalar quantum dilation observable `(qp+pq)/2`. A dilation failure would not settle its boundary law. The [free field witness](lc-field-witness-2026-12-14.md) §4 separately owns a Hilbert-state quantum history action and unitary endpoint graph. The original finite/free bet did not require a quantum local stress tensor. The current test is a stronger interacting continuation, not a retroactive replacement of the bet criterion.

## 2. The exact prescribed composite

Use normalized Haar measure on T2, admitted momenta Lambda with `|k|>|l|`, frequencies `omega_(k,l)=sqrt(k²-l²)>=1`, and `S=(1-Delta)^(-1/2)`. Retain the LC455/475 Fock representation, free K, Wick potential V, W=V+96>=0 and

    Q=D(K^1/2) intersect D(W^1/2),
    ||psi||_Q²=<psi,K psi>+<psi,W psi>+||psi||².

Here quadratic expressions denote forms when appropriate. The owned V and W are L2 Gaussian multiplication functions. Cut off symmetrically at max(|k|,|l|)<=N and use free-vacuum Wick ordering with its cutoff covariance C_N. Define on finite oscillator polynomials

    E_N(f)=integral f [ :(p_N²+(q_x,N)²-(q_z,N)²):/2
                       + :(S q_N)^4:/4 ].                  (1)

This is the local density suggested by the fixed classical action, not a newly chosen positive density. Its associated classical flux already has a nonlocal correction. Adding a flux correction without changing(1) cannot remove a domain obstruction in(1).

Let a_v be the plane-wave annihilators, [a_v,a_w†]=delta_vw. This is a unitary change from the owned real cosine/sine oscillator basis, not a new representation. The equal-time fields are

    q(x)=sum_v (a_v e^(iv.x)+a_v† e^(-iv.x))/sqrt(2 omega_v),
    p(x)=-i sum_v sqrt(omega_v/2)(a_v e^(iv.x)-a_v† e^(-iv.x)).

For distinct admitted p and q, the vacuum-to-unit-two-particle matrix element of the free part of(1) is

    - fhat(p+q) [omega_p omega_q+B(p,q)]/(2 sqrt(omega_p omega_q)),
    B(p,q)=p_x q_x-p_z q_z.                               (2)

Both ordered creation terms are included. The quartic Wick term applied to the vacuum is purely four-particle, so its two-particle matrix element vanishes **exactly for every N**. This retains, rather than drops, the quadratic Wick subtraction. Without Wick ordering that statement would fail.

## 3. Near-cone modes give an exact diverging test

Take n>=2, p=(n,n-1), r=(n,n-2), q=-r, and the normalized state

    chi_n=a_p† a_-r† |0>.

Both momenta are strictly admitted, distinct, and p-r=(0,1). Set

    a=omega_p=sqrt(2n-1), b=omega_r=sqrt(4n-4),
    B=B(p,r)=3n-2, X=ab.

For f=cos z, fhat(0,1)=1/2. For all N>=n the full matrix element stabilizes to

    <chi_n,E_N(cos z)|0>>=A_n=(B-X)/(4 sqrt(X)).          (3)

The identities and bounds are exact:

    B²-X²=n²,    0<X<B<=3n,
    B-X=n²/(B+X)>=n/6,
    A_n² >= n/1728.                                    (4)

Meanwhile K chi_n=(a+b)chi_n and a+b<=4sqrt(n). These are **two particles**, not increasing occupation number. The obstruction is the weak frequency control near the admitted cone, not a large-particle-number extrapolation.

The interaction does not make the Q norm large enough to rescue(3). In the Gaussian representation chi_n is the product of two independent normalized circular complex Gaussian first-chaos variables (the underlying cosine/sine pairs are disjoint). Each has E|Z|²=1 and E|Z|⁴=2. Consequently

    ||chi_n||²=1,  ||chi_n||_L4²=2,
    <chi_n,W chi_n> <= 2||W||_L2.

This is direct Gaussian Cauchy-Schwarz, not a claimed uniform bound on arbitrary high chaos. With C0=1+2||W||_L2<infinity,

    ||chi_n||_Q² <= 4sqrt(n)+C0.                         (5)

The vacuum belongs to Q as well. A continuous Q×Q form e agreeing with the cutoff-stable polynomial matrix elements would require

    A_n <= ||e|| ||chi_n||_Q ||0||_Q.

But (4)-(5) give

    A_n² / ||chi_n||_Q² >= n/[1728(4sqrt(n)+C0)] -> infinity.

This is a contradiction. No interchange of N and n, cutoff extrapolation, interacting vacuum assumption, or operator-domain claim is used: for each fixed n, the matrix element is already exact once N>=n. The interacting Hamiltonian need not preserve particle number; these are test vectors at one time in its established domain.

## 4. Controls and the precise surviving alternatives

For f=1 the two selected momenta do not sum to zero, so(2) vanishes. More generally the integrated free pair creation cancels for q=-p because B(p,-p)=-omega_p². The spatially integrated quartic has no vacuum-to-two-particle matrix element either. Thus adding a constant to cos z leaves(3) unchanged: `1+cos z>=0` also fails. Nonnegative smearing does not repair this domain problem.

At f=1 the full integrated Hamiltonian form **is** owned and continuous on Q. Therefore it would be wrong to infer from this result that the interacting Hamiltonian fails or no conserved positive structure exists. The state-space history action and its Green boundary graph are different objects from a local field-energy density.

The construction-relative defense is:

| Alternative | Changed assumption | What is known here |
|---|---|---|
| Constant spatial test / total H | Observable | Owned continuous energy form survives; no local density claimed |
| Stronger state domain | Domain | Not excluded; no particular invariant domain proved here |
| Spacetime smearing | Observable/test topology | Not excluded; no convergence theorem supplied |
| Local improvement terms or a nonlocal energy density | Observable definition | Not tested; must be action-related and preregistered |
| Hilbert-state history endpoint | Boundary object | Existing method, not a quantum local composite |
| Native D2/K95 current | Construction | No bridge; unchanged UNDETERMINED |

Layer0: spatial energy density versus integrated Hamiltonian and boundary one-form are kept distinct. L1 fixed scalar Fock carrier; L2 fixed full-field readout and time; L3 positive Hilbert/Q forms; L4 same unitary evolution; L5 no native emergence; L6 the prescribed cutoff agreement; L7 continuity on Q. A proposed escape must change and identify its relevant axis. This is scope confirmation of one composite/domain obstruction, **not exhaustion of a recovery class**; no automatic multi-run rescue queue or changed action is authorized.

The next useful Joint Witness question, if selected, must specify whether it seeks a stronger invariant composite domain or a genuinely different action-related current. Repeating CCR, Hamiltonian existence, or norm conservation will not address(3). A quantum dilation calculation cannot substitute for a typed endpoint variation identity.

## 5. Verification and continuation

[Exact probe](../../tests/program-focus/lc_quantum_current_probe.py) and [certificate](../../lab/process/lc-quantum-current-certificates.json):34 exact controls. [Lean](../../Lean/GUFormalization/LCQuantumCurrent.lean):six finite arithmetic controls only. [Two independent Tier1 reviews](../../lab/process/hostile-reviews/2026-12-21-lc-quantum-current-review.md) accept the scoped proof. The infinite-domain claim is the written argument above; finite arithmetic controls do not formalize it.

Outcome RULED OUT for the prescribed continuous-Q composite; Brier .135. Counter483->484, Joint16->17/24, Merge16/24, LB318 unchanged; no new guessed action variant. No original-bet completion/kill, no native transfer, eight U01 obligations unchanged; U03 deferred and E1 unspent/not ready. B484 resumes the native finite-ODE response/inverse estimate after the due LC slot.
