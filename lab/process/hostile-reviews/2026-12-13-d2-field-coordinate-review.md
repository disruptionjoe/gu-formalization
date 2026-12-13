---
title: D2 differential-coordinate T2 specialist review
status: process
created: '2026-12-13'
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
---

# Independent local variational review

Scope: [result](../../../explorations/conditional-build/d2-field-coordinate-2026-12-13.md), preregistration, exact controls, D2 primitive-block and own-wedge variation owners. One read-only mathematical specialist; internal review, not external review or proof-assistant certification.

The reviewer independently checked the nonlinear Hessian
`[[-2A+6g²+1,-2g],[-2g,1]]`, Green endpoint flux `-3`, polynomial toy determinant/Schur `-d²`, the triangular sign convention and noncommuting block cancellation. Owner reading confirmed B=A0[g] differs from the fermion split connection and g remains a base field.

**Material correction:** initial wording incorrectly used bulk E_T=0 to remove the entire Hessian acceleration correction on the native stationary germ. beta2 can reach the fibre boundary. The full correction is DI[(0,beta2)], not just its bulk integral. The own-wedge current explicitly includes one half of the boundary integral of tr[beta2(Theta T-T Theta)], with the action normalization. Final wording retains this term and makes congruence conditional on its full vanishing, or explicitly formal/interior only. The review also required distinguishing transported curved trace domains from an independent homogeneous A-domain and writing the Schur algebra with lower-left block L, without assuming a physical adjoint.

An additional exact boundary-only control was added after review: integral D(T²/2) has zero bulk Euler row while T=-x², beta2=2x² gives endpoint pairing -2. This checks the corrected limitation; it does not evaluate the D2 boundary current. Final probe has18 grouped checks and5 false-premise countercontrols.

**ESTABLISHED:** the corrected full weak chain identity and conditional congruence/Schur comparison. **UNDETERMINED:** native boundary acceleration cancellation, admissible inverse and reduced-order realization. No physical mode, class-C, state/current or SOURCE claim. Acceptance is limited to this corrected T2 scope; native gates and publication are lead-agent responsibilities.
