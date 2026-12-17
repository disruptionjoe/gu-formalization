---
title: Vacuum-channel subtraction cannot renormalize the fixed exchange resolvent control
status: exploration
doc_type: structural-result
created: '2026-12-17'
basis_revision: 3c83340f7cb3d87ecdcbaf7b6a7e9bf28910d1cc
program_target: BET-JOINT-WITNESS
tier: T1
expected_delta: Decide a specified counterterm and strong-resolvent prescription on the existing Wick vacuum column.
actual_delta: RULED OUT any self-adjoint strong-resolvent limit on the full fixed Hilbert space for this exchange control with any real vacuum-channel diagonal counterterm.
class_covered: SPECULATIVE strict-cone scalar Wick quartic vacuum/four-particle Friedrichs exchange control; same free Fock representation, fixed free four-particle energy, arbitrary real vacuum diagonal.
premises:
- explorations/conditional-build/lc-wick-form-2026-12-16.md
- explorations/conditional-build/lc-wick-domain-2026-12-15.md
source_bridge:
  status: conditional
  reason: Neither full interacting scalar realization nor native K95 action/domain/current map is supplied.
kill_condition: Divergence of the inverse-square weighted column forces the resolvent to annihilate a nonzero vector in any hypothetical strong limit, incompatible with a self-adjoint operator resolvent on the same full Hilbert space.
missing_object: A justified full interacting or dressed-domain limit with its specified renormalization; native transfer remains separate.
classification: CONVENTIONAL_COMPARATOR
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# An exact resolvent failure in a specified control

**RULED OUT in the declared class:** a self-adjoint strong-resolvent limit of the vacuum/four-particle exchange control below, for any sequence of real vacuum-channel counterterms. **ESTABLISHED:** its resolvent sends the original vacuum to zero in norm as the cutoff is removed. **UNDETERMINED:** the full interacting quartic, changed channel energies, coupling renormalization, dressed representations and native K95 transfer.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

**GU-COMPARATOR-ROUTING:** Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE comparator only. Held K95; K77 unused control. No SOURCE, grade, matrix scientific-cell/intersection status, ledger verdict, cap, priority or adopted physical choice changes.

program_target: BET-JOINT-WITNESS; tier: T1; expected_delta: specified resolvent prescription; actual_delta: scoped exclusion; observer_readout_premise: not applicable to the operator-convergence test.

## Selection and frozen prescription

At counter399 LC is due. Joint Witness has19 runs remaining, ahead of Positive Merge18. Its last two tests excluded a fixed vacuum operator domain and the unchanged free-energy form domain, but explicitly left resolvent constructions open. The present test supplies one exact resolvent prescription, rather than inferring its fate from those norm failures. Earlier packet and native-domain dependencies are unchanged.

[Preregistration](../../lab/process/lc-resolvent-preregistration-2026-12-17.json) was published at `3e55c56f7` before calculation: E/R/U=.05/.85/.10. This is verification-informed because preliminary interior-box counting suggested inverse-square divergence; it is not blind exploratory calibration or odds on GU. The primary result R scores .035.

Use the preceding normalized-Haar T2 real scalar modes, Lambda_M={1<=|k|<=M, |l|<|k|}, omega_n=sqrt(k²-l²), K=dGamma(omega), V_M=integral :q_M^4:/4, and vacuum Omega. Let H4 be the four-particle Fock sector, E=K restricted to H4, and g_M=Pi4 V_M Omega. On H=C Omega direct-sum H4 define

    H_M = [[c_M, <g_M,.>], [g_M, E]],     c_M any real number.

Its domain is C direct-sum D(E). For each finite M, g_M is a finite vector, so the off-diagonal coupling is bounded and H_M is self-adjoint. The inner product is linear in the second entry. No coupling limit or counterterm is chosen after seeing the result; the theorem quantifies over all real sequences c_M.

**Exact scope:** this is the Friedrichs exchange part of the owned interaction. It retains its exact vacuum/four-particle matrix elements but drops the quartic four-to-four block and all other particle channels. It is **not** the compression of the full quartic Hamiltonian. c_M multiplies the vacuum projection, not the identity on H; no conclusion about arbitrary global scalar energy shifts follows. Conservatively count one SPECULATIVE structural variant, not a new GU action or potential. The full comparator interaction is unchanged as an owner and is not replaced by this control.

```gu-typed-objects
result: no self-adjoint strong-resolvent limit for the specified exchange control
carrier: vacuum plus four-particle bosonic Fock sector LAYER=toy CHIRALITY=N/A
pairing: supplied positive free Fock inner product ON=Fock-sector-sum
real_structure: real scalar field with independent complex momentum annihilators
grading: particle number restricted to zero and four
action_owner: comparator -- fixed Wick quartic vacuum exchange only
target: cutoff exchange resolvent MAP-TYPE=not-a-map
```

## 1. The new weighted divergence

The inherited ordered Wick normalization gives

    B_M = ||(E-i)^(-1)g_M||²
        = (3/32) sum_(n1+...+n4=0; ni in Lambda_M)
          1/[omega1 omega2 omega3 omega4 (1+(omega1+omega2+omega3+omega4)²)].

This has inverse **square** energy weighting. Neither the earlier unweighted nor inverse-first-power divergence implies its divergence.

For N=2^j, choose n1,n2,n3 independently in

    A_N={(k,l):2N<=k<=3N-1, 0<=l<=N-1},

and n4=-(n1+n2+n3). There are N^6 ordered triples, all in Lambda_(9N), all strictly inside |l|/|k|<1/2. Their frequency product is at most243N^4 and frequency sum at most18N. Since 1+324N²<=325N² for N>=1, this box contributes at least

    (3/32) N^6/(243N^4 * 325N²) = 1/842400.

These boxes may be summed: their three positive-k momenta occupy disjoint intervals [2N,3N-1], while the fourth has negative k. Even after forgetting order to form occupation multisets, no multiset belongs to two dyadic boxes. Ordered multiplicities are already included in3/32, so no additional division or overcount correction is needed. Hence

    B_(9*2^(J-1)) >= J/842400,      J>=1.

The positive sum is monotone with cutoff, so B_M tends to infinity. Unlike the previous first-power proof, a single box gives only a constant; disjoint dyadic accumulation is essential. The effect occurs away from the cone edge.

## 2. Exact Schur complement and resolvent collapse

For z=i, let

    Sigma_M(i)=<g_M,(E-i)^(-1)g_M>,
    r_M=<Omega,(H_M-i)^(-1)Omega>
       = [c_M-i-Sigma_M(i)]^(-1).

The imaginary part of Sigma_M(i) is B_M, and c_M is real. The denominator therefore has imaginary part -(1+B_M), giving

    |r_M| <= 1/(1+B_M).

Solving the block equations also gives

    (H_M-i)^(-1)Omega = r_M * (1, -(E-i)^(-1)g_M),
    ||(H_M-i)^(-1)Omega||² = |r_M|²(1+B_M)
                           <= 1/(1+B_M) -> 0.

Equivalently its norm squared equals Im r_M, by the self-adjoint resolvent identity with the stated convention. These formulas hold for every real sequence c_M, even if it diverges. A real vacuum diagonal can alter the real denominator but cannot cancel the diverging imaginary part.

If H_M converged in strong resolvent sense to a self-adjoint H on the **same full Hilbert space**, then (H-i)^(-1)Omega=0. A self-adjoint operator's resolvent is injective, whereas Omega is nonzero. Contradiction. This excludes that specified limit, including subsequences whose cutoffs tend to infinity.

It does not exclude a generalized resolvent or a limit on a proper subspace which discards the vacuum channel. Such a result would be a different target. Nor does it exclude the full quartic: omitted channels can change the self-energy, so the scalar formula cannot be transferred to them without proof.

## 3. Verification and cost

[Probe](../../tests/program-focus/lc_resolvent_probe.py) and [certificate](../../lab/process/lc-resolvent-certificates.json):26 exact controls, including ordered normalization, dyadic-box membership/count/disjointness at N=1,2,4, denominator constants, finite-star Schur and norm identities, planted wrong Schur signs and the inherited cutoff1 value B_1=9/272. The infinite bound is the proof above, not extrapolation from these controls. Replay with `python3 tests/program-focus/lc_resolvent_probe.py --verify` in a SymPy environment.

[Lean](../../Lean/GUFormalization/LCResolvent.lean) checks seven arithmetic statements only; it does not formalize Fock space, self-adjointness, infinite sums or strong-resolvent convergence. [T1 reviews](../../lab/process/hostile-reviews/2026-12-17-lc-resolvent-review.md) provide two specialist and one hostile internal assessment, not external certification.

Joint Witness5->6/24,18 remaining; Positive Merge6/24,18 remaining. One structural ansatz this run, cumulative guessed variants4->5; no potential tuning or GU action adoption. Counter399->400, LB count unchanged255. No bet-wide kill, native packet revival or scientific matrix/ledger absorption. Lane-B transfer still requires the same-construction action, constraints, domain, pairing/current, boundary and interaction bridge.

Process validation: forecast, program-focus, frontmatter, comparator routing, public-path hygiene, routing links, conditional-evidence and kill-target checks pass. The broader typed-carrier audit still reports the same81 pre-existing defects at the basis revision; this artifact adds none. This is not a claim that the whole repository passes that audit.

## Next selection and learning

Ordinary B400 returns to eligible class-level work; the exact D2 stationary-feasibility question remains ready under unchanged hosting prerequisites. The active bets now tie at18 remaining. Further Joint Witness work must restore a specified omitted interaction channel or provide a genuinely justified different representation/renormalized domain, with estimates; another scalar-vacuum-diagonal variant is already covered and earns no rediscovery credit. Shared-object linkage: the comparator quantum-domain gap is narrowed; the native physical-state/current/domain obligation remains UNDETERMINED, with no conflict or verdict movement.

**Plain English.** In this restricted exchange model, shifting the vacuum's energy cannot cure the infinite-cutoff problem: its resolvent loses the vacuum altogether. That is stronger than the earlier norm tests for this model, but it is not a failure theorem for the full interacting scalar theory or GU. The missing work is an actual interacting-domain construction that accounts for the omitted channels, not another vacuum-channel diagonal adjustment in this exchange control.
