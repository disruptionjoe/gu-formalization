---
title: Leading native metric superpotential and the missing symplectic variation
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Decide local dilation current/state status with explicit locality and reduction maps.
actual_delta: Computed the curvature-linear primitive metric potential including its density-gradient
  correction, an explicit flat-branch superpotential, and a nonzero lapse-shape symplectic coefficient
  for fixed moments. Full native exactness remains UNDETERMINED.
class_covered: Leading1/kappa, two-base-derivative piece of own-wedge metric effective density; flat
  base, arbitrary fixed fibre moment at a point or fixed reference; separately declared covariant
  moment. No higher-order or full solution-space identification.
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

# Leading native metric superpotential and the missing symplectic variation

program_target: LB-CLASS
tier: T1
expected_delta: Decide local dilation current/state status with explicit locality and reduction maps.
actual_delta: Computed the curvature-linear primitive metric potential including its density-gradient correction, an explicit flat-branch superpotential, and a nonzero lapse-shape symplectic coefficient for fixed moments. Full native exactness remains UNDETERMINED.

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


## W3: compute the named metric term

W1 was UNDETERMINED, so this wave computes metric terms rather than searching boundary prescriptions. The owned curvature expansion supplies

    L_eff=mu(y)[2115h/16−(99h/4)y^{ab}Ric_ab(g)
                       +O(h,base-derivative-order4)+O(h³)].

Set the pointwise coefficient pi^{ab}(y)=−99h mu(y)y^{ab}/4 in a chosen product chart. No coefficient is fitted. For the general-g Palatini formula below, Pi^{ab}=integral_V pi^{ab}(y)dy is the **fixed fibre moment**, regarded as a base contravariant density of weight1 and held fixed in the primitive metric variation. The same flat-coordinate formulas apply coefficientwise before integration. The bare pointwise coefficient does not independently have a4D density transformation law under the full natural lift: the vertical Jacobian also transforms. Nothing below supplies that missing transport law. Treating the integrated moment instead as m sqrt(-g)g^{ab} is the different W2 reduction.

For this **entire fixed-moment curvature-linear sector** L2=Pi^{ab}Ric_ab, with full g dependence, Palatini variation first gives

    theta_P^e=Pi^{ab}delta Gamma^e_ab−Pi^{ae}delta Gamma^b_ab,
    C_c^{ab}=−nabla_c Pi^{ab}+delta_c^{(a}nabla_d Pi^{b)d},
    Q^{e,ij}=(g^{ci}C_c^{ej}+g^{cj}C_c^{ei}−g^{ce}C_c^{ij})/2,
    theta_2^e=theta_P^e+Q^{e,ij}delta g_ij.

Here nabla acts on the density with its weight. The last term comes from integrating C_c^{ab}delta Gamma^c_ab once more to reach the primitive g equation. It is not optional. At flat g0 and base-constant Pi, Q=0, but **delta Q generally is not zero**. Setting Q=0 before differentiating would give the wrong symplectic current.

### Actual finite-jet background superpotential

At flat g0, p=Lie_xi g0 gives delta Gamma^e_ab=partial_a partial_b xi^e for arbitrary xi(x). Since Ric(g0)=0 for this sector,

    J2^e=theta2^e=partial_a Q2^{ea},
    Q2^{ea}=Pi^{ab}partial_b xi^e−Pi^{eb}partial_b xi^a,
    Q2^{ea}=−Q2^{ae}.

This is an explicit finite-jet exactness result, not the ordinary Poincare lemma. Before fibre integration, insert pi(y) in the same flat-coordinate formula and wedge the base2-form with the **coordinate** vertical10-form dy1 wedge ... wedge dy10. The native mu factor is already in pi; it is not multiplied twice. This yields a degree12 form onY; vertical derivatives vanish by degree, so its horizontal derivative gives the corresponding13-form current in the chosen chart. This proves background-current exactness for L2. It does **not** include the nonzero constant term, higher-base-derivative pieces, O(h³) or a general coupled tangent solution.

## Exact symplectic coefficient: two independent calculations

To expose the missed variation, use a homogeneous diagonal chart

    g=diag(−N²,a1²,a2²,a3²), Pi=diag(m0,m1,m2,m3),
    Ric00=−sum_i[ai''/ai−N' ai'/(N ai)],
    Ricii=ai ai''/N²+ai ai' sum_(j!=i)(aj'/aj)/N²−ai N'ai'/N³.

The m values already include the fixed density/coupling factor. They are not new action parameters. For L2=m0 Ric00+sum mi Ricii, the **original second-order** potential is

    theta_N=partial L2/partial N',
    theta_ai' = partial L2/partial ai'',
    theta_ai=partial L2/partial ai'−D_t(partial L2/partial ai'').

At N=ai=1 with all derivatives zero, direct exterior differentiation gives

    omega2(partial_N,partial_ai')=−(m0+mi).

The surface-only contribution partial_N theta_ai' would give −2mi and misses the rest. Independent removal of the total derivative sum(partial L2/partial ai'')ai' gives the same symplectic coefficient from a first-order kinetic polynomial. For mi=ms,

    L_GammaGamma^(2)=−(m0+ms) l tr(H)/4
                    −m0 tr(H²)/4+ms[(trH)²/4−tr(H²)/2],
    l=dot h00, H_ij=dot hij.

Lapse/trace mixing disappears at the isotropic moment m0=−ms, but is nonzero for generic fixed moments. Offdiagonal fixed moments supply the tilt-spatial mixing already owned in the full moment criterion. No offdiagonal momentum or higher-order term is set to zero in the full theory; the diagonal calculation is a declared diagnostic subspace.

**Crucial limit:** these pairs of jet directions have not been proved arbitrary coupled solution variations of the full14D theory. The nonzero coefficient is not a conserved bulk charge or support for H-P. Conversely the isotropic cancellation is not a nonlinear gauge theorem. Changing to the covariant moment adds delta Pi terms and changes the result; it is not a consequence of choosing a better slice. This computation supplies an actual leading metric contribution, not another symbolic f/g assembly.

The vertical dilation decomposition from the prior T4 remains delta y=(a/2)(D−g), D=diag(3,1,1,1), at g=diag(−1,1,1,1): the traceless relative-lapse piece and trace piece both occur. The base lapse–spatial-trace coefficients above do not identify either vertical piece with an independent conserved charge; their coupled tangent transfer remains UNDETERMINED. Thus no non-exact native part has been assigned exclusively to trace, relative lapse, connection or fermions.

## Packet decision and remaining terms

| Hypothesis | W1 full local identity | W2 reduction control | W3 leading metric |
|---|---|---|---|
| H-G | UNDETERMINED | Reduced interior gauge consistent; native transfer UNDETERMINED | Background L2 exact; full symplectic degeneracy UNDETERMINED |
| H-P | UNDETERMINED | No reduced interior bulk charge; cannot contradict native H-P | Nonzero off-shell jet coefficient is not evidence for H-P |
| H-B | UNDETERMINED | Endpoint charges UNDETERMINED | No boundary search in this branch |

**Boundary is not the sole gate for the bulk question.** The remaining local gate is a finite-jet identity using the actual basic-field stationary ideal and coupled tangent equations. A boundary realization is required later for integrated charges and H-G versus H-B. Exact remaining native terms: constant-density current and its improvements; O(h,base4+) curvature/mixed contributions; O(h³) completion; variations of the full primitive metric concomitant and coupled connection equation; a common fermion action/adjoint if that larger claim is demanded. These are distinguished from the already-computed L2 term. Pointwise background stationarity is not pointwise tangent stationarity.

Forecasts: W1 clear verdict=false, binary Brier .4225. Conditional H-P given clear remains unscored. The .40 integration-artifact proposition remains UNDETERMINED and unscored. Lead operational forecasts are separately scored in the ledger. No posterior moved. Three requirements remain unclosed; no physical choices adopted.

Stop3/3, no old-budget reset. Counter251/LB144; next LC due. **Next informative calculation:** the mixed first variation of the full pointwise primitive metric Euler density on actual coupled linearized solutions, testing whether the nonintegrated remainder is a local divergence. This directly tests the missing stationary-ideal bridge; it does not ask for another boundary choice. Identifiability/factorial light items remain queued with their existing gates.

Stage `metric`:18 exact tests, including background Q2, original higher-derivative potential, independent first-order IBP and isotropic/anisotropic controls. The displayed general Palatini formula is a written derivation and reviewed identity. Full native superpotential/cohomology is not machine-certified.


## Verification / continuation

[Probe](../../tests/program-focus/dilation_local_probe.py), [certificates](../../lab/process/dilation-local-certificates.json), [limited Lean](../../Lean/GUFormalization/DilationLocal.lean), [review](../../lab/process/hostile-reviews/2026-12-03-dilation-local-review.md), [packet](../../lab/process/dilation-local.json), [forecasts](../../lab/process/scientific-forecasts.json). Stage named above. Finite algebra verifies the displayed identities, not full native finite-jet cohomology or a boundary phase space. Preregistration c0cf30d26 preceded computation. Physical choices0; no source/ledger/pillar verdict effect. Distinct registered attempt count for the targeted requirement: **11**, including the linked historical inventory; total historical attempts remain UNDETERMINED. Prior T4 shares T1 and is not a separate attempt.
