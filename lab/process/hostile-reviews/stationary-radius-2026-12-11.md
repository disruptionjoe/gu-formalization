---
title: Internal T2 review — stationary-branch radius lower bound
status: process
doc_type: internal-review
created: '2026-12-11'
---

# Accepted within the lower-bound scope

One independent read-only mathematical specialist reviewed the frozen owner, probe and certificate under the geometry/physics and source-native routing contracts. This is internal T2 acceptance, not external or Lean certification.

An independently written Python Fraction calculation confirmed:

- s=21/4, k=1061/3 (maximum output row9), n=873435976024 (row1).
- K input-column/output-row orientation and the off-diagonal N factor2.
- Frozen input hash, exact rational square-root/radius enclosure, coefficient norms and smaller dyadic contraction inequalities.
- Direct complex-phase multiplication gives S3 positive entries, K190 positive/87 negative and N5266 positive/4875 negative, with no imaginary coefficients.

The reviewer inspected the recurrence and independent polynomial-substitution verification, but did not independently rerun all order32 arithmetic. Root separately ran generation and replay of all15 exact assertions. Prior geometric closure certification is reused, not newly checked here.

**Strongest overclaim rejected:** ratios near0.0144 and failure of this first-term-aligned cone do not prove a finite upper radius, a singularity or exclusion of1/12 or1. The result preserves this limit. The particular comparison map fails positivity; other inequalities or cones remain untested.

**Reproducibility correction:** the initial probe could silently truncate the series on its120s ceiling. It now raises a clear error before writing any partial certificate; an unchanged successful certificate requires all32 orders. This fixes a replay seam without changing the computed result.

Final wording review accepted after replacing a claimed extremely conservative bound with the precise statement that it certifies only a very small disk; a large gap to actual R is not proved.
