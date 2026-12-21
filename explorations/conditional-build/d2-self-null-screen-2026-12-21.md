---
title: Native quadratic-null seeds and their principal-generated interaction
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 5724f87f6dd3bfef2eccd7e8372b07062752baba
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test the native quadratic-null cone as a necessary gate for exact noninteracting continuation.
actual_delta: ESTABLISHED a three-dimensional real quadratic-null seed subspace and explicit nonzero interaction of a principal image; actual coupled continuation UNDETERMINED.
class_covered: Fixed B437/B442 real 33-column native image seed family at its reference point, original D2 quadratic interaction and principal symbols only.
premises:
- explorations/conditional-build/d2-clock-compatibility-2026-12-21.md
- explorations/conditional-build/d2-quadratic-source-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native reconstructed-action coefficient calculation, not a solution, physical domain or SOURCE claim.
kill_condition: No absence theorem for other quadratic-null sectors or actual nonlinear solutions.
---

# Quadratic self-interaction can vanish, but propagation remains the test

**ESTABLISHED:** the inherited 33-dimensional real connection seed family contains the three-dimensional subspace

    S = span_R {2 e² gamma0 gamma1, -2 e² gamma1, -2 e² gamma0},

on which the full native quadratic interaction N(v,v) vanishes identically. These are independent native columns 3,4,5 in the existing image basis, not newly fitted vectors. The superscript2 is the adapted-frame one-form leg, not the basic spacetime coordinate x²; the frame is specified below.

**ESTABLISHED:** a principal image of the second seed has nonzero self-interaction. In the inherited normalization,

    [3 N(P1(-2 e² gamma1), P1(-2 e² gamma1))]_(e⁰ gamma0) = 3520.

Thus these particular null seeds do not by themselves give a linear sector closed under all the tested principal actions. This is a coefficient fact, not an obstruction to all exact noninteracting solutions: derivatives of a constrained solution need not be independently specifiable, and actual propagation uses the full reduced equation, not P1 alone.

**UNDETERMINED:** any nonstationary native connection solution staying in a quadratic-null family and satisfying the integrated metric equation. No L1/L2 obligation closes. No finite-h nullity, full lower-term invariance, conserved J, or solution existence is inferred from a pointwise seed.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell, ledger, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: exact real self-null coefficient subspace and principal-image interaction
carrier: inherited 33 real primary-minus connection image columns LAYER=ambient CHIRALITY=N/A
pairing: original ordered wedge/Clifford interaction, no new positive form ON=local-coefficient-seeds
real_structure: real Clifford grades1,2 modulo4 in the inherited K95 frame
grading: Clifford grade and exterior form degree, not physical counts
action_owner: repository-construction -- unchanged D2 own-wedge quadratic term
target: initial-point quadratic null cone MAP-TYPE=restriction
```

program_target: LB-CLASS; tier: T2; expected_delta: native self-null feasibility; actual_delta: ESTABLISHED explicit seeds, actual propagation open.

## 1. Selection and reuse

B465 follows the [exact metric primitive](d2-metric-first-integral-2026-12-21.md). The target remains actual nonstationary coupled solutions, not another finite initial-jet cancellation. A solution w of the full linearized connection equation with N(w,w)=0 pointwise would solve the full connection equation T=Tstar+w exactly, since the connection residual is quadratic. It would still have to satisfy the original integrated metric equation. This motivates testing an inexpensive necessary coefficient condition before claiming such a route.

[B442](d2-quadratic-source-2026-12-21.md) already owns the complete symmetric bilinear tensor on B437's independent image columns. Its rank30 component proves that some compatible interactions are nonzero; it does not say every nonzero seed self-interacts. We reuse that tensor and its native derivation. The general single-one-form cancellation below is elementary exterior algebra, not a new theorem. This run extracts its explicit occurrence in the owned family and checks the principal-image limitation. The declared search covers these owners, not the entire repository.

[Preregistration](../../lab/process/d2-self-null-screen-preregistration-2026-12-21.json) was published at `730cb5072` before the search. E/R/U=.70/.15/.15 for existence of a nonzero real coefficient seed; readiness-informed. All33 coordinate seeds were tested. The three witnesses made the optional two-coordinate and definite-combination searches unnecessary. No failed optimization is used as evidence.

## 2. Original interaction, normalization and exact witnesses

Use B442's adapted pseudo-orthonormal frame, with Gram signs

    (-,+,-,+,+,+,-,-,-,+,+,+,+,+).

Here gamma_a² is the corresponding sign. Exterior leg1 is the inherited fibre normal; leg0 is the clock. The original action gives

    N(U,U)=-(2/3) *^-1 [Theta U U + U U Theta - U Theta U].

The stored B442 tensor is 3 times the polarization
`B(U,V)=N(U+V,U+V)-N(U,U)-N(V,V)`; its diagonal is therefore **6N(U,U)**. The new direct probe computes **3N(U,U)** from ordered exterior/Clifford products and checks twice that output against every inherited diagonal. No scalar-product interpretation is used.

The complete coordinate scan finds zero exactly at indices3,4,5. In Clifford bitmask notation the fields are respectively

    {(leg2, mask3):2}, {(leg2, mask2):-2}, {(leg2, mask1):-2}.

Their preimage seed masks in B437 are4,5,6. The full fields above, not merely their preimages, are the tested image columns. Independence follows from their distinct Clifford masks at the common leg.

For any U=alpha X with alpha a scalar one-form and X a matrix coefficient, every term UU and U Theta U contains alpha twice in its exterior product. Hence each vanishes. In particular all linear combinations of the three displayed fields have N(U,U)=0, regardless of their noncommuting Clifford coefficients. This argument also holds pointwise for a varying common one-form; it does not make that ansatz solve the differential equation. The six pair polarizations are checked directly against the stored tensor.

## 3. Principal action is not enough to preserve that cancellation

Use the inherited native symbol, with signs eta_a,

    (P_j U)_a = -eta_j sum_(b distinct from a,j)
                         eta_b {gamma_a gamma_j gamma_b, U_b},

with no contribution from the longitudinal input b=j. Its action is computed on all three seeds for j=0,1, retaining every output leg. Four of these six images remain single-leg and have zero N; two have12 nonzero components and14 nonzero components of N. Complete sparse outputs are in the certificate.

For v=-2e² gamma1, P1v is one of the latter. Besides the component3520 in the opening statement, its 3N coefficient at e² gamma2 is12672. A nonzero result in either coordinate suffices. This is full native N on that vector, not just one selected term of the interaction. Homogeneity, polarization and sign-flip controls detect normalization mistakes.

This is **not** a propagation theorem or a class-level no-go. P_j is a principal coefficient; it is not the solved normal generator. Lower geometric terms, the actual small-h background, kernel reconstruction and derivatives of moving frames remain compulsory. There could be a smaller or derivative-constrained solution family, a larger null variety, or a different invariant ansatz. No claim is made about any of those.

## 4. Transfer boundary and next discriminator

The tested columns are leading normal-image seed values. An actual finite-h compatible field includes its reconstructed kernel component q=-C_h^-1 D r, with q=O(h) at fixed frequency. N(r,r)=0 does not imply N(r+q,r+q)=0: the cross and q² terms must be checked. Nullity is an equality and is not protected merely by continuity.

Even an actual field with N(w,w)=0 must solve the full linearized connection equation everywhere. And an exact connection solution must separately obey the full metric condition E_g=partial_t J=0 from B464; there is no automatic metric cancellation here. The coefficient subspace dimension3 is neither a physical mode count nor evidence that ten metric conditions can be satisfied.

The next discriminating step for this shortcut is therefore **the actual reconstructed kernel/normal derivative and first nonzero variation of N(w,w)** on these seeds, including background and geometric transport. A principal-only null vector is insufficient; do not spend another run listing more such vectors without that propagation test. If that test is not ready, the general constant-J nonlinear realization remains the main unresolved target. U03 follow-ups remain deferred; E1 unspent/not ready; eight full U01 obligations unchanged.

## 5. Verification and accounting

[Probe](../../tests/program-focus/d2_self_null_screen_probe.py), [certificate](../../lab/process/d2-self-null-screen-certificates.json):53 exact checks. They replay all33 inherited diagonal outputs through independent ordered products, verify the entire null subspace by polarization, and retain all six principal images and both nonzero sources. No linear program was needed, no statistical evidence is used, and no Lean or external certification is claimed. [T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-self-null-screen-review.md) checks native typing and inference limits.

Outcome ESTABLISHED for the registered coefficient existence question; Brier .135. This is not successful native solution construction. Counter465 to466, LB304 to305, bets14/14 unchanged; LC467 retains precedence. No scientific matrix or ledger movement.
