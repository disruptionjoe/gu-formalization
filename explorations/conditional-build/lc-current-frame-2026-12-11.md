---
title: A simultaneous current correction needs more than the declared tensor-symbol tangent
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: BET-2PLUS1
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
expected_delta: Test the joint moving-current correction against one fixed formal insertion tangent, not another kernel census.
actual_delta: ESTABLISHED an exact coefficient separator for the declared 372-coordinate insertion tangent; action-derived geometric compensation remains UNDETERMINED.
class_covered: Held K95 E1920 split-reference coefficients, O384 canonical moving record, unchanged lower L; insertion-only tensor-symbol tangent with block-diagonal form/scalar slot changes, common spin bivectors and independent covector mixing.
premises:
- lab/process/lc-current-frame-preregistration.json
- explorations/conditional-build/lc-moving-flux-2026-12-10.md
- explorations/conditional-build/d2-common-functional-2026-12-08.md
- explorations/conditional-build/e2-action-adjoint-2026-12-08.md
source_bridge:
  status: conditional
  reason: Local completed-coefficient current, not a SOURCE-selected physical observer, admitted state or family-count map.
kill_condition: A separator binds only the declared insertion tangent at the held reference; no SOURCE, physical-current or bet-wide exclusion.
---

# The missing current correction has a component outside this formal tangent

program_target: BET-2PLUS1

tier: T2

expected_delta: test simultaneous insertion-image membership at fixed evolution.

actual_delta: exact coefficient separator ESTABLISHED; physical compensation UNDETERMINED.

**ESTABLISHED:** one exact coefficient of the required first current correction is outside the entire declared insertion image. **UNDETERMINED:** whether an actual same-action geometric response or restricted admitted tangents supply it. No physical current or state has been selected.

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification: `INTERNAL_STRUCTURAL_ONLY`. Read `lab/methods/source-native-comparator-routing.md` and its source-native pointers. This coefficient diagnostic does not adjudicate SC-GEN-53 or derive a physical family count.

## Criteria, selection and reuse

This is the due LC slot331. BET-2PLUS1 had2remaining slots, versus1each for the other active bets. Its existing continuation asks for simultaneous current/readout variation. [Criteria and forecast](../../lab/process/lc-current-frame-preregistration.json) were published in `134fdabfd` before native computation: E/R/U=.65/.20/.15, attempt1 for current-insertion-compatibility. ESTABLISHED means a certified nonzero residual outside this tangent; RULED OUT would mean an exact compensating jet contradicts that diagnostic hypothesis. Neither outcome would decide physical current existence.

Reuse the [moving-flux result](lc-moving-flux-2026-12-10.md), which computed the uncorrected jets, and [moving-view-current](moving-view-current-2026-11-29.md), which already derived the compatibility formula. The [native joint current](native-joint-current-2026-12-01.md) tests a different fixed normal tensor-symmetry/graph problem. This run computes a new joint **insertion-image membership**, not another static or co-moving kernel census, and makes no novelty claim for the general linear algebra.

```gu-typed-objects
result: exact first-jet insertion-image separator
carrier: complex E1920 with O384 record LAYER=ambient BRIDGE=held-completed-coefficients CHIRALITY=S-FULL-DIRAC
pairing: independent dual eta Q u and eta Q N_a u; no positive star ON=coefficient-task
real_structure: held rational K95 Clifford coefficients; complex primal and independent dual
grading: scalar/oneform slots and Clifford blades, not physical generations
action_owner: repository-construction -- D2/E2 local current; no SOURCE action identification
target: formal insertion tangent at fixed L and canonical Q transport MAP-TYPE=linear
```

Layer0: **insertion-only variation is not a passive frame change**. The former changes a current coefficient while keeping the evolution/readout transport fixed. The latter transforms all three and preserves the original descent defect. Actual D2 metric variation is a third object, including lower, frame, source and boundary terms. No bridge equating these objects is asserted.

## Frozen linear comparison

Use the owned O,J with OJ=I, P=I−JO, and U'=LU. Canonical moving records have Q=VOU^-1 for invertible record-basis V. All five principal insertions N1,…,N5 initially descend: ON_aP=0. Their first compatibility condition is

```
O (dot N_a + [N_a,L]) P = 0,     a=1,…,5.
```

The coefficient family fixed before computation is

```
dot N_a = [S,N_a] + sum_b c_ba N_b − sum_b c_b0 N_b N_a,
N_0=I,    b=0,…,13.
```

The last term is the derivative of time normalization `(A^0)^−1 A^a`. S permits an arbitrary scalar14×14 one-form slot matrix, a separate scalar-slot scaling, and a common spin bivector on all15 slots. There is no one-form/scalar mixing. Covector coefficients in columns0,…,5 are independent. The same S and time column apply to all five currents.

| Coordinate group | Count |
|---|---:|
| One-form slot matrix | 196 |
| Scalar-slot scaling | 1 |
| Common spin bivectors | 91 |
| Five current covector columns | 70 |
| Shared time covector column | 14 |
| **Total formal coordinates** | **372** |

These are redundant coordinates, **not** a rank, number of physical choices or adopted datum. They are enlarged relative to a tied spin/tensor frame variation because the entries are independent. They are **not** the source's full U(64,64) spinor-frame freedom (SC-GEO-51), nor proved to exhaust metric/section variations. No extension of this family was made after seeing the result.

## Exact native certificate

[Probe](../../tests/program-focus/lc_current_frame_probe.py), [certificate](../../lab/process/lc-current-frame-certificates.json). Expand all coefficients in the owned rational Clifford basis. The joint system is Bx=b, where B contains the compressed formal insertion derivatives and `b_a=−O[N_a,L]P`.

The functional extracting

```
(a=1, record block=1, input slot=1, blade mask=7)
```

annihilates **every one of the372 columns**, while its value on b is **−3/2**. Indices are zero-based; mask7 denotes gamma_(0,1,2). Equivalently the uncorrected current jet has +3/2 there, and the declared insertion tangent cannot supply its negative. This is an exact one-coordinate left-null certificate. It works over either real or complex coefficients and needs no numerical rank or Gaussian-elimination estimate.

The implementation enumerates15321 image-support coefficient rows; the joint union with the target has15525 rows. These are coefficient counts, not ranks. The N1 component alone settles joint incompatibility; this run does **not** assert a separate exclusion for each of N2,…,N5. A different admitted input class may annihilate this functional; no such restriction is chosen here.

**ESTABLISHED:** nonmembership of the required joint correction in this specified formal insertion tangent. This is a constrained coefficient result retained inside LC, not a physical no-go or an exclusion of all geometric current laws.

## Why a passive frame is a different question

For u_tilde=R u,

```
N_tilde=R N R^-1,
L_tilde=dot R R^-1 + R L R^-1,
Q_tilde=Q R^-1.
```

Then the transported current-defect condition transforms covariantly. At R(0)=I and S=dot R(0), the extra `[S,N]` in dot N cancels the extra `[N,S]` from L_tilde. Thus a mere re-expression never erases a pre-existing defect. The probe checks this cancellation and a nonzero finite static defect on exact2×2 controls. This is a coordinate identity, not a newly derived gauge law.

Conversely, unconstrained dot N=[L,N] cancels the first jet algebraically. The native control checks that identity. It changes the insertion; it is neither derived from the action nor adopted. The new certificate locates one component which a genuine correction would have to supply beyond the tested tangent.

## What remains and next condition

D2 specifies a genuine metric composition differential; its integrated solution response is not supplied by this formal tangent. Its same-action connection variation at fixed geometry changes lower terms, not the principal matrices. Actual simultaneous geometry, evolving lower operator, moving evaluation, full spinor-frame structure, and derived admitted tangents remain distinct possibilities requiring their own owners and bridges. A finite-time conserved physical current additionally needs its domain and flux law.

The next informative input for **this bet's current route** is an evaluated same-action current/readout variation on an owned coupled background, or a derived class of allowed hidden tangents. Neither is manufactured here. No further formal-frame enlargement or repeat kernel census follows automatically. The tilt/trace generator question still needs its recorded differentiable boundary realization; this LC result does not supply it or use a D/E wave. Requirements(i)–(iii), SOURCE adjudication and the physical-choice budget are unchanged.

Plain English: moving the record requires its current to change too. One necessary piece of that change cannot come from the specific tensor-symbol adjustments tested here. This sharpens what a real dynamical correction must contain, without ruling out such a correction or selecting a state. The best next test on this route is the actual action-derived current response on the same admitted histories.

## Verification and accounting

24 exact checks pass on generation and full replay: initial descent, all five prior witnesses, all372 separator contractions, nonzero target, unrestricted commutator control, normalization derivative, passive covariance synthetic linear-system controls and a corrupted-annihilator rejection. [Internal T2 review](../../lab/process/hostile-reviews/lc-current-frame-2026-12-11.md) checks the implementation and claim ceiling; it is not an external or Lean certification. Input hashes are pinned in the certificate.

Forecast ESTABLISHED, Brier0.185, first registered attempt on this requirement. LC331→332, BET-2PLUS1 22→23/24; LB counters unchanged. No bet-wide kill, matrix/ledger absorption, SOURCE status, pillar grade, priority, packet-cap or physical-choice change. Existing source-native family/imposter and physical-observer bridges remain UNDETERMINED.
