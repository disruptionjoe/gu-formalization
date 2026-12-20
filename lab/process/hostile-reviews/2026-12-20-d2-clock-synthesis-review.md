---
title: T2 analytic review of actual clock-mode Fourier synthesis
status: review_record
doc_type: internal-review
created: '2026-12-20'
---

# Accepted in the declared Fourier trace class

A read-only specialist reviewed the [candidate owner](../../../explorations/conditional-build/d2-clock-synthesis-2026-12-20.md), probe, certificate, prior clock-mode proof/review, actual kernel-lower argument and imaginary-sector transfer. No files were changed and no heavy jobs were run by the reviewer.

The reviewer accepted the degree<=2 expansion with correct matrix order, lambda-independent inverse, ordered Picard bound, Gaussian domination of polynomial and complex-time factors, Cauchy estimates for normal derivatives, native real-carrier reconstruction, and actual linearized interior transfer. The kernel trace graph is necessary and sufficient only in the declared Fourier class.

The lead incorporated the review's optional uniqueness clarification: truncate to |omega|<=N, use bounded multiplication and Banach-space integral-equation uniqueness, then exhaust Fourier space. No new domain assumption was added.

Strongest scope challenge: the construction does not provide arbitrary base-Cauchy data, a physical state or boundary law, unrestricted analytic local germs, the full real-metric coupled domain, or E1. Input is a whole time profile on a fibre-normal face. Gaussian regularity is sufficient, not proved necessary or native-selected.

The lead replayed the prior26 clock-mode controls and new22 synthesis controls. The latter check algebra and auxiliary examples; native coefficient bounds and the general analytic theorem rest on the reviewed proof and inherited premises. No numerical radius, assembled native lower matrix, Lean proof or external-expert certification is claimed.
