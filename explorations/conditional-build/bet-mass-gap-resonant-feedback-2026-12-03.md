---
title: The regenerated A1 mode feeds back and forces additional admitted resonances
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: BET-MASS-GAP
tier: T1
expected_delta: Determine the actual reverse resonant feedback and whether the owned H1/H1/A1 polarizations close as a three-wave amplitude system.
actual_delta: Both reverse vertices survive; the minus return has an independent polarization. Two additional A1 frequencies have nonzero native resonant forcing inside the strict CW core, excluding the fixed three-frequency leading closure.
class_covered: Selected frozen K95 low-Phi printed equation at kappa12; existing H1 plus H1 to A1 triad and its real conjugates, leading resonant slow-time solvability.
premises:
- explorations/conditional-build/bet-mass-gap-resonant-return-2026-11-28.md
- explorations/conditional-build/bet-mass-gap-packet-response-2026-11-30.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
source_bridge:
  status: conditional
  reason: SC-ACT-02 supplies equation grammar, not this low-Phi K95 realization, physical state/current, norm or quantum spectral gap.
kill_condition: A nonzero full spectral projection outside the held polarization or frequency span excludes closure of that leading resonant ansatz.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Nonabsorbed LC evidence only; no scientific matrix-cell, source, ledger or pillar change.
---

# Result

program_target: BET-MASS-GAP
tier: T1
expected_delta: Test nonlinear feedback beyond the owned bounded first quadratic response.
actual_delta: Native reverse feedback and additional resonant channels; the original three-wave truncation does not close.

| Question | Three-state result | Scope |
|---|---|---|
| Both reverse interactions exist | **SURVIVES** | Nonzero full resonant projections, with the descriptor time normalization checked |
| Fixed three polarizations form a scalar amplitude system | **FALSIFIED** | One return forces a polarization independent of the original H1 minus mode |
| Keeping only the three original signed frequency pairs | **FALSIFIED** | Two additional A1 frequencies are forced, even starting with only the original two inputs |
| Larger resonant dynamics, controlled nonlinear packet evolution, irreversible leak or quantum mass gap | **INCOMPLETE** | No closed larger system, positive energy/current or nonlinear approximation theorem supplied |

No bet-wide kill criterion is met. New harmonics are not new particles, and
opposite-frequency classical mixing does not refute a quantum vacuum gap.
No physical law or extra action is adopted.

```gu-typed-objects
result: resonant feedback and failure of fixed three-frequency closure
carrier: T*Y tensor End_C(S128), selected frozen K95 printed connection coefficients LAYER=ambient BRIDGE=selected-low-Phi-equation CHIRALITY=N/A
pairing: exact coefficient algebra; no positive conserved physical norm ON=resonant_amplitudes
real_structure: conjugate Fourier modes in the inherited coefficient convention, no new physical bar
grading: H1/A1 symbol sectors, not physical particles or family grading
action_owner: source-print -- selected low-Phi endpoint, no new action
target: leading resonant amplitude closure MAP-TYPE=intertwiner
```

## 1. Preflight and reuse

Basis `32b9ed2156848e6ebd796e0db8d64a5bd4da179e`. Counter211 requires LC;
MASS-GAP had12 runs used versus13 for each other active bet. The preceding
packet theorem bounds a localized first quadratic response and leaves its
on-shell freedom. The older regular deletion-graph obstruction is not rerun.
The new question is what the generated mode does back to its sources.

`observer_readout_premise`: none; this is ambient coefficient dynamics, with
no single positive observer or physical quotient assumed. `property_layer`:
leading resonant envelopes. The source/current/domain bridges remain open.
The prior compact-positive stationary-torus zero-mode theorem and the recent
single-phase John family concern different objects and are not credited here.
No new stationary seed, guessed action, bath or bar prescription is used.

## 2. Actual frequencies, modes and projection

Use coordinates0,4,5 in the owned orthonormal K95 convention:

    xi_p=(27/2,21/2,6),   xi_m=(-9,-3,-6),
    xi_o=xi_p+xi_m=(9/2,15/2,0).

The first two have physical square q=-36 (H1); the output has q=36 (A1).
Use exactly the two seed polarizations and on-shell fields u_p,u_m from
[the original resonant-return test](bet-mass-gap-resonant-return-2026-11-28.md).
Let `P_xi=Phi(i xi wedge)` and
`B(u,v)=Phi(u wedge v+v wedge u)`; B already includes both ordered products.
Write Pi_xi for the full spectral projection of P_xi onto eigenvalue−12.

The calculation constructs Pi on each actual force-generated cyclic block.
The minimal polynomial is checked by exact rank and relation tests. **Its
identification with the full projection uses the owned semisimplicity at
nonzero eigenvalues** of the complete symbol. A cyclic calculation alone is
not asserted to prove a full-carrier obstruction.

Normalize the generated mode by

    Pi_o B(u_p,u_m)=270 u_o,    u_o[form_mask1,blade4]=1.    (1)

This is only a reproducible coefficient normalization, not a selected
physical amplitude. The forward projection has15 entries. The new results are

    Pi_p B(u_o,bar u_m)=(2/3)u_p,
    Pi_m B(u_o,bar u_p)=w_m,   rank[u_m,w_m]=2.             (2)

An exact two-row minor, using coefficient keys(1,2) and(16,2), is−288.
Thus the second return cannot be absorbed by a scalar amplitude change of
u_m. All these vectors remain in the correct full on-shell kernels.

## 3. Two additional frequencies cannot be omitted

The same generated mode interacts with the un-conjugated inputs:

    xi_L=2xi_p+xi_m=(18,18,6),
    xi_R=xi_p+2xi_m=(-9/2,9/2,-6).

Both have q=36, with spatial/normal squares360 and225/4, respectively.
They lie strictly inside the all19 CW region, not in the excluded fine-scale
runaway support. Their full projected native forces are nonzero:

    w_L=Pi_L B(u_p,u_o),    w_L[16,2]=416/5,
    w_R=Pi_R B(u_m,u_o),    w_R[2,20]=-36i/5.             (3)

Among the six original signed frequencies ±xi_p,±xi_m,±xi_o, each target
in(1)–(3) has exactly one unordered contributing pair. The probe enumerates
them; no omitted same-order pair can cancel the displayed projection.

The extra shell geometry is structural at this triad type. If q(p)=q(m)=-36
and q(p+m)=36, then the metric product p.m=54, so

    q(2p+m)=q(p+2m)=36.                                (4)

The computed nonzero projections persist in sufficiently small smooth
on-shell polarization charts on the resonant triad manifold where the strict-core inequalities remain.
This does not supply a packet estimate or prove an infinite cascade. Only
the two displayed additional resonances and the polarization defect are owned.

## 4. Correct time normalization and initially empty output

A left-null receiver is not a unit evolution rate. Put
`A_t v=Phi(dt wedge v)`, kappa=12. Differentiating the semisimple shell
relation gives, on each tested eigenspace,

    Pi A_t Pi=-i kappa omega/q Pi.

The probe independently checks this on u_p, u_m, u_o, w_L and w_R.
The w_m normalization uses the full-eigenspace identity above. For the
formal slow time tau=epsilon t and a leading field
`epsilon sum v_j(tau) exp(i xi_j.x)`, order epsilon² gives

    v_j'=-i q_j/(kappa omega_j) Pi_j(forcing).           (5)

For amplitudes a,b,c multiplying u_p,u_m,u_o, the projected contributions are

    c'=-180i a b,
    a'=(4i/27)c bar b,
    (minus return)'=-(i/3)c bar a w_m,
    (new L)'=-(i/6)a c w_L,
    (new R)'=(2i/3)b c w_R.                            (6)

These lines are **not a closed five-mode system**: once additional amplitudes
exist their other interactions must also be accounted for.

In particular, starting with c(0)=0 and only nonzero a,b, the initial solvability
jets already force

    (minus independent component)''=-60 |a|² b [w_m],
    (new L)''=-30 a² b w_L,
    (new R)''=120 a b² w_R.                            (7)

Here [w_m] denotes its nonzero class modulo span(u_m). These are second
slow-time derivatives; the leading Taylor terms have half these coefficients
multiplying tau². Thus choosing the initial A1 amplitude to be zero does not
preserve the three-mode ansatz. Arbitrary scalar amplitude equations on the
old modes cannot represent vectors at new frequencies. Nonresonant correctors
cannot cancel resonant projections at this order; allowing secular or larger
resonant fields changes the tested class and remains open.

Equations(5)–(7) are formal solvability statements, not a proved uniform
long-time approximation to the nonlinear PDE. The earlier bounded quadratic
weighted-packet theorem remains valid at its stated order. Nothing here proves
blowup, irreversible decay, positive energy transfer, saturation or finality.
This bosonic feedback is also not the separately owned fermionic one-way
observed-to-hidden leak: there is no typed common observation/current map.

## 5. Verification and next condition

- [Exact probe](../../tests/program-focus/mass_gap_resonant_feedback_probe.py):
  76 checks, including all projected kernels, time normalization, independent
  polarization, signed-frequency pair enumeration and conjugate kernels;
  [certificate](../../lab/process/mass-gap-resonant-feedback-certificates.json).
- [Five finite Lean lemmas](../../Lean/GUFormalization/MassGapResonantFeedback.lean):
  nonzero minor excludes scalar proportionality, its native value, next-shell
  identity and finite second-jet factors. Full Clifford/PDE calculations are
  not certified by these lemmas.
- [Two specialists and hostile review](../../lab/process/hostile-reviews/2026-12-03-mass-gap-resonant-feedback-review.md).

`linkage`: the same native P, quadratic vertex and strict CW core that allow
the bounded first response also force reverse feedback and additional admitted
channels. CW admission alone does not close the three-mode truncation.
Physical mass gap, positive current and record formation remain INCOMPLETE.
`close_match`: resonant multiple-scale solvability, not a physical decay model.

Next MASS-GAP work needs a controlled larger resonant evolution or a
source-constrained state/current prescription. Do not count an unbounded
frequency/polarization census as progress, or assume a finite Rabi oscillator,
one-way drain or infinite cascade from these first feedback coefficients.
One LC increment211->212, MASS-GAP12->13; all three bets then have11 runs
remaining. No scientific matrix-cell, ledger, source, pillar or physical
choice-budget change. Ordinary B selection resumes.
