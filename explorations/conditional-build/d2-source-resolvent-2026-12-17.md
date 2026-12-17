---
title: Native metric-source spectral support and an exact D2 mass-pencil response
status: exploration
doc_type: structural-result
created: '2026-12-17'
basis_revision: d70c8a23c0cbb8ec0a11d8cfd6045dda397dfa54
program_target: LB-CLASS
tier: T2
expected_delta: Identify native metric-source spectral support and exact diagnostic response before a finite-coupling inverse.
actual_delta: ESTABLISHED P_n squared equals 4q on the native source span and its principal-plus-mass response is rational; full D2 inverse remains UNDETERMINED.
class_covered: Local native D2 metric source with nonnull base normal; response formula only for the inherited constant-coefficient principal-plus-mass diagnostic.
premises:
- explorations/conditional-build/d2-normal-transfer-2026-12-17.md
- explorations/conditional-build/d2-normal-kernel-2026-12-16.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
source_bridge:
  status: conditional
  reason: Native symbol identity and explicitly delimited diagnostic, not full D2 dynamics or SOURCE.
kill_condition: A native source violating P_n squared b equals 4q b refutes the registered identity.
missing_object: Same-domain finite-coupling coupled inverse with geometric transport, interactions and admissible fibre integration.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The metric source sees one spectral pair, not the entire connection spectrum

**ESTABLISHED:** for the native transverse metric response b=Q_n b2 and any nonnull base covector n,

    P_n² b = 4q b,       q=n^t G^-1 n != 0.

On the invariant source-generated span V=span{b(p),P_n b(p):p a metric amplitude}, the already-owned principal-plus-mass diagnostic has the exact response

    (kappa I+z P_n)^(-1) P_n b
        = (kappa P_n b-4q z b)/(kappa²-4q z²),                    (1)

for nonzero kappa, away from the displayed poles. This is an inverse on V, not on the whole connection carrier. It supplies neither a boundary prescription nor the inverse of the actual variable-coefficient coupled D2 equations.

**UNDETERMINED:** the full finite-coupling inverse, its uniform fibre bound and an admitted coupled domain. They remain the continuation object, not an outcome supplied by (1).

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `INTERNAL_STRUCTURAL_ONLY`. Held K95; K77 unused existing control. No SOURCE, grade, scientific matrix/intersection, ledger verdict, cap, priority or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: native source spectral identity and response; actual_delta: ESTABLISHED. observer_readout_premise: not applicable to this local coefficient calculation.

```gu-typed-objects
result: native metric-source spectral support and diagnostic response
carrier: real connection one-form coefficients, faithfully complexified, and basic metric amplitudes LAYER=ambient CHIRALITY=N/A
pairing: inherited indefinite Hodge mass and Clifford scalar-trace W ON=local-linearized-fields
real_structure: primary-minus real connection carrier; complexification for Fourier symbols
grading: inherited Clifford even/odd parity, not physical chirality
action_owner: repository-construction -- existing D2 native coefficients; diagnostic explicitly omits lower background terms
target: native invariant source span MAP-TYPE=intertwiner
```

## 1. Selection, authority and what was not dispatched

Ordinary B405 follows the completed general normal transfer at d70c8a23c. Previous comparison identified uniform finite-coupling inversion and fibre integration as the next substantive boundary. What changed is a proved image formula for the native source, which makes its spectral support computable. The full coupled inverse is still not typable as a global solution operator: the metric row is basic and fibre-integrated, and its coupled domain is missing. The D2 exterior follow-up caps are unchanged; no exterior computation is dispatched here.

The selected precursor is the **existing diagnostic** in [normal-kernel section5](d2-normal-kernel-2026-12-16.md), with exactly its native P, mass kappa and source. It is not a new candidate action or a claim that lower coefficients vanish. This is LB-CLASS structural prerequisite work, not a class-C hosting proof or a reason to reopen a packet. Higher expected impact does not make the unavailable coupled domain ready.

[Preregistration](../../lab/process/d2-source-resolvent-preregistration-2026-12-17.json) was published as f765c6d79 before computation. E/R/U=.75/.05/.20 was proof-informed by the inherited pair/graph algebra. The registered question is the source identity and exact diagnostic response, not existence of a full D2 inverse. Outcome ESTABLISHED, Brier .105. The inherited null-Gram metric is reused as a supplementary interpretation control; it is not a tuned example or an additional forecast target.

## 2. Universal source identity

Work in the adapted orthogonal frame of [normal transfer](d2-normal-transfer-2026-12-17.md), with n=r e^0, nonzero diagonal entries m_a and q=r²/m_0. Leg0 denotes the normal, either sign. For one transverse base leg j and fibre leg A,

    b_j=gamma_0 gamma_A/(4m_0),
    b_A=m_A gamma_0 gamma_j/(4m_0 m_j).

The longitudinal part of b2 has already been removed by Q. Let P_0 denote the native matrix for the coordinate covector e^0; P_n=rP_0. The preceding owner exhibited

    x_j=-gamma_A/8,       x_A=-m_A gamma_j/(8m_j),
    P_0 x=b.

A second application of the same Clifford anticommutator formula gives

    (P_0 b)_j=-gamma_A/(2m_0),
    (P_0 b)_A=-m_A gamma_j/(2m_0 m_j),
    P_0 b=(4/m_0)x.

At every output leg outside {j,A}, the contributions from the j and A inputs cancel; all those output legs vanish. Hence P_n² b=4q b for each native pair and therefore for their arbitrary linear combination. The geometric reference affects those coefficients, not the identity. This proves the statement for all metric amplitudes and general nonnull base normals, rather than extrapolating finite controls.

V is invariant, P_n is invertible on V, and its complex eigenvalues there are contained in the pair satisfying lambda²=4q. For a nonzero b both spectral projections are nonzero: b is even, P_n b is odd and nonzero, so they are linearly independent. This is spectral support of a local coefficient source, not a physical normal-mode count. The much larger connection carrier has other spectral blocks.

## 3. Exact response and contracted Schur term

On V, (kappa I+zP_n)(kappa I-zP_n)=(kappa²-4qz²)I. This gives (1). Other blocks can have their own singularities; (1) neither claims global invertibility nor excludes homogeneous solutions outside V.

Let H(p,p')=b(p)^t W b(p'), the same H=-B/8 now owned. Use the formal derivative symbol z, not a Fourier covector, and the inherited variational signs

    M3=P_n b,       N3=-M3^t W,       P_n^t W=-W P_n.

The source parity gives b^t W P_n b'=0. Thus

    M3^t W (kappa I+zP_n)^(-1) M3
          = -4q kappa H/(kappa²-4qz²).

The mixed contribution to A-N E^(-1)M is consequently

    Delta S(z) = -4q kappa z^6 H/(kappa²-4qz²).                  (2)

The metric block A is not supplied or replaced by (2); this is just the exact mixed-source contribution in the diagnostic. Its high-normal limit recovers kappa z^4 H, including the previously owned cancellation of degree five.

The order of limits matters. With h=1/kappa and fixed finite z,

    Delta S = -4q h z^6 H/(1-4q h² z²).

For the scalar multiplier of H, taking high |z| first gives leading z^4/h, whereas taking h->0 at fixed z gives -4q h z^6. More precisely, the iterated limits of the scalar multiplier h DeltaS/z^4 are 1 and 0 respectively; the matrix-valued limits are H and 0. This exact native-source diagnostic explains why the two coefficient expansions cannot simply be interchanged. It is not a uniform remainder estimate for full D2.

## 4. Poles, frequency convention and what cancellation hides

For real nonzero kappa:

- q<0 (timelike normal): the formal-z poles are imaginary, z=+-i kappa/(2 sqrt(-q)). With z=i omega, they lie at real Fourier frequencies omega=+-kappa/(2 sqrt(-q)). A real-frequency pole is an ordinary on-shell resonance in this diagnostic, not by itself a growth or physical instability claim. It does not exclude retarded or distributional inverses.
- q>0 (spacelike normal): the formal-z poles are real, z=+-kappa/(2 sqrt(q)); there are no real-omega poles in this particular source pair. That fact supplies no well-posedness of the full system.

For a nonzero b, the numerator in (1) cannot vanish at either source pole because its even and odd parts are nonzero. On the two-dimensional cyclic span the forcing P_n b has a nonzero component outside the range of the singular pencil. These are genuine forced-response poles in the diagnostic. Boundary/contour prescriptions and lower-term coupling could change the relevant problem and are not chosen here.

The inherited metric y=eta+ww^t/16, w=(1,1,0,0), with n=e0 supplies an especially useful control: the source map has rank6 while its entire H matrix vanishes. Equations(1)-(2) then distinguish a **nonzero meromorphic connection response** from a **zero contracted metric correction** for every off-pole z in this diagnostic. This is consistent with [null mixed Euler response](d2-null-mixed-2026-12-15.md). A vanishing indefinite quadratic contraction is not a source-suppression theorem. Nothing in this observation removes the poles of the connection response or makes the full field equation regular there.

## 5. Actual D2 and the next discriminating step

The actual connection block is P^i nabla_i+kappa I+V_Tstar, with moving projectors and background multiplication, as in [kernel-lower sections3-5](d2-kernel-lower-2026-12-16.md). It is coupled to the metric row and its fibre integration. Neither V_Tstar nor transport is asserted to preserve V. Their omission is exactly the diagnostic ceiling, not a physical approximation adopted by this run.

The cheapest next native check is **whether the owned lower background connection operator preserves V, or leaks out of it**, with its background and coefficient order fixed first. If it preserves V, the rational response may admit an exact small matrix completion. If it leaks, the image must be enlarged before any source-restricted inverse or uniform bound is claimed. Full finite-h control still requires a certified background and admitted domain; an order-h leakage result would bind only that order. This is a clearer readiness test than attempting an unspecified global inverse.

The source identity and its null-Gram control link to the rule ledger's coupled-operator/domain obligation as ESTABLISHED coefficient constraints; physical admissibility, positivity and canonical tilt/trace typing remain UNDETERMINED. No source or particle claim changes.

## Acceptance and closeout

[Probe](../../tests/program-focus/d2_source_resolvent_probe.py), [certificate](../../lab/process/d2-source-resolvent-certificates.json), [specialist review](../../lab/process/hostile-reviews/2026-12-17-d2-source-resolvent-review.md). Exact replay covers 145 checks plus240 inherited projector checks: all thirty native pair slots for both normal signs, all-amplitude off-diagonal/oblique response, symbolic inverse and limit checks, explicit pole incompatibility, a wrong-sign denominator control and the inherited null-Gram source. No full Lean formalization or external certification is claimed.

Counter405->406, LB259->260; discovery bets unchanged. No scientific matrix-cell/intersection/shrinkage, grade, ledger verdict, SOURCE, cap, priority or physical-choice movement. The complete inverse remains UNDETERMINED; the native source spectral identity and diagnostic response are ESTABLISHED. No Joe decision is required.
