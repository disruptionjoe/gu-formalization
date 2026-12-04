---
title: Same-history quadratic continuation of the full-lower John graph
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: LB-CLASS
tier: T2
expected_delta: Test the declared full-lower John graph, stability and owned-order
  continuation without a fitted state selection.
actual_delta: ESTABLISHED formal continuation through second interaction order with
  equation-determined central feedback. Stable physical-state selection remains UNDETERMINED.
class_covered: Fixed K95 E1920 coefficient system, all lower terms retained, prescribed
  actual linearized A1 plus/minus harmonics; no coupled source solution.
premises:
- explorations/conditional-build/boundary-admission-wave-2026-12-04.md
- lab/process/work-packets/full-john-packet-2026-12-04.md
source_bridge:
  status: conditional
  reason: Prescribed frozen printed John connection and completed fermion coefficient
    evolution; no common coupled source action or physical selection.
kill_condition: Only the fixed harmonic/all-input claim is tested; no physical or
  SOURCE kill.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Same-history quadratic continuation of the full-lower John graph

program_target: LB-CLASS
tier: T2
expected_delta: Full-lower fixed-harmonic graph and its separate stability obligations.
actual_delta: ESTABLISHED formal continuation through second interaction order with equation-determined central feedback. Stable physical-state selection remains UNDETERMINED.

**GU-COMPARATOR-ROUTING — scope before inference:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). GU* K95; no SOURCE or physical-state transfer. `observer_readout_premise`: coefficient task maps, not physical detectors. `property_layer`: full ambient coefficient system at fixed frequencies.

```gu-typed-objects
result: full-john-packet
carrier: E1920 complex frozen completed coefficient carrier LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: no physical positive form ON=E1920
real_structure: faithful complex Clifford representation; paired primary-minus John harmonics
grading: Clifford and form degree, not particle content
action_owner: repository-construction -- prescribed printed A1 connection and completed fermion operator; no common variational model asserted
target: full-lower forced graph and stability MAP-TYPE=intertwiner
```

## Same history, not a splice

Wave3 criteria were fixed in8bddccdf8 after the first-order graph survived and the dueLC slot completed. Use the SAME paired single-phase A1 history, not the three different phase pairs available in older quadratic examples:

    T_s=(12-P(i s p))beta/2, s=+-1,
    beta=theta6 gamma7-theta7 gamma6,
    p0=p1=1,p4=6, k4=-6,k10=5.

The frozen printed nonlinear equation supplies the next coefficient:

    Q_r=sum_(s+u=r)Phi(T_s wedge T_u),
    (12+P(i r p))T2_r=-Q_r, r=0,+2,-2.

This is a repository-owned frozen printed equation with prescribed completed-fermion coupling. It is not a common on-shell source action/fermion solution, nor an adoption of a new stationary background.

## Connection correction — ESTABLISHED through order2

| Harmonic r | Q_r terms | T2_r terms | Insertion W_r terms |
|---|---:|---:|---:|
|0|0|0|0|
|+2|12|59|1346 in224 Clifford blocks|
|-2|12|59|1346 in224 Clifford blocks|

For r=+-2 the owned polynomial inverse has denominator58475520. Every coefficient of (12+P(i r p))T2_r+Q_r vanishes exactly. The corrections are Fourier conjugates. This is coefficient reality, not a proof of physical-adjoint or spinor-real-domain descent. An explicit example in each correction is coefficient-24 at exterior index4, Clifford blade gamma4. No unrelated interaction pair enters.

## Fermion graph and central feedback

Write the Fourier expansion, with x the actual central k coefficient:

    psi_0=x,
    psi_s=epsilon exp(i s t)H_s x+O(epsilon³),
    psi_(2s)=epsilon² exp(2i s t)H2_s x+O(epsilon³),
    x_dot=[A+epsilon²G2]x+O(epsilon³).

The central embedding is identity by the definition of x, so H0=0 is a coordinate convention, not a physical projection. Substitution into the same native equations forces

    G2=W0+V_+H_-+V_-H_+=V_+H_-+V_-H_+,
    2i s H2_s+H2_s A-B2_s H2_s=W_(2s)+V_s H_s,
    B2_s=-iN(k+2s p_sp)+L.

All lower L terms remain. For each second harmonic the full matrices again split into two960-coordinate blocks. Eight exact modular characteristic-polynomial gcds between A and B2_s-2isI are1. Consequently all second-harmonic Sylvester maps are invertible in characteristic zero. Since H_s and W_(2s) exist, this proves a unique implicit H2_s for the fixed central coordinate convention. The same adjugate/nonzero-resultant construction as wave1 applies.

The exact matrix expressions for G2 and H2_s are defined, but their full entries have not been materialized. **No claim that G2 is nonzero, has a particular sign, or changes an eigenvalue is made.** Holding A unchanged and demanding a stationary zero-harmonic correction would be a different test, potentially resonant; it is not substituted here. The feedback is fixed by the equations, not chosen as a stabilizing frequency shift.

An independent exact2x2 control solves all relevant Sylvester equations directly and checks central-feedback bookkeeping. The native connection coefficients and complete spectral certificates are retained for reproduction.

## Packet synthesis

| Wave / scheduled control | Three-state outcome | Remaining gap |
|---|---|---|
|1: full-lower first harmonic|ESTABLISHED unique implicit graphs; full output reachability1920|Selected physical state space, explicit H readout coefficients|
|2: stability/preparation|ESTABLISHED growing/decaying input/output and some unbounded initial-zero output; particular graph-output boundedness UNDETERMINED|Exact growing-input kernel/graph visibility, physical detector/current|
|LC: reduced scalaron validity|ESTABLISHED35/4 times absolute epsilon cubed error bound on the fixed local interval|Full tensor and14D remainder control|
|3: next owned John order|ESTABLISHED formal quadratic continuation with forced central feedback|All-order/analytic-domain continuation, finite-strength stability and physical selection|

The same full-operator Sylvester structure serves waves1 and3. It resolves algebraic compatibility in this fixed expansion; it does not resolve positivity, current/adjoint, boundary realization or preparation. No requirement(i)–(iii) is closed. The boundary question has not been rerun or resolved by these coefficient results.

The most informative narrow successor is to **determine the exact input kernel and evaluate the forced reduced feedback G2 on the growing input sector**: does the particular graph output see it, and what spectral change does the native feedback actually cause? That is distinct from selecting a stable subspace or assuming frequency dressing. Physical consequences still require the common variational metric/current/readout map. This is a recommendation, not new authorization, a packet extension or a priority change.

## Verification, forecasts and stop

The reproducible probe retains all coefficients, exact polynomial inverses, finite-field characteristic polynomials and Bezout certificates. [Certificate](../../lab/process/full-john-packet-certificates.json), [review](../../lab/process/hostile-reviews/full-john-packet-2026-12-04.md). Run `python tests/program-focus/full_john_packet_probe.py --stage preservation --verify`.

Forecast [.65,.15,.20] resolves ESTABLISHED, Brier .185; named attempt1, historical aggregate unknown. The three packet waves are exhausted. ScheduledLC was separate. Counter277->281, LB163->166, COSMOLOGY18->19/24; other bets unchanged. No SOURCE verdict, scientific-ledger grade, pillar, physical rule, choice-budget or priority change. K95-specific finite coefficients; no K77 rerun, continuum decay or uniform finite-strength claim.
