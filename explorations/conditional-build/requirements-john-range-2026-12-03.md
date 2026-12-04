---
title: Weighted John boundedness is not yet a conserved energy
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Test whether derived state structure unifies principal positivity
  and action current, with boundary realization separate.
actual_delta: ESTABLISHED H3 time-translation growth; shell-prescription selection and
  physical conserved energy and fermion adjoint descent UNDETERMINED.
class_covered: Owned compact-chart H3 John input packets, weighted first-quadratic
  tempered response with unselected smooth shell kernel V and its induced C; no strict product closure.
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

# Weighted John boundedness is not yet a conserved energy

program_target: LB-CLASS
tier: T1
expected_delta: Test whether derived state structure unifies principal positivity and action current, with boundary realization separate.
actual_delta: ESTABLISHED H3 time-translation growth; shell-prescription selection and physical conserved energy and fermion adjoint descent UNDETERMINED.

**GU-COMPARATOR-ROUTING — scope before inference:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). Comparators are not identifications. GU* K95 working premise; no SOURCE transfer. `observer_readout_premise`: no self-sufficient global observer assumed; fixed forms are diagnostic candidates only. `property_layer`: ambient canonical / connection / coefficient state as specified, not an established physical Hilbert space.

```gu-typed-objects
result: requirements packet john-range
carrier: declared K95 bosonic or completed fermion coefficient class LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: formal native trace or explicitly auxiliary G ON=declared_coefficient_carrier
real_structure: primary-minus John and faithful complex Clifford control
grading: form degree and coefficient slots, not particle families
action_owner: repository-construction -- own-wedge or held printed completion explicitly distinguished
target: state current and boundary requirements MAP-TYPE=intertwiner
```

## Wave 3 — the surviving weighted John class

Reuse [john-packet-deformation](john-packet-deformation-2026-11-30.md), ecfd87d3, and [structural-wave](structural-wave-2026-11-30.md), 89e6f408. Strict John product closure is already ruled out and is not retested. On a compact noncharacteristic chart,

    xi0 = a−br, xi1 = a+br, xi2 = b−ar, xi10 = b+ar, xi4=±6.

The owned first-quadratic response is tempered in the spectator directions and bounded in active-space H^s, with input H³(a,b,r) control and a homogeneous term C(p) induced bilinearly by f,g and a fixed smooth shell kernel V:

    U1hat(t,p)=exp(i omega_*(p)t)
      [PV integral exp(it d) A(p,d)/d dd + C(p)].

This construction has a formal residual O(epsilon³); it is not exact nonlinear closure. Its positive input norm and its bounded response must be distinguished from physical conserved energy.

### 1. The owned H³ control norm is not time-translation conserved

Linear base-time translation acts by f_t=exp(it(a−br))f. For every nonzero smooth compact-chart f,

    partial_a³ f_t = exp(it(a−br))
      [partial_a³f+3it partial_a²f−3t² partial_af−it³f].

Consequently |t|^-3 ||partial_a³ f_t||_2 tends to ||f||_2>0 as |t| tends to infinity. The fixed H³ norm grows at least cubically. This is a coordinate-fixed Sobolev control norm, not a conserved energy. By contrast the source L² norm is conserved by the linear phase. The owned quadratic estimate requires H³; it does not establish an L² energy estimate through the resonance shell. No replacement norm is selected.

### 2. Shell prescription is not automatically independent state data

The owner permits each fixed smooth shell kernel V in ker L, with C=C_V(f,g) and an estimate depending on V. No particular V is selected by boundedness. Thus the same input data need not select a unique correction across the family of prescriptions. This is **not** a proof that a fixed-V transform has a norm radical: different fields may have equal positive norms, and at f=g=0 the owned bilinear C_V is zero.

A separate finite diagnostic clarifies a possible future enlargement. **If** arbitrary homogeneous shell data are added as independent linear state coordinates, a norm pulled back only from the source projection has those shell directions in its radical. A positive norm would then have to account for them, or an owned quotient/selection would be needed. That enlargement is not imported into the owned fixed-V class. The source-only positive-definiteness question on each actual transform range remains UNDETERMINED.

### 3. Bounded response is not a conservation theorem

For the demodulated response r_C(t)=r_0(t)+C, r'_0=i integral exp(it d)A(d)dd. In the **separate unrestricted-additive-shell diagnostic**, requiring a fixed positive norm of r_C to be constant for every independent C forces r'_0=0, by varying C in 2 Re<C+r_0,r'_0>. The elementary interval A=1 control gives r'_0(0)=2i despite bounded PV response. This is a finite control showing why boundedness is insufficient; it is not a no-go on the native fixed-V family. We have not proved that varying native V spans all shell offsets or evaluated a full coupled energy. The wave's native conservation failure is specifically the H³ norm in section1.

| Test | Three-state result |
|---|---|
|1: inherited conserved non-negative energy|ESTABLISHED linear source L² conservation; RULED OUT conservation of the owned fixed H³ norm; full physical energy UNDETERMINED|
|2: class and energy preserved under interaction|ESTABLISHED owned bounded first-quadratic deformation at its order, reused; energy preservation and higher closure UNDETERMINED|
|3: adjoint/current descends|UNDETERMINED: connection transform to completed fermion state/current map not owned|
|4: fibre boundary removed/reduced|UNDETERMINED: tempered spectator completion is not a finite native fibre reference or own-wedge boundary law|

No joint pass on (1)+(2); the class remains a useful connection-solution candidate, not a leading derived physical Hilbert space. The first-quadratic shell kernel is an unselected prescription, not automatically a “bit,” arrow or measure. Need: a state map that specifies how V and its induced C enter, an energy for the coupled dynamics and an action/bar/boundary bridge. K95-specific chart and interaction; the norm and kernel arguments themselves are signature-independent.

## Verification, reuse and linkage

Shared [probe](../../tests/program-focus/requirements_packet_probe.py), [exact certificates](../../lab/process/requirements-packet-certificates.json), [limited Lean](../../Lean/GUFormalization/RequirementsPacket.lean), [review](../../lab/process/hostile-reviews/2026-12-03-requirements-packet-review.md). Finite checks certify the stated algebra, not the full native bracket chain, functional analysis or physical positivity. Written proofs are labeled above. Reuse owners appear in front matter and inline; no borrowed status is promoted. Actual delta is narrower than the requested complete physical construction. Shared objects: native lower generator, John input class and boundary potential; no one object supplies all required bridges. Remaining choices are unselected, not physically adopted. See the [living synthesis](../../docs/positivity-physical-state-requirements.md). No SOURCE/ledger/pillar/choice-budget effect.
