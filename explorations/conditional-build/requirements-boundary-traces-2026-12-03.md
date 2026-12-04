---
title: Branch-containing isotropic boundary traces exist locally but are not selected
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Test whether derived state structure unifies principal positivity
  and action current, with boundary realization separate.
actual_delta: ESTABLISHED local isotropic/Lagrangian trace feasibility containing
  the native branch trace; complete Hamiltonian realization and charges UNDETERMINED.
class_covered: Native14D connection boundary potential at fixed geometry and fixed
  metric boundary jets, constant-rank real trace charts, no boundary law adopted.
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

# Branch-containing isotropic boundary traces exist locally but are not selected

program_target: LB-CLASS
tier: T1
expected_delta: Test whether derived state structure unifies principal positivity and action current, with boundary realization separate.
actual_delta: ESTABLISHED local isotropic/Lagrangian trace feasibility containing the native branch trace; complete Hamiltonian realization and charges UNDETERMINED.

**GU-COMPARATOR-ROUTING — scope before inference:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). Comparators are not identifications. GU* K95 working premise; no SOURCE transfer. `observer_readout_premise`: no self-sufficient global observer assumed; fixed forms are diagnostic candidates only. `property_layer`: ambient canonical / connection / coefficient state as specified, not an established physical Hilbert space.

```gu-typed-objects
result: requirements packet boundary-traces
carrier: declared K95 bosonic or completed fermion coefficient class LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: formal native trace or explicitly auxiliary G ON=declared_coefficient_carrier
real_structure: primary-minus John and faithful complex Clifford control
grading: form degree and coefficient slots, not particle families
action_owner: repository-construction -- own-wedge or held printed completion explicitly distinguished
target: state current and boundary requirements MAP-TYPE=intertwiner
```

## Wave 4 — a local boundary feasibility result, not a selected realization

No preceding wave produced an admitted physical class. We use the strongest owned bosonic datum: the analytic own-wedge stationary branch T_w at large finite |kappa|. Wave3's connection transform has no owned map into that branch's boundary phase space, so no transfer is presumed. The diagnostic fixes geometry and its needed boundary jets (hence deltaB=0 and theta_geom=0), then varies only the connection traces on a smooth constant-rank face patch. **These are declared test restrictions, not derived boundary laws.** Geometry is fixed across the entire diagnostic. The primitive g(x) is not independently variable on different fibre faces; this calculation supplies no physical metric boundary phase space.

At fixed geometry the native potential and presymplectic form are

    theta_T(T;u)=1/2 tr[u(Theta T−T Theta)],
    omega_T(u,v)=1/2 tr[v(Theta u−u Theta)−u(Theta v−v Theta)].

The traces include pullback/contraction to the oriented face. Degrees are degT=degu=1, degTheta=11. Graded cyclicity gives

    theta_T(T;u)=1/2 omega_T(T,u),
    theta_T(T;T)=0.

This exact identity is independently checked with signed cyclic words. It explains why free traces fail while restricted traces can work: **radial traces T=f T_w have zero connection potential**. They contain the branch and are isotropic. No amplitude f or boundary law is adopted.

### Local Lagrangian extensions and their freedom

Let W be the real boundary connection trace space, K=rad omega, and rank omega=2r on the patch. W/K is symplectic. The previous native boundary witness shows omega(T_w,.) is nonzero for every nonzero fibre conormal at sufficiently large finite |kappa|, so [T_w] is a nonzero vector. Every such line extends to a Lagrangian subspace: form a symplectic basis with its first vector [T_w] and take the span of the q vectors. The preimage in W is maximal isotropic and contains T_w. On it both theta_T and omega_T vanish. Smooth local choices exist on a constant-rank patch; global corners/topology are untested.

The set of Lagrangian extensions containing the fixed line is the Lagrangian Grassmannian of its symplectic quotient, dimension **r(r−1)/2 per boundary point**. If r=1 the extension is unique in that quotient; if r>1 it is not. The native numerical r has not been computed here. This parameter count is mathematical freedom in the diagnostic, not an adopted physical choice budget. It is not a claim of a finite-dimensional global boundary-law family.

| Boundary obligation | Three-state result |
|---|---|
|Local connection trace laws containing T_w|ESTABLISHED existence of radial isotropic and maximal-isotropic extensions|
|Native selection among trace laws|UNDETERMINED|
|Connection part of boundary variation/flux on those laws|ESTABLISHED zero at fixed geometry|
|Branch trace compatibility|ESTABLISHED algebraic inclusion; well-posed evolution/domain preservation UNDETERMINED|
|Full Hamiltonian differentiability and metric/corner terms|UNDETERMINED; fixed-geometry diagnostic does not settle them|
|Boundary-moving RT charges|UNDETERMINED: such generators are not tangent to the fixed-box phase space; no selected moving-domain phase space or integrable charge one-form|

Only the formal charge obligation can currently be written: delta H_xi=Omega_phase(delta,R_xi), with its boundary potential and corner contributions. Evaluating it requires a tangent symmetry action, preserved trace law and integrability. A moving-face bulk flux is not a Hamiltonian charge. No edge modes are introduced. Native Omega/chi and the lapse/tilt verdict remain unfinished.

## Packet synthesis and stop

The merge hypothesis has **not** been established. Keep **three separately unclosed proof obligations**: positive admitted dynamics; an action-compatible adjoint/current; a differentiable branch-compatible boundary realization. It is reasonable to organize the first two as one research workstream, but that organizational count is not a theorem.

The largest constructive delta is that the stationary branch is compatible with local isotropic connection traces; free-trace failure does not exclude all branch-containing boundary laws. The norm deltas explain why the surviving principal and John constructions do not yet identify such a physical class. No leading admitted physical class emerged. No SOURCE, ledger, pillar or physical choice changes. Four requirements waves consumed; the earlier learning wave4 remains unused/gated. The next most informative task remains actual native Omega/chi contraction and preservation on a specified differentiable realization, using the new full feedback formula; no further fixed-bar variants are authorized by this packet.

## Verification, reuse and linkage

Shared [probe](../../tests/program-focus/requirements_packet_probe.py), [exact certificates](../../lab/process/requirements-packet-certificates.json), [limited Lean](../../Lean/GUFormalization/RequirementsPacket.lean), [review](../../lab/process/hostile-reviews/2026-12-03-requirements-packet-review.md). Finite checks certify the stated algebra, not the full native bracket chain, functional analysis or physical positivity. Written proofs are labeled above. Reuse owners appear in front matter and inline; no borrowed status is promoted. Actual delta is narrower than the requested complete physical construction. Shared objects: native lower generator, John input class and boundary potential; no one object supplies all required bridges. Remaining choices are unselected, not physically adopted. See the [living synthesis](../../docs/positivity-physical-state-requirements.md). No SOURCE/ledger/pillar/choice-budget effect.
