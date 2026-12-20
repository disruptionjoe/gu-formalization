---
title: The oscillatory connection sector has no common invariant core
status: exploration
doc_type: structural-result
created: '2026-12-20'
basis_revision: e7fc893269ed0eefbb456a91250f5bad6c966bbb
program_target: BET-POSITIVE-MERGE
tier: T1
classification: CONVENTIONAL_COMPARATOR
expected_delta: Classify the maximal common invariant oscillatory restriction and retained views.
actual_delta: ESTABLISHED core dimension zero; native admission remains UNDETERMINED.
class_covered: SPECULATIVE S128^6 frozen pair N6 and C4(T45), common invariant complex linear subspaces with one positive conserved form for every real lambda.
premises:
- explorations/conditional-build/lc-connection-merge-2026-12-17.md
- explorations/conditional-build/lc-merge-positive-2026-12-19.md
- explorations/conditional-build/lc-merge-visibility-2026-12-20.md
source_bridge:
  status: conditional
  reason: Frozen coefficient pair, not a same-action solution domain or physical adjoint.
kill_condition: Zero core closes this static restricted-state route only; no original bet-wide kill.
---

# Restricting states does not rescue this frozen pair

**ESTABLISHED:** C alone has a256-dimensional oscillatory sector, but its maximal subspace invariant under both N and C is zero. **RULED OUT in this class:** a nonzero complex linear invariant restriction supporting one strictly positive conserved Hermitian form for every L_lambda=-iN-lambda C. **UNDETERMINED:** a fixed full generator, time-dependent forms, nonlinear admission and native D2 solution/domain transfer.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE lane C, K95 held; K77 unused control. No action variant, physical domain or norm adoption, scientific matrix/ledger/SOURCE verdict, cap or priority change. No lane-B absorption.

program_target: BET-POSITIVE-MERGE; tier: T1; expected_delta: invariant restricted-state core; actual_delta: ESTABLISHED zero core in the declared pair.

```gu-typed-objects
result: maximal common invariant core inside the imaginary-spectrum C sector
carrier: six complex S128 outputs of E1920 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: hypothetical positive Hermitian form on an invariant restriction, auxiliary coordinate dagger ON=frozen-coefficient-quotient
real_structure: independent complex amplitudes with rational real Clifford coefficients
grading: predictive coordinate blocks, not physical particle grading
action_owner: repository-construction -- frozen principal generator plus owned connection variation
target: linear invariant admission MAP-TYPE=restriction
```

## 1. Selection and novelty

LC431 is due: Positive Merge9/24 has15 runs remaining, Joint Witness10/24 has14. The existing rule selects Positive Merge. No unfinished Tier1 was identified on the selected chains. Native L1/L2 continues next ordinary B432.

The earlier [full-form test](lc-merge-positive-2026-12-19.md) and [visibility result](lc-merge-visibility-2026-12-20.md) concern all states, including quotienting null data. They explicitly leave restricted initial states open. Here the changed discriminator is the **maximal common invariant restriction**, determined from the existing pair rather than choosing another norm or connection. No action-derived restriction is claimed. This is a bounded owner-lineage novelty check, not an exhaustive corpus claim.

[Preregistration](../../lab/process/lc-merge-restriction-preregistration-2026-12-20.json) was published at166a3feac before computation: E/R/U=.85/.02/.13 for exact classification, not for a nonzero surviving space. E occurs; Brier .0398. The computation terminates after one closure step, within the768-step bound. No guessed action variant.

## 2. Which sector can carry a C-skew positive form?

Use exactly the natural quotient coordinates z=(f,a,b,c,d,e), each S128, with original O=(f,a,b) and q±=(f,a±b). The inherited two-sided coordinate certificate proves Z is onto; the26-check full-form probe is replayed at closeout. The owned pair descends from the E1920 fixture via the same readout Z; the probe rechecks NZ=Z N6 and CZ=Z C4(T45).

Evolution is L_lambda=-iN-lambda C for real lambda. On a fixed complex linear invariant subspace, conservation of one positive Hermitian form for every lambda implies N is self-adjoint and C is skew-adjoint for that form. In particular C is diagonalizable with imaginary spectrum on that subspace. This is not a test of any one fixed L_lambda.

The inherited exact minimal polynomial is

    (x²-1/8)(x²+1/8)(x⁴-49x²/288+1/64).

For y=x² the last factor has discriminant -2783/82944<0. Its roots are not real, so it supplies no purely imaginary eigenvalues. The only allowable C eigenvalues are ±i/sqrt8. Thus every such positive invariant restriction lies inside

    Vosc = ker H,                 H=C²+I/8.

This implication uses finite-dimensional positivity and the spectral theorem, not the physical adjoint of a native solution space. The projector onto Vosc is explicitly

    Posc=-(2/121)(8C²-I)(576C⁴-98C²+9I).

Exact checks: Posc²=Posc, CPosc=PoscC, HPosc=0, tracePosc=256. Independent row reduction gives rankH=512. Therefore imPosc=kerH and dim Vosc=256. C alone is a genuine control: its square is -I/8 there, and averaging any positive form over its periodic flow gives a C-invariant positive form. We do not adopt that form.

## 3. One N application defeats the restriction

Exact rational Clifford elimination produces a6-by12 block matrix W with

    W [ H ; HN ] = I_6.                         (1)

All blocks act on S128. The [certificate](../../lab/process/lc-merge-restriction-certificates.json) stores W and the stacked matrix; multiplication checks the identity exactly. Pivots are invertible Clifford blades, so each pivot accounts for a full128-dimensional spinor block, not merely a scalar rank estimate.

Consequently, Hv=0 and HNv=0 imply v=0. Any N-invariant subspace of kerH satisfies both equations on every vector and is therefore zero, even before imposing C invariance. Equivalently HN restricted to Vosc is injective: **every nonzero vector of the oscillatory sector leaves it under N**. This is stronger than finding one leaking vector, but says nothing about decay or growth for a particular combined L_lambda.

| Constraint stage | Independent spinor rows | Remaining complex dimension |
|---|---:|---:|
| H v=0 | 4 | 256 |
| H v=0 and HN v=0 | 6 | 0 |

The full common closure via row multiplication by N and C gives the same zero result in one step. Original O and both q± consequently have rank0 on the surviving common core. No nonzero original view is retained. This is a restriction of states, unlike the prior quotient of all states.

## 4. Verification and scope

[Probe](../../tests/program-focus/lc_merge_restriction_probe.py):21 grouped exact checks, inherited native intertwiners and dependency hashes, C polynomial and discriminant, explicit projector/rank, row-operation witnesses, direct left inverse (1), C-only sector control (positivity follows by the analytic averaging argument) and planted wrong-sign/omitted-N failures. An initial test-development assumption that the C-only sector had128 dimensions failed; exact trace and four independent full-spinor H rows independently give256. No criterion or forecast was changed.

[Lean](../../Lean/GUFormalization/LCMergeRestriction.lean) checks the abstract two-map left-inverse implication and arithmetic. It does not formalize Clifford multiplication, the full native fixture or the spectral theorem. [T1 review](../../lab/process/hostile-reviews/2026-12-20-lc-merge-restriction-review.md) records two specialists and a hostile review; acceptance is internal, not external-expert certification.

This closes common positive **linear invariant restrictions** for this frozen pair and all real connection amplitudes. It does not close a fixed combination of the generators, a time-dependent form, nonlinear/on-shell constraints, or a changed action-owned generator/domain. It does not test the original instantaneous positive-merge/composition kill criterion and does not kill the bet. Do not repeat full-space common static norm, full-state null quotient or strictly positive common-form invariant-restriction searches on this pair. A proper invariant restriction followed by a radical quotient (an invariant subquotient) is not classified here and remains UNDETERMINED; this caveat does not schedule it. A new test needs an authenticated changed dynamical/domain discriminator; native U01 remains the ordinary-B priority.

Accounting: counter431→432; Positive Merge9→10/24,14remaining; Joint10/24 unchanged; LB279 unchanged. Eight U01 obligations unchanged, E1 unspent, December26 checkpoint unchanged. No scientific matrix-cell or ledger movement.
