---
title: Clock reduction preserves the scalaron instability
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: BET-COSMOLOGY
tier: T2
expected_delta: Derive the homogeneous clock Hamiltonian and determine whether clock reduction removes
  the owned scalaron instability.
actual_delta: Derived homogeneous lapse constraint and expanding-clock Hamiltonian; the positive background
  square root has an indefinite perturbation Hessian and retains the scalaron growth.
class_covered: Owned leading K95 positive-reference4D action in its F>0 Einstein-frame chart; flat
  FLRW on spatial T3, a,N,F0>0; expanding branch near de Sitter; no full14D reduction.
premises:
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md
- explorations/conditional-build/boundary-phase-space-2026-12-03.md
- explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md
source_bridge:
  status: conditional
  reason: Repository own-wedge and leading4D construction, not selected SOURCE dynamics or physical
    observer quotient.
kill_condition: The clock-gauge explanation of scalaron growth is ruled out in this reduced class
  if the gauge-invariant growing scalar persists after the derived clock reduction.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Counter/evidence only; no scientific ledger, SOURCE, pillar or physical choice
  change.
---

# Clock reduction preserves the scalaron instability

program_target: BET-COSMOLOGY
tier: T2
expected_delta: Derive the homogeneous clock Hamiltonian and determine whether clock reduction removes the owned scalaron instability.
actual_delta: Derived homogeneous lapse constraint and expanding-clock Hamiltonian; the positive background square root has an indefinite perturbation Hessian and retains the scalaron growth.

**GU-COMPARATOR-ROUTING.** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). Noether, ADM and canonical reduction are typed comparators; no SOURCE or physical Hilbert-space transfer. Property layer is the stated local action or reduced state space. No single all-mode positive observer or autonomous literal readout is assumed.

```gu-typed-objects
result: homogeneous lapse constraint and relational-clock Hamiltonian
carrier: homogeneous FLRW scale/lapse/scalaron canonical variables in the declared F-positive Einstein-frame reduction LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: reduced canonical symplectic form and quadratic Hamiltonian Hessian ON=homogeneous_FLRW_scalar_variables
real_structure: real homogeneous metric and scalar variables
grading: canonical degree and quadratic amplitude order; leading inverse-kappa action
action_owner: repository-construction -- own-wedge and explicitly conditional leading reduction
target: homogeneous constraint reduction and scalaron evolution MAP-TYPE=quotient
```


**ESTABLISHED at scope:** first-class homogeneous time-reparametrization constraints and the explicit reduced clock Hamiltonian below. The already owned growing scalaron is retained under that reduction. **UNDETERMINED:** native14D physical-state positivity and full coupled constraint transfer. No new instability theorem is claimed: the new calculation is the derived clock Hamiltonian and its perturbation Hessian.

Counter247 requires LC; COSMOLOGY has9remaining, others8. Reuse the same-action Einstein-frame rewrite, not a new scalar model. Weyl curvature vanishes for every homogeneous isotropic metric, including variable lapse. Per unit coordinate spatial volume, remove the exact EH endpoint derivative 6F0 a² adot/N, keeping that boundary change explicit:

    L=−6F0 a adot²/N + a³ psidot²/(2N)−N a³V(psi),
    p_a=−12F0 a adot/N, p_psi=a³psidot/N, p_N=0,
    H=N C, C=−p_a²/(24F0 a)+p_psi²/(2a³)+a³V.

Preservation gives C=0; {p_N,C}=0 and {C,C}=0. Thus p_N and C are first-class in this finite homogeneous interior system. The generator epsilon C+epsilon_dot p_N implements time reparametrization on shell, epsilon=N xi. Gauge parameters vanish at fixed time endpoints for this interior statement; temporal dilation with nonzero endpoint values still needs an endpoint prescription. This does not classify boundary-physical versus zero endpoint charge.

On the expanding chart a is a valid clock locally. Choose the branch p_a<0 dictated by adot>0, not fitted stability, and solve C:

    H_a=−p_a=sqrt(12F0 p_psi²/a²+24F0 a⁴V(psi)).

Near V(0)=6F0H², V'(0)=0, V''(0)=−mu², the exact square root is real and positive in a neighborhood. Its quadratic expansion is

    H_a=12F0 H a² + p_psi²/(2H a⁴)−mu² a²psi²/(2H)+higher amplitude.

The scalar perturbation Hessian has opposite signs despite positive total H_a. Its canonical equations give

    psi_aa +4 psi_a/a −[mu²/(H²a²)]psi=0,
    psi=a^r, r(r+3)=mu²/H².

This retains the positive root of the owned growth law. At psi0 constant, delta_xi psi=xi psidot0=0, so the nonzero scalar perturbation is not a clock-gauge mode. A first-class clock and positive branch Hamiltonian do not imply a stable vacuum or positive quadratic energy. This is reduced conditional physics only; neither the full Weyl tensor sector nor fermions were deleted as a physical prescription. Homogeneous restriction removes them from this control.

Stage `lc`:11 exact checks. One specialist review. Counter247->248; COSMOLOGY15->16,8remaining. No LC evidence absorbed into a native gauge verdict. Later packet work may reuse this control without recounting its derivation.


## Verification / continuation

[Probe](../../tests/program-focus/dilation_local_probe.py), [certificates](../../lab/process/dilation-local-certificates.json), [limited Lean](../../Lean/GUFormalization/DilationLocal.lean), [review](../../lab/process/hostile-reviews/2026-12-03-dilation-local-review.md), [packet](../../lab/process/dilation-local.json), [forecasts](../../lab/process/scientific-forecasts.json). Stage named above. Finite algebra verifies the displayed identities, not full native finite-jet cohomology or a boundary phase space. Preregistration c0cf30d26 preceded computation. Physical choices0; no source/ledger/pillar verdict effect. Distinct registered attempt count for the targeted requirement: **5**, including the linked historical inventory; total historical attempts remain UNDETERMINED. Prior T4 shares T1 and is not a separate attempt.
