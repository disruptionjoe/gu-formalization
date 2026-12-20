---
title: T2 geometry and ODE reviews of actual D2 clock-mode realization
status: review_record
doc_type: internal-review
created: '2026-12-20'
---

# Accepted after a real-carrier notation correction

Two read-only specialists reviewed the concrete [owner](../../../explorations/conditional-build/d2-clock-mode-2026-12-20.md), prerequisites, probe and certificate under the repository's standing scientific review request. Neither edited files or ran verification.

## Geometry/native transfer

Accepted within the local fixed-lambda small-h scope. The reviewer checked Schur-complement orbit transitivity, SO(3) stabilizer, normalization by time translations, dual fibre-normal norm rho²/2, analytic homogeneous transport, native imaginary-carrier preservation and the nonzero invariant image witness. The proof reuses W2 geometry only; D2 supplies its own operator equivariance and actual stationary branch.

Strongest counterexample considered: the fixed regulator is not G0-invariant, or orbit-transport terms were lost. The connection equation is local and equivariant; imaginary mixed-metric cancellation occurs before integration; all orbit/projector/frame terms remain. Hence neither defeats this restricted interior construction. The lead added an explicit statement that analytic representative transport intertwines the invariant spaces and normalized normal projectors, ensuring constant restricted ranks.

## ODE and coupled compatibility

Accepted the substantive construction, requiring one typing correction. Frames K,R already lie in the imaginary-valued real bundle E; the original draft erroneously wrote an additional scalar i in reconstruction and traces. The lead removed that extra i consistently. The native seed remains i dt I.

The reviewer checked that full equivariance leaves no omitted invariant receiver, normal projectors preserve E, mass dominance supplies local invertibility, actual coefficient and projector derivatives are retained, analytic ODE existence supplies actual fields, and conjugation/Noether identities handle other linearized rows. Uniqueness binds only the fixed-lambda invariant germs on the fibre-normal face.

## Acceptance limits and lead checks

Both reviews distinguish exact controls and a reviewed invariant proof from an assembled native lower matrix or a Lean proof. The lead ran generation and deterministic replay of26 exact controls. No numerical h radius, arbitrary base-Cauchy theorem, unrestricted L1/L2, physical domain, instability, nonlinear solution or E1 claim is accepted. This is internal review, not external certification.
