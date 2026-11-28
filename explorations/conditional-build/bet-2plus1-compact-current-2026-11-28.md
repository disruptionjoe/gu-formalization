---
title: Horizontal compact primitive current on the actual hidden fermion resonance
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: BET-2PLUS1
tier: T2
expected_delta: Compute the actual resonant packet current for horizontal compact normal spin generators and distinguish geometric compensation
actual_delta: Horizontal compact primitive detection survives on the actual hidden packet; geometric compensation cancels this detector
class_covered: Existing completed K95 weighted wedge/SE flat-section reference with F=U=0, normal density jet b=H, nonzero constant chiral weights, full Dirac spinors and independent barred density rows; fixed-coframe primitive variations versus explicitly compensated normal geometric connection
premises:
- Draft p45 eq9.7 and p46 eq9.16-20 authenticate primitive connection and independent fields, not the selected completed NW/SE operator
- Reuse the accepted normal gamma-kernel resonant packet and its band-limited free evolution
- The adapted K95 normal Gram is (2,2,2,2,6,12,-2,-2,-2,-4); K77 is not transferred
- Compact normal Spin(6) x Spin(4) is a declared subgroup test, not a selected physical weak current
source_bridge:
  status: conditional
  reason: The physical primal and dual domains, observed current, compact gauge binding and mass-family map remain unselected; the source primitive variation acts on spin coefficients at fixed observation tensors
kill_condition: Exact cancellation of the full primitive horizontal current would defeat this detector; this test does not close the bet or a source claim
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Lane C context only; no scientific matrix or physics-ledger absorption
---

# Does compact, horizontal coupling hide the resonance?

program_target: BET-2PLUS1
tier: T2
expected_delta: Compute the actual compact horizontal current and geometric control.
actual_delta: The primitive detector survives on the accepted packet; simultaneous geometric compensation cancels it.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact borders
> conventional generation, weak-gauge and physical-quotient comparisons. Its
> result binds the named reconstruction and current, not Weinstein's native
> 2+1 mechanism without the action/domain/current/family bridge. Read
> [source-native routing](../../lab/methods/source-native-comparator-routing.md).

```gu-typed-objects
result: actual hidden-packet horizontal compact current
carrier: full complex Dirac S128; one-form plus scalar with H4/N10, q=(zeta_H,Gamma zeta,nu), hidden normal gamma kernel LAYER=ambient+observed BRIDGE=actual-q-and-primitive-current CHIRALITY=S-FULL-DIRAC
pairing: independent density-dual rows; optional representations through Kminus and Kplus ON=declared_carrier
real_structure: K95 adapted DeWitt Gram; primary Clifford-skew and comparator Clifford-self forms kept distinct; compact generators are real Lie combinations
grading: ambient chirality and temporal characteristic; neither is the physical mass-family map
action_owner: repository-construction -- existing completed weighted wedge/SE reference with source-authenticated primitive variation grammar
target: full primitive current under two distinct generator actions MAP-TYPE=intertwiner
```

## 1. Source and reuse boundary

Basis `834358df23e9a45f85ee5c20ec822a4f4d96b95e`. The [rendered draft extraction](../../lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md) records independent barred/unbarred fields and the candidate-strength operator. The [primitive-current audit](source-prescription-current-2026-11-13.md) holds g, epsilon, Clifford tensors and density fixed when varying `varpi` in `A=A0[g]+varpi`. It varies the spin connection on S-valued forms. It does not simultaneously vary the cotangent connection.

SC-GRP-02 ASSERTS the full U(64,64) parent (draft p25 eq3.32). SC-GRP-03 ASSERTS the maximal-compact/complex reduction intersection (p29 eq4.6). SC-META-53 at TOE01:22:30 remains UNCERTAIN on physical shielding and positivity. These are not a selected physical compact current. SC-OP-04 is candidate strength; SC-OP-05 admits unspecified SE rivals. The present completed nonzero-SE operator is not the uniquely printed theory.

The earlier [weak transport theorem](source-weak-action-transport-2026-11-13.md) already distinguishes fixed spin-only action F, simultaneous geometric action G and moving-Clifford covariance M. Its generic kernel classification is reused. The [resonant-current test](two-plus-one-resonant-current-2026-11-28.md) already computed a central normal current; its horizontal central control vanished. The [positive-current result](bet-2plus1-positive-current-2026-11-28.md) already makes the actual eigenpacket radical for the declared stationary conserved PSD norm class. No such theorem is reproved here.

The new calculation asks whether the **actual accepted packet**, rather than an arbitrary hidden vector, has a full current against **horizontal compact noncentral probes and a horizontal-only independent dual**. It changes the primal/dual polarization and removes two assumptions from the earlier concrete detector: central U(1) and a normal probe leg. It does not remove the physical-admission burden.

## 2. Exact vertex and readout

Write `R=(R_n)` for the accepted normal vector-spinor receiver, with

    Gamma_N R = sum gamma_n R_n/d_n = 0,  R_H=0, nu=0.

It is not the source-labeled imposter: its imposter extractor vanishes. The imposter has a nonzero normal trace tied to its observed horizontal trace.

For a horizontal covector xi and an even normal spin generator T, define

    v_T = Gamma_N(T W R).

Here T acts on spin coefficients only, with the form basis held fixed. The reconstructed NW symbol is

    A_w(xi) z = c(xi) z - xi Gamma z + J(c(xi) Gamma z - i_xi z).

The full primitive vertex on `(R,0)` has NW `A_w(xi) T W R`. NE and SE vanish because nu=0; SW vanishes because xi is horizontal and R is normal. This uses the complete current, not a selected entry. Normal even T commutes with W, while `Gamma W=Wsharp Gamma`.

Since `i_xi TWR=0`, Clifford anticommutation gives

    V_H = -xi v_T + J_H c(xi) v_T,
    Gamma_H V_H = 3 c(xi) v_T,
    Gamma_Y V = 12 c(xi) v_T,
    qV = (V_H, 12 c(xi) v_T, 0).                         (1)

For nonnull horizontal xi, c(xi) is invertible, so the literal horizontal output is nonzero exactly when v_T is nonzero. An augmented trace receiver is unnecessary for this detector. At central T=iI, v_T=0; this reproduces the earlier horizontal control rather than overturning it.

## 3. Actual compact generators

Normalize `e_n=gamma_n/sqrt(abs(d_n))`. For equal-sign pairs a<b, take

    T_ab = e_a e_b/2.

There are 15 generators in the positive six-plane and 6 in the negative four-plane. Each is anti-Hermitian in the coefficient control and skew for both owned Krein forms. This compact subalgebra contains no central iI generator.

At unit weights, the contraction defect is exactly

    v_ab = (gamma_b R_a - gamma_a R_b)/sqrt(abs(d_a d_b)). (2)

This follows by expanding Gamma(T R)=T Gamma R+[Gamma,T]R, not by a finite approximation. The exact probe evaluates (2), the full NW vertex and all q rows on the accepted R. The real and complex rank of the resulting 21-column map concern **one fixed packet**. Its kernel is not asserted to be a Lie subalgebra, a physical shielding algebra, or a common annihilator of all states.

The exact accepted packet gives:

| Test | Exact result |
|---|---:|
| Compact generator map, complex rank | 4 |
| Same map over real Lie coefficients, real rank | 5 |
| Fixed-packet real kernel dimension | 16 of 21 |
| Witness T03, coefficient norm squared of v | 4/3 |
| Witness horizontal vertex norm squared, xi=dx2 | 4 |
| Complete horizontal density-dual current in(3) | 4 |
| Each oriented compact su(2) ideal, real defect Gram | (4/3) I3 |

For the last row, any real nonzero combination of that ideal's three displayed generators has nonzero defect on this packet: its squared coefficient norm is `(4/3)(a1²+a2²+a3²)`. This is independent of which oriented ideal is later named left or right. It still does not identify either with a physical weak current. The witness uses spatial xi=dx2, transverse to the held fermion momentum axis1. No physical transverse-particle or BRST status is inferred from that coordinate choice.


The negative compact four-plane has two oriented su(2) ideals. The probe also computes both sets

    (T67 ± T89)/2, (T68 ∓ T79)/2, (T69 ± T78)/2.

Neither is called the physical SU(2)_L until the actual reduction and chirality convention select that identification. Their evaluation is a finite control, not another representation census.

For every admitted nonzero constant chiral weight pair,

    Gamma_N(T W R)=Wsharp Gamma_N(T R).

Wsharp is invertible. Thus a nonzero unit-weight detector persists; changing those weights cannot erase it. This is an algebraic coverage statement, not a normalized physical coupling prediction.

## 4. Independent horizontal dual and actual free packets

For a nonzero horizontal vertex u_H, choose the independent initial density-dual row `ell_h=u_h^dagger`, with all normal and scalar rows zero. Then

    ell V = sum_h u_h^dagger u_h > 0.                    (3)

The coefficient norm in this equality proves nonvanishing only. It is not a physical energy or probability. In either tensor-Krein convention the same row is represented by `bar_zeta_h = eta_h K u_h`; the probe checks the contraction with eta_h and K explicitly. No source Riesz law between independent fields is imposed.

The pointwise test extends to free reference solutions. On a compact Fourier annulus the owned time-normalized fermion generator and its density-dual are smooth finite matrices. Arbitrary independent dual initial rows extend by the adjoint ODE, even when subsequent dual evolution no longer remains horizontal. The accepted resonant eigenpacket R(k), a fixed generator and fixed nonnull horizontal probe have a continuous nonzero defect on a small momentum patch. A real smooth cutoff chi gives an integrated initial-time current proportional to `integral |chi|^2 ||u_H(k)||^2`. Parseval, a sufficiently large spatial cutoff and a short time cutoff yield a nonzero compactly tested bilinear response.

This establishes a current on matched free primal/dual packets coupled to an external primitive variation. It is not a fully coupled boson-fermion solution, a scattering amplitude or admission to the source's physical domain. The preexisting zero literal observation of R and autonomous free observed evolution remain true; **variation of the connection/current is a different test**.

## 5. The geometric compensation control

On covariant normal form components define, for the same pair,

    (L_ab R)_a = d_a R_b/sqrt(abs(d_a d_b)),
    (L_ab R)_b = -d_b R_a/sqrt(abs(d_a d_b)),

with other components zero. This is the dual vector action on coefficient components, not the same-index matrix of `[T,gamma_a]`. Then

    Gamma_N((T_spin+L_form)R)=T_spin Gamma_N R=0.         (4)

The complete horizontal vertex of this compensated connection has q output zero. The normal coefficient output can remain nonzero; this is not full current sterility for arbitrary normal barred rows. It only cancels the horizontal/q detector being tested.

Equation(4) is the already-owned Category G covariance, now checked on the same actual receiver and complete-vertex control. It shows why the spin-only and joint geometric constructions cannot be conflated. Treating a full-parent primitive variation at fixed g/epsilon as automatically including L_form would change the varied operator. Conversely the spin-only calculation does not invalidate an actually supplied correlated geometric connection or a moving-Clifford/epsilon construction. Such a construction needs its own source law, variational owner and physical current bridge.

## 6. Three-state return and next burden

- **ESTABLISHED:** the concrete current, compact-generator coverage and geometric compensation control above, with exact controls and the independent review recorded below.
- **RULED OUT at the inference level:** extending the central horizontal zero to all compact horizontal probes, or treating joint geometric covariance as the fixed-spin-frame primitive variation without a bridge.
- **NOT MODELED / UNDETERMINED:** the source-selected physical weak current, positive quotient, actual barred readout/domain, a measured third-family effect, its scale, and a chiral count. No source claim or complete action family is excluded.

The existing stationary-PSD result may be combined logically with this detector only under its exact packet-admission hypotheses: the same radical representative would change the retained current. This is useful additional input for that physical bridge, not a second proof or a new T1 acceptance of a quotient-class kill. No new physical choice or action is adopted; the historical 10/4/net6/0 grouping is unchanged.

Lane-C evidence stays outside the physics ledger and scientific matrix until a selected lane-B rederivation. The source/native readings, K95/K77 distinction and all survivors remain visible. Internal verification is [exact probe](../../tests/program-focus/compact_current_probe.py), [certificate](../../lab/process/compact-current-certificates.json), [evidence](../../lab/process/bet-2plus1-compact-current.json) and [independent review](../../lab/process/hostile-reviews/2026-11-28-compact-current-review.md).

## 7. Verification

381 exact new controls and 110 reused prerequisite checks cover complete vertex rows, both Clifford pairings, all21 compact basis generators, both oriented su(2) ideals, all-weight algebra control, and geometric/central controls. A sign error in the initial covector compensation implementation was caught by the exact trace check and corrected before acceptance; the displayed dual-action signs are the verified ones. The uniform weight statement follows the written even/odd algebra, not the single numerical weight control. Packet extension and physical/source limits are separately reviewed prose. No novelty-to-world claim or fully coupled quantum calculation is made.
