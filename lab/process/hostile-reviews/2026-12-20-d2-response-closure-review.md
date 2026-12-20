---
title: T2 specialist review of native principal response closure
status: review_record
doc_type: internal-review
created: '2026-12-20'
---

# Accepted within the principal-module scope

A read-only specialist independently checked the candidate using lightweight exact `fractions.Fraction` arithmetic rather than executing the implementation probe. The review confirmed joint ranks8→9→11→12→12, both null ranks5→6→6, all three coefficients of D(eta)H(eta)=-S(eta), recorded closure bases/intertwiners, and dependency hashes. Minimality follows from the span of all generator words of bounded length and stabilization.

The specialist accepted the scoped T2 result without mathematical correction. The review explicitly challenged transfer to actual PDEs: simultaneous two-generator closure is stronger than fixed-covector closure; neither supplies derivative compatibility, varying-coefficient control, lower-term invariance, an actual solution domain or physical admission. No such transfer is claimed.

Weakest reproducibility seam: native matrices are inherited from the prior certificate, and hashes alone do not validate their Clifford derivation. The lead replayed `d2_mixed_factor_probe.py --verify` (15 checks) and `d2_response_closure_probe.py --verify` (22 checks). The latter includes supplementary49 matrix-unit tests on each nontrivial null-channel kernel; the zero joint-kernel check is explicitly identified as vacuous. The right-factor proof is the substantive general statement.

This is internal agent review plus exact arithmetic, not external-expert or Lean certification. Reviewers changed no files or scientific statuses. Accepted owner: [principal response closure](../../../explorations/conditional-build/d2-response-closure-2026-12-20.md).
