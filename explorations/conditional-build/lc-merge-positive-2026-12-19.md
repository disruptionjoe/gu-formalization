---
title: No common positive conserved form on the rank768 merge closure
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: 4bf0e6c8dc834fbeb04803189b8a48120a1b9060
program_target: BET-POSITIVE-MERGE
tier: T1
classification: CONVENTIONAL_COMPARATOR
expected_delta: Decide common positive conservation for the existing N6 and C4(T45)
  quotient.
actual_delta: 'RULED OUT common positive metric: connection generator has a nonzero
  positive-square invariant subspace of rank256.'
class_covered: SPECULATIVE frozen rank768 quotient of E1920 under the fixed pair N6,C4(T45);
  all real lambda, one fixed Hermitian positive G, auxiliary dagger.
premises:
- explorations/conditional-build/lc-connection-merge-2026-12-17.md
- explorations/conditional-build/lc-conserved-merge-2026-12-16.md
source_bridge:
  status: conditional
  reason: Frozen auxiliary coefficient quotient; no actual perturbed on-shell D2 operator,
    current or solution domain.
kill_condition: Exclude only common positive conservation on this frozen pair; no
  original bet-wide merge/composition kill.
---

# Closing the readout does not make its two generators jointly positive

**RULED OUT in the declared class:** a single strictly positive Hermitian form conserved by every `L_lambda=-i B_N-lambda B_C` on the owned rank768 closed quotient. The connection term alone has real eigenvalues `±1/sqrt(8)`, each with multiplicity128, so cannot be skew-adjoint for a positive form. This fails before imposing any view-norm constraints or asking for uniqueness. **UNDETERMINED:** positive realization of a full on-shell D2 operator/domain.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.


Held K95; K77 control only. Classification: `CONVENTIONAL_COMPARATOR`. SPECULATIVE lane C; no matrix/ledger absorption without lane-B re-derivation. No physical norm, action, boundary choice, datum, SOURCE, grade, cap or priority change.

program_target: BET-POSITIVE-MERGE; tier: T1; expected_delta: common positive conserved form; actual_delta: RULED OUT by exact spectral certificate in this frozen class.

```gu-typed-objects
result: scoped nonexistence of common positive conserved coefficient metric
carrier: rank768 joint predictive quotient of the frozen E1920 coefficient carrier LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: auxiliary positive coordinate dagger and hypothetical Hermitian G ON=finite_quotient
real_structure: arbitrary complex amplitudes; inherited rational Clifford operators
grading: no new chirality or physical polarization
action_owner: conventional-comparator -- frozen D2-derived principal plus one off-shell connection variation
target: common conservation for all real lambda MAP-TYPE=intertwiner
```

## Selection and prior work

Counter415 is LC due. BET-POSITIVE-MERGE has17 runs remaining and BET-JOINT-WITNESS16, so the existing selection rule chooses the former. The native B414 result was closed first at `4bf0e6c8d`; this result is not a substitute for its solution/domain continuation. No Tier1 unfinished item displaced. T1 depth is used for this scoped exclusion: two independent specialist reviews and a limited Lean core.

[Preregistration](../../lab/process/lc-merge-positive-preregistration-2026-12-19.json) was published at `04ef77d80` before inspecting the matrix entries or running the screen. E/R/U=.35/.50/.15; outcome R, Brier .395. The stated rule stops at an exact spectral obstruction. No feasibility solver, commutant census, norm tuning or guessed action was run.

At basis `4bf0e6c8d`, [conserved merge](lc-conserved-merge-2026-12-16.md) owns a positive conserved family on the rank512 N-only quotient with both original minimum-quotient norms fixed. [Connection merge](lc-connection-merge-2026-12-17.md) shows this quotient is not autonomous under C4(T45), and gives the minimal common rank768 closure. Its natural coordinates retain the old four readouts and add two; its normalized row coordinates are equivalent by an owned invertible map. This test uses that exact pair, with no additional term or parameter fitted.

## Conservation convention

For one fixed G=G†>0, conservation under all real lambda is

    L_lambda† G+G L_lambda=0
       iff B_N†G=G B_N and B_C†G+G B_C=0.

The first term is multiplied by -i; the second is not. Therefore real spectrum is the necessary screen for B_N, while purely imaginary spectrum is necessary for B_C. Treating both as self-adjoint would ask a different question. Separate admissible spectra would still not prove a common G exists.

With covariance Sigma=G^-1 the original costs would be `q_plus Sigma q_plus†=q_minus Sigma q_minus†=I256`, where q± are the original view maps transported to the closed quotient. Since common positive conservation fails without these extra constraints, no choice of cross-correlations or quotient normalization can restore it on the same full quotient.

## Exact screen and obstruction

Write N=B_N and C=B_C in the inherited natural six-block coordinates. Each block acts on the complex128-spinor module. Exact Clifford arithmetic gives

    N²=I/2,
    m_C(x)=(x²-1/8)(x²+1/8)(x⁴-49x²/288+1/64).

The minimal-polynomial calculation uses exact scalar Krylov elimination in the faithful Clifford block algebra, not numerical eigenvalues. The decisive certificate does not depend on minimality. Define

    P=(2/23)(8C²+I)(576C⁴-98C²+9I).

Direct multiplication verifies

    P²=P,       P≠0,       CP=PC,       C²P=P/8,
    tr(P)=256,              tr(CP)=0.

P is an algebraic projector, not asserted orthogonal in the supplied coordinate norm. Since the complex spinor representation is faithful, these are identities on the actual rank768 quotient. The carrier is the full complex Dirac S128, where the even-dimensional nondegenerate complex Clifford algebra is a full matrix algebra. Each nonempty blade anticommutes with an invertible Clifford generator, including the top blade, so has trace zero; scalar blocks have trace128 times their scalar coefficient. An idempotent has rank equal to trace, so rank P=256. On im P, the distinct roots of x²−1/8 give real eigenvalues±1/sqrt8. Trace CP=0 gives equal multiplicities128.

Suppose G>0 and C†G+GC=0. For any nonzero v in im P,

    (Cv)†G(Cv) = -v†G C²v = -(1/8)v†Gv < 0,

contradicting positive definiteness. In fact C²v=v/8 ensures Cv≠0, so both quadratic values are strictly positive. This is the explicit certificate of infeasibility; it does not rely on an SDP or a heuristic spectrum. Every G satisfying the C-conservation equation must be null on an eigenvector with nonzero real eigenvalue, so none can be strictly positive.

## Controls and proof boundary

[Probe](../../tests/program-focus/lc_merge_positive_probe.py) and [certificate](../../lab/process/lc-merge-positive-certificates.json) provide26 exact assertions: inherited dependency hashes, normalized/natural inverse maps, RN/RC intertwining, N², C minimal polynomial, projector identities/rank, and planted sign/normalization errors. The prior N-only positive-control probe and its fixed-view cost identities are replayed unchanged. This checks that the correct mixed self/skew convention rejects the enlarged pair without falsely rejecting the earlier N-only case.

Run `python tests/program-focus/lc_merge_positive_probe.py --verify` for deterministic replay. The [Lean core](../../Lean/GUFormalization/LCMergePositive.lean) formalizes only the scalar positivity contradiction and basic counting, not the Clifford representation, quotient closure or full analytic statement. [T1 review](../../lab/process/hostile-reviews/2026-12-19-lc-merge-positive-review.md) independently checks the certificate and scope; no outside certification is claimed.

## What is closed and what survives

The cone of **strictly positive common conserved forms** on this full fixed quotient is empty. Thus the suggested uniqueness-by-commutant and view-tomography tests on this pair do not arise. Additional view norms can only further restrict an already empty feasible set. This is not evidence that all positive merge problems are impossible.

The original bet concerns positive extension and staged/direct merging under a declared operation. Their existing coefficient classifications are untouched. This test rejects the stronger common-dynamics requirement on one pair; it neither supplies a forced negative Gram direction for the original instantaneous merge nor refutes its composition law. The original bet-wide kill criterion is therefore not newly met; status stays active, runs7→8, remaining16.

A single fixed full L_lambda, a smaller invariant admitted domain, a time-dependent form or a completed on-shell operator is a different problem, **UNDETERMINED here**. Do not reinterpret this result as growth of the full native theory or as an adopted restriction. In particular, spectral growth of C alone does not establish growth of each -iN-lambda C. No extra experiment on those variants is hidden in this run.

Lane-B re-derivation would need same-action on-shell generator/readout/current/domain maps, then an exact conserved-form test in that declared native class. The present off-shell pair is not such a bridge. Stop repeating common-positive-form searches on this pair; revisit only with a changed owned operator or domain discriminator, not a new norm guess.

Accounting: counter415→416, LB267 unchanged; both active bets now have16 runs remaining. Existing selection rules handle the future tie; no priority change. Native ordinary B continuation remains the coupled solution/constraint/current/boundary-domain obligation.

Plain English: adding the connection term makes the observations self-contained, but it destroys the possibility of one positive norm conserved by both terms. The obstruction is exact and appears before any choices about the two view norms. This is a useful limit of the frozen model, not a physical positivity verdict for GU.
