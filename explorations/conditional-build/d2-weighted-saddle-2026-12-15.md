---
title: Mixed-order variational blocks force a paired saddle restriction
status: exploration
doc_type: structural-result
created: '2026-12-15'
basis_revision: 2a089dd9ee1178de61302a819937a88da6f8a23f
program_target: LB-CLASS
tier: T1
expected_delta: Prove the structural paired-inertia theorem and authenticate its native D2 coefficient application.
actual_delta: ESTABLISHED active inertia(6,6) of the weighted local D2 variational coefficient, independently of its unknown metric4 block.
class_covered: Real variational local coefficient blocks with orders gg<=4, mixed<=3, TT<=1 and nonzero rank mixed top; D2 fixed inherited Kerr-Schild point and base covector dt, zero matter.
premises:
- explorations/conditional-build/d2-null-mixed-2026-12-15.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
source_bridge:
  status: conditional
  reason: Fibrewise reconstructed D2 variational density coefficient, not a same-domain integrated physical pairing or class-C hosting bridge.
kill_condition: Counterexample to the paired-inertia assertion within its fixed variational/order hypotheses; no physical positivity mechanism is killed.
missing_object: Same-domain fibre-integrated coupled realization and canonical/current/state interpretation.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The mixed block fixes a saddle sector without knowing the metric block

**ESTABLISHED:** a real variational coefficient with block orders(4,3,1) and an invertible rank-r mixed minor has a weighted leading active restriction with inertia(r,r). Its metric fourth-order block can be arbitrary. The existing D2 mixed minor supplies r=6 at the fixed Kerr-Schild point: **six positive and six negative coefficient directions**.

**UNDETERMINED:** physical energy, physical-state positivity, Hamiltonian stability, canonical reduction, the integrated field equations and class-C membership. An indefinite variational symbol is not a ghost or instability theorem. No physical norm, measure, domain or state is adopted.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 only an existing control. No SOURCE, grade, ledger verdict, scientific matrix-cell status, cap, bet, priority or physical-choice change.

program_target: LB-CLASS; tier: T1; expected_delta: structural weighted-inertia bridge; actual_delta: ESTABLISHED active paired sector; observer_readout_premise: not applicable.

## 1. Selection and what this adds

Fresh basis2a089dd9e, ordinary B382; prior T1 accepted, LC383 next. No new domain/regulator or class-C hosting input has appeared. The prior result distinguished a zero leading gg coefficient from a nonzero mixed map at one point. This run extracts the **general block-order consequence**, retaining the unknown gg block rather than computing another point, clock or Taylor coefficient. It avoids the unsupported assumption that correcting that block alone can make this particular unreduced weighted coefficient positive.

[Preregistration](../../lab/process/d2-weighted-saddle-preregistration-2026-12-15.json)3b9a86957 preceded exact computation. Forecast E/R/U=.85/.05/.10, outcome E, operational Brier .035. The congruence was expected elementary algebra; this verification forecast is excluded from blind discovery calibration. The test includes authenticating the native dual and order hypotheses, not just replaying an abstract matrix identity.

It supplies no matrix decision: positivity of this weighted density coefficient is not established as a necessary P1 requirement. It does give the coupled-block interpretation of the existing native rank certificate and keeps the missing integrated/domain bridge explicit. No capped exterior is reopened; earlier documentary port dispatch is not repeated.

```gu-typed-objects
result: paired inertia of a weighted local variational coefficient and native D2 active restriction
carrier: complex Fourier amplitudes of real metric6 and connection6 variations LAYER=ambient CHIRALITY=N/A
pairing: second variation of native real density, using actual trace-dual tests ON=primitive-local-amplitudes
real_structure: real primitive fields with Fourier conjugate-pair reality; primary-minus grade1 connection tests
grading: auxiliary derivative weights metric2 connection1; top orders4,3,1
action_owner: repository-construction, unchanged D2 Sw plus SF at zero matter
target: active local coefficient inertia, not a physical inner product MAP-TYPE=restriction
```

## 2. Structural theorem and Fourier sign

Let p and t be real primitive amplitude blocks of a real variational density. Freeze coefficients at one point and one real base covector xi. Suppose the gg row has order<=4, the mixed row<=3, and TT<=1. Select r metric and r connection directions for which the actual mixed dual matrix C is invertible. Let A=A^T be the restriction of the metric fourth-order coefficient, with no sign assumption.

With formal real-derivative mixed row C partial^3, its variational adjoint row has coefficient -C^T partial^3. Under partial->i R xi, these become -i R^3 C and +i R^3 C^T. The leading fourth-order metric factor is real. Apply the positive real amplitude rescaling

    D_R=diag(R^-2 I_p,R^-1 I_t).

Then the restricted frozen coefficient has the limit

    D_R H(R xi) D_R -> S = [[A, i C^T],[-i C, 0]].

At each fixed finite parameter value where the local coefficients exist, lower coefficients vanish in this limit: gg orders<4, mixed<3 and TT<=1. In particular TT contributes at most R/R². No uniform simultaneous h->0 and R->infinity limit is asserted. These weights are an auxiliary bookkeeping device dictated by the displayed orders, not an energy norm, a selected regulator or an amendment of the class-C derivative-order clause.

For S, set t=-i z. Its Hermitian quadratic form becomes

    p* A p + 2 Re(z* C p).

Now put z=C^-T(w-Ap/2). This invertible congruence makes the form exactly2 Re(w* p), with matrix [[0,I],[I,0]]. The invertible substitution p=v_++v_-, w=v_+-v_- gives2||v_+||²-2||v_-||². Hence inertia(S)=(r,r,0), independent of A. The same proof uses C^-* and the adjoint congruence T* S T for complex Hermitian A. The inertia count is over complex Fourier amplitudes, not a count of real canonical coordinates.

The assertion is for the selected active2r-dimensional complex Fourier restriction, not an invariant subspace under the full operator. The full form may have additional positive, negative or zero directions. It is not claimed to have total inertia(r,r) when other amplitudes remain. The phase shift is a cosine/sine relative phase of real Fourier modes; it does not replace the real fields by independently adopted complex fields.

**Essential hypothesis:** a degree2 TT block survives this scaling. For example [[2,1],[1,2]] is positive despite a nonzero mixed entry. Thus neither mixed rank alone nor arbitrary order assignments imply the saddle. The native TT order is part of the bridge being checked.

## 3. Native D2 application

The [primitive-order owner](d2-principal-order-2026-12-13.md) establishes gg<=4, gT/Tg<=3 and exact TT<=1 for the unchanged bosonic primitive action. The [full primitive blocks](d2-primitive-blocks-2026-12-12.md) authenticate the variational transpose and retain geometric second-chain terms. Zero matter is the background; taking zero fermion amplitudes gives the declared bosonic restriction. Unknown finite-h gg coefficients, including same-action geometric contributions, remain in A. Their value is not required.

At the [fixed inherited point](d2-null-mixed-2026-12-15.md), y=eta+ww^T/16 with w=(1,1,0,0), xi=dt, the mixed map has rank6 and is independent of Tstar and kappa at its top derivative order. Its six independent metric columns are p11,p12,p13,p22,p23,p33. The same six output rows from its certified minor have complementary one-form duals with matching grade1 Clifford generators. These are allowed real primary-minus connection tests.

Do **not** identify those output coordinates with a Euclidean dual. The [probe](../../tests/program-focus/d2_weighted_saddle_probe.py) multiplies each actual complementary one-form/Clifford test by the full Euler covector and takes the native real normalized trace. All36 pairings agree with the diagonal dual-factor conversion. The resulting mixed dual minor is

    det C = 4913/391378894848000000 != 0.

Therefore the active local weighted coefficient restriction has inertia(6,6), regardless of the unknown A. This statement does not require the leading gg zero or extend it to finite h. Indeed the structural result still holds if the full finite-h A at the point is nonzero. It is conditional only on the already-declared local background/coefficient existence, not a numerical continuation to kappa12.

## 4. Why this is not a physical negativity result

The metric amplitude p is basic on X, while connection amplitudes depend on Y. Its metric Euler row involves fibre integration. Accordingly this calculation is a **fibrewise variational density coefficient**, not a completed mixed-dimensional PDE operator on a common domain. A pointwise restriction does not prove the integrated operator has the same inertia, nor allow arbitrary fibre-dependent metric perturbations.

The four base gauge-symbol directions of the preceding map are not a complete canonical constraint algebra. Other constraints, boundary laws, nonlocal admissions and the true physical pairing remain separate. Negative directions of an action Hessian are not automatically negative norms, growing modes, unbounded Hamiltonian energy or failed hyperbolicity. In particular this is not a replacement for the requested state/current/boundary realization and does not strengthen an old frozen-fermion no-go by silent transfer.

What it **does** settle is narrower and useful: changing only the gg top coefficient cannot make the retained active(4,3,1) variational density symbol definite. A proposed simplification must explain what happens to the mixed map, its admitted amplitude sector or the stated order structure; modifying A alone cannot do it. This is a conditional algebraic restriction, not a demand that physical viability require definite S.

## 5. Verification and continuation

[Certificate](../../lab/process/d2-weighted-saddle-certificates.json):63 exact checks. These cover actual trace-dual conversion, arbitrary-block congruence controls, Fourier transpose signs, scaling orders and the degree2-TT countercontrol. The universal theorem is the symbolic block argument, not extrapolation from the finite A controls. [Lean](../../Lean/GUFormalization/D2WeightedSaddle.lean) checks three arithmetic facts only; [T1 reviews](../../lab/process/hostile-reviews/2026-12-15-d2-weighted-saddle-review.md) check native bridge and interpretation separately.

No new background, action candidate, density or physical norm was introduced. Scientific cells/intersections/shrinkage and bets remain unchanged. B382->383, LB242->243; the next slot is LC, with Positive Merge having21 remaining versus Joint Witness20.

Plain English: the coupling, not the unknown metric block, forces a paired saddle in this auxiliary local coefficient. This makes another gg-only repair test unnecessary. The next substantive native step needs the same-domain integrated system or an independently supplied admitted-amplitude law; the due LC slot proceeds under its existing selection rule.
