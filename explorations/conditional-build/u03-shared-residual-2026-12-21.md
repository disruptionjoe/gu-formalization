---
title: W2 and own-wedge stationary germs agree through their third coefficient in the held dictionary
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 6ef8772bf02d1fc191b153a84767860aa6979766
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Authenticate the U03 common frame and compare the first three stationary coefficients.
actual_delta: ESTABLISHED exact agreement of sources and first three branch coefficients; full U03 identification UNDETERMINED.
class_covered: K95 homogeneous constant-base geometry, identity displacement dictionary, native oriented Hodge and primary-minus real form; analytic germs at h=0.
premises:
- explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md
- explorations/conditional-build/source-action-endpoint-cubic-2026-11-27.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Comparison of two reconstructed action recipes, not SOURCE identification.
kill_condition: Finite coefficient agreement cannot establish equality of the germs or transfer W2 continuation.
---

# The two stationary germs agree to third order; their identification remains open

**ESTABLISHED:** in the same authenticated homogeneous frame and identity displacement dictionary, the W2 and own-wedge source forms coincide. Their unique analytic stationary branches have the same coefficients of h, h² and h³. Consequently the own-wedge residual on the W2 branch is O(h³); no sharper order is established here because the mass term is T/h.

**UNDETERMINED:** equality at higher orders, equality of the actions or full residual maps, own-wedge closure in W2's real59 subspace, a shared finite-h branch/fold, and U03 as a full identification. This comparison supplies no new native time-dependent solution or constraint-preservation estimate. Eight U01 obligations remain open; E1 remains unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: shared-frame finite-order comparison of stationary germs
carrier: full homogeneous End(S128)-valued connection forms on K95, real u64,64 LAYER=ambient CHIRALITY=N/A
pairing: native real trace/form pairing and oriented Hodge ON=connection-coefficients
real_structure: primary-minus real skew coefficients in the inherited Clifford frame
grading: Clifford and exterior degree, analytic h order, no physical particle grading
action_owner: repository-construction -- W2 and D2 own-wedge kept distinct
target: identity displacement dictionary on common homogeneous geometry MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: bounded U03 comparison; actual_delta: ESTABLISHED finite-order agreement, full identification UNDETERMINED.

## 1. Readiness, registration and scope

The [atlas U03](../../docs/construction-atlas.md) names a shared invariant geometry but an uncomputed residual comparison. The existing [W2 exact producer](../../tests/program-focus/source_action_deep_algebra.py) and [homogeneous geometry](../../tests/program-focus/source_action_deep_geometry.py) supply the necessary common frame. Its exterior/Clifford multiplication, curvature, covariant exterior derivative and Hodge operations can evaluate the own-wedge formula without assuming its real59 closure. The first three W2 coefficients are already authenticated in the [cubic owner](source-action-endpoint-cubic-2026-11-27.md).

Joe's December20 authority allowed one bounded U03 run if this frame was ready, without follow-ups before the checkpoint. The prior readiness inspection rejected repeated metric-fourth and fifth-normal tests as already owned. No new native harmonic inverse estimate was ready for acceptance; the main L1/L2 continuation remains the actual coupled convergence problem. This run uses the independent ready comparison rather than consuming another duplicate symbol calculation.

[Preregistration](../../lab/process/u03-shared-residual-preregistration-2026-12-21.json) was published at `f5a8e982f` before computation. E/R/U=.80/.01/.19, readiness-informed, one attempt, at most60 controls. The registered finite comparison is ESTABLISHED whether the coefficients agree or disagree; it is not a forecast of full equivalence. Brier .0762. Source agreement and the common leading t1 are already stated in own-wedge dynamics section3 and are authenticated here, not counted as new. The evaluated second- and third-coefficient cross-construction comparison was not supplied by these owners.

## 2. One explicit frame, with no fitted normalization

Use the inherited rational adapted frame in which the diagonal Gram is

    (1,1,1,-1,-16,8,24,48,8,8,-8,8,-8,-8),
    oriented volume = 196608.

Indices0..3 are horizontal, index4 is the vertical trace, and indices5..13 are vertical shape directions. This is a different index ordering from recent off-section probes; no slot numbers are copied between them. The inertia is (9,5). Clifford generators square to the displayed Gram entries. Exterior and Clifford masks retain their literal values.

The coefficient dictionary is the identity on the full ambient connection forms in this frame. The real skew test is the inherited primary-minus condition. Phi3 is the sum of e^a wedge e^b wedge e^c gamma_a gamma_b gamma_c over a<b<c; Theta=*Phi3, with this same oriented volume. B is the inherited spin Levi-Civita connection. Curvature and D_B are computed from its exact nonholonomic homogeneous geometry, not by setting derivatives of invariant fields to zero. This builds the own-wedge operations in W2's frame; no component scale is adjusted to produce agreement.

The own-wedge equation on the compatible reference is

    E_w(T)=T/h+J+P T+N_w(T,T),
    J=*^-1[-(Theta F_B+F_B Theta)],
    P T=*^-1[-(Theta D_B T+D_B T Theta)],
    N_w(T,T)=-(2/3)*^-1(Theta T²+T²Theta-TThetaT).

These are [the owned action-derived formulas](wedge-shiab-dynamics-2026-11-27.md), not the printed endpoint. Products are ordered matrix wedges. W2 is separately E_2(T)=T/h+S+K T+N_2(T,T), with its formal-adjoint K and N_2 retained.

## 3. Exact result and order bookkeeping

Write the owned W2 branch T_2(h)=h t1+h² t2+h³ t3+O(h⁴). The native full-form calculation gives

    J=S,
    P t1=K t1,
    P t2+N_w(t1,t1)=K t2+N_2(t1,t1).

These are identities on the stated operands. The last equation does not separately identify its linear and quadratic summands. No equality P=K or N_w=N_2 on the complete carrier is inferred.

Both source maps give minus21/4 in the horizontal and trace diagonal slots and minus15/4 in the nine shape slots. Thus t1 has the opposite coefficients. The common t2 has21 nonzero full-frame coordinates, including coefficient3/8 at exterior/Clifford masks(1,33). The common t3 is diagonal: horizontal coefficients -44199/8, trace coefficient -11043/2, and shape coefficients -5826. The [certificate](../../lab/process/u03-shared-residual-certificates.json) records every coordinate of all three coefficients, not only these checks.

The own-wedge recurrence is independently applied:

    u1=-J,  u2=-P u1,  u3=-P u2-N_w(u1,u1).

It returns u1=t1, u2=t2 and u3=t3. The existing finite-dimensional analytic IFT for each construction then gives

    T_w(h)-T_2(h)=O(h⁴)

in the common finite-dimensional homogeneous carrier and hence on compact local field seminorms. This is comparison of germs near zero, not an evaluated radius at h=1/12.

Direct substitution produces zero coefficients at orders h^0,h^1,h^2 in E_w(T_2). The unknown W2 t4 contributes at h³ through T/h, so the calculation does not supply the h³ residual. The printed endpoint's known +(183/8)h³ receiver is a different equation and cannot be imported as the own-wedge residual.

## 4. Verification and continuation

[Probe](../../tests/program-focus/u03_shared_residual_probe.py):20 exact controls authenticate the Gram, Hodge inverse, W2 source and branch recurrences, own-wedge source/linear/quadratic products using an independent raw Clifford/exterior producer, real structure, homogeneity, sign sensitivity and equation-difference bookkeeping. Rational arithmetic is used throughout. It reads the owned W2 basis only to expand its coefficients; own-wedge outputs are computed as full forms without projecting to that basis. The independent producer shares the declared frame/Hodge convention, so these are not independent proofs of the geometry owner. Dependency hashes preserve that boundary.

Acceptance requires [independent T2 review](../../lab/process/hostile-reviews/2026-12-21-u03-shared-residual-review.md) and native gates. No Lean certification is claimed. This finite result does not move the atlas edge to SAME OBJECT. A later comparison would need the actual higher residual/dictionary or a full operator identity; that follow-up is deferred until after the checkpoint under Joe's one-run condition.

Counter460->461, LB300->301; Joint14/24 and Merge13/24 unchanged. Next ordinary work returns to native L1/L2 actual time-dependent coupled existence. U03 now has an authenticated common frame and agreement through third branch order, while full identification remains UNDETERMINED. E1 remains unspent, and no cap or scientific status is changed.
