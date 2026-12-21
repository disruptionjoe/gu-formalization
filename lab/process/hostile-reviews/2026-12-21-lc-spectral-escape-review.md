---
title: Tier1 review of full-cutoff spectral escape
status: process
operational_state: reviewed
created: '2026-12-21'
---

# Acceptance: fixed-vacuum spectral escape, comparator only

[Candidate](../../../explorations/conditional-build/lc-spectral-escape-2026-12-21.md), preregistration38a274846. Two independent read-only specialists and one hostile reviewer inspected the actual domain/moment premises, proof, scope, probe and certificate. All accepted without substantive correction. These are internal reviews, not external or full formal certification.

The domain chain is sufficient: g_M=H_M Omega belongs to D(H_M), hence Omega belongs to D(H_M^2). The fourth spectral moment is the squared norm of H_M^2 Omega, not an unsupported H_M^4 Omega expression. The vacuum-return s_M^2 term and all occupation channels are retained. The inherited source/response bounds give fourth moment<=16208677 times the second moment squared.

Cauchy-Schwarz forces spectral mass at least1/64834708 beyond M/(1000sqrt2). Every cutoff-diverging subsequence is non-tight. A hypothetical densely defined selfadjoint limit on the same full Fock space would yield a unit-mass spectral probability for the same vacuum; compactly supported functional-calculus convergence contradicts that escape. No semibound, common core or limiting vacuum-domain assumption enters. The primary Teschl theorem pointer was checked independently.

The rare-tail and moving-projection countercontrols defeat arguments based only on divergent second moments or spectral bottoms. The earlier retained-form obstruction remains valid at its own scope; this is a different, stronger limit exclusion, not a correction erasing the earlier uncertainty at the time it was recorded.

Lead verification: exact probe PASS30 with certificate replay; direct repository-toolchain `lean Lean/GUFormalization/LCSpectralEscape.lean` PASS six arithmetic lemmas on Lean4.32.0-rc1. An initial `lake env lean` attempted an unnecessary dependency clone in the isolated worktree and failed network resolution; the import-free file was then checked directly with the same pinned Lean compiler, with no weakened lemma or substituted toolchain. The six lemmas do not formalize domains, probability measures or spectral convergence. Reviewers inspected rather than independently replayed the probe.

Accepted: ESTABLISHED fixed spectral escape and RULED OUT the stated same-Fock selfadjoint strong-resolvent subsequential limit. No original bet kill, native K95 inference, total-escape claim, zero-resolvent claim, generalized-limit exclusion or exhaustion of altered constructions. Changing only the candidate limit domain cannot repair the fixed-sequence contradiction; changing the moment sequence, identification or admission is a distinct untested construction.
