---
title: D2 algebraic reduction transports the variational current and trace jets
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: e221c8fbe73bdc7fb95cf512b92467056f04e3fb
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Derive current and boundary-trace transport under the existing local
  kernel reconstruction.
actual_delta: ESTABLISHED local quadratic current pullback and reconstructed trace
  relation; native kernel has nonzero fibre-face flux. Admitted solution-domain existence
  remains UNDETERMINED.
class_covered: Local quadratic D2 metric/connection system on its own zero-matter
  small-h germ, epsilon=1 chart, fixed compact fibre region with uniform kernel inverse;
  basic metric variations, actual primitive potential retained.
premises:
- explorations/conditional-build/d2-reduced-symbol-2026-12-16.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-connection-kinetic-2026-12-16.md
- explorations/conditional-build/d2-boundary-realization-2026-12-11.md
source_bridge:
  status: conditional
  reason: Action-owned local coefficient identity; no SOURCE identification or completed
    physical solution domain.
kill_condition: A same-action reconstruction/current mismatch defeats this local bridge
  only; no whole-theory exclusion.
---

# Algebraic elimination carries the current only with the reconstructed traces

**ESTABLISHED:** the owned D2 normal-kernel reconstruction defines an exact local reduced quadratic action and an admissible variational-current representative obtained by pulling back the original primitive current. Boundary relations must be pulled back through the same differential reconstruction, including its jets. **UNDETERMINED:** existence and well-posedness of an admitted coupled solution/trace domain, canonical constraint classification, integrable exterior generators and physical positivity.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.


Held K95; K77 control only. Classification: `INTERNAL_STRUCTURAL_ONLY`. No new action candidate, boundary realization, density, state, norm or datum. No cap reopening, SOURCE, grade, ledger verdict, matrix-cell or priority change.

program_target: LB-CLASS; tier: T2; expected_delta: variational current and trace reconstruction; actual_delta: ESTABLISHED local bridge, physical domain UNDETERMINED.

```gu-typed-objects
result: quadratic-action current pullback under existing differential reconstruction
carrier: basic metric perturbations p(x) and real primary-minus connection one-forms t(x,y), split by a nonnull base normal LAYER=ambient CHIRALITY=N/A
pairing: actual indefinite variational dual and primitive boundary potential ON=metric_connection_tangent_fields
real_structure: native real connection carrier; no physical state restriction
grading: kernel/image coefficient split, not removal of differentiation directions
action_owner: repository-construction -- unchanged D2 Sw+SF at zero matter, metric/connection quadratic block
target: reduced current and boundary-jet relation MAP-TYPE=pullback
```

## 1. Selection and inherited obligations

Counter416 is ordinary B; no unfinished Tier1 identified. The [stationary preservation result](d2-stationary-conjugation-2026-12-19.md) and its older native reality owner already settle the coefficient symmetry and real metric-forcing parity. Those are not tested again. The next missing bridge concerns solutions, currents and traces. A bounded search of D2 reduction/current owners and reuse index found the reduced bulk equations and original current separately, but no explicit current/trace reconstruction result.

[Criteria/forecast](../../lab/process/d2-schur-current-preregistration-2026-12-19.json), published at `0ea9799cc` before computation: E/R/U=.85/.02/.13, verification-informed from the owned formulas and auxiliary-variable chain rule. Outcome E, Brier .0398. No matrix status or shrinkage moves: this supplies a same-action U01/ROR-42 prerequisite.

Every owner below is read at basis `e221c8fbe`. [Primitive blocks §1](d2-primitive-blocks-2026-12-12.md) fixes the own-wedge stationary germ, p basic on X, t on Y, original density, independent bars and epsilon=1 chart. This calculation sets matter tangent variations to zero and studies the existing metric/connection quadratic block; it does not quantize the decoupled matter block. The two W2 sheets are not D2 backgrounds. Small-h uniformity gives no numeric admissible radius and no result at kappa12.

## 2. The same-action reconstruction

[Reduced-symbol §§2–3](d2-reduced-symbol-2026-12-16.md) already owns the exact differential system, including native fibre integration in the metric row. Let Pi project to ker P_n, Q=I−Pi to im P_n, for a smooth nonnull base conormal n. On a fixed compact fibre chart where C_h is uniformly invertible write

    t=i0 q+i1 r,       z=(p,r),
    q=K z=-C_h^-1(M0 p+D r),
    R z=(p,i0 Kz+i1 r).                                  (1)

This run uses homogeneous tangent equations; prescribed sources would need their matching affine reconstruction. C_h includes projector transport and full stationary background multiplication. All products are differential compositions: differentiating K acts on C_h^-1 and every moving coefficient. No h-truncation replaces that inverse.

Native principal skew-duality and semisimple zero imply ker P_n and im P_n are orthogonal for the nondegenerate native W pairing. Hence vanishing of the projected kernel row is equivalent to vanishing of its actual variational covector, not just a non-faithful projection. In compatible local kernel coordinates the precise relation is `E_q^(2)=G0(C_h q+M0p+Dr)`, with `G0=i0^t W i0` nondegenerate. C_h is order zero. The older bulk reconstruction theorem therefore gives the identity

    E_q^(2)(R z)=0                                        (2)

for arbitrary sufficiently differentiable z, not only for solutions. Here E^(2) denotes the Euler derivative of the quadratic perturbation action; its equations are the linearized native equations. The superscript does not mean a new action candidate.

Projectors/inclusions are fixed background bundle maps for this linearized problem. Their coordinate derivatives remain in (1). No nonlinear elimination around arbitrary fields, or removal of four negative differentiation directions, is being asserted.

## 3. Variational current transport

Let ell_2 be the actual quadratic density and theta_2 one primitive potential with **all** same-owner boundary contributions retained. Define the reduced density by differential substitution, including the prolonged jets:

    ell_red = R* ell_2.

Variation gives, in the original variational identity,

    delta ell_red
      = (R* E_z^(2)) delta z + (R* E_q^(2)) K(delta z)
          + d(R* theta_2).                                (3)

The middle term vanishes identically by(2). Consequently an admissible reduced potential is

    theta_red=R*theta_2,
    omega_red=delta theta_red=R*omega_2.                   (4)

The pullback includes variations of all jets appearing in K(delta z). No integration by parts of a nonzero residual is being discarded. If another reduced potential is produced by integrating the reduced density into a different normal form, it may differ by the usual total-derivative/corner representative. Use the inherited representative in(4) on both sides of an interface; do not tune away its flux.

This is a standard auxiliary-variable chain rule applied to the authenticated native reconstruction. The native content is its applicability to the moving-projector, derivative-bearing D2 elimination with a basic metric row. It is not a new general variational theorem.

**Basic-metric and fibre-face caveat.** Equation(3) is shorthand for the owner's mixed X/Y variational identity. The metric Euler row is obtained after the declared fibre integration and base integrations by parts; it is not an independent pointwise ambient metric equation. Perform substitution inside that same identity and retain the fibre-face/corner terms. The resulting full Green boundary functional obeys

    BoundaryGreen_red(z1,z2)=BoundaryGreen_D2(Rz1,Rz2).     (5)

At the level at which the original variational problem supplies on-shell flux balance, the reconstructed problem has the identical balance. **Do not conclude d_Y omega=0 from the integrated metric row**, or conclude a conserved base-slice norm after discarding lateral fibre flux. On a compact region this is a local variational identity; it neither constructs a global conserved charge nor supplies an integrable outer-boundary generator. The capped exterior is untouched.

The reduced Euler equations are exactly the already-owned Schur equations. Conversely, a sufficiently regular reduced solution reconstructs a full tangent solution wherever C_h is invertible. This is a bijection of local solution germs under those premises, not an existence theorem for any initial/boundary data set.

## 4. What happens to boundary data

Let B_full be any already-declared primitive boundary-jet relation. Its exact reduced counterpart is the inverse image

    B_red = {j z : j(Rz) belongs to B_full}.                (6)

The prolongation in(6) is compulsory. From the owned operator bounds, q uses at most third total base derivatives of p and first derivatives of r; relative to the chosen base normal the respective bounds are two and zero. Thus a k-jet boundary relation for q has safe reconstruction ceilings k+3 for p and k+1 for r, with the sharper pure-normal counts inherited from the owner. Fibre derivatives and coefficient derivatives must be retained. These are bounds, not a proof that every highest derivative occurs or a minimal native data count.

For the **existing identity-transmission realization**, if the full required reduced jets and background coefficients match, (1) reconstructs matching q jets. Opposite oriented faces then cancel the pulled-back potential/current just as they cancel the original one. Pi is unchanged by n→−n, so the two orientations do not by themselves change the kernel/image split. Matching only values cannot generally substitute for(6). No new matching law or boundary choice is adopted.

The still-unknown image of actual global solutions in B_red is not made equal to all formal jets by this result. Maximality, solution extension, evolution preservation and positive state requirements remain separate. In particular, a valid local transmission relation is not an exterior completion.

## 5. Why the eliminated coefficients cannot be erased from every boundary

At fixed metric the connection current has normal coefficient J_n(u,v)=tr[u K_n(v)]. Since q is in ker P_n and K_n=W P_n, J_n(q,v)=J_n(v,q)=0. Thus its normal flux depends only on r. This statement is already implicit in the owned normal radical; it does **not** describe the full mixed metric current or every other face.

A new sparse native control uses an orthonormal K95 frame with eta=(-1,+1,...,+1,-1,-1,-1,-1), n=e0, and

    q=e0 gamma0,        u=e5 gamma4 gamma5.

Both are allowed real c-negative connection directions. The actual primitive potential curl gives, in the same scalar-Clifford-trace normalization and orientation as the probe,

    J_0(u,q)=0,        J_4(u,q)=-2.                        (7)

Only the complementary Theta triple(0,4,5) contributes to the fibre pairing; the two ordered terms agree and give the displayed−2. Direction4 is a fibre direction in this adapted dictionary. The nonzero coefficient is a pointwise boundary-current statement, not proof that these arbitrary coefficient variations extend to coupled solutions. It suffices to catch the invalid step “normal kernel implies no current through any face.” An overall trace normalization or common orientation changes the displayed number, not its nonvanishing.

## 6. Verification control and limitations

One scalar verification action, not an alternative GU member, is

    ell = a q²/2 + q(b r_y+d p_tt) + r_t²/2 + p_tt²/2,
    a=2+t²+y², b=1+ty, d=1+y.

The scalar p(t,y) is an unconstrained verification field: this control does not certify the native basic-metric/fibre-integration structure, which rests on the inherited variational identity and proof above. Its exact elimination is q=−(b r_y+d p_tt)/a. The independently differentiated reduced density reproduces both remaining Euler equations. Its time potential is `r_t delta r+A delta p_t−A_t delta p`, A=p_tt+dq, and its y potential is `bq delta r`. The potential curls obey the exact Green identity after reconstruction, with derivatives of a^-1 retained.

The control detects three tempting omissions: freezing the inverse, dropping the y-face flux, and keeping only the r part of the time current. It also exhibits p=0 and p=t² with the same value and first time derivative at t=0 but different reconstructed q. That is a control against a general values-only inference, not a new native minimal-data theorem.

[Probe](../../tests/program-focus/d2_schur_current_probe.py), [certificate](../../lab/process/d2-schur-current-certificates.json) and [T2 review](../../lab/process/hostile-reviews/2026-12-19-d2-schur-current-review.md).24 exact controls pass; no finite-difference, PDE solver or full-rank enumeration. The universal variational proof supplies the native consequence; the scalar action is only a check of the chain rule and boundary terms. The native witness independently evaluates the owned ordered potential and its curl. Internal review is not outside or Lean certification.

## 7. Next test and accounting

This closes the **formal current/trace reconstruction bridge**, not the domain problem. The next informative native test is to choose an already-owned boundary-jet relation and check whether the actual reduced equations admit local compatible data with that relation and preserve it; formal-current transport alone is not evidence of existence. Start with the same fixed compact local class and the known branch, retain the integrated metric row, and do not invent a new exterior condition. If no action-owned solution-existence adapter is available, name that missing object rather than repeating coefficient parity or Green-identity work.

Counter416→417; LB267→268; bets unchanged, LC cadence unchanged. Shared U01/ROR-42 bridge advanced; requirements(i)–(iii), tilt/trace constraints, physical positivity and SOURCE remain under existing owners. No matrix cell/intersection or shrinkage change.

Plain English: the existing elimination can carry the action's current and boundary relation exactly, but only when the eliminated components and their boundary jets are reconstructed. Their flux can survive on other faces even when it vanishes on the chosen normal face. We now have the rule for transporting any eventual solution domain; we still need to prove that such a domain exists and is preserved.
