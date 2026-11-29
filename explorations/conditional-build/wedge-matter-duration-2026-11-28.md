---
title: "A uniform duration bound for matter-like expansion in the positive-reference wedge"
status: exploration
doc_type: conditional_response_result
created: "2026-11-28"
program_target: LB-CLASS
tier: T1
expected_delta: Decide whether lower-H or broad-reference states permit a prolonged matter-like epoch in the declared leading reduction
actual_delta: Every contiguous interval with epsilon between 7/5 and 8/5 lasts less than 0.827 e-fold for any conserved total NEC perfect fluid, at every Hubble scale
class_covered: Spatially flat expanding classical FLRW solutions of the fixed-clock leading reduction f(R)=bR²-aR+c with a,b,c,kappa positive, conserved perfect-fluid stress and rho+p nonnegative
premises:
- explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md -- declared leading positive-reference reduction
- explorations/conditional-build/wedge-observable-bridge-2026-11-28.md -- conditional physical matter and clock dictionary
- explorations/conditional-build/bet-cosmology-matter-era-2026-11-28.md -- prior high-H bound and open lower-H transient
- lab/sources/source-claim-register.yaml -- source custody; no native perfect-fluid identification
source_bridge:
  status: conditional
  reason: The same-wedge native stress and clock, total NEC and validity of the leading reduction through a physical matter epoch are not supplied by the source or proved here
kill_condition: Exclude a prolonged contiguous stated kinematic band only in the declared reduction and dictionary; no source-GU, retained-parent or empirical cosmology verdict
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: "INTERNAL_TARGET: prolonged matter-like expansion in the constant positive-reference leading wedge with conserved NEC matter"
canon_verdict_change: none
matrix_or_ledger_effect: Independently derived B-class evidence and pending versionless delta; scientific verdicts unchanged
---

# The lower-H escape is a short transient

program_target: LB-CLASS
tier: T1
expected_delta: Bound or exhibit a sustained matter-like interval without a high-H restriction.
actual_delta: Full-row NEC identity gives a uniform duration below 0.827 e-fold.

**ESTABLISHED:** in the declared leading reduction, every contiguous expanding interval with `7/5 <= epsilon=-Hdot/H² <= 8/5` has

    Delta N <= 15/47 + 5 log(9)/28 + 10/87
            = 0.826452996573... < 0.827,                 (1)

where `N=log(scale factor)`. The result is uniform in all positive coefficients, reference-moment spread, initial states and Hubble scale. It does not require `F>0` or positive total energy density. It does require the total null energy condition (NEC), `rho+p>=0`, and stress conservation in the stated matter/clock dictionary.

**RULED OUT:** a longer contiguous interval in that band within this class, including attempts to produce one by state or future-boundary selection alone. The band is a declared approximation to dust expansion (`w_kin=2 epsilon/3-1` lies within +/-1/15); it is not an observational confidence interval or a substitute for density and perturbation tests of matter domination.

**NOT MODELED / UNDETERMINED:** whether source-native matter obeys this dictionary and NEC; the native parent with retained displacement/connection; nonminimal derivative stresses; other clocks or spatial curvature. Source and overall GU remain INCOMPLETE. No new matter action, repair or physical choice is adopted.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

```gu-typed-objects
result: all-H duration obstruction for a contiguous matter-like expansion band
carrier: flat FLRW metric and conserved total perfect fluid LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: existing fixed Jordan matter-clock metric and finite positive covariant reference ON=declared_reduced_fields
real_structure: Lorentz minus-plus-plus-plus base; K95 leading positive-reference reduction, not native indefinite fibre integration or K77
grading: kinematic epsilon band; no physical chirality or index grading
action_owner: repository-construction -- existing leading wedge coefficient class, no new selected action
target: full constraint and evolution solution class MAP-TYPE=restriction
```

## 1. Reuse and source relevance

Basis `96785b5dbdbf077fd6f25502824435202a981e9c`; counter153, ordinary B, LB-CLASS/T1. The prior exploratory [matter-era test](bet-cosmology-matter-era-2026-11-28.md) bounded a high-H interval but exhibited a lower-H state with upward epsilon derivative. This wave independently derives a wider B-class theorem from the full equations, rather than importing a discovery-bet verdict. It consumes the lower-H duration question; it preserves the old transient exactly.

For positive reference moments the owned coefficients are `a=99 h m1/4`, `b=17 h m0/12`, `c=2115 h m2/16`. The proof covers every `a,b,c,kappa>0`, a larger class than the reference moment cone. No moment tuning or asymptotic high-H approximation is used. On conformally flat FLRW the Weyl-squared variation vanishes; this is the existing effective `f(R)=bR²-aR+c` subsystem, not a declaration that tensor perturbations are absent.

SC-ACT-02 (draft p45 eq9.7–10) and SC-ACT-05 / SC-OP-04/05 (p46 eq9.16–20) authenticate the translation and fermion arrows, not this minimally coupled physical fluid. SC-GEO-07 (p21 eq3.17 and p22) supplies observation geometry. Observation remains contraction, not KK projection. Geometer T04/T08/T09/T11/T15/T16 govern the transfer. The [observable bridge](wedge-observable-bridge-2026-11-28.md) leaves the same-wedge native stress/clock binding open; recent native-matter results preserve it as a genuine missing tuple.

Standard metric-f(R) background equations are reviewed in [De Felice–Tsujikawa, section 2.1](https://arxiv.org/html/1002.4928v2). The matter-epoch analysis of [Amendola et al.](https://arxiv.org/abs/gr-qc/0612180) is prior art for testing these models; the present finite-band estimate is checked directly below. No world-novelty claim is made.

## 2. Full equations and constraint

Set `F=2bR-a`, `F*=4bc/a-a`, `U=(F+a)²/(4b)-c`, and `v=Fdot`. With an arbitrary total perfect-fluid pressure, the full rows are

    Hdot = (F+a)/(12b)-2H²,
    Fdot = v,
    vdot = a(F-F*)/(6b)-3Hv+kappa(rho-3p)/3,
    rhodot = -3H(rho+p),
    C = 3FH²-U/2+3Hv-kappa rho = 0.                    (2)

Direct differentiation gives `Cdot=-4HC`. The spatial row
`-2F Hdot-3FH²+U/2-vdot-2Hv-kappa p` equals `C/3` under (2). Thus this is not a trace-only trajectory. There is no division by F: the algebraic result covers passage through F=0, without claiming physical regularity or positive tensor norm there. Classical differentiability of all displayed rows on the interval is assumed.

For H>0, put

    epsilon=-Hdot/H²,   f_epsilon=3 epsilon(2-epsilon)/2,
    X=a/(12bH²), Y=c/(72bH⁴), D=kappa rho/(36bH⁴),
    W=Y-X-D.

The H equation gives `F=12b(2-epsilon)H²-a` and its derivative gives
`v=12bH³[-epsilon_N-2epsilon(2-epsilon)]`. Substitution in the constraint gives

    epsilon_N = W-f_epsilon,
    W_N = 4 epsilon W + 2 epsilon X
          + kappa(rho+p)/(12bH⁴).                      (3)

Only total stress conservation and total NEC enter (3). For nonnegative dust d and radiation r the last term is `kappa(3d+4r)/(36bH⁴)`. Nonnegative total rho alone is insufficient; signed components need their own NEC check.

## 3. Three stages prove the bound

In the specified band, `24/25 <= f_epsilon <= 63/50`, `X>0`. Whenever W>0, (3) implies

    W_N >= (28/5)W > 0.                               (4)

Consequently each positive threshold can be crossed upward at most once while the history remains in this contiguous band. It cannot be crossed downward: its derivative is strictly positive at the threshold. The portions below, between and above the thresholds are therefore ordered connected intervals (possibly empty). No monotonicity of negative W is asserted.

* `W<=1/3`: `epsilon_N<=-47/75`. The available epsilon width is 1/5, so this portion lasts at most `15/47` e-fold.
* `1/3<W<3`: `(log W)_N>=28/5`. Integrating across a ratio at most9 gives duration at most `5 log9/28`.
* `W>=3`: `epsilon_N>=87/50`. The width1/5 gives duration at most `10/87`.

Summing proves (1); limits handle open endpoints and threshold equality. It also excludes an infinite interval since each portion has finite length. The result does not bound the sum of disjoint visits separated by departures from the band.

For a rational check, the degree-eight positive Taylor lower sum for `exp(11/5)` is `142077223121/15750000000>9`. Hence `log9<11/5`, and the bound is less than `94679/114492<827/1000`. Numerical integration is unnecessary.

## 4. Controls and exact scope boundary

**Old lower-H state survives.** At `a=b=kappa=1,c=10,H=1/2,F=1/2,rho=1/100,p=0,v=-4067/1200`, all full rows satisfy the constraint, epsilon=3/2 and `epsilon_N=1367/1800>0`. Its W lies between1/3 and3. It is a short transient, not a counterexample to (1).

**NEC-dropping counterexample.** For any positive coefficients choose `H_N=-3H/2` and

    F=6bH²-a, v=-18bH³,
    kappa rho=c/2-3aH²-(81/2)bH⁴,
    kappa p=-c/2-(81/2)bH⁴.                            (5)

Every row of (2), the spatial row and conservation hold exactly. Epsilon stays3/2 indefinitely and W=9/8. But `kappa(rho+p)=-3aH²-81bH⁴<0`, cancelling the growth argument. Starting with sufficiently small H even gives rho>=0 throughout the forward interval. This is a diagnostic NEC-violating stress, not ordinary dust, an adopted matter action or a healthy native state. It demonstrates why positive rho does not replace NEC.

**GR control.** Positive-Einstein GR with coefficient A>0 admits `H=2/(3t)`, `rho=4A/(3kappa t²)`, p=0 and arbitrary dust duration. Its constraint, acceleration and conservation pass. It is a different `b=0` differential-order class, not a singular substitution into (3).

**Radiation control.** The exact wedge solution F=F*,v=0,p=rho/3, `H²=c/(6a)+kappa rho/(3F*)` passes all rows where defined. For F*>0 its high-density epsilon tends2, outside the closed band in (1). The barrier degenerates at that boundary, as it should. Trace-sign and missing-pressure mutations fail constraint propagation.

## 5. What this changes; what remains open

The positive-reference reduction cannot obtain a long interval in this kinematic band merely by spreading reference moments, choosing lower H, adjusting initial state or selecting a future-stable subset. This shrinks a whole declared coefficient and solution class, not only a displayed trajectory. It does not decide observations until the physical fluid/clock and epoch-long reduction are justified.

| Shared object | Co-delivered item | Status / conflict |
|---|---|---|
| Same positive reference and leading elimination | Scalar gravity, dark-energy response and matter-era duration | ESTABLISHED conditional duration bound; state choices do not repair it |
| Same physical stress/clock binding | Static Newton/light tests, equivalence principle, fluid conservation/NEC | NOT MODELED / UNDETERMINED for native matter; primitive connection current is not this stress |
| Future/arrow state rule | Select histories inside this class | RULED OUT as a state-only way to exceed (1); no arrow/gravity transfer is assumed |
| Signed or zero-quadratic reference | Potential escape from coefficient premises | UNDETERMINED here; retain owned gauge-kinetic composition costs |
| Retained parent displacement/connection | Possible change of gravity and source together | UNDETERMINED; no new coupling or parent truncation adopted |

No physical choice is added. The historical grouping10/4/net6/0 stays unchanged and is not interpreted as a parameter dimension. No source-selected prediction, empirical bet kill, canon promotion, paper release or ledger verdict change follows.

The same-wave evidence projection repair attaches previously accepted material-matching, native-contact, on-shell-current and matter-order evidence to the actual `gravity_shiab` class cell. Prior integration used the nonexistent id `gravity` and silently skipped that cell. This is a visibility correction with an exact matched-cell assertion, not extra scientific credit or a verdict revision.

## 6. Verification and continuation

`tests/program-focus/wedge_matter_duration_probe.py` provides49 exact checks and identical replay. `Lean/GUFormalization/WedgeMatterDuration.lean` checks13 finite algebraic/inequality cores without sorry. ODE barrier ordering, integration and source applicability are reviewed mathematical prose, not a fully formalized cosmology theorem. Internal T1 acceptance requires two noncontributing specialists plus a hostile reviewer; acceptance and frozen hashes live in `lab/process/wedge-matter-duration.json` and its review artifact.

The completed native-receiver sequence is not reopened by this result. The next useful native delta requires the same-owner source/stress/state/detector tuple or a retained-parent gravity/source calculation together. A repeated square-completion or reference-support lemma has no new value; use the eligible ranked matrix alternative while that tuple is missing.
