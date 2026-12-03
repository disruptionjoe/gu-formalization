---
title: On-shell obstruction to the supplied massive tensor control
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: BET-COSMOLOGY
tier: T1
expected_delta: Decide on-shell realization of the existing Q12 coefficient control.
actual_delta: Positive-reference vacuum and nonnegative dust/radiation cannot realize Q12; a specific additional vacuum stress can.
class_covered: Leading K95 positive-reference wedge, flat regular FLRW, positive F, minimally coupled nonnegative dust/radiation or vacuum, zero tensor anisotropic stress, unchanged metric waveform.
premises:
- explorations/conditional-build/bet-cosmology-canonical-rule-2026-11-28.md
- explorations/conditional-build/bet-cosmology-gr-sector-2026-12-03.md
- explorations/conditional-build/bet-cosmology-nonlinear-roll-2026-11-28.md
- explorations/conditional-build/wedge-matter-duration-2026-11-28.md
- explorations/conditional-build/wedge-static-gravity-2026-11-28.md
source_bridge:
  status: conditional
  reason: Repository K95 reduction and reference are not source-selected physical dynamics or native matter.
kill_condition: Target coefficient conflicts with all retained background rows and the positive-moment inequality in the stated class.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
matrix_or_ledger_effect: No source, scientific cell, ledger or pillar verdict change.
---

program_target: BET-COSMOLOGY
tier: T1
expected_delta: Test the on-shell compatibility left open by the supplied massive control.
actual_delta: Exact positive-moment gap excludes that control in vacuum/nonnegative dust-radiation; necessary additional vacuum stress is determined.

# Coefficient survival does not imply a background realization

**ESTABLISHED conditionally:** the vacuum de Sitter coefficient obeys q >= 2912/235 > 12. **RULED OUT:** the specific Q=12/(eta-eta0)^2 control on a regular positive-F positive-reference vacuum or nonnegative dust/radiation background. **UNDETERMINED:** source-native matter realization, physical admission, norm, detector, stability and observable correspondence. Other altered-mass factors remain open. This does not revise the exact coefficient theorem.

> GU-COMPARATOR-ROUTING: `INTERNAL_STRUCTURAL_ONLY`. The [routing method](../../lab/methods/source-native-comparator-routing.md) applies. No source-GU or observed cosmology exclusion follows.

```gu-typed-objects
result: on-shell massive tensor coefficient compatibility
carrier: K95 reduced FLRW metric and TT Fourier coefficient LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: no physical positive pairing selected ON=reduced-metric-coefficients
real_structure: real smooth Lorentzian four-metric; positive reference moments
grading: background scalar and spatial TT sectors
action_owner: repository-construction -- existing leading wedge metric action
target: background realization of an exact tensor inclusion MAP-TYPE=intertwiner
```

## Preflight and class

Counter223 requires LC; COSMOLOGY has11 remaining versus10 each for the other active bets. Reuse the factor criterion and Einstein-frame rigidity; earn credit only for their previously untested on-shell moment compatibility. T1 for the exact scoped exclusion. No new action, stationary seed, fit or physical rule is adopted. Hold alpha>0, a,b,c>0, b=17alpha/6 and finite positive moments with h>0, m0,m1,m2>0 and m1²<=m0m2. Dust/radiation are a declared physics-import comparator, not source-native matter. Work on a connected regular interval avoiding eta0, with positive scale factor and F. Boundary topology and a full positive state space are not supplied.

Observer premise: retain the metric waveform h; no global positive observer, view closure or physical detector is assumed. Property layer: reduced background/tensor equations, not quantum probability or full-carrier energy. The application is K95-specific; finite moment algebra is signature-independent once these coefficients are supplied. No K77 transfer.

## 1. Rolling data cannot evade this particular test

The existing control has p=0, Q=12/tau², r=-6/tau², tau=eta-eta0, and exact factor L_Q=(D²+k²-6/tau²)². The background dictionary is Q=ell²F/alpha, F=2bR-a. This p is a factor coefficient, not ordinary GR friction.

Reuse [canonical-rule §2](bet-cosmology-canonical-rule-2026-11-28.md): ell_E=ell sqrt(F/Fref), so inverse-square Q implies constant H_E on either regular side of tau=0. The same-action identity is

    -4 Fref Hdot_E = psidot_E² + 2 kappa (rho_E+p_E).

With kappa>0 and matter NEC, both terms are nonnegative. They therefore vanish: Fdot=0 and rho+p=0. Constant F makes Jordan H constant too. For nonnegative dust and radiation, rho+p=rho_d+4rho_r/3, forcing both to zero. Thus the specified entire background class reduces to vacuum de Sitter. This argument concerns the background Q, irrespective of the chosen tensor factor p. It does not exclude NEC-saturating vacuum stress.

## 2. Exact moment gap

Reuse [static-gravity §5, equation (13)](wedge-static-gravity-2026-11-28.md): the q formula below is already owned, and its minimum is an immediate inherited inequality. Neither receives new theorem credit. The owned full background rows give H0²=c/(6a), F*=4bc/a-a. Consequently

    q_dS = F*/(alpha H0²) = 68 - 6a²/(alpha c).
    a=99h m1/4, alpha=h m0/2, c=2115h m2/16.
    z=m1²/(m0m2), 0<z<=1.
    q_dS=68-(13068/235)z
         >=2912/235 =12+92/235 >12.

Equality in the bound corresponds to the extremal moment equality, not to the target12. A target12 would require z=3290/3267>1, violating positive-moment Cauchy–Schwarz. The normalization of ell or a shift of conformal time cannot change q=F/(alpha H²): for constant H, ell²=1/(H² tau²). The new result is applying this inherited bound, together with background rigidity, to the specific Q12 survivor and determining its required extra stress. It is not a new tensor-factor or scale-bound theorem.

## 3. Sharp scope control: the missing stress

Allow, only as a diagnostic, a constant fluid pV=-rhoV. Keeping the same native coefficients, the target demands

    H²=a/(56alpha), F=3a/14,
    kappa rhoV=c/2-3a²/(56alpha)
              =(c/2)[1-(3267/3290)z] >=23c/6580>0.

The exact probe checks every retained background row from the matter owner:

    Hdot=(F+a)/(12b)-2H²; Fdot=v;
    vdot=a(F-F*)/(6b)-3Hv+kappa(rho-3p)/3;
    rhodot=-3H(rho+p);
    0=3FH²-U/2+3Hv-kappa rho; U=(F+a)²/(4b)-c.

The matter owner also gives the spatial-row residual as C/3 on the evolution equations, so the scalar/constraint calculation does not omit an independent spatial equation. This stress solves all rows and yields Q12 in the corresponding de Sitter chart. It is not chosen as a physical repair: its required value quantifies an extra source input that GU has not supplied here. NEC alone cannot support a broader no-go. If a,b,c are unconstrained positive coefficients, c=3a²/(28alpha) also realizes the target in vacuum; the native positive-moment relation is essential. Removing the required stress from the native target leaves nonzero scalar and Hamiltonian residuals (checked explicitly).

The tensor potential remains -6/tau²; neither this diagnostic nor positive F supplies healthy physical energy or nonlinear stability. No new prediction, cosmological fit or source one-form dark-energy identification follows.

## 4. Verification and postflight

[Probe](../../tests/program-focus/cosmology_onshell_massive_probe.py):24 exact SymPy checks; [certificate](../../lab/process/cosmology-onshell-massive-certificates.json) pins its inputs. [Lean](../../Lean/GUFormalization/CosmologyOnshellMassive.lean):six finite algebra/inequality lemmas, not the background equations or the Einstein-frame derivation. The background identity is also checked directly: substituting the full evolution rows into H_E=sqrt(Fref/F)(H+v/(2F)) gives Hdot_E= -Fref*kappa*(rho+p)/(2F²)-3Fref*v²/(4F³)-2Fref*C/(3F²). On C=0 this recovers the nonnegative-sum argument without relying only on the old frame derivation. The general smooth-background implication remains reviewed prose, not a Lean theorem. Two specialist reviews plus a hostile review are required for acceptance; see the [review record](../../lab/process/hostile-reviews/2026-12-03-cosmology-onshell-massive-review.md).

Linkage: the same reference moments, Einstein weight and tensor Q connect background realization to the prior factor survivor. They deliver no fermion positivity, current, record, gluing or gravity-scale selection. Close match: on-shell compatibility of a factorized higher-derivative equation; no new literature identification. Three-state ceiling and no-promotion rules remain intact.

Counter223->224, COSMOLOGY13->14,10 runs remaining; LB unchanged. Zero physical choices adopted. Physical-state packet remains3/3 used; no renewal. No verdict, source, cell, ledger or pillar changes. Revival of this control requires a source-compatible stress with the derived value, nonpositive moments or changed dynamics/domain; none is installed. Other massive factors require their own on-shell test. Regular work next rechecks dependencies of the existing priority queue; this LC result does not reopen a gated packet.
