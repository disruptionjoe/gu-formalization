---
title: K2 range and singular response internal review
status: process
doc_type: review-receipt
created: '2026-11-29'
---

# Internal acceptance

| Reviewer | Scope | Disposition |
|---|---|---|
| k2_integral_review | John transform, Fourier-slice injectivity, actual A1 lift, spectral/domain distinction | ACCEPT K2 |
| k2_pde_review | Global spatial L2 theorem, simple phase, full distributional response and delta freedom | ACCEPT K2 and T2 bet |
| k2_hostile_review | Shell-smearing countercase, source/domain/readout overclaims, half-rank premise | ACCEPT K2; optional LC scan also accepted |

These are read-only internal agent reviews of concrete results, not independent
human or external certification. Reviewers did not edit science or run heavy
jobs. They inspected probes and certificates/dependency hashes; the lead ran
the exact checks and Lean serially.

Integrated precision corrections:
- Threshold half-rank needs the owned native kernel-multiplicity/rank result;
  square-zero and trace-zero alone are insufficient.
- Homogeneous distributional freedom follows directly from BLH=Delta dtilde H=0,
  avoiding an unnecessary smooth normal-form premise.
- Global L2 incompatibility includes arbitrary spectator dependence and shell
  smearing; changed topology/domains remain outside its scope.

Lead checks:29 new K2 exact identities/native controls;18 local phase/residue
controls; unchanged44-check actual resonant owner replay;9 finite Lean
statements compiled with pinned `lake env lean -j1` and exit0. The first
coordinate-code attempt had the s/y derivative signs transposed; the control
failed before certification and was corrected to the stated coordinate map.
Lean compilation was rerun after correcting a file-placement mistake; the
mounted anchor was restored clean. No scientific claim depended on either
failed attempt.

Lean covers finite algebra, not transforms, full native Clifford decomposition,
L2/measure theory, distributions, domains or source applicability. The exact
John class is conditional GU*; the singular response is nonabsorbed lane-C.
No physical observer, quantum gap, new choice, ledger or pillar verdict follows.

Accepted scientific report hashes before metadata-only gate normalization:
K2 `7392635c8c1d3982d1d1e4dc5811ac9232722e1ec40a9c38f0df37d97dcea75f`;
LC `aec35474d905df6d300ad88644f3a119e161b11c5b569924edaef9d80582f82d`.
Final edits only added body pointers to existing frontmatter, normalized map
tokens to the registered vocabulary and added Classification punctuation.
Scientific statements were unchanged.

Two unrelated baseline gate failures remain: the prior joint-record-transfer
review lacks a typed block, and reverse_scaffold_direction_audit expects the
literal sentence "A reroute is never zero work or scale reduction." Both were
reproduced on the clean starting revision. No new gate failure is accepted.

## Frozen scientific artifacts

- `explorations/conditional-build/k2-john-range-2026-11-29.md`: `0402bf74b5ca8a38d82c4160f06b052453bd9ee45a0226463be559f5fd002df6`

- `explorations/conditional-build/bet-mass-gap-singular-response-2026-11-29.md`: `724caa65f7192055fd87910227b06d47fdd69079fa06657b7818a73f25a8fa1b`

- `tests/program-focus/k2_john_range_probe.py`: `a3b9d39b583fb20f2a33df20da475a8f06eb870f2809afb485108134e12caabe`

- `tests/program-focus/mass_gap_singular_response_probe.py`: `af16a60f9411a774eb24a6595b63a129bd0debf3dc4395458346d668b9c59ad4`

- `lab/process/k2-john-range-certificates.json`: `d51af238d77943b08ed75a1042b9ab23f6e6e5fea0ca0813e9fdf36938d5b306`

- `lab/process/mass-gap-singular-response-certificates.json`: `689295fb1c73061350190b587b9a2f26239c6f564bdfd0811495ad30fc5d1876`

- `Lean/GUFormalization/JohnRange.lean`: `ee0c0653d911c3b601bf0de284bdf0a619b3fc8d11a58da21c2b61cfe2b9fd74`

- `lab/process/k2-john-range.json#scientific_payload`: `b35fb3133161b706e1a8e47cc3622b8ae1b272c58b546f964c953433dac16bed`

- `lab/process/bet-mass-gap-singular-response.json#scientific_payload`: `de394805b052e4790c46585ee69acbf20d918cde61f2d0d2366e41a6920fd652`
