---
title: Zero memory can retain hidden initial information
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: 658476e9735a8b79062575ac51bf605463a60320
program_target: LB-CLASS
tier: T2
expected_delta: Exact two-map audit and minimum predictive extension of an owned finite reference realization.
actual_delta: ESTABLISHED split-dependent memory dimension and invariant four-state predictive realization; two extra coordinates beyond the Cauchy readout.
class_covered: Owned real oscillator pair with squared frequencies1,4, fixed summed Cauchy readout, all initial states; autonomous finite linear realizations with linear initialization and readout.
premises:
- lab/process/admission-readout-assessment-2026-12-14.md
- tests/program-focus/admission_readout_reference_check.py
source_bridge:
  status: conditional
  reason: Reference finite oscillator matrices are not a native D2 action/domain/current realization.
kill_condition: An exact identity failure refutes the proposed finite realization only; no new physical exclusion is selected.
missing_object: Same-construction native generator, admitted domain, readout and current for transfer of the two-map audit.
classification: CONVENTIONAL_COMPARATOR
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Audit both maps before interpreting memory

**ESTABLISHED:** the owned oscillator pair admits an exact description with zero feedback memory but two hidden initial data that affect its future output. The smallest autonomous linear realization reproducing all its output trajectories has four state coordinates: two more than the observed value/velocity pair.

**ESTABLISHED:** changing only the algebraic splitting can give a nonzero memory kernel and even a growing hidden resolvent pole, while leaving the same stable full system and output unchanged. Kernel poles alone are not physical growth diagnoses.

**UNDETERMINED:** a native D2 minimal predictive extension and action-compatible current/domain. This finite audit supplies neither. The older four-state/minimal-order theorem is reused, not new credit.

**GU-COMPARATOR-ROUTING:** Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). One owned finite reference system, no new action candidate or physical admission. K95 remains held; K77 only existing control, unused. No SOURCE, grade, ledger verdict, scientific matrix, cap, bet, priority or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: two maps and exact predictive state cost; actual_delta: complete finite audit.

## 1. Duplicate check and scope

The [admission/readout assessment](../../lab/process/admission-readout-assessment-2026-12-14.md), sections1 and5, already proves the distinct-frequency order count and the memory-plus-initial-forcing identity. Its [reference probe](../../tests/program-focus/admission_readout_reference_check.py) already supplies osc([1,4]), summed Cauchy readout and the asymmetric right inverse used below. [Unitarity assessment](../../lab/process/unitarity-readout-assessment-2026-12-14.md) separates fixed readout-kernel invariance from positive norm transport; [holonomy assessment](../../lab/process/holonomy-readout-assessment-2026-12-14.md) separates genuine quotient transport from curvature alone.

Targeted searches of December conditional-build and process notes for memory poles, minimal realization, Kalman decomposition, Hankel and initial-state transfer found no same-fixture rational two-map/splitting audit. This is bounded coverage, not a claim of corpus-wide novelty. The general control mathematics is standard. What is newly extracted here is its exact application to those owned matrices, with a finite reproducible certificate and an explicit continuation boundary.

Joe's directed finite test takes LB-CLASS388; no LC is due and prior T1 work is accepted. [Preregistration](../../lab/process/memory-two-map-preregistration-2026-12-16.json) was published8d63fa40a before computation. Forecast E/R/U=.85/.05/.10, verification-informed and excluded from blind discovery calibration: the prior theorem already predicts four states, and preliminary reasoning suggested the zero-memory example. Outcome E, Brier .035.

```gu-typed-objects
result: exact two-map and minimum predictive-extension audit
carrier: R4 oscillator initial data, observed R2 Cauchy pair, hidden R2 LAYER=toy CHIRALITY=N/A
pairing: no pairing needed for realization ranks; standard positive oscillator energy is unchanged ON=reference-state-space
real_structure: real state matrices, complex Laplace variable for resolvents
grading: observed/hidden coordinate split only, not a physical particle grading
action_owner: comparator -- previously owned finite reference matrices; not native D2
target: exact output trajectory realization and hidden transfer MAP-TYPE=intertwiner
```

## 2. One system, a family of bookkeeping splits

Let x=(q1,p1,q2,p2), xdot=A x, with

    A=diag([[0,1],[-1,0]], [[0,1],[-4,0]]),
    y=R x=(r,v)=(q1+q2,p1+p2).

The system has frequencies1 and2 and positive conserved oscillator energy (q1²+p1²+4q2²+p2²)/2. We do not infer any quantum interpretation.

For real a define the right inverse J_a y=((1-a)y,a y) and hidden coordinate h=(q2,p2)-a y. This is invertible coordinate bookkeeping on the same system and same output; it neither changes the physical readout nor chooses an admitted state. In coordinates(y,h),

    ydot=D_a y+C h,        hdot=B_a h+F_a y,
    D_a=[[0,1],[-(1+3a),0]],   B_a=[[0,1],[-(4-3a),0]],
    C=[[0,0],[-3,0]],          F_a=[[0,0],[-3a(1-a),0]].

The a=0 splitting is exactly the inherited reference right inverse. Symmetric a=1/2 and nonorthogonal a=2 are preregistered algebraic controls; the formulas classify all real a. No tuning or new model family is involved.

## 3. The two Laplace maps

Set b=4-3a and g=9a(1-a). Eliminating h gives

    ydot=D_a y + C exp(t B_a) h0
         + integral_0^t C exp((t-u) B_a) F_a y(u) du.

For Re(s) sufficiently large the ordinary unilateral Laplace transforms are

    Khat_a(s)=C(sI-B_a)^(-1)F_a = [[0,0],[g/(s²+b),0]],
    Hhat_a(s)=C(sI-B_a)^(-1)    = [[0,0],[-3s/(s²+b),-3/(s²+b)]].

Khat maps the history of y to the memory contribution in ydot. Hhat maps the independent hidden initial data to the forcing in that same equation. **Neither is by itself the complete transfer to y.** That response includes the inverse of sI-D_a-Khat_a.

| Split | Feedback memory | Hidden-initial-data channel | Minimum memory realization | Hidden initial response realization |
|---|---|---|---:|---:|
| a=0, inherited | zero | denominator s²+4 | 0 | 2 |
| a=1, other oscillator | zero | denominator s²+1 | 0 | 2 |
| a=1/2, symmetric | lower-left (9/4)/(s²+5/2) | denominator s²+5/2 | 2 | 2 |
| a=2, nonorthogonal | lower-left -18/(s²-2) | denominator s²-2 | 2 | 2 |

For every a, (C,B_a) is observable: stack C and CB_a to obtain rank2. For a outside{0,1}, columns F_a[:,1] and B_a F_a[:,1] span R2 (here [:,1] denotes the first column in one-based notation); their determinant is -9a²(1-a)². Thus (B_a,F_a,C) is controllable and observable, with two memory states. At a=0 or1, F_a=0 and the feedback memory vanishes, but the hidden initial channel still needs two states. The exact block Hankel ranks agree.

Hhat has normal rational matrix rank1, yet its minimal realization dimension is2. Pointwise transfer rank is not a count of hidden initial data or dynamical states.

### Explicit zero-memory example

At a=0, h=(q2,p2) evolves independently and

    rddot+r=-3[q2(0) cos(2t)+(p2(0)/2) sin(2t)].

Compare x0=0 with x0=(-1,0,1,0). Both have y0=(0,0), but the second gives r(t)=cos(2t)-cos(t), with rddot(0)=-3. Dropping the hidden forcing would replace it by r(t)=0. A vanishing memory kernel did not make the readout autonomous.

## 4. What is invariant, and the minimum extension

Let T_a x=(y,h). The probe proves the rational identity

    [sI-D_a-Khat_a(s)]^(-1) [I,Hhat_a(s)] T_a
        = R(sI-A)^(-1)

for every a, as a rational function. As actual Laplace integrals it first holds in their common convergence half-plane; subsequent cancellation is a meromorphic identity, not an assertion that every intermediate Laplace integral converges elsewhere.

The full poles are only ±i and ±2i. At a=2 the intermediate B_a has ±sqrt2 and a growing exponential, but this is not an eigenmode of the complete system. The exact feedback and initial-data reconstruction cancels the artificial singularities. Setting y feedback or h0 to zero independently can change the question. A numerical near-cancellation is not a certificate; this one is exact.

For a splitting-independent predictive extension take

    w=(r, rdot, rddot, rdddot),
    wdot=[[0,1,0,0],[0,0,1,0],[0,0,0,1],[-4,0,-5,0]] w.

The map x->w is the observability matrix with rows O,OA,OA²,OA³, O=(1,0,1,0). Its determinant is9. Thus every x is distinguished by its output trajectory; a finite-dimensional autonomous linear realization with linear initialization/readout reproducing all these trajectories needs at least four state coordinates. Four suffice by the displayed companion realization. If the existing pair(r,rdot) is retained, exactly **two additional scalar coordinates** are needed. They may be rddot,rdddot, or q2,p2, related by

    q2=-(rddot+r)/3,       p2=-(rdddot+rdot)/3.

The order-four relation r''''+5r''+4r=0 and its minimality were already owned. We supply the explicit extension maps and distinguish its invariant cost from the split-dependent memory order. A single extra linear state cannot retain the missing two independent initial data. This statement does not cover nonlinear encodings, an externally supplied forcing history or a preparation restriction.

A record of sufficiently regular exact output history can recover derivatives; actual noisy measurements need a conditioning/noise analysis. The mathematical extension is not a free new sensor or a physically supplied observation law.

## 5. Follow-ups and acceptance

| Follow-up | Readiness and disposition |
|---|---|
| Repeat oscillator order/rank theorem | Already owned; drop. This audit records reuse. |
| Fit a memory kernel while discarding hidden initial forcing | Do not treat as equivalent to the full initial-value problem. Any such simplification must declare its preparation law. |
| Finite native two-map audit | First authenticate A, O, a domain and the actual initial-data class on one atlas node; assembled coefficients alone do not supply a native invariant sector. UNDETERMINED bridge, no solver launched. |
| Approximate predictive extension with noisy readouts | Needs declared noise, accuracy and observation horizon. No numerical conditioning claim follows from exact rank. |
| Positive storage / contractive scattering | Existing same-construction port-and-supply audit remains prerequisite. Memory/observability does not supply the action-derived supply rate. |
| Current ordinary B continuation | Actual lower-order coupled D2 connection-row projection after the normal-kernel theorem; unchanged priority. |

[Exact probe](../../tests/program-focus/memory_two_map_probe.py) and [certificate](../../lab/process/memory-two-map-certificates.json):39 controls and deterministic replay, including input authentication, symbolic formulas, all-initial-data reconstruction, reachable/observable/Hankel ranks, jet companion identity and planted wrong interpretations. [T2 specialist review](../../lab/process/hostile-reviews/2026-12-16-memory-two-map-review.md) checks the distinction between transfer rank, realization dimension, unknown initial data and splitting artifacts. No proof-assistant or external-expert certification claimed.

Counter388->389; LB-CLASS246->247. Bets unchanged Joint Witness5/24, Positive Merge4/24; LC due391. No scientific matrix cell/intersection/shrinkage, ledger verdict, grade, SOURCE, cap, priority or physical-choice effect.

Plain English: the kernel can disappear without the missing information disappearing. Two extra scalar data make this particular view predictive; that count stays fixed even when bookkeeping changes the apparent memory or its poles. Native use now has a precise checklist: authenticate the full generator/readout/domain, compute both channels, and verify reconstruction before interpreting growth or choosing an approximation.
