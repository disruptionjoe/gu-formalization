---
title: Full-lower John packet independent review
status: review
doc_type: specialist-review
created: '2026-12-04'
---

# Wave1 — T2 read-only specialist

The specialist independently verified all8 stored polynomial gcds with SymPy and36 additional generic/banded/zero-column characteristic-polynomial controls (dimensions1–12, seed7459), separate from the producer's7 controls. All passed. No parallel heavy native replay was run. The lead integrates the same controls and regenerates the complete native certificate.

Accepted at scope: C=B-i nu I has the correct Sylvester sign; good-prime reduction and nonzero modular resultants prove characteristic-zero invertibility. Native finite arithmetic stays within int64. [V,BV] full rank proves output reachability1920. The rank1792 vertex calculation is only a characteristic-zero lower bound. A unique implicit adjugate solution is an exact construction; explicit H entries are not claimed.

Corrections incorporated: call this ring reduction, not a Q-to-finite-field embedding; distinguish support components from invariant linear closure; retain only complex coefficient acceptance. No stability, positive pairing, real-spinor descent, common analytic domain, SOURCE transfer or finite-strength claim follows. Weakest remaining seam is matrix-to-polynomial reproduction, supplied by the retained probe rather than review authority. Review is internal specialist scrutiny, not independent-expert or Lean certification.
