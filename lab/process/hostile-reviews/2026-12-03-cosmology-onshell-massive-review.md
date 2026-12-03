---
title: Internal reviews of the Q12 on-shell realization test
status: exploration
doc_type: review-record
created: '2026-12-03'
program_target: BET-COSMOLOGY
tier: T1
---

# Scoped acceptance

Two read-only specialists (`onshell_background`, `onshell_moments`) and one hostile reviewer (`onshell_hostile`) inspected the concrete report, exact probe and equation owners. All accept the conditional vacuum/nonnegative dust-radiation exclusion; no reviewer edited the repository. Internal reviews are not external certification. Lead verification:24 exact checks and six finite Lean lemmas.

The background specialist checked inverse-square Q on both regular conformal-time sides, NEC rigidity, constant F/H and the vanishing of nonnegative dust/radiation. The spatial-row identity in the matter owner confirms completeness beyond a trace-only test. The moment specialist independently checked all rational constants, normalization invariance and the extra vacuum stress. Their attempted default-python replay lacked SymPy; they inspected the probe and did not claim an independent passing run. The lead used the existing CAS environment for exact replay.

The hostile reviewer found the key reuse correction: static-gravity §5 equation(13) already owns q=68-(13068/235)z. The report now explicitly credits that owner and treats the minimum as inherited. New credit is only its application, with background rigidity, to the previously untested Q12 control and the required additional stress. Opening wording was narrowed to the vacuum de Sitter coefficient. The hostile reviewer also supplied a direct check from full rows: Hdot_E= -Fref*kappa*(rho+p)/(2F²)-3Fref*v²/(4F³)-2Fref*C/(3F²). Lead added this exact identity to the probe; it agrees with the old frame argument on C=0.

**ESTABLISHED conditionally:** q>=2912/235>12 and the exact missing-stress formula. **RULED OUT:** the specific Q12 control in the stated positive-reference vacuum/nonnegative dust-radiation class. **UNDETERMINED:** source-native stress, physical norm/domain/current, healthy propagation and other massive factors. NEC alone is insufficient for the exclusion: the positive NEC-saturating vacuum fluid is an explicit algebraic survivor, not a selected physical rule. K95 application only; no source, scientific cell, ledger, pillar or choice-budget verdict change.

[Report](../../../explorations/conditional-build/bet-cosmology-onshell-massive-2026-12-03.md).
