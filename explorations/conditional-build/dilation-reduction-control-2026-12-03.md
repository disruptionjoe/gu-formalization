---
title: Four-dimensional gauge control changes the reference variation law
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Decide local dilation current/state status with explicit locality and reduction maps.
actual_delta: The owned moving-reference leading4D action admits local diffeomorphism constraints;
  this does not show the fixed-fibre obstruction is an integration artifact. Full native transfer
  remains UNDETERMINED.
class_covered: Owned leading inverse-kappa conformal-support positive-reference reduction and F>0
  Einstein frame, arbitrary4D metric and compact interior gauge parameters; full14D and fixed-box
  realizations not identified.
premises:
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md
- explorations/conditional-build/boundary-phase-space-2026-12-03.md
- explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md
source_bridge:
  status: conditional
  reason: Repository own-wedge and leading4D construction, not selected SOURCE dynamics or physical
    observer quotient.
kill_condition: Only the declared local identity/control is tested; a missing native finite-jet map
  is UNDETERMINED, not absence or falsification.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Counter/evidence only; no scientific ledger, SOURCE, pillar or physical
  choice change.
---

# Four-dimensional gauge control changes the reference variation law

program_target: LB-CLASS
tier: T1
expected_delta: Decide local dilation current/state status with explicit locality and reduction maps.
actual_delta: The owned moving-reference leading4D action admits local diffeomorphism constraints; this does not show the fixed-fibre obstruction is an integration artifact. Full native transfer remains UNDETERMINED.

**GU-COMPARATOR-ROUTING.** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). Noether, ADM and canonical reduction are typed comparators; no SOURCE or physical Hilbert-space transfer. Property layer is the stated local action or reduced state space. No single all-mode positive observer or autonomous literal readout is assumed.

```gu-typed-objects
result: local dilation identity and conditional reduction
carrier: own-wedge primitive base metric plus ambient connection; declared reduced4D control separate LAYER=ambient+observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: native real action trace; reduced canonical symplectic form, not physical positive energy ON=declared_bosonic_fields
real_structure: real Lorentz metric and primary-minus coefficient convention
grading: form degree, base jets and inverse-kappa order
action_owner: repository-construction -- own-wedge and explicitly conditional leading reduction
target: local Noether/current and reduction compatibility MAP-TYPE=intertwiner
```


## W2: the actual reduction map

A14-form pulls back to zero on a4D section. The nonzero effective action therefore uses the **owned fibre integration/reduction**, not literal pullback of the action density. Source-chimeric geometry and wedge-shiab-einstein-reduction give a leading h=1/kappa functional and, on the declared positive conformal-support measure depending on g,

    S4=integral sqrt(-g)[−a R+alpha Ric²+(5alpha/2)R²+c],
    a=99h m1/4, alpha=h m0/2, c=2115h m2/16.

The moment parameters are constant in this covariant reduction, but the measure/support moves with g. They are not the native fixed box. On F>0 the owned Legendre/conformal map gives

    S4=integral sqrt(-g_E)[F0 R_E+alpha C_E²/2−(dpsi)²/2−V(psi)]

modulo stated total derivatives/Euler density. This loses off-conformal fibre data, all higher inverse-kappa terms, the original reference response and the unbuilt boson/fermion observation map. General curved elimination is formal, not the analytic stationary theorem extended without proof.

## ADM constraint structure, with its ceiling

Use spatial metric gamma_ij and independent K_ij, enforcing dot gamma_ij=2N K_ij+Lie_shift gamma_ij by a multiplier. Curvature contains dot K/N and spatial derivatives of N, but no dot N or dot shift in these variables. The scalar likewise has (dot psi−shift·Dpsi)/N. Therefore p_N=p_shift=0 are primary constraints. Legendre transforming the regular acceleration sector and integrating spatial derivatives of N on a closed slice puts N and shift linearly as multipliers of H_perp,H_i. Local diffeomorphism invariance of this **declared covariant action** supplies the associated first-class gauge combinations, after any auxiliary second-class elimination; extra higher-derivative constraints are not presumed absent.

For the spatial transformations the canonical generator is explicit:

    D[beta]=integral[pi^{ij} Lie_beta gamma_ij
                     +P^{ij} Lie_beta K_ij+p_psi Lie_beta psi],
    H_i=−2D_j pi^j_i+P^{jk}D_i K_jk
                         −2D_j(P^{jk}K_ki)+p_psi D_i psi.

Its brackets implement the spatial Lie algebra by the tensor Lie-derivative commutator. This is a structural canonical proof, not a finite numerical full constraint matrix. The homogeneous lapse generator and its preservation were actually computed in the due LC control: p_N,C are first-class. We do **not** supply the full higher-derivative4D bracket rank, all auxiliary constraints or a completed Hamiltonian differentiability theorem here. Lapse/shift as local gauge generators in this covariant reduced action is ESTABLISHED; the full native lapse/tilt classification is still UNDETERMINED. Base lapse/shift are not an identification of negative fibre modes.

Temporal dilation is an interior diffeomorphism gauge direction when its parameter is localized/vanishes at endpoints; rigid nonvanishing endpoint dilation may carry boundary data. Its gauge-versus-boundary-physical classification at endpoints is UNDETERMINED. No nonzero bulk charge is inferred in this reduced diffeomorphism sector. This is a control, not evidence that native H-P has been ruled out.

## The reference correction that cannot be omitted

For a moving fibre reference,

    delta integral_V(g) L=integral_V(g) delta L
                         +integral_boundaryV(g) i_v L,

plus any interior density variation. The native fixed box omits the domain-motion term. In the leading Ricci term this difference is already visible in the integrated moment M^{ab}:

    fixed reference: delta M=0,
    covariant reference: M^{ab}=m sqrt(-g)g^{ab},
    delta M^{ab}=m sqrt(-g)[(tr_g p)g^{ab}/2−p^{ab}].

The old owner already established that this term reverses the fixed-isotropic versus moving-EH quadratic coefficient. It is reused, not new credit. The new control exposes why local gauge in S4 does not remove a problem in the fixed-reference theory without changing that theory's variation law.

| Question | Result |
|---|---|
| (a) Reduced lapse/shift classification | ESTABLISHED local diffeomorphism gauge structure; homogeneous chain computed. Complete4D auxiliary rank not evaluated. |
| (b) Reduced dilation status | Interior gauge; endpoint charge UNDETERMINED. No transfer to native14D. |
| (c) Native fixed-fibre obstruction merely artifact? | UNDETERMINED. Its manifestation is changed/moving reference data and loss of the original variation law, not a proof of equivalence. |

Stage `reduction`:5 exact reduction/type checks; general ADM argument as above, not claimed machine-verified. Standard conformal comparator [De Felice–Tsujikawa](https://arxiv.org/abs/1002.4928), Noether framework [Iyer–Wald](https://arxiv.org/abs/gr-qc/9403028), plus exact owner formulas. No novelty claim for these standard structures. Counter249->250. The .40 physical artifact forecast remains unscored because the proposition is UNDETERMINED; absence of a proof is not a false outcome.


## Verification / continuation

[Probe](../../tests/program-focus/dilation_local_probe.py), [certificates](../../lab/process/dilation-local-certificates.json), [limited Lean](../../Lean/GUFormalization/DilationLocal.lean), [review](../../lab/process/hostile-reviews/2026-12-03-dilation-local-review.md), [packet](../../lab/process/dilation-local.json), [forecasts](../../lab/process/scientific-forecasts.json). Stage named above. Finite algebra verifies the displayed identities, not full native finite-jet cohomology or a boundary phase space. Preregistration c0cf30d26 preceded computation. Physical choices0; no source/ledger/pillar verdict effect. Distinct registered attempt count for the targeted requirement: **10**, including the linked historical inventory; total historical attempts remain UNDETERMINED. Prior T4 shares T1 and is not a separate attempt.
