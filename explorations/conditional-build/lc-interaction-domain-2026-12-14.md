---
title: Quartic interaction tests the free witness's admission and endpoint law
status: exploration
doc_type: structural-result
created: '2026-12-14'
basis_revision: 2d5e232ae7d4d8b65a04eb936f07877debb20fed
program_target: BET-JOINT-WITNESS
tier: T2
expected_delta: Test one fixed interaction on the existing strict-cone field domain and symmetric endpoint potential, distinguishing local and projected evolution.
actual_delta: Exact non-tangency of the local cubic force; local projected classical flow with positive conserved energy; nonlinear trace graph has a nonzero exact endpoint-potential defect.
class_covered: SPECULATIVE real scalar on R times T2, strict Fourier cone, fixed positive quartic interaction; classical local projected flow only, no interacting quantum state.
premises:
- explorations/conditional-build/lc-field-witness-2026-12-14.md
- lab/process/lc-interaction-domain-preregistration-2026-12-14.json
source_bridge:
  status: conditional
  reason: Comparator admission, quartic interaction and canonical structure are not a native K95 D2 action/domain/current adapter.
kill_condition: A failed exact identity or local domain argument defeats that declared comparator subtest only; original bet and native theory are not killed.
missing_object: Native action-preserved admitted domain and compatible current/readout; separately an interacting quantum construction for this comparator.
classification: CONVENTIONAL_COMPARATOR
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Interaction exposes two costs hidden by the free witness

**ESTABLISHED, SPECULATIVE comparator:** the unchanged strict-cone domain is not tangent to the fixed local quartic equation. Restricting the variational problem produces a different, nonlocal projected equation with a local classical Hamiltonian flow and positive conserved energy. Its solution-trace graph remains symplectic but does not preserve the old symmetric endpoint potential; the defect is an exact, explicitly determined on-shell action differential. **UNDETERMINED:** the interacting quantum joint witness and any native K95 transfer. No bet-wide kill or physical adoption follows.

**GU-COMPARATOR-ROUTING:** Classification: `CONVENTIONAL_COMPARATOR`; [routing](../../lab/methods/source-native-comparator-routing.md). K95 held, K77 only existing control. No SOURCE, ledger verdict, grade, priority, packet cap, native action or boundary realization change. This is one specified comparator interaction, not a new GU action candidate.

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: interaction/domain and endpoint test; actual_delta: exact leakage, projected local flow and nonzero endpoint primitive.

## Selection and fixed question

Counter371 requires LC. JOINT-WITNESS and POSITIVE-MERGE each have22 remaining. Select the former because its [field witness](lc-field-witness-2026-12-14.md) supplies all inputs for a named interaction/domain test; the latter's next current/dynamics adapter is still unprovided. This is not another free-field/oscillator variant. The earlier product-support warning is reused; the new work varies a fixed interacting action, supplies a local domain for the projected equation, and checks the actual endpoint potential.

[Preregistration](../../lab/process/lc-interaction-domain-preregistration-2026-12-14.json) fixes coefficient1, initial modes, domain question and boundary potential before computation. Forecast E/R/U=.80/.05/.15 concerns completion of this classical typing question, not completion of a physical quantum state. No post-result mode or coefficient tuning. One comparator ansatz; native physical adoption zero.

```gu-typed-objects
result: quartic domain-tangency test and local projected Hamiltonian/endpoint relation
carrier: real scalar on R times T2; strict cone Fourier phase data E_s, s>1 LAYER=toy BRIDGE=unproved CHIRALITY=N/A
pairing: canonical weak symplectic form and positive nonlinear classical energy ON=projected-classical-phase-space
real_structure: real Fourier conjugation symmetry
grading: admitted versus excluded Fourier support, not physical chirality or gauge
action_owner: SPECULATIVE scalar action with positive quartic potential; unrestricted and restricted variational problems explicitly distinct
target: admitted-domain preservation and exact endpoint-potential transport MAP-TYPE=restriction-and-flow
```

## 1. The fixed local equation fails tangency, exactly

Use normalized Haar integral on T2 for coefficients (multiplying the entire action by a constant does not change the equation). Fix

    I[u]=integral (u_t²-u_x²+u_z²)/2 - u⁴/4,
    u_tt-u_xx+u_zz+u³=0.

Keep the prior domain Lambda={(k,l):k²>l²} for both q=u and p=u_t. The temporal Legendre map remains p=u_t; no gauge constraint is introduced. At t=0 choose exactly

    q=cos(2x+z)+cos(3x-2z),   p=0.

All four signed Fourier labels are strictly admitted. But 2(2,1)−(3,−2)=(1,4) has k²−l²=−15. Exact convolution gives

    Fourier_(1,4)(q³)=3/8,
    Fourier_(1,4)(p_t)=-3/8,

or cosine coefficient−3/4. The linear part has no excluded support. Therefore any twice-time-differentiable solution of the **local** equation through these data cannot stay in the admitted phase space. This is an initial tangency certificate, not a numerical evolution or an existence theorem for the unrestricted ultrahyperbolic problem. The pre-existing generic product warning alone did not compute this fixed cubic force.

## 2. Restricted variation supplies a different equation

Let P be the orthogonal Fourier projector onto Lambda, Omega²=k²−l² on its range. Vary the same functional only through admitted histories. Since the variations have range P, the Euler equation becomes

    q_t=p,   p_t=-Omega²q-P(q³).

This is the Hamiltonian system on the restricted symplectic phase space for

    H(q,p)= (||p||²+||Omega q||²)/2 + integral q⁴/4.

It is not an invariant-sector derivation of the unrestricted local equation: their force difference (I−P)q³ is nonzero on the fixed data. The prescription is nonlocal and supplied. H is strictly positive away from zero since Omega>=1. No norm, constraint or state is adopted for GU.

### Local domain and proof

Fix s>1 on the two-dimensional torus. Let H^s_Lambda be the real admitted Sobolev space and

    E_s = {q in H^s_Lambda : Omega q in H^s} × H^s_Lambda,
    ||(q,p)||_s²=||Omega q||_Hs²+||p||_Hs².

The diagonal free group from the predecessor is strongly continuous and unitary for this norm because the Sobolev multiplier commutes with Omega. It has the usual generator domain Omega²q,Omega p in H^s. P is bounded on every H^s. Since Omega>=1, E_s controls ||q||_Hs. H^s(T2) is an algebra for s>1: the Fourier-weight inequality and Cauchy–Schwarz with sum_(n in Z2)<n>^(-2s)<infinity bound ||fg||_Hs by C_s||f||_Hs||g||_Hs. Thus

    ||P(q³-v³)||_Hs <= C_s (||q||_Hs²+||v||_Hs²) ||q-v||_Hs.

The nonlinear vector (0,−Pq³) is locally Lipschitz, indeed smooth, E_s→E_s. The Duhamel map on C([-T,T],E_s) is a contraction on a ball when T times that local Lipschitz bound is small. This proves a unique local mild solution, continuous dependence, a C1 local flow, and a local inverse by time reversal. Smooth/strong data have the corresponding regularity; differentiating the integral equation gives the linearized flow. This is a written Banach fixed-point proof, not inferred from a finite Fourier truncation. The maximal lifespan has the ordinary E_s blow-up alternative; no global bound on that norm is claimed.

For strong solutions,

    dH/dt=<p,-Omega²q-Pq³>+<Omega q,Omega p>+<q³,p>=0,

because Pp=p and P is self-adjoint. Approximation by regular admitted data and local continuous dependence extends conservation to E_s. Here s>1 makes the separate gradient integrals finite, unlike the predecessor's weakest energy completion. Conservation controls the basic energy, not the full E_s norm, so it does not prove global well-posedness.

On smooth solutions the old local current with e=(u_t²+u_x²-u_z²)/2+u⁴/4 and (j_x,j_z)=(-u_tu_x,+u_tu_z) obeys

    partial_t e + partial_x j_x + partial_z j_z = p (I-P)(q³).

The right side has zero spatial integral but need not vanish pointwise. The old local-current identity therefore is not silently retained by projection. A positive conserved global energy is not the entire requirements(i)–(iii) package.

## 3. Symplectic traces do not automatically cancel the endpoint potential

Keep exactly the predecessor's symplectic form omega=dq wedge dp and symmetric canonical one-form

    theta=(<p,dq>-<q,dp>)/2,    dtheta=-omega.

The projected force is the gradient of the restricted quartic potential V=integral q⁴/4. Its linearization is self-adjoint on admitted variations: <a,P(3q²b)>=<P(3q²a),b>. Hence the linearized Hamiltonian flow preserves omega. For each time within its local existence domain, the graph of Phi_t is a local Lagrangian relation: its tangent graph is maximal isotropic in −omega⊕omega, by invertibility of D Phi_t and weak nondegeneracy. This does not assert a global trace relation for all data and times.

The Hamiltonian and Lie-derivative identities below are first stated on strong/smooth histories: X_H includes the unbounded free generator and is not an everywhere-defined E_s vector field. The pullback identity extends to mild E_s data by regular approximation and C1 dependence of the local flow and of G_t.

The stronger endpoint-potential statement changes. Euler homogeneity gives <q,grad V>=4V, so

    theta(X_H)-H=V,
    Lie_XH theta=dV,
    Phi_t^*theta-theta=d G_t,
    G_t(z0)=integral_0^t V(q(s;z0)) ds.

For the fixed initial q, normalized integral q⁴=9/4, hence dG_t/dt at0 is9/16. More importantly dV is nonzero: under radial variation delta q=q it is9/4. Consequently dG_t is nonzero for sufficiently small positive t at these data. The boundary variation on the full nonlinear solution graph is not zero with the old potential. A nonzero scalar G alone would not prove this; the radial derivative does.

A determined classical counterterm is now explicit: subtract G_t(z0) from the endpoint action, on the same local flow domain. Then its variation cancels the graph pullback difference. Equivalently use the transported endpoint potential. G_t is the on-shell symmetric canonical action, fixed by this flow up to an irrelevant constant; it is not a coefficient fitted to cancel a residual. This displays the cost of making that comparator boundary realization differentiable. It does not authorize any new native boundary realization, and no full interacting quantum witness follows.

The free case had V=0 and therefore preserved theta automatically. Its cancellation relied on quadratic homogeneity as well as symplecticity. This is the decision-relevant addition to the prior admission warning: preserving the domain, conserving energy, preserving omega and preserving a chosen potential are four different checks.

## 4. What this advances and what it leaves open

| Object | Outcome in this fixed comparator | Native implication ceiling |
|---|---|---|
| Local quartic equation on unchanged strict cone | ESTABLISHED non-tangency at the explicit data | No claim about actual D2 nonlinear force. |
| Projected quartic equation | ESTABLISHED local classical flow and positive conserved global energy | Projection changes the equation; not a derived native admission rule. |
| Old local current | ESTABLISHED nonlocal residual whose integral vanishes | Do not identify global conservation with the original local current. |
| Solution-trace geometry | ESTABLISHED local symplectic/maximal-isotropic tangent graph | Does not by itself cancel the specified endpoint potential. |
| Endpoint potential | ESTABLISHED defect dG_t and determined classical counterterm | No native boundary choice adopted; full D2 exterior caps unaffected. |
| Quantum state | UNDETERMINED interacting Hamiltonian/domain/representation | Free Fock positivity and normal ordering are not an interacting construction. |
| GU transfer | UNDETERMINED same-action canonical/domain/current/readout adapter | No P-row, matrix, grade, ledger or SOURCE consequence. |

No more changes of scalar potential are warranted by this result. The next informative Joint Witness test needs an actual native interaction/admission adapter or an independently typed interacting quantum construction; neither is supplied by generic oscillator/Fock language. Positive Merge now has22 runs remaining against Joint Witness21 and therefore leads the next LC selection if both remain active. Ordinary B resumes first, with the previously named native all-clock sign/separation question; this comparator does not displace it.

## Verification and postflight

[Exact probe](../../tests/program-focus/lc_interaction_domain_probe.py), [certificate](../../lab/process/lc-interaction-domain-certificates.json), [specialist review](../../lab/process/hostile-reviews/2026-12-14-lc-interaction-domain-review.md). Twenty exact checks, four planted false conclusions, independent Laurent/convolution coefficient agreement. Domain and local-flow arguments are the written proof above, not machine-certified PDE theorems. Specialist review is internal analytic/code review, not external review or Lean certification.

Compound classical question ESTABLISHED, forecast Brier0.065. The full interacting quantum/native bet remains UNDETERMINED and active; no criterion altered or bet killed. One LC wave371→372, JOINT-WITNESS2→3/24, cumulative comparator ansatz count3→4; no LB credit or other bet changes.

**Plain English:** the free witness does not carry over unchanged to a local interaction. Keeping its admitted modes requires projecting the force, and the nonlinear boundary law needs an on-shell action correction. The projected classical model is locally coherent, but its quantum state and its connection to GU are still unbuilt. The useful next native test is whether the actual coupled action preserves an independently specified admission law and supplies its current and boundary correction together.
