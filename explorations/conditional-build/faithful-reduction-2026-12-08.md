---
title: Faithful real-linear reductions separate bulk phase space from endpoint polarization
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Classify joint finite graph obligations before attempting another native completion.
actual_delta: ESTABLISHED finite real-linear graph classification; the same full graph cannot be both Lagrangian endpoint polarization and faithful invariant bulk phase reduction. Positive faithful moving graphs exist as controls but do not supply uniform stability or the native coupled boundary realization.
class_covered: Real finite commuting independent-dual action integral y-transpose(xdot-A(t)x), arbitrary smooth prescribed A and real-linear B(t), unrestricted coefficient histories. No physical PDE domain, quantum algebra or coupled GU completion claimed.
premises:
- lab/process/faithful-reduction-preregistration.json
- explorations/conditional-build/positive-graph-variation-2026-12-08.md
source_bridge:
  status: conditional
  reason: Generic local grammar applies to the realification of D2 coefficients; state selection, coupled tangency, spatial domains and physical boundary/readout are not supplied by this finite theorem.
kill_condition: Only simultaneous use of the same full invariant linear graph as faithful bulk reduction and Lagrangian fixed-time polarization is excluded; separate endpoint conditions and other derived reductions survive.
---

# One graph cannot do two incompatible geometric jobs

program_target: LB-CLASS
tier: T1
expected_delta: A family-level compatibility discriminator and a finite constructive control, without another native action.
actual_delta: General graph Euler/transport identities, exact empty intersection, and the cost of time-dependent positive control.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Generic finite mathematical analysis of an owned action grammar, not an imported physical prescription. No SOURCE, grade, action, adjoint, state or choice adopted. F/M/J remain coefficient task maps. No world-novelty claim; linear Hamiltonian and Lyapunov identities are standard tools.

```gu-typed-objects
result: finite real-linear graph variational and boundary compatibility
carrier: real coefficient space R^m plus independent dual LAYER=ambient BRIDGE=conditional CHIRALITY=S-FULL-DIRAC
pairing: y-transpose x and candidate quadratic x-transpose H x ON=coefficient_carrier
real_structure: realification of commuting complex coefficients, not source-selected reality
grading: symmetric H and skew K parts of B; no Clifford grade identification
action_owner: repository-construction -- real independent-dual grammar inherited from D2
target: faithful reduction and endpoint polarization MAP-TYPE=not-a-map
```

## 1. Criteria, bounded routes and reuse

Criteria/forecast committed at `a747508a` before exact computation. The fixed family is

    S[x,y] = integral y^T (xdot-A(t)x) dt,
    y=B(t)x,  B=H+K,  H^T=H, K^T=-K.

All matrices are real and smooth on an interval, m>=1. A is prescribed; variation has compact support or fixed endpoints. y is an independent covector before restriction. Parent equations are xdot=Ax, ydot=-A^T y. A positive current here means x^T H x>0 for nonzero x, not an owned physical energy. K95 E1920 gives m=3840 only as an algebraic instance, not as a closed field domain.

This expands [the Hermitian-graph result](positive-graph-variation-2026-12-08.md) to every real-linear coefficient graph, rather than repeating P scans. It reuses the [unrestricted local descent exclusion](local-positive-descent-2026-12-03.md); nothing below bypasses its PDE hypotheses. The [D2 functional](d2-common-functional-2026-12-08.md) and [E2 boundary calculation](e2-action-adjoint-2026-12-08.md) remain unchanged.

The five procedures remain bounded: endpoint polarization; post-variation subsidiary selection; constrained bulk variational problem; quotient; nonlocal state/domain. Only the real-linear graph portion has a complete finite classification here. The other procedures are typed in section6, not claimed exhausted.

**Empty-case criterion:** if the same full graph cannot meet the fixed simultaneous obligations, report RULED OUT for that class, with the failing identity. An unprovided boundary law or quotient is UNDETERMINED, not an empty-set proof. Joe's clarification after preregistration does not change the family or frozen forecast. His separate native-realization odds are not scored by this finite test.

## 2. All-m Euler, transport and symplectic identities

Write T_B=Bdot+A^T B+B A. Parent flow preserves the graph for every initial x iff T_B=0: differentiate y=Bx and substitute both parent equations. The restricted density is x^T B^T(xdot-Ax). Direct Euler differentiation gives

    d_t(partial_xdot ell)-partial_x ell
      = (B-B^T) xdot + (Bdot+B^T A+A^T B)x
      = 2K(xdot-Ax)+T_B x.                         (1)

This retains every entry of A; it is not a principal or massless truncation. For the canonical potential theta=y^T dx,

    (graph* dtheta)(v,w)=v^T(B^T-B)w=-2v^T K w.   (2)

The symmetric and skew parts of T_B are respectively

    T_H=Hdot+A^T H+H A,   T_K=Kdot+A^T K+K A.     (3)

Along parent solutions d_t(x^T H x)=x^T T_H x. Thus an invariant graph transports both the symmetric current and the skew phase form.

**Faithfulness theorem.** On an invariant graph, unrestricted restricted-action Euler histories are exactly the parent x histories iff K is invertible. Sufficiency follows from (1). For necessity, let U solve Udot=AU, U(t0)=I. Then B(t)=U^-T B0 U^-1 and K has constant rank. With x=Uz the restricted equation is K0 zdot=0. If v is a nonzero vector in ker K0, z=z0+f(t)v supplies extra histories for any nonconstant smooth f, including compactly supported f preserving endpoints. These are not parent solutions. This proves necessity without assuming a smooth kernel field or relying on a finite rank sample.

The full graph has dimension m in the real parent phase space dimension2m. It is Lagrangian iff K=0 by (2). Therefore for m>0:

**RULED OUT:** the same full invariant graph as both a Lagrangian fixed-time endpoint subspace and an equivalent unrestricted bulk phase reduction. The intersection is empty. This is a graph-role incompatibility, not an exclusion of theories using separate endpoint polarizations of a nondegenerate reduced phase space. Such separate endpoint subspaces have dimension m/2 when m is even; their existence does not supply native GU boundary conditions. Lagrangian isotropy alone does not make theta vanish or finish variational differentiability: allowed endpoint data or a compatible generating term must also be specified.

Intermediate rank is informative: rank K=2r leaves m-2r unconstrained velocity directions in the restricted variational problem. They are not automatically gauge. When invariant, the time-indexed finite quotient bundle R^m/ker K(t) carries dynamics induced by parent transport; a positive-definite H on all R^m cannot descend to it as the same quadratic form unless the radical is zero (a nonzero kernel vector has positive norm). A semidefinite form annihilating the radical would be a different, separately tested obligation.

## 3. Constructive controls and initial-data cost

The classification is not an all-positive-reduction no-go. For m=2 let

    J=[[0,-1],[1,0]], A=J, B=I+J.

H=I>0, K=J invertible, T_B=0. Restricted variation faithfully gives xdot=Jx and x^T x is conserved. The graph is symplectic, not Lagrangian. This is a finite mathematical witness on the same action grammar, **not a second D candidate or a physical bar adoption**.

For any prescribed A(t) and even m, transport any H0>0 and any nonsingular skew K0:

    B(t)=U(t)^-T(H0+K0)U(t)^-1.                    (4)

This gives a faithful finite reduction and positive conserved coefficient current. It supplies no preferred H0 or K0. Before symmetry/equivalence restrictions the initial matrices have m(m+1)/2 and m(m-1)/2 real entries, respectively: m² total. These are dimensions of an explicitly parameterized containing family, **not a minimal joint physical choice count**. Odd m admits no nonsingular skew form.

## 4. Positivity does not give a uniformly controlling state for free

For constant A, a stationary H>0 solving A^T H+H A=0 exists iff A is diagonalizable over C with purely imaginary spectrum. Forward direction: H^(1/2) A H^(-1/2) is real skew. Converse: a real basis reduces a semisimple imaginary-spectrum matrix to rotation blocks and a zero block, which admit a positive Euclidean invariant form; pull it back. For even m a nonsingular invariant K can also be chosen: use J on each rotation plane and pair the zero directions (their number is even). This is a class statement; neither the example choices nor the stationary matrices are inferred to be source-selected.

Thus nonzero-real-part eigenvalues **or defective imaginary/zero eigenvalues** exclude stationary positive faithful graphs on the whole finite carrier. A growing mode cannot be excused merely by changing from a Hermitian to a general real-linear graph.

Moving graphs evade stationary exclusion, but may conceal growth. If for all t>=t0

    c I <= H(t) <= C I,  0<c<=C<infinity,

then U^T H(t)U=H0 implies ||U(t)|| <= sqrt(C/c). In fact a uniform lower bound H(t)>=cI alone suffices for ||U(t)||<=sqrt(lambda_max(H0)/c); the upper bound is needed only to assert two-sided uniform norm equivalence. In particular unbounded evolution excludes such uniformly equivalent conserved forms. For x(t)=exp(alpha t)v, alpha>0 and ||v||=1, invariance forces v^T H(t)v=exp(-2alpha t)v^T H0 v. Its lower coercivity bound tends to zero. More generally ||U(t)|| growth gives lambda_min(H(t))<=lambda_max(H0)/||U(t)||².

Exact hyperbolic control: A=diag(1,-1), U=diag(exp(t),exp(-t)), H(t)=diag(exp(-2t),exp(2t)), K=J. The graph is invariant and faithful, its current positive and conserved, yet x=exp(t)e1 grows. A nilpotent Jordan control excludes stationary positive H even with all eigenvalues zero. This separates positivity, conservation and uniform stability before any native spectral estimate.

The existing [invariant-measure result](invariant-measure-2026-12-08.md) and frozen growing-cluster certificates already exclude stationary full-carrier positive control in their scopes. Equation(4) does not contradict them. No new native eigenvalue or backreacted stability is computed.

## 5. Coupled compatibility: exactly where the finite witness stops

A symmetric q-dependent part can be shifted into a bosonic momentum, but K remains. With Q=x^T H(q,t)x/2,

    theta = pi_old dq + x^T(H-K)dx
          = (pi_old-Q_q)dq - x^T K dx + dQ-Q_t dt.

At fixed time the canonical change pi_new=pi_old-Q_q removes the symmetric mixed term, not the skew phase structure. The declared control H(q)=diag(1+q,2), K=J has joint symplectic rank4 on (q,pi_new,x1,x2), unlike the rank2 Hermitian control. For varying K(q) there are additional mixed terms; they cannot be dropped.

A useful general coupled criterion is available without inventing a new action: if a fixed (time-independent) symplectic embedded submanifold of a Hamiltonian parent is invariant under its Hamiltonian vector field, the pullback Hamiltonian yields exactly the restricted vector field. Proof: with omega=dtheta and the action theta(dot)-H, pull back i_X omega=-dH and use nondegeneracy for uniqueness. Tangency is essential. A moving embedding i_t instead requires X_parent-partial_t i_t to be tangent and the induced time-dependent term; the fixed-embedding statement is not a shortcut for that case. A frozen prescribed-A transport calculation does not prove tangency for dynamical q, pi, connection and independent bar.

On D2, this needs the same-action coupled tangency equations and a closed spatial/history realization with a compatible **separate** maximal trace law. Parent local metric/source differentials are owned; their sourced solution and boundary/state representation remain UNDETERMINED. The generic ODE matrix U is not a bounded invertible propagator on that field domain. No section trace bound, GNS null ideal or finite graph rank supplies this gap. No existing certificate is relabeled a physical current or energy.

## 6. Bounded procedure table and simultaneous-realization disposition

| Procedure | Class-level finding | Native simultaneous realization |
|---|---|---|
| Endpoint polarization | ESTABLISHED: full graph Lagrangian iff K=0; use only at endpoints preserves interior independent variations | UNDETERMINED: maximal coupled trace law/branch compatibility |
| Post-variation subsidiary selection | ESTABLISHED: T_B=0 is exact finite graph-invariance condition; does not require pre-substitution | UNDETERMINED: selected B, physical star/state and closed coupled domain |
| Bulk constrained variational problem | ESTABLISHED for direct graph substitution: faithful iff invariant K invertible; same-graph Lagrangian combination RULED OUT | Multipliers/Dirac constraints are outside this substitution family; UNDETERMINED without their derived constraint structure |
| Quotient | ESTABLISHED finite invariant-radical dynamics; same positive-definite form cannot descend through a nontrivial radical | UNDETERMINED: owned gauge/null quotient and interaction-stable physical form |
| Nonlocal state/domain | Not tested by finite local classification; UNDETERMINED | Common domain and physical map required; no claim that no such construction exists |

A finite simultaneous **bulk-dynamics/current** witness is established in section3. A simultaneous **native action/state/domain/boundary/evolution/readout** witness is UNDETERMINED. The stricter demand that one full graph itself be both bulk symplectic and endpoint Lagrangian is RULED OUT in this class. These are three different conclusions, not a relabeling of a failed candidate as an all-GU result. Requirements(i)–(iii) remain distinct and unclosed. D remains2/3 with D3 gated, E2/2 exhausted; no action or packet reset.

## 7. Verification, power and next discriminator

Accepted after two independent read-only specialist reviews and a hostile review; [review record](../../lab/process/hostile-reviews/faithful-reduction-2026-12-08.md). The Hamiltonian sign, fixed-embedding scope, endpoint differentiability and time-indexed quotient wording were corrected/clarified before acceptance. All27 exact checks and the scoped Lean core pass. Forecast ESTABLISHED scores .065; no native-realization posterior is scored.

The exact probe derives Euler equations by differentiation separately from the proposed formula, checks symplectic pullback and transport, and tests stable, hyperbolic, defective and rank-deficient controls. Lean covers the scalar two-coordinate polynomial core and elementary stationary-growth/Jordan contradictions, not the all-m functional theorem or PDE transfer. Full proofs are sections2–5; no large-carrier numerical extrapolation.

This finite theorem has no kappa, stationary-branch, regulator or K95 sign dependence. Application to a native operator retains each owner's assumptions. Exact identities detect any failure in the declared graph class; they have no detection power for an unprovided PDE boundary realization. Attempt2 for registered variational-faithfulness tests; historical broader positivity total remains unknown. Forecast scores operational class resolution, not native-realization odds.

**Next discriminator:** on the unchanged D2 functional, supply a derived or explicitly authorized state prescription with separate bulk reduction and endpoint trace roles, then test full coupled tangency and boundary flux. Do not spend D3 on spectra until that common realization exists. A small finite witness is not that authorization or that realization. No further graph variants are scheduled by this result.

### Plain-English closeout

A positive boundary graph and a dynamical state space are different objects. We classified every real-linear graph in the finite action grammar and found that making the same whole graph perform both jobs is impossible. Allowing a skew part restores genuine dynamics and admits simple positive finite controls, but the graph then needs separate endpoint conditions. Transporting a positive pairing can preserve its numerical value while the original coordinates grow without bound, so uniform control remains a substantive requirement. This narrows what a common GU* realization must specify without selecting a physical datum or advancing the backreacted-spectrum claim.
