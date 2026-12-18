---
title: The omitted four-particle interaction is positive but changes the exchange resolvent
status: exploration
doc_type: structural-result
created: '2026-12-18'
basis_revision: 4c01e08d8b9a1d68098d91c651b2910a66b40a68
program_target: BET-JOINT-WITNESS
tier: T2
expected_delta: Authenticate the actual four-particle compression and its finite-cutoff effect.
actual_delta: ESTABLISHED positive number-preserving quartic block and exact changed M1 Schur weight; full interacting limit UNDETERMINED.
class_covered: SPECULATIVE existing strict-cone scalar Wick quartic on normalized Haar T2 at finite cutoff; no change to potential or Fock representation.
premises:
- explorations/conditional-build/lc-resolvent-2026-12-17.md
- explorations/conditional-build/lc-wick-form-2026-12-16.md
source_bridge:
  status: conditional
  reason: No native K95 state/domain/current adapter; comparator only.
kill_condition: A negative number-preserving form or inconsistent exact compression refutes the registered coefficient statement only.
missing_object: Uniform estimates for the full interacting channel resolvent and its limiting domain.
classification: CONVENTIONAL_COMPARATOR
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Restore the interaction inside the four-particle channel

**ESTABLISHED:** the previously omitted four-to-four block of the fixed Wick quartic is positive semidefinite at finite cutoff. Restoring it changes the actual vacuum/four-particle compression and the weighted source response. **UNDETERMINED:** a self-adjoint infinite-cutoff interacting limit and native transfer. Positivity of this block is not positivity of the whole Wick interaction.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `CONVENTIONAL_COMPARATOR`. SPECULATIVE comparator only; K95 held, K77 unused control. No matrix-cell, ledger, SOURCE, grade, cap, priority or physical-choice change.

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: actual omitted-channel authentication; actual_delta: ESTABLISHED. observer_readout_premise: not applicable to this Fock block calculation.

## Selection and fixed question

LC407 is due. Joint Witness has18 remaining, Positive Merge17. The [previous exchange owner](lc-resolvent-2026-12-17.md) explicitly omitted the four-to-four block and other particle channels. We restore that named block, not another vacuum diagonal or potential variant. [Preregistration](../../lab/process/lc-four-particle-preregistration-2026-12-18.json)76837156c preceded computation; E/R/U=.85/.05/.10, verification-informed from normal ordering, closes E with Brier .035. No infinite-limit success forecast is implied.

```gu-typed-objects
result: finite-cutoff Wick particle-channel compression
carrier: bosonic Fock particle sectors of the existing scalar toy LAYER=toy CHIRALITY=N/A
pairing: supplied positive free Fock inner product ON=Fock-sector-sum
real_structure: real scalar field; independent complex momentum annihilators
grading: particle number
action_owner: comparator -- unchanged projected scalar quartic
target: vacuum and four-particle compression MAP-TYPE=projection
```

## Positive omitted block, for every finite cutoff

Reuse q=q_minus+q_plus, q_plus=q_minus dagger, and V_M=integral :q^4:/4 with the exact modes and normalized Haar measure of the preceding owner. Particle-number preservation selects exactly two creation and two annihilation operators. On H4,

    C_M=P4 V_M P4=(3/2) integral (q_minus²)^dagger q_minus²,
    <psi,C_M psi>=(3/2) integral ||q_minus² psi||² >=0.

For each finite momentum cutoff this is a bounded positive operator on the fixed four-particle sector: annihilation operators restricted to at most four particles are bounded and only finitely many occur. It is not a positive operator statement for all of V_M. With E the free four-particle energy and the inherited g_M=P4 V_M Omega, the actual compression to vacuum plus H4, with an optional real vacuum diagonal c, is

    H_compressed=[[c,g_M dagger],[g_M,E+C_M]].

This is not the old exchange control, which used E alone. Nor is its resolvent the compression of the full Hamiltonian resolvent: further particle sectors supply additional Schur terms. If one analyzes the compressed operator, the source weight is now

    Btilde_M=||(E+C_M-i)^(-1)g_M||².

The old divergence proof estimates B_M with E, not this new expression. Operator positivity C_M>=0 alone gives no general comparison of these imaginary-axis weights: E and C_M need not commute, and squared resolvent magnitudes are not operator-monotone functions. This run does not prove convergence, divergence or a uniform bound for Btilde_M.

## Exact smallest-cutoff control

At M=1 the admitted momenta are (+1,0),(-1,0), both of frequency1. Use normalized zero-momentum occupation vectors |j,j>. The vacuum is j0; momentum conservation makes the zero-total-momentum four-particle channel one-dimensional, j2. Other total-momentum sectors also occur in H4. Exact normal ordering gives

    <2,2|V|0,0>=3/4,
    <2,2|V|2,2>=15/2,
    <3,3|V|2,2>=9,
    <1,1|V|2,2>=3.

The four-particle free energy is4, so its restored compressed diagonal is23/2. At spectral parameter i,

    Btilde_1=9/2132,     B_1=9/272.

The omitted block therefore changes the finite response even at the first cutoff. The nonzero four-to-six and four-to-two entries directly show why this two-sector space is not an invariant subspace of the full interaction. They are not new action variants. The certificate gives the j=0,...,4 truncation of the zero-momentum matrix and an independent diagonal number formula; this is not the full finite-cutoff Fock operator.

**Countercontrol:** the Wick interaction compressed to vacuum and |2,2> has determinant -(3/4)², despite its positive four-particle diagonal. Do not infer a positive total interaction, Hamiltonian bound or a physical state from C_M alone.

## Acceptance and continuation

[Probe](../../tests/program-focus/lc_four_particle_probe.py), [certificate](../../lab/process/lc-four-particle-certificates.json), [T2 review](../../lab/process/hostile-reviews/2026-12-18-lc-four-particle-review.md). Nineteen exact checks authenticate the Fock normalization, all M1 matrix elements, factorization coefficient, Schur identity and overclaim control. The all-finite-cutoff positivity statement is the factorization proof, not extrapolation from M1. Full interacting limit remains UNDETERMINED.

Joint Witness6->7/24,17 remaining; Positive Merge stays7/24,17 remaining. No new guessed action variant, cumulative5 unchanged. Counter407->408, LB261 unchanged. No bet-wide kill, native packet revival or matrix/ledger absorption. The next Joint Witness discriminator is a uniform estimate for the actual channel-resolved self-energy with the specified omitted channels; more vacuum-diagonal variants remain closed. This is not permission to replace the domain by a fitted regulator.

Plain English: the earlier exchange obstruction is not automatically the full interaction's fate. The missing internal interaction is positive and materially changes even the smallest example. We have now authenticated that block, but have not solved its infinite-cutoff limit. The authorized ordinary B408 kernel-feedback test follows.
