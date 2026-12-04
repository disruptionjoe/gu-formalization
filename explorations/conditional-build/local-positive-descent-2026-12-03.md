---
status: exploration
doc_type: structural-result
created: '2026-12-03'
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
source_bridge:
  status: conditional
  reason: Held completed K95 equation and selected printed John coefficient are repo constructions. Source supplies no common physical state, adjoint, boundary or norm selection.
canon_verdict_change: none
matrix_or_ledger_effect: No SOURCE, scientific cell, ledger, pillar or physical choice change.
title: No finite differential descent to real-speed evolution on the unrestricted ambient domain
program_target: LB-CLASS
expected_delta: An open negative Clifford cone excludes every nonzero finite-order spatial differential intertwiner from unrestricted completed dynamics to a finite first-order real-spectrum target. Positive local quotients are included; constrained domains and nonlocal reductions are not.
actual_delta: An open negative Clifford cone excludes every nonzero finite-order spatial differential intertwiner from unrestricted completed dynamics to a finite first-order real-spectrum target. Positive local quotients are included; constrained domains and nonlocal reductions are not.
class_covered: Analytic first-order source with unrestricted initial jets on an ambient open set; [N(x,xi)-c_x(xi)I]^2=q_x(xi)I with real linear c_x and q_x<0 on an open cone; finite differential readout; first-order target with real principal spectrum for every real covector.
premises:
- explorations/conditional-build/learning-operator-universality-2026-12-03.md
- explorations/conditional-build/source-action-slice-completion-2026-11-25.md
kill_condition: Exact identity or native counterexample excludes only the declared class; missing map or domain remains UNDETERMINED.
---

# No finite differential descent to real-speed evolution on the unrestricted ambient domain

**GU-COMPARATOR-ROUTING — scope before inference.** Classification:
`INTERNAL_STRUCTURAL_ONLY`; follow [routing](../../lab/methods/source-native-comparator-routing.md).
No conventional family count, particle content or physical norm is inferred.

```gu-typed-objects
result: physical descent of the completed symbol
carrier: E1920=(S128)^15 K95; toy9 completed coefficient algebra LAYER=ambient BRIDGE=declared-completed-symbol CHIRALITY=S-FULL-DIRAC
pairing: none in exclusions; auxiliary Euclidean adjoint in spectral control ON=full-held-coefficient-carrier
real_structure: complex full even14 Clifford representation; John primary-minus; no physical adjoint adopted
grading: Clifford grade, not physical chirality
action_owner: repository-construction -- completed fermion operator and selected printed connection
target: linear readout or admitted coefficient domain MAP-TYPE=intertwiner
```

## Preflight and result

`program_target: LB-CLASS`; `tier: T1`;
`expected_delta:` classify the fixed readout/domain class;
`actual_delta:` An open negative Clifford cone excludes every nonzero finite-order spatial differential intertwiner from unrestricted completed dynamics to a finite first-order real-spectrum target. Positive local quotients are included; constrained domains and nonlocal reductions are not.

LB-CLASS; independently derived from the principal Clifford identity, without
absorbing the LC bet into a scientific matrix cell. **Observer premise:** a
local readout of all unrestricted data with autonomous target dynamics.
**Property layer:** target evolution on the same ambient open set. A target
independent of fibre derivatives is included. A section-only trace is a
different map, handled by the previous note. No condition that one view retain
every mode or be injective is imposed: even a nonzero partial local quotient
fails *when it must intertwine every unrestricted history*.

| Three-state result | Finding |
|---|---|
|ESTABLISHED|Open negative principal cone separates the source from every real-spectrum target.|
|RULED OUT in class|Nonzero finite differential autonomous readout into such a target; hence local positive symmetric-hyperbolic quotient of the unrestricted system.|
|UNDETERMINED|Derived constraints, physical nonlocal norm/current and an interaction-stable reduced state space.|

## The theorem and proof

Let P=partial_t+N(x,partial_z)+L and Q=partial_t+B(x,partial_z)+K
be first-order systems. Suppose [N(x,xi)−c_x(xi)I]^2=q_x(xi)I, where c_x is real and linear in xi, q_x is negative on
an open real cone at each point, and every B(x,xi) has real spectrum.
Let R(t,z,partial_z) be any finite-order spatial differential operator to
any finite target carrier, with Q(Ru)=0 for every local analytic solution
Pu=0. Then R=0 as an on-solution readout.

At an arbitrary initial time, all spatial jets can be assigned. The leading
symbol of the induced identity Q R−R P therefore gives

    B(x,xi) r_m(x,xi) = r_m(x,xi) N(x,xi).
    [(B(x,xi)−c_x(xi)I)^2 − q_x(xi) I] r_m(x,xi) = 0.                 (1)

For q_x<0, (B−c_x I)^2−q_x I is invertible because the eigenvalues of B are real.
No diagonalizability assumption is needed for this invertibility. Thus the
polynomial r_m vanishes on an open cone, hence everywhere. Descend the finite
order to obtain R=0. Lower terms and derivatives of coefficients cannot cancel
this highest-order identity. □

A point-dependent positive symmetrizer G with B^dagger G=GB supplies real
spectrum and is a special case. This is stronger than the already-owned
failure of a full-carrier pointwise positive ruler: a rectangular readout or
quotient is also excluded in the specified universal-intertwining class.
It is *not* a no-go for BRST, Gupta–Bleuler or first-class reduction on a
restricted solution ideal, which changes the allowable initial jets.

## Native application and signature dependence

For the held orthogonal/frozen K95 completed symbol c=0,

    q(xi)=xi1^2+xi2^2+xi3^2
          +sum_(a=4..13) xi_a^2/s_a,
    s=(2,2,2,2,6,12,−2,−2,−2,−4).

Its negative cone is open. The toy9 exact identity has the same hypothesis.
For a varying metric patch one must not infer vanishing time-space cross terms
from a frozen test. Reuse the owned completed-symbol factorization from
`source-action-slice-completion` §4: with temporal covector tau, set
A=G_ambient^−1(tau,tau)<0, D=G_ambient^−1(tau,xi), E=G_ambient^−1(xi,xi).
The prior owner uses the evolution generator M=−A_t^−1 A(xi); here
N=−M=A_t^−1 A(xi). Thus N²−2D/A N+E/A I=0, so c=D/A and q=D²/A²−E/A. Extra negative directions
in tau-perp give q<0 on an open cone. The *centered* polynomial above therefore
covers that owned varying principal family too, without importing frozen
orthogonality. The lower matrices remain arbitrary. This extension uses the
prior analytic factorization, not a newly computed variable-frame harness.
All cross anticommutators as well as squares are checked; checking squares
alone would not establish the cone relation. The abstract theorem is
signature-independent once an open negative cone exists. K95 is the native
application; no fresh K77 computation or SOURCE inference is made.

**LITERATURE:** spectral separation for Sylvester intertwiners is standard;
see [Nevanlinna, 2019](https://arxiv.org/abs/1904.07549). Equation(1) gives the
special-case proof directly. Nonlocal admissibility for ultrahyperbolic
problems is established by [Craig–Weinstein](https://arxiv.org/abs/0812.0210).
Neither reference proves a GU physical reduction or fixes the interaction
problem. Novelty is not claimed for the general symbol technique; the scoped
GU application and its relation to readout and interaction tests are the
program's contribution.

**Linkage:** negative principal cone → any unrestricted local positive descent
is RULED OUT in class. Requirement: change the admitted solution space, use a
nonlocal/memory construction, or change the principal dynamics. This does not
prove which option the source selects. No universal claim that nonlocality
is logically necessary once constrained local solutions are permitted.

## Verification and custody

Shared exact harness: `tests/program-focus/physical_descent_probe.py`; finite
certificates: `lab/process/physical-descent-certificates.json`. Limited Lean:
`Lean/GUFormalization/PhysicalDescent.lean`. These certify the stated finite
algebra only; the arbitrary-order jet, principal-symbol and analytic arguments
are written proofs, **not Lean-verified PDE theorems**. Scoped T1 acceptance uses the
read-only two-specialist/hostile review recorded in
`lab/process/hostile-reviews/2026-12-03-physical-descent-review.md`.

No physical rule is selected; choice-budget delta0. Full native Omega/chi,
boundary realization, physical current and SOURCE transfer stay UNDETERMINED.
