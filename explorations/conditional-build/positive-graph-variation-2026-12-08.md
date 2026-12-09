---
title: 'A positive boundary graph is not automatically a faithful bulk variational reduction'
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS physical-state requirements
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: 'Decide whether substituting the entire positive Hermitian graph before variation preserves the independent-dual first-order equations.'
actual_delta: 'ESTABLISHED universal real-action pullback identity; an invariant Hermitian graph makes the restricted action an endpoint term. RULED OUT equivalent bulk variation by this substitution alone. Boundary-only polarization and varying first remain distinct survivors.'
class_covered: 'Finite commuting complex coefficients, arbitrary n>=1, real independent-dual action Re integral p(udot-Lu), prescribed smooth L(t), all-time graph p=u-dagger P(t) with P Hermitian. Conditional local grammar, not all action class C.'
premises:
  - explorations/conditional-build/d2-common-functional-2026-12-08.md
  - explorations/conditional-build/e2-action-adjoint-2026-12-08.md
source_bridge:
  status: conditional
  reason: 'D2/E2 supplies this local commuting-coefficient grammar; no SOURCE physical bar, quantization or complete coupled domain is identified.'
kill_condition: 'A non-solution of the original equation stationary for the pulled-back action excludes equivalence of these two variational procedures in the declared class only.'
---

# Boundary polarization versus bulk variation

program_target: LB-CLASS physical-state requirements

tier: T1

expected_delta: decide variational faithfulness of all-time positive graph substitution.

actual_delta: a dynamically transported Hermitian graph removes the bulk real action; it cannot alone reproduce the original first-order equation by restricted variation.

**ESTABLISHED:** the universal identity below and explicit variational-loss
counterexample. **RULED OUT:** claiming that all-time graph substitution into
this real action generally preserves nontrivial first-order evolution. The strongest exclusion is for transported graphs (R=0).
**UNDETERMINED:** the physical state, adjoint, boundary and constraint realization
of GU*. This is not a source kill, not a new E wave and not a rejection of
positive boundary polarization. Held application is K95; the finite algebraic
proposition is signature-independent.

## 1. Fixed question, reuse and objects

Basis `1fe22a569b3e3d06829a97420937233e168d6615`; the
[criteria and forecast](../../lab/process/positive-graph-variation-preregistration.json)
were published at `39605e87b` before computation. E/R/U=.85/.05/.10 for
proof of this obstruction / counterexample to it / unresolved proof. This is
an analytic expectation, not a forecast that a physical positive state exists.
First registered variational-faithfulness attempt; historical total unknown.

At counter308 no LC is due. D3 is gated, E2/2 exhausted; the older selected
source-required/six-spinor/quick-win packets are complete and order3 is parked.
The ordinary LB-CLASS structural task tests all actions with this declared
finite first-order grammar, without selecting a new member of C or resetting
D/E. It does not assert every action in C has this grammar or realization.

Reuse searches across conditional-build notes, docs and the reuse index for
`Hamilton.Jacobi`, graph/kinetic/total-derivative, substitution-before-variation
and Lagrangian/bulk terms found the relevant E2 boundary identity and
[native-graph-variation](native-graph-variation-2026-12-01.md). The latter retains
an **independent** reduced bar and nonzero kinetic pairing; it does not impose
p=u†P throughout the bulk. E2 establishes boundary isotropy, transport and the
mixed bosonic correction, but not equivalence of the two variational orders.
This run tests that new interface, not another positive-form existence search.
No novelty claim is made for elementary variational/symplectic geometry.

```gu-typed-objects
result: bulk variational pullback under a Hermitian positive-graph candidate
carrier: finite E=C^n and independent complex dual; underlying real phase dimension4n; n1920 conditional held instance LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: Re(pu), canonical potential Re(p du); Hermitian P family unselected ON=commuting_coefficient_primal_and_dual
real_structure: ordinary conjugation on commuting coefficients, not Grassmann or CAR quantization
grading: primal and dual, not particle or gauge grading
action_owner: repository-construction -- generic real independent-dual first-order grammar, authenticated locally by D2/E2
target: all-time graph inclusion into real phase space MAP-TYPE=inclusion
```

Take an interval I, smooth prescribed L(t) in End(C^n), independent column u
and row p, and

```
S[u,p] = Re ∫ p(udot−L u) dt.                         (1)
```

Compactly supported interior variations suffice for every assertion about
Euler equations; endpoint conditions are not manufactured. Independent real
and imaginary variations give udot=L u and pdot=−p L. The D2 density/time
symbol is already included in the canonical p=w barChi A0 on a noncharacteristic
finite coefficient chart. This is not a closed14D PDE construction.

Candidate (declared, not adopted): p=u†P(t) at **every** time, with P=P†
smooth. Positivity P>0 is only an additional interpretation; the identities
hold for any Hermitian P. No P or state law is fitted. Observer maps F/M/J are
not used as physical detectors. There is no requirement of an autonomous view.

## 2. Universal action identity and Euler equation

Define the Hermitian transport residual

```
R = Pdot + L†P + P L,       Q = (1/2)u†P u.
```

For every differentiable history, including off-shell ones,

```
Re[u†P(udot−L u)] = dQ/dt − (1/2)u†R u.             (2)
```

**Proof for arbitrary n.** The product rule gives
2 dQ/dt = udot†P u+u†Pdot u+u†P udot. Hermiticity combines
the first and last terms into2 Re(u†P udot). Likewise
2 Re(u†P L u)=u†(P L+L†P)u. Subtract these identities.
No normal-mode truncation, spectral approximation or lower-term omission occurs:
L is arbitrary in this finite family.

After substitution, compactly supported real variations of u give

```
R u = 0,                                             (3)
```

an **algebraic** equation containing no udot. Varying first and then imposing the graph instead retains both udot=L u and R u=0.
When R=0—the very condition making the graph invariant under the original
primal/dual evolution—the entire restricted action is the endpoint expression
Q(tf)−Q(ti), and every sufficiently smooth u is stationary for compactly
supported restricted variations. Only some of those histories solve (1).
Thus graph invariance as a selection among solutions and variational equivalence
of a substituted action are logically different.

**Explicit control, stable rather than unstable:** n=2, P=I and
L=[[0,−1],[1,0]]. R=0. On0≤t≤1, u=(t,0) has original residual
udot−L u=(1,−t), nowhere zero. Yet its restricted action is1/2 and has zero
interior first variation. The family u_lambda=(t+lambda t(1−t),0) keeps both
endpoints and the same action1/2 for every real lambda. This is a counterexample
to equivalence even for a benign norm-preserving rotation; growing spectra are
not responsible for the variational loss. As a post-review verification control (same frozen L,P, not a new candidate), u=t(1−t)e1 has both endpoints zero, just like the genuine zero solution. It is nevertheless off shell, with residual(0,−1/4) at t=1/2, and its restricted action is zero.

The declared hyperbolic control L=diag(1,−1), P=diag(exp(−2t),exp(2t)) also
has R=0 and positive P. Its constant u=(1,0) is off shell but stationary for
the substituted action. If instead P=I is held fixed for that L, R=diag(2,−2)
and the substituted Euler equation is u=0. In that example varying first and imposing this nontransported graph also leaves only the zero history. Such trivial-sector coincidence is not excluded; it does not recover nontrivial first-order dynamics. These
are controls of the fixed theorem, not candidate physical forms.

## 3. The symplectic reason and the mixed boundary check

At fixed t, the graph pulls back the real canonical potential to dQ and
therefore pulls back Omega_F=Re(dp∧du) to zero. Its real dimension is2n,
but its induced symplectic rank is0 and its radical is all2n tangent directions.
For n1920: ambient real phase dimension7680, graph dimension3840, induced
symplectic rank0, radical dimension3840. These are universal dimensional
consequences, not a numerical rank test on a dense GU matrix.

This is exactly why it can serve as a **Lagrangian boundary polarization**.
It is not by itself a nondegenerate classical physical phase space. Quotienting
this restricted two-form by its entire radical locally collapses the fermionic
graph; that is a geometric observation, not a native gauge classification or a
physical degree-of-freedom count. Retaining the original equations separately
can still give a nontrivial selected solution space.

E2's q-dependent compensation does not fix the issue by itself. In a declared
canonical bosonic chart (q,pi_old), let P=P(q) and set

```
p=u†P(q),  pi=pi_old+(1/2)u†(partial_q P)u.
Theta_total|graph = pi_old dq + d[(1/2)u†P(q)u].        (4)
```

The pulled-back two-form is only the original bosonic form; the fermionic
tangents remain radical in coordinates(q,pi_old,u). The exact n2/m1 control
P(q)=diag(1+q,2), q>−1, has rank2 on a6-real-dimensional graph, with all four
fermion-coordinate tangents in its kernel. This is a conditional canonical-chart
identity. It neither derives a native bosonic chart nor evaluates the coupled
Hamiltonian, constraints, backreaction or boundary law. Those may introduce
additional equations; they cannot be silently inferred from this pullback.

## 4. What survives and what a realization must say

| Procedure / claim | Three-state result | Scope |
|---|---|---|
| Positive graph is a real Lagrangian fermion endpoint polarization | ESTABLISHED, reused E2 | No bulk dynamical equivalence claimed |
| Vary independent fields first, then restrict to a transported graph | ESTABLISHED compatible finite solution selection | Requires supplied P and original equations retained |
| Impose the graph throughout histories before varying the real action | RULED OUT as a general equivalent reduction of nontrivial evolution (in particular R=0) | Equation(3) and explicit off-shell stationary control |
| Add only the E2 quadratic bosonic momentum compensation | ESTABLISHED boundary identity; does not restore fermion symplectic rank | Conditional chart only |
| Derive a physical positive state, native constraints or coupled domain | UNDETERMINED | Not computed or adopted here |

A proposed realization must specify whether its bar relation is endpoint data,
a restriction **after** deriving equations, or a new constrained bulk variational
problem. The last route owes its own constraints/variations and a map back to
the original equations. An exact endpoint counterterm changes endpoint
variation, not the lost compact-support Euler equation. No altered action phase,
extra multiplier or quantization is adopted here. Non-Hermitian bar graphs are also outside the fixed family; positivity of a real current alone does not establish the Hermitian graph premise. Such different constructions
are outside the exclusion.

This clarifies requirements(i)–(iii) without declaring them solved or merged.
A positive form that polarizes fermion traces is useful, but it is insufficient
on its own to supply a faithful bulk action/state/current realization. The
result binds this specific substitution prescription; it does not close all
physical selection rules, the D2 action, E2 boundary graphs or SOURCE GU.

## 5. Verification, forecast and continuation

The [exact probe](../../tests/program-focus/positive_graph_variation_probe.py)
passes30 exact assertions, including a fully general n2 complex L and Hermitian P/Pdot, Euler residuals,
independent-bar equations, stable and hyperbolic controls and the mixed bosonic
form. The [certificate](../../lab/process/positive-graph-variation-certificates.json)
binds the script, frozen criteria and owners. The general-n proof is (2);
[Lean](../../Lean/GUFormalization/PositiveGraphVariation.lean) verifies the
scalar real polarization/transport identity, zero scalar graph two-form,
nonzero rotation residual and dimension arithmetic. It does not formalize the
functional Euler theorem, native PDE or all-n matrix proof.

T1 [internal review](../../lab/process/hostile-reviews/positive-graph-variation-2026-12-08.md)
checks the scope and counterconstruction. Outcome ESTABLISHED for the structural
obstruction theorem, Brier .035, attempt1. The high analytic forecast is not
calibration of physical-state existence. The procedure-level exclusion above
is not a separate forecast or a physical failure.

Validation:30 exact assertions pass on write and replay; the Lean core passes with single-thread execution. Two specialist reviews and hostile review accept the scoped result after the standard dTheta matrix-sign correction and trivial-sector qualification. Program-focus, conditional-evidence, public-path, link, source-routing, frontmatter, kill-target and whitespace checks pass. Four inherited typed-object errors and six old forecast entries referencing four missing requirement IDs are unchanged; all91 registered forecasts validate. No fully green repository claim is made.

Counter308→309, LB-CLASS186→187; no LC/bet credit, no D/E/C wave or budget reset,
no matrix-cell/ledger/SOURCE/pillar/priority/adoption change. D3 remains gated.
The single most informative next test, when a native prescription is supplied,
is whether its allowed variations preserve the original independent-dual
Euler equations as well as the desired positive/boundary relation. No more
positive-ruler or static-kernel sweeps are justified by this result.
