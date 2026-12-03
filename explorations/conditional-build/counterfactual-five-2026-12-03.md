---
title: Five quick counterfactuals for the physical-state priority
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T3
expected_delta: Discriminate whether a dropped lower term, clock choice, trace reversal, weak coupling or future state selection is carrying a proposed resolution.
actual_delta: The massless canonical control acquires a gauge chain absent at nonzero mass; trace time and plain Frobenius leave negative directions; arbitrarily weak negative derivatives defeat finite scalar damping without a cutoff; future-selected initial data can change an earlier CTP insertion.
class_covered: Five explicitly changed finite canonical/principal/coefficient controls. K95 held as the reference; 9D toy principal calculation and cheap n4 inertia check. No full GU action, physical-state or admissibility classification.
premises:
- explorations/conditional-build/physical-state-constraints-2026-12-03.md
- explorations/conditional-build/observer-agreement-triage-2026-12-03.md
- explorations/conditional-build/eve-causal-ab-2026-12-03.md
- explorations/conditional-build/eve-causal-fg-2026-12-03.md
- explorations/conditional-build/ctp-initial-dual-current-2026-12-01.md
source_bridge:
  status: conditional
  reason: Canonical and principal controls reuse the held reconstruction; changed mass, trace form, clock, damping and future state are not source-selected. The CTP control is a finite comparator only.
kill_condition: Only the corresponding control inference fails if its fixed algebraic criterion fails. No full candidate, source, action-class or physical-quotient kill is attempted.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Result in brief

program_target: LB-CLASS
tier: T3
expected_delta: Five quick assumption-changing probes relevant to the existing physical-state gate.
actual_delta: None supplies a physical repair; each identifies a condition a proposed repair must meet. Full lower/fibre-integrated Dirac analysis remains first.

| Counterfactual | Exact control finding | Three-state interpretation |
|---|---|---|
|CF1 remove the lower mass term|A first-class chain appears only in the zero-mass coefficient control; nonzero mass gives four second-class constraints|**ESTABLISHED** sensitivity to omitted lower terms; full tilt/trace classification **UNDETERMINED**|
|CF2 use trace as time|Three negative spatial principal squares remain in the toy; four remain in K95|**RULED OUT** as a principal cure by time relabelling alone|
|CF3 undo trace reversal|The negative trace disappears, but time-space metric mixings remain negative|**RULED OUT** as a cure of all extra negative directions by this change alone|
|CF4 weak negative derivative plus damping|Any nonzero derivative strength beats every finite scalar damping at sufficiently high frequency|**RULED OUT** as a uniform unbandlimited principal cure; a cutoff is an additional input|
|CF5 future-bounded admission plus initial-dual current|Fixed initial data retain future-insensitivity; future-selected hidden initial data change an earlier insertion|**ESTABLISHED** dependency in the comparator; actual GU admitted-intervention causality **UNDETERMINED**|

These are counterfactual controls, not five new physical laws or five GU falsifications. No source, ledger, pillar, matrix-cell or choice-budget change.

```gu-typed-objects
result: five counterfactual controls for physical-state assumptions
carrier: finite Ostrogradsky coefficient action; completed 9D principal form-spinor carrier; two-coordinate CTP comparator LAYER=ambient+observed BRIDGE=declared-counterfactual-controls CHIRALITY=S-FULL-DIRAC
pairing: canonical Poisson brackets, fibre bilinear form, independent row-column duality ON=each_declared_control
real_structure: real canonical and fibre variables; complex Fourier coefficient evolution
grading: canonical/principal/coefficient controls kept separate
action_owner: repository-construction -- existing coefficient action changed only as an explicit control
target: assumption sensitivity MAP-TYPE=intertwiner
```

**GU-COMPARATOR-ROUTING — scope before inference.** `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). Gauge-chain counts below belong to the displayed finite coefficient action, not particle generations or native GU physical degrees of freedom. Damping and future admission are comparators, not imported mechanisms.

## Selection, fixed criteria and reuse

Basis 9e7b040c8. One T3 LB-CLASS probe wave at counter217; no LC due. The five controls were fixed before computation. CF1 targets the leading-nullity/gauge inference directly; CF2–CF4 distinguish cheap geometric or slow-rate escapes; CF5 tests the state-selection loophole in an otherwise causal coefficient formula. These were preferred over another full matrix census or an open-ended pairing search. The full Dirac chain remains the stronger substantive next task, beyond this requested quick pass.

Reuse: the existing physical-state result already owns nonzero-kappa constraint brackets and principal squares; Q1–Q4 owns derivative-deletion versus quotient distinctions; EVE owns metric-tilt versus boost and finite-propagation distinctions. The new comparisons are zero versus nonzero mass **through the full finite constraint chain**, trace-time normalization, variable trace-reversal signature, the small-coupling/high-frequency limit, and explicit future-selected initial-state sensitivity. No old physical conclusion is promoted by rerunning a check.

`observer_readout_premise`: no positive global observer or physical quotient. CF5 uses explicit M/J/insertion maps and distinguishes fixed versus future-dependent J. `property_layer`: canonical constraints, principal evolution and record causality remain different objects. Success would require the specified property in the changed control; failure cannot close an untested native completion.

## CF1 — what if the lower mass term were absent?

Use exactly the previously owned one-channel highest-mixed coefficient action, with q,w nonzero,

    L = w x z2' + q w (x y' - y x') + kappa w (x²-q y²)/2,
    z0'=z1, z1'=z2.

Its canonical Hamiltonian is H=p0 z1+p1 z2-kappa w(x²-q y²)/2. Primary constraints are

    phi=(p2-wx, px+qwy, py-qwx),
    chi=phi1-phi3/(2q).

At nonzero kappa, psi={chi,H}=-p1+kappa w y/2; the four-constraint Dirac matrix has determinant kappa² w⁴/4. This is the previously owned second-class control, not the complete parent chain.

Now set kappa=0 **only in this control**. Stabilization gives

    chi -> -p1 -> +p0 -> 0.

All five constraints are independent. Their bracket matrix has rank2. The combinations chi,-p1,+p0 are first-class; phi2,phi3 form the second-class pair with bracket2qw. The finite canonical count changes from (10-4)/2=3 to (10-2*3-2)/2=1 degrees of freedom. The three first-class constraints form **one gauge-function chain**, not three independent observer choices. With

    G[e]=e'' chi+e' p1+e p0,
    partial_t G+{G,H}=e''' chi,

and delta z2=e'', delta y=-e''/(2q), the massless L changes by the boundary derivative d(w x e''/2)/dt. Restoring the mass contributes kappa w y e''/2, breaking that particular symmetry. These direct checks supplement the bracket rank.

**Learning:** a dropped lower term can create a gauge symmetry absent from the retained equation. Leading nullity cannot decide whether tilts are gauge. Kappa=0 is not a continuation of the owned large-|kappa| analytic branch and is not adopted as an admissible background. Omitted direct-metric, lower and fibre-integrated terms remain necessary for the real Step1 classification.

## CF2 — what if zoom were the clock?

The toy signs are (-1,1,1;2,6,2,-2,-2,-3/2), with trace index8. Let N_j=A0^-1 A_j, so N0=I and N_j²=1/s_j for j!=0. Choosing trace time uses

    A_trace^-1 A_j = s_trace N_trace N_j,
    (A_trace^-1 A_j)² = -s_trace/s_j I   (j!=trace).

The probe computes these actual toy Clifford-block products. The remaining negative squares are -3/2 for the old base time and -3/4 for each tilt. The K95 sign formula similarly leaves the old time plus three tilts negative: four directions. More generally, selecting a nonnull negative time covector leaves inertia (p,q-1) on its orthogonal complement.

**Learning:** changing which negative direction is called time does not remove the others. This does not forbid a physical intrinsic clock accompanied by a derived restriction; it shows the clock alone cannot provide that restriction. No lower operator, domain or physical clock law is transported or adopted here.

## CF3 — what if trace reversal were the mistake?

Replace only the vertical form by the comparator

    K_lambda(h,k)=tr(g^-1 h g^-1 k)-lambda tr(g^-1h)tr(g^-1k).

The trace is orthogonal to the traceless complement, K_lambda(g,g)=n(1-n lambda), and every unit raw time-space mixing has norm -2, independent of lambda. Exact Gram inertia (positive,negative,null) is:

| Base n | Plain lambda0 | Held lambda1/2 | Degenerate lambda1/n |
|---|---|---|---|
|3|(4,2,0)|(3,3,0)|(3,2,1)|
|4|(7,3,0)|(6,4,0)|(6,3,1)|

Thus plain Frobenius removes one negative conformal direction but leaves all tilt negatives; with the base included the n4 ambient signature becomes (10,4), not one-time. The degenerate value has no inverse fibre metric in this grammar; a null direction there is not a derived first-class constraint.

**Learning:** trace reversal causes the *additional conformal* negative direction, not the whole multiple-time obstruction. Changing it cannot by itself deliver local positive energy on the unrestricted completed carrier. This is a nonnative form variation, not a newly admitted Shiab or source branch.

## CF4 — what if the dangerous coupling were tiny or damped?

Keep the exact toy negative square N6²=-I/2. Scale its derivative by epsilon and add scalar damping -gamma I as a control. On a normal Fourier mode eta, the temporal principal block is

    A=-i epsilon eta N6-gamma I,
    max Re lambda = epsilon abs(eta)/sqrt(2)-gamma.

The two-dimensional calibrated normal form has J²=-I and characteristic polynomial (r+gamma)²-epsilon² nu². For every epsilon>0 and finite gamma, a large enough normal frequency gives any prescribed positive growth. At epsilon=0 the bad derivative vanishes exactly; the limit is singular if frequency is unbounded. With an independently imposed abs(eta)<=Lambda, gamma>=epsilon Lambda/sqrt(2) controls this isolated principal block. That bound neither proves native damping nor nonlinear preservation of the cutoff.

**Learning:** “small coupling” or “slow at the modes sampled” is not a high-frequency well-posedness argument. A bounded rate for a lower-order cluster is still useful, but cannot substitute for a domain condition on the negative principal derivatives. These controls do not claim a physical loss channel, and they do not rerun the already-owned lower-cluster spectrum.

## CF5 — what if admission looks at the future?

Use the finite comparator x'=0, h'=r h+f(t)x, with r>0. Histories agree with f=0 through a meeting time tm; afterwards one keeps f=0 and the other has constant f until T. Fix visible x(0)=1. The future condition h(T)=0 selects

    h(0)=-f (exp(-r tm)-exp(-r T))/r.

For t<tm, U(t,0)=diag(1,exp(rt)). Set M=(1,0), J=(1,h(0))^T and C=[[0,1],[0,0]]. The initial-dual insertion is

    j(t)=M U(0,t) C U(t,0) J=exp(rt)h(0).

If J is held fixed, the later forcing changes nothing in this earlier insertion, exactly as the owned CTP argument requires. If J is reselected by the terminal condition, the earlier insertion changes by the displayed nonzero amount. The probe verifies the terminal condition and both derivatives with respect to future f.

**Learning:** a causal propagator plus a future-dependent state-selection map need not give a future-independent composite prescription. This comparison changes hidden initial data; it is **not a signalling experiment with the full past held fixed**. A future-admission law could instead restrict allowed future interventions so that the selected past remains fixed. GU must supply that actual rule before this comparator can decide its causality. Coefficient-level CTP causality is not withdrawn.

## Postflight and next action

50 exact checks in [probe](../../tests/program-focus/counterfactual_five_probe.py) and [certificate](../../lab/process/counterfactual-five-certificates.json); deterministic replay. The first draft expected -p0 for the massless tertiary constraint; the exact Poisson calculation corrected it to +p0 before any result was recorded. The explicit generator and boundary-variation checks agree. This T3 control wave is not T1/Lean certification of a full action or a physical no-go.

**Priority unchanged, with a sharper reason:** finish the lower/direct-metric/fibre-integrated Dirac chain. Do not infer gauge from a principal or massless truncation. Any clock or positive-domain proposal must handle the remaining negative principal directions; any future-bounded admission must specify how it acts on fixed-past interventions.

`linkage`: lower mass terms affect constraint type; principal signature affects every clock choice; future state admission affects the otherwise retarded current. No single tested object resolves these together. `close_match`: singular perturbation, canonical constraint bifurcation and boundary-selected state dependence; comparator only. No new choice, packet, rule-layer row or governance. No source/cell/ledger/pillar change; counter217->218, LB118->119. The existing full constraint gate continues; no further unbounded parameter scan is proposed.
