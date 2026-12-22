---
title: T2 review of the full leading longitudinal metric residual
status: exploration
doc_type: review
created: '2026-12-21'
---

# T2 independent review

Scope: [B474](../../../explorations/conditional-build/d2-longitudinal-metric-2026-12-21.md), preregistered at `7d576274c`, basis `26e2504f69fee752cb773202f699b8490891e53e`. Internal read-only specialist review; no external or Lean certification.

**Disposition:** accepted subject to successful exact replay and native gates, completed before result publication.

The reviewer checked the native leading algebraic elimination and corrected a readiness-stage normalization ambiguity: with the whole action normalized `-ReTr/128`, the curvature contraction density has coefficient **+h/2**, equivalently `-h<J,J>/2` for the owner's indefinite pairing. The preregistration already fixes this sign.

The algebraic connection gradient vanishes pointwise at its leading solution, so the eliminated metric variation is the original partial metric variation. B473 supplies the derivative of that solution along the longitudinal input. No finite-h inverse or arbitrary-metric connection existence is inferred.

The review checked dual multiplication/inversion, temporal inverse and Christoffel derivatives, repeated-coordinate multiplicities in the fibre metric, full Q^T M Q derivative distribution, and the coordinate Ricci contraction. Initial code imposed Ricci symmetry by assignment; independent reversed-index contractions were added. Symbolic fibre K derivatives, noncommuting inverse controls, direct temporal Christoffel checks, native background density2115/16 and an omitted-second-chain control were also added. A separate raised-index Ricci contraction checks the scalar contraction. The reviewer ran no concurrent computation.

The boundary limit is material: a dt form leg does not annihilate a fibre-face integral. Direct coordinate curvature differentiation performs no fibre integration by parts and retains the order-h metric/reference boundary contributions. Connection-variable boundary contributions begin at h² for this substitution only.

Continuity is applied in the correct order: first fix a sufficiently small compact regulator inside the positive leading-coefficient neighborhood, then choose sufficiently small nonzero h. No arbitrary large-regulator claim or numerical threshold follows. The37 zero entries apply only at the selected point, frequency and order.

The residual narrows the natural lapse response alone; it does not exclude compensating spatial metric or homogeneous connection responses, change a physical-class verdict, or complete L1/L2. No SOURCE, matrix, ledger, cap or priority change.
