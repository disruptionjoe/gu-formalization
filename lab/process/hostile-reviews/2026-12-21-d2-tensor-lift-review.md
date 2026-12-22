---
title: Review of the tensor-family lift into the nonlinear solution map
status: process
doc_type: review
created: '2026-12-21'
---

# Independent T2 review

A read-only mathematical specialist inspected the candidate and B446, B453, B457, B482 and B436. The reviewer separately checked the final artifact wording. No owner edits or heavy verification were delegated. The lead executed and replayed32 exact controls.

**Accepted: ESTABLISHED at the finite-family tangent-lift scope.** The exact projected trace removes the unknown auxiliary highest jet; finite equivariant orbit transport turns the remaining tangential operator into an affine frequency pencil with invertible leading small-h coefficient. Its inverse is rational outside finitely many frequencies. Natural auxiliary evolution and descriptor initial-value uniqueness identify whole fields, not just point values. B457's bounded derivative supplies one common output neighborhood even when the norm of an individual direction grows with frequency.

The following qualifications are incorporated:

- Use B482's volume-normalized convention: Qraw=v_R Q_ODE; no extra h in the new boundary lift.
- Retain finite exceptional frequencies. A previously selected clock frequency is not automatically pole-free.
- Polynomial growth refers to the finite inverse at fixed h. Analytic data retain the exponential clock-character norm.
- The normal jet trivialization is equivariant on the invariant rho surface. This is affine naturality, not general diffeomorphism covariance.
- No nonlinear W196 closure, equality with the old fixed bank, sampled metric inverse estimate, or coupled convergence is inferred.

The unrestricted tangential-operator counterexample remains valid; the theorem avoids it through its explicitly finite family. The controls are symbolic structural and planted-error checks, not a census of native matrix entries or a proof-assistant check of CK uniqueness. Initial substitution of h=0 before cancelling h/h failed a harness limit check; the lead corrected simplification and all32 controls passed. This is internal specialist review, not external-expert or Lean certification. Eight full U01 obligations remain.
