---
title: Fixed Wick free-energy form review
status: review
doc_type: internal-review
created: '2026-12-16'
---

# Internal T1 review

Candidate: [fixed Wick form](../../../explorations/conditional-build/lc-wick-form-2026-12-16.md). Preregistration completed and published ba7b992ba. Internal agent review and limited Lean arithmetic are not external certification or a formal Fock-space proof.

- Functional-analysis specialist: ACCEPT. Weighted Riesz criterion is necessary and sufficient for the vacuum column to be continuous on Q. The interior-box divergence excludes Q-continuous and K-relative-form-bounded perturbations retaining the stabilized matrix elements. Other closed-form domains and strong-resolvent limits remain open. Reviewed proof and wording; no independent probe execution.
- CCR/counting specialist: ACCEPT, including probe/certificate inspection and dependency hashes. Ordered3/32 and occupation9/(4 product m!) factors agree; N^6 counts ordered tuples without excess multiplicity, all inside Lambda9N and |l|/|k|<1/2. Product243N^4 and energy18N give N/49248. No cone-edge or disjoint-box assumption. Did not rerun the probe.
- Hostile reviewer: ACCEPT, including probe/certificate and limited Lean scope. Weighted divergence is new versus Hilbert norm divergence. Degree<=2 counterterms cannot change the four-particle column. No broader bet, native or all-quantization kill.

Lead validation:28 exact controls and deterministic replay pass; five Lean arithmetic statements pass. During probe development an illustrative large-N control erroneously asserted 10^6/49248>100; corrected to10^7, with no change to theorem, criterion or constants. Forecast-view validation initially found an omitted requirement index entry; fixed and published before any computation. Both corrections are process/test fixes, not discarded scientific outcomes.
