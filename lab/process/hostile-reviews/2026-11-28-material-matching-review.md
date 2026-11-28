# Material matching: independent T1 review

Accepted internally, 2026-11-28. Two noncontributing specialists and one hostile reviewer inspected the frozen report, probe, finite Lean core, certificate, scientific payload and nine dependency hashes. The two reconnaissance contributors did not serve as reviewers.

| Reviewer | Role | Verdict |
|---|---|---|
| material_match_ode_review | Radial ODE and boundary matching | ACCEPT |
| material_match_current_review | Gravity/source-current and reciprocity | ACCEPT |
| material_match_hostile | Counterexamples, scope and source inference | ACCEPT |

Required wording corrections were applied and reread before acceptance: stationary response and spherical average; full deltaR distinguished in the all-row operator; static radial seed restriction in the charge-cancellation identity; symmetric Schur realization and separate retarded detector factor. The required source operator applies to a prescribed whole metric, not every current sharing only an exterior or every GR-equivalent readout. A native escape is a target, not an implemented source coupling.

The exact proof excludes an Einstein exterior only for the declared regular, stationary, contact-free trace-sign/radius class. It preserves trace-free/sign-changing matter, surface contacts, singular or nonlinear interiors, different physical source/readout and approximate finite-distance correspondence. Native universality, detector/contact response and reduction validity remain open. No source-GU or experimental verdict follows.

39 exact controls and an identical replay passed; root ran10finite Lean lemmas single-threaded. Reviewers checked their scope and artifacts without claiming independent reexecution. Radial ODE positivity, Green identity, source custody and physical limits are reviewed prose, not full proof-assistant certification.

## Frozen hashes

- `explorations/conditional-build/wedge-material-matching-2026-11-28.md`: `ea1a6faf78f67eb2c61107fe07b850f5a8c372804d74c00f7bc6fccaa1cfe72a`
- `tests/program-focus/material_matching_probe.py`: `f426b8df8aa7ec6bfeaf974beca536369a687e05e9aa9d22661aebd4db3d537c`
- `Lean/GUFormalization/MaterialMatching.lean`: `91932bef7124f96c32767b7014f06af9e9ef6d4b19437d6903bc30c276c97d45`
- `lab/process/material-matching-certificates.json`: `0a863a9390b5a434f3592c9660be09cb6eda98135e364277edc61a9ae4918048`
- `lab/process/wedge-material-matching.json#scientific_payload`: `b4205c3832fd4b478f3c8c1226b2136ef25f099fdd011be74c0c4da85d79087e`

Scientific payload excludes only top-level status and verification.
