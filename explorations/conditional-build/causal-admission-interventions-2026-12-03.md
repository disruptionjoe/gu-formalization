---
title: Fixed-past interventions require a forcing and selection map
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T3
expected_delta: Make priority04 intervention and state-selection requirements explicit using the actual John cutoff residual and the owned CF5 control.
actual_delta: The two native John quadratures have independent time-symbol images; varying their amplitudes requires forcing. In CF5 the exact fixed-past and fixed-terminal future-forcing space is a nontrivial codimension-one weighted-moment kernel.
class_covered: GUstar K95 frozen low-Phi printed connection at kappa12, one owned linear John pair and finite temporal Fourier support through the checked quadratic order; separately the two-coordinate CF5 boundary-selection control. No coupled physical admission theorem.
premises:
- explorations/conditional-build/native-graph-preservation-2026-12-01.md
- explorations/conditional-build/native-boundary-causality-2026-12-01.md
- explorations/conditional-build/ctp-initial-dual-current-2026-12-01.md
- explorations/conditional-build/counterfactual-five-2026-12-03.md
- lab/process/protocol-layer-mechanisms-2026-12-03.md
source_bridge:
  status: conditional
  reason: The native John coefficient equation and independent-dual CTP grammar do not select coupled source interventions, physical initial-state selection, a physical adjoint or positive state space.
kill_condition: Rank below two invalidates the fixed-pair cutoff diagnostic; failure of the control moment identity invalidates that control characterization. No GU route or source kill is attempted.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: none
---

# The past can stay fixed, but the allowed future must be specified

program_target: LB-CLASS
tier: T3
expected_delta: Replace the vague allowed-future bridge with explicit forcing and selection obligations on the existing objects.
actual_delta: Native rank-two cutoff residual; nontrivial fixed-past future kernel in the CF5 control. Physical coupled admission remains UNDETERMINED.

| Test | Three-state finding |
|---|---|
| Actual John pair under a time-dependent envelope | **ESTABLISHED:** exact time-symbol rank2; a changing amplitude requires a nonzero source residual in this pair |
| Finite homogeneous histories with the same entire past | **ESTABLISHED:** unique in the stated finite temporal span; this does not model freely changeable future interventions |
| CF5 future forcing with fixed full past and terminal condition | **ESTABLISHED:** exactly one weighted-moment condition; nonzero future forcings satisfy it |
| Native coupled intervention and state-selection rule | **UNDETERMINED:** no such map supplied by the tested owners; not an absence theorem |
| Physical causality, positivity or records | **UNDETERMINED:** no promotion from either finite calculation |

**GU-COMPARATOR-ROUTING — scope before inference.** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). The CF5 boundary-selection system is a comparator. Its moment kernel is not a native GU admission rule. The John calculation is native to the declared frozen printed member, not a source-selected physical system.

```gu-typed-objects
result: native cutoff residual and fixed-past selection control
carrier: frozen printed K95 connection coefficients; separately CF5 two-coordinate histories LAYER=ambient+observed BRIDGE=explicit-coefficient-control-only CHIRALITY=N/A
pairing: independent row-column insertion; coefficient rank uses no physical norm ON=coefficient_controls
real_structure: conjugate John quadratures; real CF5 coefficients
grading: connection form/Clifford grades, not particle grading
action_owner: repository-construction -- printed linear equation and separate finite boundary control
target: admissible intervention requirements MAP-TYPE=restriction
```

## Preflight, reuse and limits

Basis `89b22e4189194d06e2584a29f562032451e57c15`. Priority04 permits light dependency typing while its physical verdict is gated. Items02/03 remain gated; item11 is consumed. Boundary3/3 and additional quotient1/1 stay closed. Counter230, LB128; no scheduled LC displaced. This is one T3 diagnostic, not a new boundary packet or a class kill.

Reuse: native-boundary-causality already distinguishes external cutoff probes from on-shell histories; CF5 already shows that future-selected hidden initial data can change an earlier insertion. Neither result is rerun for new verdict credit. The new calculations are the **actual residual rank** of both native quadratures and the **complete allowed-future kernel in that finite control**, including nonzero examples. PL1's selection obligation is thereby sharpened without adopting it.

`observer_readout_premise`: global indefinite evolution with the owned partial/shared readouts; no globally positive form or self-sufficient single view. Full past includes hidden state, not just M's visible summary. `property_layer`: coefficient interventions and shared-current dependence, with physical admission/positivity gated. Success criteria were fixed before computation: native residual and control kernel computed, or their precise failure; no inferred physical causality.

## 1. Native cutoff residual

Use the existing sparse engine and actual seed

    S_(6,7)=1, S_(7,6)=−1,
    f=(f0,f1,f4)=(1,1,6), kappa=12,
    P(f)T=Phi(i f wedge T),  Tc=(12−P(f))S.

The engine verifies `(12+P(f))Tc=0`. Put `V=Re(Tc)`, `W=Im(Tc)` and

    Q_R=V cos(theta)−W sin(theta),
    Q_I=V sin(theta)+W cos(theta), theta=f dot x.

These are real quadrature solutions of the held constant-coefficient linear equation. The coefficient involution/current reality questions are not replaced by an ordinary positive Hilbert interpretation. For real differentiable envelopes a(t),b(t), the product rule gives

    L(a Q_R+b Q_I)=a' Sigma0 Q_R+b' Sigma0 Q_I,
    Sigma0 T=Phi(dt wedge T).                              (1)

The two columns `(Sigma0 V, Sigma0 W)` have rank2 on the full14D form/Clifford carrier. In engine coordinates (form mask, Clifford mask), rows `(128,65)` and `(128,64)` give the exact minor

    [24  0]
    [ 0  4],            determinant96.                     (2)

The full coefficient Gram is diag(1152,23712); this is a convenient rank check in a finite coordinate list, **not physical energy**. The independent compact symbol formula agrees with both columns. The phase rotates the two columns by a determinant-one real matrix, so (2) remains invertible for every phase. Therefore (1)=0 forces a'=b'=0 in this fixed pair. A smooth future-only change in these amplitudes needs the explicit nonzero forcing (1). Other polarization/source families are not classified.

The spatial square is r_spatial²=1+36=37, giving margin1 over kappa²/4=36. A time envelope does not change these spatial frequencies. Thus passing that spatial support inequality does not by itself make the cutoff solve the homogeneous equation. **This is not a claim that arbitrary cutoff jets satisfy all CW compatibility conditions:** the constrained input-to-solution map and forced equation must still be checked. Nor are these plane waves global spatial-L2 data; they retain the owned finite-mode/tempered status.

The finite first/quadratic histories used by the owned graph calculation have temporal frequencies in {−2,−1,0,1,2}. At any fixed spatial point, the five time jets form a Vandermonde matrix with determinant−288. Consequently a difference vanishing on an open past interval vanishes identically in this finite span. This elementary uniqueness is not an interacting common-domain theorem, and higher nonlinear orders are not covered. Testing only identical homogeneous pasts would therefore provide no nontrivial future intervention in this class. It cannot certify physical causal independence by itself.

## 2. What a nontrivial allowed-future class looks like in CF5

Keep exactly the owned comparator

    x'=0, x(0)=1;   h'=r h+f(t)x, r>0;   h(T)=0.

Two forcings agree up to tm. Terminal selection implies

    delta h(0)=−integral_tm^T exp(−rs) delta f(s) ds.        (3)

Because the past forcing agrees, **the entire past state agrees iff this moment is zero**. On continuous real forcings supported in the future interval, the moment is a nonzero linear functional, so its kernel has codimension1. This is the maximal linear space of forcing differences satisfying both fixed-past and fixed-terminal requirements **in this control**, not a count of GU law parameters or information bits.

The kernel is nontrivial. Let g vanish at both interval endpoints and set

    delta f=g'−r g.

Then exp(−rs)delta f=(exp(−rs)g)' has zero integral; the hidden response is delta h=g with zero past and zero terminal value. Conversely, if the moment vanishes, define

    g(t)=exp(rt) integral_tm^t exp(−rs)delta f(s) ds.

It has both zero endpoints and solves the same response equation. For a compactly supported smooth forcing, g is also smooth and zero outside the interval. Thus the parametrization covers the smooth compact-support kernel as well; it is not merely one handpicked cancellation.

For finite symbolic verification shift the future interval to[0,1], take g=t³(1−t)³ and extend it by zero. The response is C2 and its required forcing C1. The probe verifies the weighted primitive exactly and repeats it for g times t^j, j=0,...,3. Arbitrary C-infinity compactly supported g gives the smooth version; no claimed C-infinity regularity for the polynomial extension. A constant future forcing, by contrast, has moment (1−exp(−r))/r and requires a changed past under the terminal rule.

The named early insertion in CF5 is j(t)=exp(rt)h(0), whereas M(x,h)=x alone is blind to h. Hence unchanged M is insufficient: the current detects every nonzero delta h(0) in this control. Restricting future variations to the kernel makes this early insertion unchanged without forbidding all future changes. This resolves neither the native terminal-bar/initial-dual incompatibility nor physical signalling: the control has no native coupled source/detector realization.

## 3. Exact bridge requirements and stop

A meaningful native fixed-past test must supply, together:

1. A joint equation/source map producing a nontrivial future forcing class, including the residual(1) or an alternative native intervention. Merely cutting off a free John mode is not that map.
2. An admission and selection map on the coupled connection/fermion data, with the complete past held fixed. It must determine which future changes are allowed; the control's scalar moment is not a substitute.
3. The chosen current/readout on the same domain, including its dependence on selected initial data and bars. For all named early insertions, selection changes must either vanish or lie in their common invisible subspace, **not just ker M**.
4. A common evolution domain for those sources and currents. The owned finite-interval base-L2 multiplier construction supplies coefficient evolution for smooth bounded John envelopes, but not a coupled CW admission law or physical adjoint.

These are requirements, not four adopted ingredients. Nothing here changes the causal fixed-initial coefficient CTP identity. The old terminal response still has its future tail; whether native admissible interventions realize it remains UNDETERMINED. No positive pairing, quantum probability, irreversibility or observer activation follows.

**Linkage:** the same native John time symbol identifies the missing forcing, while the control's terminal selection identifies the missing allowed-future rule. Neither supplies the other; no single object closes both gates. The rank computation is K95-specific; the product-rule and finite boundary-selection logic are general at their stated assumptions. K77 is not rerun.

**Postflight:** 33 exact checks in the [probe](../../tests/program-focus/causal_admission_interventions_probe.py) and [certificate](../../lab/process/causal-admission-interventions-certificates.json). A read-only mathematical scope review accepted the diagnostic after clarifying Fourier support and certificate key normalization. T3 diagnostic acceptance only, not a new Lean-certified or T1 physical theorem. Counter230->231, LB128->129. Priority04's light dependency pass is consumed; its physical test revives only with the joint forcing/selection/current/domain tuple above. No further arbitrary endpoint variants. Next regular dispatch follows the due LC slot at231. No SOURCE, ledger, pillar, choice-budget or priority change.
