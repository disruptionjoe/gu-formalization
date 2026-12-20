---
title: T2 review of the full excitation response floor
status: review_record
doc_type: internal-review
created: '2026-12-20'
---

# Accepted within the declared scalar comparator

A read-only specialist inspected the [candidate](../../../explorations/conditional-build/lc-response-floor-2026-12-20.md), its probe/certificate, full-cutoff domain owner and Wick-form source owner under the GU comparator prerequisites. No edits or heavy verification were delegated.

The review accepted the fourth-chaos contraction estimate (368064=639(4!)²), polynomial–Gaussian operator-domain proof for g_M, positive-sum source monotonicity and interior-box bound, and the actual selfadjoint full-block resolvent Cauchy estimate. No mathematical correction to the bound was required.

The weakest reproducibility seam was an insufficient floor(M/9) probe that only checked a rational identity. The lead replaced it with symbolic quotient/remainder controls: M=9q+r, q>=1, 0<=r<=8, and 18q-M=9(q-1)+(9-r)>=1. The analytic proof was already correct. The lead also clarified “no cutoff-uniform upper bound”; selfadjointness already gives B_M<=s_M at each cutoff.

The result proves neither convergence nor divergence, supplies no real self-energy control, native K95 bridge or bet-wide kill. Finite Hermitian matrix checks are algebra controls, not the all-occupation operator proof. The lead replayed all19 grouped exact checks after the correction. This is internal T2 review, not external-expert or Lean certification.
