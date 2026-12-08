---
title: CW finite-window specialist review
status: process
doc_type: review-receipt
created: '2026-12-08'
---

# Internal T2 review

One read-only specialist reviewed the new probe/report, inherited spectral graph
and joint receiver, exact inverse-defect routine and finite-time inequalities.
No heavy computation or owner edits were delegated. This is internal independent
review, not external review or Lean verification.

```gu-typed-objects
result: CW-shell finite-window review
carrier: O8 complex1024, baseline C8, coefficient S128 output LAYER=ambient BRIDGE=held-section-normal-jet-completion CHIRALITY=S-FULL-DIRAC
pairing: auxiliary coordinate norms and output Gramian ON=full-held-coefficient-carrier
real_structure: K95 primary-minus connection, complex fermion coefficients
grading: auxiliary spectral cluster, not chirality
action_owner: repository-construction -- distinct printed connection and completed fermion owners
target: coefficient readout F MAP-TYPE=intertwiner
```

**Disposition:** accepted at declared coefficient scope after two small fixes.
Duhamel remainder, waveform tolerance and Gramian dimension factors are sound.
The receiver is jointly injective on all eight columns; old parity blocks are
not treated as independent under interaction.

1. The stored binary64 coordinate radius1e-5 is slightly greater than the exact
   decimal rational. The final probe uses the inherited certified graph-image
   bound<1e-5 instead; it also checks the stored radius<2e-5. The Schur graph
   B=16 bound and every resulting constant are unchanged. Stored numeric bounds
   are compared as exact dyadic rationals, not rounded decimal strings.
2. Corrected a comment that said ceil(sqrt(d)); the implemented rational
   majorant is isqrt(4d), valid for the declared d=1,2,3,6 radicals.

The report prominently states T*=8.32e-14 coefficient-time units. This is not
practical detection, long-time growth, physical positivity or spatial-packet
transfer. No physical current, state rule, detector or SOURCE inference is made.

Validation:34 fresh exact checks on the final probe, written Duhamel proof,
inherited spectral/receiver certificate hash checks. The inherited numerical
certificate is reused, not claimed as freshly recomputed. Relevant gates and
explicit inherited audit debt are recorded in the run evidence.
