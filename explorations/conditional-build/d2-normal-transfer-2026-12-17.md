---
title: Universal D2 nonnull-normal coefficient transfer
status: exploration
doc_type: structural-result
created: '2026-12-17'
basis_revision: 2c8b83a1f29a6c3d1918d3c2a531517c1598d1f9
program_target: LB-CLASS
tier: T1
expected_delta: Extend the diagonal-axis transfer to arbitrary metrics in A and nonnull base normals.
actual_delta: ESTABLISHED H_y,xi equals minus one eighth of B_y,xi on the declared class.
class_covered: Leading local reconstructed D2 coefficients; split-preserving metric y, nonnull base covector xi, real symmetric metric amplitudes.
premises:
- explorations/conditional-build/d2-fourth-normal-2026-12-16.md
- explorations/conditional-build/d2-regulator-class-2026-12-16.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
source_bridge:
  status: conditional
  reason: Same reconstructed D2 local coefficients only; no physical domain or SOURCE bridge.
kill_condition: Exact off-diagonal or oblique counterexample to H=-B/8.
missing_object: Uniform finite-coupling coupled inverse and admissible fibre integration.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The normal-image projection preserves the native transverse response

**ESTABLISHED:** on A={y:y00<0, spatial block positive definite}, for every base covector xi nonnull for y and every pair of real symmetric metric amplitudes p,q,

    H_y,xi(p,q) = b2(p)^t W Q_xi b2(q) = -B_y,xi(p,q)/8.

Here B is the inherited normalized fixed-connection curvature coefficient and H is the leading large-kappa coefficient of the eliminated fourth-normal term. The normal projector is retained, not replaced by an identity on the entire connection carrier. This closes the previously diagonal/axis-only bridge. It does not equate the full operators or their asymptotic expansions.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `INTERNAL_STRUCTURAL_ONLY`. Held K95; K77 unused control. No grade, SOURCE, ledger verdict, scientific matrix/intersection status, cap, priority or physical-choice change.

program_target: LB-CLASS; tier: T1; expected_delta: universal nonnull-normal transfer; actual_delta: ESTABLISHED. observer_readout_premise: not applicable to this coefficient calculation.

```gu-typed-objects
result: universal leading D2 normal coefficient transfer
carrier: local real symmetric metric amplitudes and native connection coefficients LAYER=ambient CHIRALITY=N/A
pairing: inherited real Clifford scalar trace and mass Gram W ON=local-linearized-fields
real_structure: real Lorentzian metric and real Clifford coefficients
grading: inherited Clifford grade
action_owner: repository-construction -- unchanged D2 own-wedge action
target: normalized bilinear coefficient identity MAP-TYPE=not-a-map
```

## Selection and preregistration

Ordinary B404 follows LC connection-merge. Previous comparison favored completion of the global zero locus; that theorem is now complete. What changed is that its fixed-connection coefficient has a useful general sign/zero classification, while transfer to the eliminated coefficient remains diagonal/axis-only. This could affect which leading eliminated terms a positive regulator can cancel. The bridge is owned but uncomputed and wins over another census or untyped physical-domain proposal. It supplies a coefficient bridge, not a matrix-cell status change; class-C hosting and the empty-class obligations remain open.

[Preregistration](../../lab/process/d2-normal-transfer-preregistration-2026-12-17.json) was published at d83b78d31 before computing. E/R/U=.45/.15/.40 was informed by diagonal controls and covariance, not blind. Outcome ESTABLISHED; Brier .485. One symbolic wave, fixed rational controls, no new regulator or normal census.

## 1. Definitions and inherited normal decomposition

Use the [fourth-normal owner](d2-fourth-normal-2026-12-16.md) and [regulator-class comparison](d2-regulator-class-2026-12-16.md). The normal connection matrix P_xi is W-skew; its zero eigenspace is semisimple in this nonnull class by the [normal-kernel theorem](d2-normal-kernel-2026-12-16.md). Q_xi is the W-orthogonal projection onto its image, including zero on longitudinal one-form components. The two asymptotic statements are distinct: the fixed-connection coefficient is -(39/2) h B; the eliminated fourth-normal coefficient is H/h+O(1), at the inherited fixed local normal and large-kappa limit h=1/kappa. The identity concerns B and H only. It does not interchange normal-frequency and h limits or establish a uniform remainder.

Choose an orthogonal base frame whose leg 0 is parallel to y^-1 xi, and an orthogonal DeWitt fibre frame. Leg 0 denotes the normal, and need not be timelike. Write the fourteen nonzero diagonal metric entries as m_a; xi=r e^0 with r nonzero. Multiplication of P by r does not change Q. Clifford generators obey gamma_a^2=m_a. The normalized mass Gram on a coefficient (a,M) is scalar(gamma_M^2)/m_a. No spinor state pairing is being selected.

## 2. Native pair and an explicit range preimage

Let j be one of the other three base legs and A a fibre leg. The native spin connection response to a unit horizontal-curvature fibre displacement in the (0,j;A) slot is

    b_0 = -gamma_j gamma_A/(4 m_j),
    b_j =  gamma_0 gamma_A/(4 m_0),
    b_A =  m_A gamma_0 gamma_j/(4 m_0 m_j).

The arbitrary native response is a linear combination of these pairs, with the curvature-displacement coefficients (including the factor r) supplied by the same geometric reference connection. This is the owned native connection formula, not a new connection candidate.

For transverse coefficients, the inherited normal matrix acts as

    (P x)_a = -sum_{b != a,0} {gamma_a gamma_0 gamma_b, x_b}/(m_0 m_b).

Set

    x_j = -gamma_A/8,  x_A = -m_A gamma_j/(8 m_j),

with all other x zero. The Clifford anticommutator vanishes if its vector index differs from a,0,b. For the two nonzero output legs it gives

    (P x)_j = gamma_0 gamma_A/(4 m_0),
    (P x)_A = m_A gamma_0 gamma_j/(4 m_0 m_j).

Thus the transverse part b_perp is in image P for every nonzero m_a. Consequently Q b=b_perp. This is the universal step; rational controls do not stand in for it. The longitudinal component is removed, and Q is certainly not the identity on arbitrary connection inputs.

Distinct (j,A) pairs have orthogonal coefficient/Clifford-mask support. Each pair contributes two equal terms to the mass Gram:

    <b,Qb> = -m_A/(16 m_0 m_j) - m_A/(16 m_0 m_j)
             = -m_A/(8 m_0 m_j).

Polarization gives the cross-amplitude identity.

## 3. Identification with B and frame independence

Let R_0j be the reference linearized curvature endomorphism and F_0j=R_0j^t y+y R_0j its fibre displacement. Its y-trace is 2 tr R_0j=0. Therefore the trace-reversed fibre metric evaluates as

    K_y(F_0j,F_0j) = tr((y^-1 F_0j)^2).

This is exactly the Cartan-defect trace in B. In the normal-adapted frame only curvature pairs (0,j) survive. If F_0j=sum_A c_jA e_A, the fixed-connection quadratic form is

    B = sum_{j,A} m_A c_jA^2/(m_0 m_j).

The pair calculation gives H=-B/8, and polarization gives the asserted bilinear identity. The reference metric eta need not remain diagonal in this frame: it determines the coefficients c, while the algebraic identity holds for every c. A change of frame transforms the base one-form, fibre and Clifford legs together. Hence adapting to xi loses no nonnull normal or metric in A. The proof does not assume simultaneous diagonalization of eta and y.

## 4. Exact controls and failure controls

The [probe](../../tests/program-focus/d2_normal_transfer_probe.py) independently builds the general native connection response and compares all 100 bilinear entries with the curvature implementation of B for ten symmetric amplitudes per case:

| Metric / normal | y-inverse norm of xi | rank H |
|---|---:|---:|
| preregistered off-diagonal y / e0 | -3/7 | 6 |
| same y / e0+e1 | 1/7 | 6 |
| eta / e0 | -1 | 0 |
| diag(-2,3,5,7) / e0 | -1/2 | 6 |
| eta+ww^t/16, w=(1,1,0,0) / e0 | -17/16 | 0 |

The probe also checks all thirty abstract pair preimages on the oblique frame, a symbolic mass-Gram identity, and rejects the wrong sign, missing factor and a null-normal control. The last control's zero H does not erase the separately owned nonzero mixed Euler output in [d2-null-mixed](d2-null-mixed-2026-12-15.md).

Reproduce with `uv run --offline --with sympy --with numpy --with scipy python tests/program-focus/d2_normal_transfer_probe.py --verify` (set UV_CACHE_DIR to a writable installed cache if needed). The [certificate](../../lab/process/d2-normal-transfer-certificates.json) records complete matrices and dependency hashes. Limited Lean arithmetic checks are explicitly smaller than this analytic theorem.

## 5. Consequence and next boundary

For the same nonnull-normal bilinear coefficient, vanishing and exact positive-weight cancellation transfer between B and H by the nonzero scalar -1/8; sign is reversed. Linear functionals on matching coefficient coordinates transfer with the same normalization. Do not infer full curvature-form equality or physical positivity from one normal, nor identify a zero invariant projection with a zero tensor. The [global zero theorem](d2-global-zero-2026-12-17.md) retains its own class, full-coefficient and integrability qualifications.

The most informative next step is the **uniform finite-coupling coupled inverse and admissible fibre integration**, with the inherited cap/authority check first. The present coefficient bridge supplies no uniform inverse near null normals, no interchange of fibre integration with elimination, and no evolution-preserved boundary domain. A divergent leading term can still have an integrable finite-h completion. No capped exterior is reopened.

## Acceptance

Exact probe and replay, limited Lean controls, required T1 internal reviews and process gates are recorded in the [review](../../lab/process/hostile-reviews/2026-12-17-d2-normal-transfer-review.md). Existing typed-carrier audit defects remain baseline rather than being declared green. Counter advances 404 to 405; LB-CLASS runs 258 to 259; discovery bets unchanged. No Joe decision is required.
