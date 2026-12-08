---
title: Packet C Lean interface pilot — internal mathematical and implementation review
status: process
doc_type: internal-review
created: '2026-12-08'
tier: T3
claim_effect: none
---

# Internal review

**Accept at T3 infrastructure scope after two hardening changes.** A read-only specialist inspected the [Lean source](../../../Lean/GUFormalization/StateInterface.lean), [harness](../../../tests/program-focus/state_interface_lean_pilot.py), and [interface contract](../../../docs/packet-c-common-representation.md). The reviewer did not run Lean or heavy jobs; the primary execution recompiled all seven declarations and ran the exact controls. Internal review is not external-expert certification.

Findings:
- Quotient descent requires N⊆ker r. Pairing descent requires ker r⊆ker h. With N=ker h, equality follows. No direction is reversed.
- The collapsed-coordinate example distinguishes descent from faithful pairing transfer.
- The symplectic plane, swapping generator and identity generator independently expose nonzero flux, failure of subspace invariance and nonconservation despite invariance.
- Scaling r by two scales the induced metric by one-quarter; a fixed naive Euclidean metric would change the question.
- Positive H and h are supplied hypotheses. No native GNS construction, conserved physical current, native John preservation, trace regularity or boundary realization is proved.

Integrated hardening:
1. Compare fingerprints after Lean with the precompile fingerprints; changed inputs abort evidence acceptance.
2. Add h=r=0 as an explicit passing zero-space fixture. Nontrivial physical-state existence requires another witness.

Certificate scope: input hashes and recompilation detect accidental stale reuse. This is not tamper-proof validation or an independent audit of cached Mathlib binaries. The evidence JSON itself is not a Lean proof and replay does not trust its status without rechecking.

No new scientific result or scope promotion. The native physical realization remains UNDETERMINED. No changes to SOURCE, grades, packet budgets, forecasts, scientific counters, priorities or choice budget.
