---
title: Full formal chi with spatial feedback; native contractions unfinished
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Test whether derived state structure unifies principal positivity
  and action current, with boundary realization separate.
actual_delta: ESTABLISHED full formal chi assembly with spatial feedback; native Omega/chi
  evaluation, further chain and rank remain UNDETERMINED.
class_covered: Formal bulk quadratic action, complete lower coefficients retained
  symbolically, six-spatial invertible block, K95 closed base and fixed fibre reference.
premises:
- explorations/conditional-build/learning-boundary-brackets-2026-12-03.md
- explorations/conditional-build/matter-admission-interaction-2026-12-03.md
- explorations/conditional-build/john-packet-deformation-2026-11-30.md
- explorations/conditional-build/boundary-phase-space-2026-12-03.md
source_bridge:
  status: conditional
  reason: Declared GU* K95 constructions; no source-selected state, bar or boundary.
kill_condition: Failure binds only the fixed declared candidate; missing map or unfinished
  native computation remains UNDETERMINED.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Full formal chi with spatial feedback; native contractions unfinished

program_target: LB-CLASS
tier: T1
expected_delta: Test whether derived state structure unifies principal positivity and action current, with boundary realization separate.
actual_delta: ESTABLISHED full formal chi assembly with spatial feedback; native Omega/chi evaluation, further chain and rank remain UNDETERMINED.

**GU-COMPARATOR-ROUTING — scope before inference:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). Comparators are not identifications. GU* K95 working premise; no SOURCE transfer. `observer_readout_premise`: no self-sufficient global observer assumed; fixed forms are diagnostic candidates only. `property_layer`: ambient canonical / connection / coefficient state as specified, not an established physical Hilbert space.

```gu-typed-objects
result: requirements packet native-chain
carrier: declared K95 bosonic or completed fermion coefficient class LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: formal native trace or explicitly auxiliary G ON=declared_coefficient_carrier
real_structure: primary-minus John and faithful complex Clifford control
grading: form degree and coefficient slots, not particle families
action_owner: repository-construction -- own-wedge or held printed completion explicitly distinguished
target: state current and boundary requirements MAP-TYPE=intertwiner
```

## Wave 1 — partial result, not completion of the requested native chain

The native action owns A21/B2/B1/B0. Their full fibre-integrated differential contractions are **still uncomputed here**. This is an execution shortfall, not missing source input. The following supplies an exact assembly formula for the remaining chi, retaining lower terms and feedback from all six spatial rows. It cannot classify native lapse/tilts without evaluating its inputs and continuing preservation. Closed base removes base faces; fibre boundaries remain.

### Complete quadratic assembly

After the owned canonical shift and elimination of the invertible K=kerP block, write the full potential as

    V = V0(w,Q0,Q1) + Q2^dagger ell + 1/2 Q2_s^dagger D Q2_s,
    V0 = 1/2 w^dagger K w + w^dagger E0 Q0 + w^dagger E1 Q1
       + 1/2 Q0^dagger H00 Q0 + Q0^dagger H01 Q1 + 1/2 Q1^dagger H11 Q1,
    ell = E2^dagger w + H21 Q1 + H20 Q0.

All daggers here are formal integrated operator adjoints, **not** an adopted physical Hilbert adjoint. D is the six-spatial Schur block; temporal acceleration and cross blocks vanish by the owned Ward identities. With CKK inverse and D_r as in dirac-integrated-chain, the full coefficients include

    K = CRR − CRK CKK^-1 CKR,
    E_r = B_r,R − CRK CKK^-1 D_r             (r=0,1),
    E2 = B2,R − CRR Rm − CRK CKK^-1 D2,
    H_rs = A_rs − delta_(r2) Rm^dagger B_s,R
         − delta_(s2) B_r,R^dagger Rm
         + delta_(r2)delta_(s2) Rm^dagger CRR Rm
         − D_r^dagger CKK^-1 D_s.

No massless or principal truncation is taken. Use z=p1_s−ell_s, Q2_s=D^-1 z and
H0=p0·Q1−V0+1/2 z^dagger D^-1 z. With w bracket P_R^-1, temporal psi=p1_theta−ell_theta, direct differentiation gives

    Omega = H21_theta,theta^dagger − H21_theta,theta
          + E_theta^dagger P_R^-1 E_theta,
    chi_theta = −p0_theta + (d_Q1 V0)_theta − H20_theta,* Q1
              + E_theta^dagger P_R^-1(Kw+E0Q0+E1Q1)
              + (H21_s,theta^dagger−H21_theta,s
                 +E_theta^dagger P_R^-1 E_s) D^-1 z.

This is the missing **feedback term** in an assembly-ready form. It also recovers the owned coefficient d chi_theta/d p0_theta=−I. In the native temporal block E_theta=B2_R,theta and H21_theta,*=A21_theta,* by the Ward identities. These identities do not evaluate A21 or B2.

The shared probe independently computes Poisson brackets in a populated finite quadratic control with two temporal rows, one spatial row and a two-coordinate symplectic w block. All lower matrices are nonzero. It agrees with the complete expression above. Its Omega has rank2; setting appropriate lower matrices to zero gives rank0 with the same zero acceleration block. **Neither rank is assigned to GU.** Extension to operator-valued coefficients requires their formal adjoints and boundary terms, already explicit in the formula.

| Requested output | Status |
|---|---|
|Full formal chi assembly including six-row feedback|ESTABLISHED algebraic identity|
|Native A21/B2/B1/B0 contractions; Omega; full chi|UNDETERMINED, owned computation unfinished|
|Lapse / all three tilts|UNDETERMINED|
|Full bracket rank and constraint pairs|UNDETERMINED; inherited formal six spatial pairs only|
|HKT comparison / derived reduced class|UNDETERMINED, gated|

The original bracket task remains unfinished after this wave. Later waves use the fallback class declared before computing; they do not count as completing this task. Exact revival: assemble the displayed coefficients from native metric jets and fibre integrals on a differentiable boundary realization, evaluate Omega and propagate its left-null chi constraints. A finite generic matrix rank cannot substitute.

## Verification, reuse and linkage

Shared [probe](../../tests/program-focus/requirements_packet_probe.py), [exact certificates](../../lab/process/requirements-packet-certificates.json), [limited Lean](../../Lean/GUFormalization/RequirementsPacket.lean), [review](../../lab/process/hostile-reviews/2026-12-03-requirements-packet-review.md). Finite checks certify the stated algebra, not the full native bracket chain, functional analysis or physical positivity. Written proofs are labeled above. Reuse owners appear in front matter and inline; no borrowed status is promoted. Actual delta is narrower than the requested complete physical construction. Shared objects: native lower generator, John input class and boundary potential; no one object supplies all required bridges. Remaining choices are unselected, not physically adopted. See the [living synthesis](../../docs/positivity-physical-state-requirements.md). No SOURCE/ledger/pillar/choice-budget effect.
