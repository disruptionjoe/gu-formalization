---
title: Full occupation-space realization of the finite-cutoff Wick Hamiltonian
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: 41225ef341c3e26762725a856b2dc7f1885819ab
program_target: BET-JOINT-WITNESS
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Supply the full finite-momentum-cutoff operator domain behind the channel-resolvent question.
actual_delta: ESTABLISHED closed semibounded cutoff form and full-channel vacuum resolvent; uniform interacting limit UNDETERMINED.
class_covered: Existing SPECULATIVE strict-cone scalar Wick quartic on normalized Haar T2, unchanged free Fock representation, all occupation sectors at each finite momentum cutoff, inactive modes free.
premises:
- explorations/conditional-build/lc-wick-domain-2026-12-15.md
- explorations/conditional-build/lc-four-particle-2026-12-18.md
- explorations/conditional-build/lc-channel-return-2026-12-19.md
source_bridge:
  status: conditional
  reason: Scalar comparator only; no K95 action/domain/current or observer adapter.
kill_condition: Exact contradiction in the stated finite-cutoff form construction or domain-correct resolvent identity, not a native or bet-wide kill.
---

# Every finite momentum cutoff has a full occupation-space operator

**ESTABLISHED:** the unchanged scalar Wick quartic has a densely defined closed semibounded quadratic form, hence a self-adjoint Hamiltonian, at every finite momentum cutoff with no occupation truncation. Its vacuum lies in the operator domain. The full excitation block has a genuine self-adjoint resolvent, so the channel-return formula now has a precise full-operator meaning. **UNDETERMINED:** a cutoff-uniform interacting limit and every native K95 transfer.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE existing scalar toy. K95 held; K77 unused control. No new potential, coupling, counterterm, physical state, norm, boundary law, cap, priority or SOURCE/ledger/matrix verdict. No lane-B absorption.

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: full finite-cutoff domain authentication; actual_delta: ESTABLISHED within declared class.

```gu-typed-objects
result: closed cutoff form and full vacuum/excitation Schur identity
carrier: entire supplied scalar bosonic Fock space, active finite momentum modes and free complement LAYER=toy CHIRALITY=N/A
pairing: inherited positive free Fock inner product ON=Fock-sector-sum
real_structure: real scalar, independent complex annihilators paired into real cosine/sine oscillators
grading: particle number, with all occupation sectors retained
action_owner: comparator -- unchanged strict-cone projected scalar Wick quartic
target: full finite-cutoff Hamiltonian resolvent MAP-TYPE=projection
```

## 1. Selection and reuse

LC419 is due. Joint Witness and Positive Merge both have16 runs left. The latter's rank768 common-positive test is complete; its next meaningful native test requires a same-action generator/domain. Joint Witness has a ready domain seam: [channel-return](lc-channel-return-2026-12-19.md) expressly leaves unbounded omitted-block domains unprovided. We supply that domain at each finite momentum cutoff, not another arbitrary occupation truncation. No unfinished Tier1 was identified on these chains.

[Wick-domain](lc-wick-domain-2026-12-15.md) and [Wick-form](lc-wick-form-2026-12-16.md) already distinguish finite-cutoff existence from the problematic infinite limit. [Four-particle](lc-four-particle-2026-12-18.md) supplies the exact source and positive number-preserving compression. None of these is re-presented as new. The modest new result is the explicit all-occupation form domain, full excitation self-adjointness and resulting domain-correct response formula.

[Preregistration](../../lab/process/lc-full-cutoff-preregistration-2026-12-19.json) published at96a133950 before exact execution: E/R/U=.80/.03/.17, verification-informed from the polynomial representation and preliminary domain review. No infinite-limit success forecast. Observer/readout premise: vacuum response in the supplied Fock space, not a native observer or autonomous slice. No new guessed action variant.

## 2. Cutoff variance and the polynomial

Retain the owned modes Lambda_M={(k,l):1<=|k|<=M, |l|<|k|}, omega_n=sqrt(k²-l²), K=dGamma(omega), normalized Haar T2 and

    q_M(x)=sum_(n in Lambda_M) (a_n exp(in.x)+a_n^dag exp(-in.x))/sqrt(2omega_n),
    V_M=(1/4) integral :q_M(x)^4: dx.

The equal-time field coordinates commute. Passing unitarily to real cosine/sine oscillators identifies the active Fock factor with L2 of finitely many real oscillator coordinates; q_M(x) is a real linear multiplication function. Its vacuum variance is the x-independent number

    C_M=sum_(k=1)^M sum_(|l|<k) 1/sqrt(k²-l²).

Normal ordering is therefore the exact multiplication polynomial

    V_M = (1/4) integral (q_M^4-6C_M q_M²+3C_M²)
        = (1/4) integral (q_M²-3C_M)² - (3/2)C_M².       (1)

Thus V_M>=-b_M, b_M=3C_M²/2. The shift is a proof device only: it is subtracted back, not an energy renormalization or chosen counterterm. Positivity of V_M is false; the inherited positive four-to-four compression does not imply it.

For each k, omega<=k gives sum_l 1/omega >=(2k-1)/k>=1. On the other side, k²-l²>=k(k-|l|); duplicating l=0 bounds the sum by

    (2/sqrt k) sum_(r=1)^k r^(-1/2) <=4.

The last inequality follows by the decreasing-function integral bound sum r^(-1/2)<=1+integral_1^k x^(-1/2)dx<=2sqrt k. Hence

    M <= C_M <=4M,       (3/2)M² <= b_M <=24M².           (2)

This particular lower-bound certificate deteriorates quadratically. It does not prove that the true ground energy diverges, that no better uniform lower bound exists, or that a resolvent limit fails.

## 3. The full finite-cutoff form

On the fixed full Fock space define W_M=V_M+b_M>=0 as multiplication on the active modes, tensor identity on the inactive modes. Use

    Q_M=D(K^(1/2)) intersect D(W_M^(1/2)),
    h_M[psi]=||K^(1/2)psi||²+||W_M^(1/2)psi||²-b_M||psi||².  (3)

Q_M is dense: smooth compactly supported active-coordinate functions tensor finite-mode, finite-particle inactive vectors lie in it and span a dense set. The nonnegative sum form is closed: its form-norm Cauchy sequence converges in Hilbert norm, and closedness of both square-root operators identifies both derivative limits with the same vector. Subtracting the finite constant preserves closedness and semiboundedness. The closed-form representation theorem therefore defines a unique associated self-adjoint H_M. This is the associated form realization of the unchanged cutoff expression K+V_M. We do not need an unproved claim that a chosen small test space is an operator core or the entire form domain.

All active occupation numbers and all their interaction channels are retained. Inactive modes remain free, so this is not a finite-dimensional Hamiltonian matrix. The construction uses the already supplied Fock representation; it is not a quantization of D2.

The vacuum Omega is a Gaussian in active coordinates times the inactive vacuum. Polynomial multiplication gives V_M Omega in Hilbert space, while K Omega=0. For every form-domain test vector the polarized form with Omega equals its pairing with V_M Omega. Thus Omega belongs to D(H_M), with

    H_M Omega=V_M Omega=g_M,    <Omega,g_M>=0,
    g_M=P4 V_M Omega.

The final two identities are the inherited Wick normalization. In particular g_M is a finite-norm vector at each M, although its cutoff growth is already owned. No uniform operator-domain membership of the limiting vacuum follows.

## 4. Actual all-channel Schur formula

Put P=|Omega><Omega|, Q=I-P. The coupling T_M=|g_M><Omega|+|Omega><g_M| is bounded, self-adjoint and finite rank. Subtract it from H_M. The resulting self-adjoint operator annihilates Omega, so P reduces it; its restriction A_M to QFock is self-adjoint. Consequently the full operator has the domain-correct block form

    H_M = [[0,g_M dagger],[g_M,A_M]],
    D(H_M)=C Omega direct-sum D(A_M).                     (4)

A_M contains all nonvacuum particle sectors and all their mutual interactions. It is not the free four-particle energy, the positive four-to-four block, or a finite occupation compression.

At z=i let v_M=(A_M-i)^(-1)g_M, B_M^full=||v_M||² and Sigma_M=<g_M,v_M>, with inner product linear in the second entry. Self-adjointness gives Im Sigma_M=B_M^full>=0. Solving(4),

    a_M = [-i-Sigma_M]^-1,
    (H_M-i)^(-1)Omega = a_M(Omega-v_M),
    ||(H_M-i)^(-1)Omega||² = |a_M|²(1+B_M^full)
                          = Im a_M <=1/(1+B_M^full).     (5)

This is the same Schur algebra as the earlier finite controls, now justified for the actual full cutoff excitation block. The established divergence of the exchange-only weight cannot be substituted for B_M^full. Equation(5) gives a precise full-channel target, not its cutoff estimate. If a future proof showed B_M^full diverges, the previous injectivity argument would exclude a self-adjoint strong-resolvent limit on this same full Hilbert space; that premise is not established here. Boundedness of B_M^full alone would not prove convergence either: the real self-energy and the rest of the resolvent still matter.

## 5. Controls and limits

At M=1 use normalized real oscillator coordinates X,Y, s=X²+Y². Direct Haar integration gives

    V_1=(3/8)s²-(3/2)s+3/4,
    H_1=-(partial_X²+partial_Y²)/2+(3/8)s²-s-1/4.

The vacuum Gaussian has E[s^n]=n!, so E[V_1]=0 and ||V_1 Omega||²=9/16, matching the owned source3/4. This is an exact full differential operator, not an occupation cutoff. A small independent matrix tests only the Schur signs and hidden norm factor, not the infinite-dimensional existence theorem.

[Probe](../../tests/program-focus/lc_full_cutoff_probe.py), [certificate](../../lab/process/lc-full-cutoff-certificates.json):23 exact controls with owner hashes. Square completion, real-coordinate/Haar normalization, polynomial Gaussian action, inherited source norm, frequency comparisons and full response identities pass; false positive-Wick and omitted-hidden-weight readings are rejected. The all-M form construction is the proof above, not an extrapolation from the controls.

## 6. Outcome and continuation

**ESTABLISHED:** full occupation-space cutoff realization and all-channel response formula. **UNDETERMINED:** uniform interacting limit, dressed domain or representation, and K95 transfer. Shared-object linkage: comparator domain gap narrowed; native state/current/domain obligation unchanged. No bet-wide kill or original criterion change.

This completes the finite-cutoff domain subproblem. Do not spend another slot on a finite occupation or scalar-vacuum-diagonal variant. The next Joint Witness test must bound the actual A_M response or establish a cutoff comparison on a declared dense domain; the deteriorating elementary lower bound does not settle it. Lane-B re-derivation still needs the native same-action constraints, domain, pairing/current, boundary and readout bridge.

Joint Witness8->9/24,15 remaining; Positive Merge8/24,16 remaining. Counter419->420; LB270 unchanged. The next ordinary B returns to the actual variable-coefficient D2 existence estimate; LC subsequently follows the existing most-remaining rule. No reprioritization.

Acceptance: [T2 specialist review](../../lab/process/hostile-reviews/2026-12-19-lc-full-cutoff-review.md).
