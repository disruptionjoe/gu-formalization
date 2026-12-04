---
title: Finite-time readout bounds for weakly exposed growing clusters
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: LC-BETS
tier: T2
expected_delta: Quantify signal strength and observation horizon beyond the existing
  rank certificate.
actual_delta: 'ESTABLISHED: on the owned four-dimensional growing clusters, finite-time
  F readout has two-sided bounds proportional to epsilon squared. Exact weak-coupling
  visibility has no coupling-uniform absolute finite-time lower bound; physical/on-shell
  detection remains UNDETERMINED.'
class_covered: Frozen K95 O8, spinor-only off-shell C4(T45), axis1 k=+1/-1, one four-dimensional
  complex cluster in a512 auxiliary block per sign. Real coupling |epsilon|<=1e-9;
  auxiliary Euclidean cluster-coordinate and128-output norms.
premises:
- lab/process/dirac-threshold-memory-certificates.json
- tests/program-focus/dirac_threshold_memory_probe.py
- lab/process/work-packets/finite-readout-2026-12-04.md
source_bridge:
  status: conditional
  reason: C4(T45) control is off-shell. F is a coefficient task map; no physical detector,
    norm, clock or actual John-history transfer supplied.
kill_condition: A failed bound changes only this coefficient diagnostic; no physical
  exclusion.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: LC counter and BET-2PLUS1 evidence only; no scientific row,
  SOURCE, pillar, choice or priority change.
---

# Finite-time readout bounds for weakly exposed growing clusters

program_target: LC-BETS (BET-2PLUS1)
tier: T2
expected_delta: Quantitative bounds beyond qualitative cluster injectivity.
actual_delta: Accumulated squared coefficient readout is proportional to coupling squared at each fixed positive time; logarithmic waiting-time bounds quantify exposure.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). No established-physics identification or SOURCE claim.

```gu-typed-objects
result: finite-time coefficient observability estimate
carrier: four-dimensional complex invariant-cluster coordinates inside a512 auxiliary block of frozen K95 O8 LAYER=ambient BRIDGE=physical-detector-unestablished CHIRALITY=S-FULL-DIRAC
pairing: auxiliary coordinate/output Euclidean norm; no physical energy ON=declared_cluster_coordinates
real_structure: existing complex Clifford realization and real coupling; a single complex cluster is not asserted to be a real physical state
grading: inherited auxiliary parity and growing/decaying clusters, not families
action_owner: repository-construction -- frozen completed fermion control, not an on-shell coupled action
target: F readout accumulation MAP-TYPE=homomorphism
```

Basis `a40e3046586f437ef2f44c7ef044318b6a79b86e`; criteria and forecast published as `3143a04bd` before computation. [Criteria](../../lab/process/work-packets/finite-readout-2026-12-04.md), [certificate](../../lab/process/finite-readout-certificates.json), [probe](../../tests/program-focus/finite_readout_probe.py), [review](../../lab/process/hostile-reviews/finite-readout-2026-12-04.md). Reuses the [threshold-memory owner](dirac-threshold-memory-2026-11-29.md), committed at `8437fd0e`; the [CW-admission owner](bet-2plus1-cw-admission-2026-11-29.md), `dd6f0a72`, establishes the off-shell warning.

## Result

**ESTABLISHED at coefficient scope:** exact visibility can coexist with arbitrarily weak finite-time signal. Every nonzero coupling in the certified interval gives a positive finite-time observability Gramian on each tested growing cluster, but all its eigenvalues scale as epsilon² at fixed T>0. At epsilon=0 this cluster is F-invisible. The waiting time for a fixed auxiliary amplitude threshold diverges logarithmically as |epsilon| tends to zero.

**UNDETERMINED:** physical detectability, physical instability, actual John-interaction transfer, noise and units, a common admitted PDE domain, or a physical positive current. This is not a state-selection rule. No physical interpretation follows from the positive Gramian: it is defined by squaring an auxiliary output norm.

The previously owned whole-record observability at epsilon=.01 and1 is not extended here. Our bound is for four-dimensional clusters and |epsilon|<=1e-9 at k=±1, not arbitrary strength, all O8 states, the full carrier, or all momenta. No generation count or BET-2PLUS1 verdict follows. The norm argument is general finite-dimensional algebra; the certified cluster, constants and coupling interval are K95-specific and have not been transferred to K77.

## Proof and certificate semantics

The owner's `graph_certificate` fixes Schur coordinates T and a graph X_epsilon=T[I;U_epsilon]. In those coordinates its reduced generator is

\[
K_\epsilon=cI+\Delta_\epsilon,\qquad F X_\epsilon=\epsilon Z_\epsilon.
\]

The stored `eigenvalue_disk_radius` bounds **||Delta||infinity**, since it is constructed as `b11+b12*rho`; it is stronger than an eigenvalue location. This distinction is essential: eigenvalues alone would not bound nonnormal transient behavior. The stored readout certificate supplies a left inverse of Z, with infinity norm at most L, and ||Z||infinity at most U. All statements are uniform on the owner's real coupling interval. Stored JSON floats are converted to their exact binary64 rational values; an additional conservative10^-15 center allowance is retained. The certificate's coupling bound contains the stated rational interval.

For both k signs and both growing/decaying clusters, exact comparisons with the owned outward bounds give

\[
|\Re c|-2\|\Delta\|_\infty>\alpha=.733,
\quad |\Re c|+2\|\Delta\|_\infty<\beta=.737,
\quad L<18,\quad U<1/3.
\]

In dimension4, ||Delta||2<=2||Delta||infinity. A left inverse yields ||Zz||2>=||z||2/(2L)>=||z||2/36. Its128 output rows give ||Zz||2<=sqrt(128)U||z||2<4||z||2. The Hermitian part of K, or the exponential and its inverse, therefore bounds singular growth without assuming normality. For a growing cluster and t>=0,

\[
\frac{|\epsilon|}{36}e^{\alpha t}\|z\|_2
\le \|F X_\epsilon e^{K_\epsilon t}z\|_2
\le4|\epsilon|e^{\beta t}\|z\|_2.
\]

Define W_T=integral0^T exp(K* t)(FX)*FX exp(Kt)dt, an auxiliary coordinate Gramian. Integrating the same trajectory on both sides proves

\[
\boxed{\frac{\epsilon^2(e^{2\alpha T}-1)}{1296(2\alpha)}I
\quad\le W_T\le\quad
\frac{16\epsilon^2(e^{2\beta T}-1)}{2\beta}I.}
\]

For every fixed T>0, this is a two-sided Theta(epsilon²) bound. Inverse amplitude recovery has absolute gain proportional to1/|epsilon|; this is **not** a claim that the relative condition number must diverge. The ratio of these bounds is independent of epsilon at fixed T. A rescaled observation F/epsilon removes the amplitude factor algebraically but changes the task map and any output-noise normalization; no such readout is adopted.

The decaying-cluster control similarly gives

\[
\frac{\epsilon^2(1-e^{-2\beta T})}{1296(2\beta)}I
\le W_T\le
\frac{16\epsilon^2(1-e^{-2\alpha T})}{2\alpha}I.
\]

It saturates as T grows; the growing-cluster integral instead diverges at fixed nonzero epsilon. Thus the limits epsilon→0 and long observation time have different effects. This is finite coefficient observability, not irreversible leakage or physical energy.

## Quantitative horizon

Fix ||z||2=1 and auxiliary threshold q=1 before computing. Continuity and the envelopes imply that the first threshold crossing lies between

\[
\left[\frac{\log(q/(4|\epsilon|))}{\beta}\right]_+
\quad\hbox{and}\quad
\left[\frac{\log(36q/|\epsilon|)}{\alpha}\right]_+.
\]

No monotonic-readout assumption is required: the upper envelope excludes earlier crossings and the lower envelope guarantees a crossing by the upper time. The following decimal endpoints are rounded outward.

|Absolute coupling|First threshold crossing, auxiliary time|
|---:|---:|
|10^-9|[26.237410,33.160689]|
|10^-12|[35.610212,42.584639]|
|10^-15|[44.983014,52.008589]|

A thousandfold coupling reduction shifts these lower/upper bounds by roughly9.37/9.42 time units. These are envelope shifts, not an exact measured delay. The certificate also gives integrated bounds at T=1,10,30,50. Neither q=1 nor the coordinate norm nor these time units are physical normalizations.

## Verification, learning and continuation

63 checks pass: owned certificate and five dependency hashes; all four graph/readout premise checks; rational common constants; two independent exponential/log interval implementations (Taylor/atanh rational series with outward rounding, versus mpmath interval arithmetic); scalar endpoint/derivative and nonnormal Hermitian-envelope controls; epsilon0 and decaying controls. These checks verify the new consequences. The owner's large matrix interval computation is **reused**, not independently rerun. The proof above supplies the general matrix inequalities; the finite controls alone do not prove them. An initial scalar-control assertion compared unsimplified SymPy syntax; replacing it with exact simplification fixed the checker without changing the calculation or criterion.

Single read-only T2 specialist review: PASS, no blocking corrections. Forecast E/R/U=.85/.05/.10 resolves ESTABLISHED, raw multiclass Brier=.035. This is prospective quantitative-readout attempt1; qualitative predecessors are correlated reused evidence, and historical unregistered totals remain UNDETERMINED. No GU posterior update.

This answers the bounded diagnostic without changing the physical-state gate: a binary rank test overstates what one knows about finite-time signal size. Next informative input is an owned on-shell interaction and physical readout/current map to which a quantitative bound can be transferred. Do not restart a norm or boundary search from this coefficient result. LC counter275→276; BET-2PLUS1 runs18→19/24; LB162 unchanged; existing regular queue and priorities remain. No SOURCE verdict, scientific ledger, pillar, choice-budget or publication-status change.
