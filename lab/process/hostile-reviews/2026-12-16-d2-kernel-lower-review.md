---
title: D2 kernel lower-row review
status: review
doc_type: internal-review
created: '2026-12-16'
---

# Internal T2 specialist review

Candidate: [kernel lower row](../../../explorations/conditional-build/d2-kernel-lower-2026-12-16.md). Preregistration d72375d44. Internal review, not external certification.

Independent read-only algebra specialist: ACCEPT subject to two labeling corrections, both applied: “spatial derivatives” is replaced by “derivatives tangential to the chosen nonnull normal”; certificate field `block_projectors_used` is renamed `cached_symbol_blocks`, because controls test image membership using cached block/nullspace data without constructing full projectors.

The reviewer checked the constant-rank compression proof, the covariant decomposition retaining projector derivatives and connection/frame terms, background multiplication, and primitive metric forcing including Hodge variation. The inverse-Hodge variation vanishes only on the background connection solution. Small-h invertibility holds on the stated compact chart, without a numerical coupling radius or an exterior-uniform bound. No material mathematical correction was found.

64 grouped exact controls include 828 native kernel-vector/covector checks. Representative n=14 checks corroborate the general proof and do not replace it. Deterministic replay passes after the certificate-label correction. Constraint preservation, canonical classification, reduced physical signature and positivity remain UNDETERMINED. Tier T2 specialist review is complete; no Lean proof is claimed.
