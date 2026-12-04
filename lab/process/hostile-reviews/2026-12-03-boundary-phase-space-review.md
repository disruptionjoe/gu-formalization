---
title: Boundary phase-space internal review
status: exploration
doc_type: review-record
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
---
# Scoped acceptance

Two specialists (boundary_geometry_review, boundary_canonical_review) and hostile reviewer (boundary_hostile_review) ACCEPT the revised candidate at its exact scope. All reviews were read-only. Review basis: boundary waves1/2 at389bcaef1; the intervening c3e82dd5e LC result supplies no boundary premise.

Corrections integrated before acceptance:
- A nonnull conormal with nonzero Green form does not imply invertible symbol. The retained first-order symbol still has a kernel.
- The total potential is on held epsilon1/eta0. Reopening epsilon variations adds boundary chain-rule and trace obligations; bulk redundancy does not prove a boundary gauge fixing.
- A rank-r edge requirement applies only to a separate compensating symplectic sector, not every cross-coupled extension. No minimal GU edge count follows.
- The round regulator has mixed/null normals; it does not demonstrate an everywhere timelike or spacelike boundary. Null-boundary deferral rests on no universal exclusion having been proved.

The native graded potential and metric Green concomitant are sound. Compactly supported free-trace variations yield nonzero integrated field-space curl; a smooth counterterm alone cannot cancel it. The full14D grade-one/grade-two Clifford witness obeys primary-minus reality. The9D control uses its own odd-degree anticommutator, not the even-degree commutator. The Witten result is limited to the unrestricted local Riemannian/elliptic transfer pattern, not every positive-energy theorem.

Lead verification:20 exact graded, Clifford, inverse-metric, variable-jet and finite-curl checks; four limited Lean lemmas PASS. Lean certifies finite algebra only, not the functional obstruction, boundary PDE, native charge or physical positivity. Native Omega/chi and boundary Euler contractions remain owned but uncomputed; trace/corner/flux prescriptions remain unspecified. The packet's3/3 budget stop is not a theorem of impossibility. [Report](../../../explorations/conditional-build/boundary-phase-space-2026-12-03.md).
