---
title: D2 subtraction corner cancels locally; full exterior still needs a primitive-current bound
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS
tier: T2
expected_delta: Test the same exterior current and corner completion without imposing a tuned decay law
actual_delta: ESTABLISHED local radial transgression cancellation and divergent formal metric-current coefficient; finite-h primitive domain UNDETERMINED
class_covered: Same D2 identity transmission and native density; local Schur chart, full primitive target and separately typed formal order-h effective metric diagnostic
premises:
- explorations/conditional-build/d2-exterior-normalization-2026-12-11.md
- explorations/conditional-build/metric-quadratic-completion-2026-12-03.md
- explorations/conditional-build/dilation-metric-concomitant-2026-12-03.md
- lab/process/returning-exterior-preregistration.json
source_bridge:
  status: conditional
  reason: Same single reconstructed D2 action and conditional transmission; no source-selected asymptotic state or corner law
kill_condition: None from a divergent formal coefficient; an exact primitive on-shell obstruction would be needed
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
---

# The known corner mismatch cancels, but the full exterior is not closed

program_target: LB-CLASS
tier: T2
expected_delta: Full current/corner completion of the same exterior
actual_delta: ESTABLISHED local subtraction transgression; full primitive domain UNDETERMINED

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Boundary transgression and higher-derivative Green forms are mathematical tools, not adopted physical state rules.

```gu-typed-objects
result: local subtraction-corner cancellation and formal metric-current tail
carrier: same D2 primitives and moving transmission exterior LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: variational presymplectic current and native integration density ON=declared-jets
real_structure: real K95 geometry, independent complex fermion bars, zero-matter background
grading: primitive finite-h target versus formal h coefficient after connection elimination
action_owner: repository-construction -- unchanged D2 Sw plus SF; effective coefficient separately labeled
target: noncompact current integrability and corner representative MAP-TYPE=conditional-construction
```

## Selection, domain test and cost

Criteria published at8482ef862 before computation. This is PartB wave1 of the newly authorized cap2, continuing prior boundary-construction waves1–2 without resetting them. Same action, transmission and native density. Physical adoption remains0. The second new wave is gated on a completed preserved domain and is not consumed here.

The test core retains smooth compact-base-supported **basic** metric variations p(x), with arbitrary finite time jets; it does not make them compact in the fibre or impose a cancellation of selected moments. Connection and independent fermion variations can be tested with compact ambient support on finite charts, but all common transmitted jets remain allowed. Zero matter and the inherited homogeneous bosonic branch are the background, not a claimed completed noncompact on-shell phase space. The branch remains locally admitted and has zero relative density. Evolution-preserved trace/perturbation completion of this core is not yet established.

## 1. Radial transgression removes the subtraction curl

In the already-used Schur chart, write spectator volume as dV and

```
mu=rho(S) dt wedge dr wedge dV,
beta=−r rho(S) dt wedge dV,        d beta=mu.
```

This is a local primitive of the existing subtracted density, not a replacement measure or a second action. With chi=delta X composed with X^-1, the subtraction −ell(h)d beta changes the extended potential by

```
−ell X*(i_chi mu + d i_chi beta) = −ell delta(X*beta).
```

The equality is Cartan's formula with beta independent of primitive dynamical fields and h fixed. Its field-space curl is zero. Thus the **radial-chart transgression convention**, including the corner term, cancels exactly the kinematic normalization curl computed in the preceding wave.

For X_(a,b):(t,r)→(exp(b)t+a,exp(−b)r), the old cap density is ell rho exp(−b) da dr. The corner density d(i_chi beta) is its negative; both b components vanish on reference t0. The opposing two-form curls cancel with the same orientation and Maurer–Cartan convention. Omitting the corner restores the old nonzero curl.

This is not a unique canonical global GU prescription: beta→beta+dalpha changes the representative, and global patching/other fibre ends are not settled. No extra free coefficient is fitted. The result resolves the **known additive-subtraction artifact** in this chart; it does not cancel the full field-dependent native current or establish finite charges.

## 2. Complete formal-order-h metric concomitant has a nonintegrable tail

The owned formal connection elimination gives L_eff=(h/2)(F2+F4+F6)+O(h³) at quadratic metric amplitude. F2 is the fixed-y curvature-linear/GammaGamma sector; F4 is quadratic in linear curvature (second base derivatives); F6 is quadratic in its derivative (third base derivatives). All three belong to the same formal h coefficient. This is not the exact finite-h primitive Hessian.

Take local time-only diagonal metric histories, and two compact-base-supported variations equal near the cap to a constant lapse variation and an affine spatial-scale variation. Their second and higher jets vanish there. At the flat background, coefficients are base-constant. Every polarized F4 Green-current term distributes three derivatives across the pair; every F6 term distributes five. Neither can be distributed with at most one derivative on each variation, so **all mixed-component/multiindex terms vanish** for this pair. Scalar controls illustrate the identity; the derivative-count proof covers the full tensor expression.

The surviving complete formal coefficient is the owned primitive lapse–scale concomitant

```
omega_h(partial_N,partial_ai') = −(m0+mi)
                             = (99h/4)rho(S)(Y00+Yii),
m_a=−(99h/4)rho(S)Yaa.
```

The metric family has Ric0i=0 identically, so nonzero mixed Y0i do not add a term for this diagnostic. The full Schur inverse gives

```
Y00=(w^T S^-1 w−1)/r²,       Yii=(S^-1)ii,
omega_h=(99h rho/4)[(S^-1)ii+(w^T S^-1w−1)/r²].
```

Choose a **witness subset**, not an admitted domain: a compact spectator neighborhood of the exact SPD matrix in the probe, with (S^-1)ii>1/2 and bounded w. Positive definiteness and the inverse-diagonal margin are exact; continuity supplies an open positive-volume neighborhood. For r≥2 the bracket is at least1/4 because w^T S^-1w≥0. Native rho is positive and bounded below there. The radial integral therefore diverges linearly. Explicitly its R coefficient is99h rho(S)(S^-1)ii/4. This uses an open tube, not the measure-zero set w0/SI.

**ESTABLISHED at formal coefficient scope:** subtracting the constant background density does not make this metric-current coefficient integrable on the full fibre. The radial-chart embedding improvement is field-independent; on this pair of metric variations at fixed embedding it does not remove that coefficient.

## 3. Why this is not an exterior no-go

Connection elimination correlates delta T=−h delta J+… with metric variations. It is not the primitive fixed-varpi slice, and no uniform h expansion on the whole noncompact r tube has been proved. Even h exp(−hr) has a nonintegrable first h coefficient1 but a finite integral at every h>0. The exact countercontrol prevents exchanging expansion and integration.

These test jets have not been proved to be coupled on-shell tangent solutions. A legitimate derived domain may constrain their connection response; merely deleting basic metric variations would change the requested class. Fermionic and connection compact-support test cores alone cannot supply the missing metric completion.

**UNDETERMINED — remaining coupled realization problem:** the exterior perturbation/trace domain with finite integrable generators. Its next calculation is a uniform radial bound for the **full finite-h primitive metric/connection current on coupled tangent solutions**. Global corner patching, other fibre ends and evolution preservation remain separate completion obligations; a radial bound alone would not supply them. The D2 composition differential and full primitive potential are owned; the required contractions and coupled solution estimate are still uncomputed, not source formulas declared nonexistent. This wave computes the complete formal h coefficient on a decisive jet pair, not that full all-h estimate.

Consequently PartB wave2 does not run. Tilt/trace first-/second-class classification, boundary charges, reduced signature and reduced measure remain UNDETERMINED. MG1/MG5 gates remain unmet. The four negative principal directions remain covector directions of differentiation; no field elimination or quotient removes them here. Different exterior laws could change global charges/domain; no second realization was tested.

## Verification and closeout

[Probe](../../tests/program-focus/exterior_corner_completion_probe.py), [certificate](../../lab/process/exterior-corner-completion-certificates.json), [internal T2 review](../../lab/process/hostile-reviews/returning-exterior-2026-12-11.md). Exact transgression/orientation, higher-jet controls, non-diagonal Schur inverse, SPD margin and nonuniform-limit control. Overall forecast UNDETERMINED, Brier0.095; third registered D2-boundary-realization attempt. Regular341→342/LB211→212. No SOURCE, grade, ledger verdict, bet, priority, D/E reset or physical-choice adoption.

Plain English: the previously identified subtraction corner can be cancelled by including its own local boundary transgression. But a genuine metric-current term still grows across the fibre in the controlled formal expansion. That is a warning about the full exterior, not a proof it fails. The single next informative calculation is the exact coupled primitive current's radial bound; without it there is no honest generator classification yet.
