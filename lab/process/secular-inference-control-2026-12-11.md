---
title: Secular coefficients do not determine nonlinear fate — owned scalar control
status: process
doc_type: inference-calibration
tier: T3
created: '2026-12-11'
program_target: LB-CLASS inference calibration
basis_commit: c2dcdab24e58d16c28156ec22ac2c4f06e950101
claim_effect: none
---

# A secular coefficient can expand a bounded exact observable

**ESTABLISHED: known-answer control reproduced.** The existing scalar equation has a bounded exact solution and an unbounded coefficient in its fixed-time small-rate expansion. This calibrates an inference; it supplies no new GU stability result, physical state or action transfer.

**Disposition: ADAPT seed3.** Reuse the already-owned one-dimensional nonlinear equation rather than inventing another toy action. This is sweep item1 of2 executed runs; the completed transfer audit is not rerun. The second item will supply the empty-class tally and final handoff. Scheduled priorities and LC cadence stay unchanged; process replication earns no scientific, LC, bet or packet credit.

## Frozen objects and provenance

[Criteria](secular-inference-control-preregistration.json) and the known-answer forecast were committed at `56850ca44`, with registry repair at `d3e71355e`, before computation. The pre-existing [curved-slice owner](../../explorations/conditional-build/bet-cosmology-curved-slices-2026-12-04.md) gives the constant-scalar closed-slicing relation Hdot=q, H²+q=H_star², and H=H_star tanh(H_star(t−t0)). This note replays only that scalar identity, not its cosmology interpretation or the LC result as a B-lane scientific finding. Set t0=0 and denote the already-positive rate H_star by e. This does not identify e with 1/kappa or the native John amplitude.

```gu-typed-objects
result: known-answer inference control, no new native evolution or physical observable
carrier: real scalar H on t>=0 LAYER=observed BRIDGE=conditional-scalar-control CHIRALITY=N/A
pairing: scalar absolute value only ON=control-observable
real_structure: real H and positive real rate e
grading: fixed-time formal order in e, not the native epsilon-order identification
action_owner: repository-construction -- scalar equation reused from the owned conditional leading metric model
target: control identity and inference boundary MAP-TYPE=not-a-map
```

The [geometry/physics distinction](../../GEOMETER-VS-PHYSICS-OBJECTS.md) and [source routing](../methods/source-native-comparator-routing.md) remain in force. `INTERNAL_STRUCTURAL_ONLY`: no source mechanism or physical interpretation is inferred. H boundedness is not bounded scale factor, geodesic completeness, or stability against other perturbations.

## Exact control and the time-scale distinction

The frozen scalar equation and initial data are

    dH/dt = e² − H²,    H(0)=0,    e>0, t>=0.

Its existing exact solution is H=e tanh(e t). Put z=exp(2e t)>=1. Then

    H=e(z−1)/(z+1),      e−H=2e/(z+1)>0.

Thus 0<=H<e for every finite t>=0; the limit is e. In contrast, at fixed t its Taylor expansion is

    H = e² t − e⁴ t³/3 + 2e⁶ t⁵/15 + O(e⁸).

The leading coefficient t is unbounded as t grows. The bounded nonlinear history therefore cannot be classified by extrapolating that coefficient to all time. The nonlinear feedback −H² eventually matters; dropping it gives a different equation.

A useful explicit error bound needs no numerical fit. For x>=0, 0<=tanh(x)<=x, because its derivative is 1−tanh²(x) and tanh(0)=0. Integrating

    x−tanh(x) = integral_0^x tanh²(s) ds

gives 0<=x−tanh(x)<=x³/3. Consequently

    0 <= e²t − H(e,t) <= e⁴t³/3.

For fixed t this justifies the first approximation. At t=T/e with T fixed, however, the exact error is e[T−tanh(T)], the same order in e as the leading prediction eT. A fixed-time expansion is not a uniform long-time bound. A failed uniform approximation is also not proof of instability.

**UNDETERMINED for the native printed two-phase John problem:** whether its mean response is bounded or unbounded in actual nonlinear evolution. The [native secular-modulation owner](../../explorations/conditional-build/secular-modulation-2026-12-11.md) already states this distinction and supplies a formal slow-corrector decomposition. The missing object is its genuine two-phase solution/graph with a uniform remainder and propagation estimate controlling complementary growing mean modes. This scalar replay neither supplies that object nor removes the native exact secular coefficient.

## Verification, forecast and process correction

[Probe](../../tests/program-focus/secular_inference_control_probe.py) and [certificate](secular-inference-control-certificates.json):15 exact checks on generation and replay. They check the differential and initial identities in hyperbolic and rational-exponential forms, expansion coefficients, recursive residual, bound identities and source formula. A changed nonlinear sign and a falsely constant-drift history are rejected by nonzero residuals. Inequalities use the written analytic proof above; they are not inferred from finite samples. No Lean or independent novel-theorem certification is claimed for this T3 known-answer replay.

Forecast E/R/U=.98/.01/.01; actual ESTABLISHED; Brier .0006. Attempt1 in the separate `secular-inference-calibration` requirement. This is a known-answer stratum, not evidence for GU or calibration of novel physical discovery. No prior forecast entry or outcome changed.

The forecast validator initially failed on **eight pre-existing entries referencing six missing requirement IDs**, identically at the starting basis. The repair registers those already-used IDs with empty historical-report lists; it does not infer historical attempts or alter their probabilities/outcomes. The generated view now validates. This small referential-integrity correction was necessary to validate the new entry, not a new governance rule or scientific result.

## Closeout

The exact control confirms why the native secular slope is useful evidence about perturbation theory but does not decide nonlinear fate. The substantive next test must control the actual nonlinear history on its stated time scale; another toy or another preparation bank would not answer it. No hard item is started here. All scientific counters, SOURCE status, ledger verdicts/grades, packet caps, priorities and physical choices remain unchanged.
