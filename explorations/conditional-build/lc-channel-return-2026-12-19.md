---
title: Omitted particle channels return both a self-energy and hidden norm weight
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: c667c636a013e98f1a332d93204263da89c52023
program_target: BET-JOINT-WITNESS
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Authenticate omitted-channel return before any uniform estimate.
actual_delta: ESTABLISHED exact Schur return and changed source weight on the owned M1 compression; uniform interacting limit UNDETERMINED.
class_covered: Existing SPECULATIVE strict-cone scalar Wick quartic, normalized Haar T2, M1 zero-momentum occupation states j0 through4 only, z=i, no counterterm.
premises:
- explorations/conditional-build/lc-four-particle-2026-12-18.md
- explorations/conditional-build/lc-resolvent-2026-12-17.md
source_bridge:
  status: conditional
  reason: Finite scalar comparator; no native K95 state/domain/current transfer.
kill_condition: Exact failure of the registered compression/identity, not a physical kill.
---

# A positive four-particle block is not the full channel response

**ESTABLISHED on the fixed finite compression:** restoring its two-, six- and eight-particle channels changes the vacuum source weight from `9/2132` to `67650200577/3866953767764`, about4.14 times larger. The exact elimination adds a complex self-energy *and* the norm carried in the eliminated channels. **UNDETERMINED:** any cutoff-uniform bound or full interacting limit. This is neither a new quartic model nor a vacuum-diagonal counterterm variant.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `CONVENTIONAL_COMPARATOR`; [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE existing toy only. K95 held, K77 unused control. No matrix cell/intersection, SOURCE, grade, verdict, cap, priority or physical-choice change; no lane-B absorption.

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: registered exact coefficient/control test; actual_delta: ESTABLISHED in the declared class.

```gu-typed-objects
result: exact nested particle-channel Schur response
carrier: supplied scalar toy Fock states |j,j>, j0..4 LAYER=toy CHIRALITY=N/A
pairing: inherited positive free Fock pairing ON=finite-occupation-compression
real_structure: real scalar with independent complex annihilators
grading: particle number, not chirality
action_owner: comparator -- unchanged strict-cone Wick quartic
target: compressed vacuum excitation resolvent MAP-TYPE=projection
```

## Selection and frozen scope

LC411 was due; active bets each had17 runs remaining. Joint Witness has an owned finite matrix and a named missing-channel obligation. This step types that return before a uniform estimate; the alternative Positive Merge requires a same-action admitted response/current bridge. No unfinished T1 item was found on these current chains. [Criteria](../../lab/process/lc-channel-return-preregistration-2026-12-19.json) and forecast E/R/U=.80/.05/.15 were published before execution, with requirement/view metadata completed at98fa18a7f. They are algebra-informed, not blind physical odds. Outcome E, Brier .065. One attempt, no new guessed action variant.

Reuse [the four-particle owner](lc-four-particle-2026-12-18.md), including **all** its already-computed M1 matrix entries. The change is the resolvent question, not matrix rediscovery. This is the fixed `j=0,...,4` zero-total-momentum compression: it is not the whole finite-M Fock space, and its upper occupation boundary discards transitions to higher states. Observer/readout premise: inherited vacuum source response on the supplied Fock compression; no native observer or autonomous slice asserted.

## The return that a uniform estimate must control

On the excitation block, separate the four-particle state from the remaining two/six/eight states:

    H_exc = [[d,b*],[b,D]],  d=23/2,
    Sigma(z)=b*(D-z)^(-1)b,
    F(z)=d-z-Sigma(z).

Here `D` is Hermitian and `g4=3/4` is the vacuum-to-four source; the other vacuum source components vanish. At z=i,

    w4=g4/F(i),
    w_rest=-(D-i)^(-1)b w4,
    Gamma=||(D-i)^(-1)b||²=Im Sigma(i)>=0,
    ||w||²=g4²(1+Gamma)/|F(i)|².

These are exact finite-dimensional block identities. For a genuinely self-adjoint unbounded omitted block the same formulas require the stated resolvents and coupling domains; none is supplied for the infinite-cutoff toy. At general z with Im z>0 the identity is `Im Sigma(z)=(Im z)||(D-z)^(-1)b||²`.

For the owned matrix,

    b=(3,9,9/2)^T,
    Sigma(i)=(23812410681+2484923121 i)/5031765832,
    ||(H_exc-i)^(-1)g||²=67650200577/3866953767764.

The exact ratio to the four-only weight is `4006395211949/966738441941`. Both the denominator and the extra factor `1+Gamma` matter. Dropping either return or hidden-channel norm fails an exact check. The outer vacuum resolvent agrees with `[-i-g*(H_exc-i)^(-1)g]^-1`, verified directly from the complete five-state inverse.

No monotonicity in occupation cutoff, stabilizing effect or infinite-cutoff divergence follows from this one compression. The all-finite-cutoff positivity of the four-to-four block remains true. Its old exchange-only comparison remains a different operator. The exact finite bound `||w||²<=||g||²` is the ordinary z=i self-adjoint resolvent bound; it is not uniform in the original momentum cutoff when its source norm changes.

## Acceptance and continuation

[Probe](../../tests/program-focus/lc_channel_return_probe.py), [certificate](../../lab/process/lc-channel-return-certificates.json), [review](../../lab/process/hostile-reviews/2026-12-19-lc-channel-return-review.md). Seventeen exact checks replay the whole inherited interaction matrix, reconstruct both channels, verify imaginary-part and adjoint identities, and reject deletion of the return/norm factor. A finite exact identity is established; the limiting domain remains UNDETERMINED.

The next useful object is a uniform control of the actual channel self-energy and source reconstruction, including omitted sectors. The new formula identifies the combined quantity `g4²(1+Gamma)/|F|²` that needs control; separate estimates on its factors are sufficient approaches, not necessary individually. It supplies no uniform estimate. Do not infer convergence from a positive diagonal or launch another arbitrary occupation-cutoff sequence as a substitute. No further finite variant is selected here.

Accounting after acceptance: Joint Witness7->8/24,16 remaining; Positive Merge stays7/24,17 remaining. Counter411->412; LB264 unchanged. The authorized D2 preservation test follows as B412.

Plain English: the extra channels feed back into the response and retain part of its norm. Even this smallest owned example reverses much of the suppression seen when only the four-particle interaction was restored. This does not settle the infinite theory; it tells a future bound exactly what it must retain.
