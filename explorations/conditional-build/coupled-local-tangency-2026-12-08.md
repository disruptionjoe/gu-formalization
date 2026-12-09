---
title: Coupled local state-graph tangency fails before boundary or quadratic feedback can repair it
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS physical-state requirements
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test native PDE tangency and leading flux on the unchanged D2 construction, beyond finite transported graphs.
actual_delta: RULED OUT smooth pointwise full-carrier state graphs through zero matter with a positive-definite quadratic fermion current and unrestricted interior first jets. Native negative principal squares obstruct first-order tangency; quadratic sourced feedback and boundary terms retaining interior freedom cannot cancel it. Restricted or nonlocal simultaneous realizations remain UNDETERMINED.
class_covered: C2 pointwise real state graph y=F(z,q,x), F(z,q,0)=0, symmetric part of D_x F positive definite at a zero-matter branch point. No fermion derivatives/history; finite bosonic jets allowed. Unrestricted linearized interior fermion first jets, independent q1=0 allowed. Unchanged local D2 K95 operator and independent dual; no claim on every physical state or constrained domain.
premises:
- lab/process/coupled-local-tangency-preregistration.json
- explorations/conditional-build/d2-common-functional-2026-12-08.md
- explorations/conditional-build/faithful-reduction-2026-12-08.md
- explorations/conditional-build/positivity-gate-2026-12-03.md
source_bridge:
  status: conditional
  reason: D2 is a declared GU* completion; its coefficient realification and local full-jet graph are not a SOURCE-selected physical state/domain.
kill_condition: Exclusion binds smooth pointwise nondegenerate-positive graphs retaining unrestricted interior tangent jets; derivative/history-dependent, constrained, singular and different-background classes are not exhausted.
---

# The finite positive graph does not lift to unrestricted local field data

program_target: LB-CLASS
tier: T1
expected_delta: Native coupled tangency discriminator before a spectrum or boundary search.
actual_delta: Local positive full-jet graph class excluded; no backreacted spectral verdict.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). No second action, selected bar, boundary law or physical datum. F/M/J remain coefficient task maps. This is an applicability theorem using the existing principal obstruction, not a claim to discover that obstruction again.

```gu-typed-objects
result: coupled local positive-current graph tangency obstruction and flux typing
carrier: realification of commuting E1920 plus independent dual and D2 bosonic variables LAYER=ambient BRIDGE=conditional CHIRALITY=S-FULL-DIRAC
pairing: positive-definite quadratic part of real independent-dual temporal current ON=full_coefficient_tangent
real_structure: underlying real3840 coefficient carrier, not source-selected physical reality
grading: fermion amplitude and differential order; no physical particle identification
action_owner: repository-construction -- unchanged D-candidate-1 local Sw plus SF
target: pointwise state-graph tangency to primal and dual PDE MAP-TYPE=not-a-map
```

## 1. Fixed family and reuse

[Criteria](../../lab/process/coupled-local-tangency-preregistration.json) and forecast published at `9adaae1b4` before computation. The [D2 action](d2-common-functional-2026-12-08.md), its density, all lower terms, connection and metric source maps are unchanged. D stays2/3 and E2/2; this is an authorized structural successor, not D3 or a cap reset.

[Faithful reduction](faithful-reduction-2026-12-08.md) established finite ODE controls with positive transported forms and separated endpoint roles. The current question is whether such a *local state graph* can be tangent to the **field** equations with their spatial/normal derivatives. Earlier [positivity-gate](positivity-gate-2026-12-03.md) and [local-positive-descent](local-positive-descent-2026-12-03.md) already supply the linear symbol obstruction. The new work derives its exact necessity for smooth nonlinear coupled bar graphs, places boundary/mixed flux terms, and states which restrictions could actually evade it.

Let q denote bosonic fields and, where needed, finitely many of their jets. At a noncharacteristic time face use E2's normalized covector p=w barChi A0 and realify the contraction to y^T x. The declared family is C2 maps

    y=F(z,q,x),  F(z,q,0)=0,
    B(z)=D_x F(z,q0,0), H=(B+B^T)/2>0.              (1)

No fermion derivatives, nonlocal integrals or history occur in F. Admissible tangent data contain unrestricted interior fermion values and first spatial jets; the independent homogeneous bosonic perturbation q1 may be set to zero. This premise is substantive. CW or another constraint need not satisfy it and is not silently included.

The zero-matter D2 branch is inherited locally in the owned large-|kappa| class; membership of kappa12 is unproved. Its connection displacement changes lower terms, not the principal matrices. This result neither certifies the branch globally nor constructs a boundary solution on it.

## 2. Exact field tangency equation, with lower structure retained

On a prescribed smooth background normalize the real equations as

    x_t = sum_a N^a x_a + L x,
    y_t = sum_a partial_a((N^a)^T y) - L^T y.       (2)

Indices a include every non-time ambient direction. L includes the actual lower completion; derivatives of density/A0 are already present through y. We do not substitute a principal-only dynamics. For a linear graph y=B(z)x, chain and product rules give the dual residual

    sum_a [B N^a-(N^a)^T B] x_a + R_B x,
    R_B=B_t+B L+L^T B-sum_a partial_a((N^a)^T B).  (3)

Thus unrestricted first-jet tangency requires **both**

    B N^a=(N^a)^T B,   R_B=0.                     (4)

Taking the transpose of the first equation and adding/subtracting shows that H and K=(B-B^T)/2 separately satisfy

    H N^a=(N^a)^T H,   K N^a=(N^a)^T K.           (5)

A non-Hermitian or general real-linear graph does not remove the positive symmetric-part condition. Explicit z dependence can affect R_B, not the coefficient of an independently variable x_a. At a point with x=0, any lower residual vanishes and the principal test is isolated by arbitrary x_a. This uses an identity on admissible initial jets, not an assertion that all those jets have a globally well-posed solution.

## 3. Exact negative-square discriminator on the native carrier

If N²=-c I with c>0 and H>0, (5) is impossible. For any nonzero v,

    (Nv)^T H(Nv)=v^T H N²v=-c v^T Hv<0,

whereas the left side is positive because N is invertible. This proof is basis-independent and does not use eigenvalue sampling, stationary positive forms, or a specific time-dependent choice.

Sparse exact reconstruction on the full14D grammar authenticates the same raw principal matrices as the held D2 fixture, then checks all13 spatial/normal normalized squares. In the raw K95 basis:

| Directions | N_a² | Consequence |
|---|---|---|
| Tilt10–12 | -I/2 | Each independently excludes (5) with H>0 |
| Trace13 | -I/4 | Same exclusion |
| Remaining non-time raw directions | I/s_a with s_a>0 | These do not supply this negative-square witness |

The9D (5,4) analogue has negative normal indices6,7 with -I/2 and8 with -2I/3. Its dimension-adjusted completion is a grammar control, not a literal truncation of E1920. Realification preserves the matrix square, so the proof covers arbitrary real-linear B, not just complex-linear or Hermitian graphs.

**RULED OUT in class:** any B satisfying (4) with H>0 on the full unrestricted tangent carrier. The all-lower identity R_B is retained but need not be solved after the independently necessary principal condition fails. No trace/tilt deletion is adopted. Principal signs at the stationary connection branch are the same: the affine connection displacement contributes a zeroth-order V_varpi, as D2 proves.

## 4. Why smooth backreaction does not cancel this order

D2's fermionic action is bilinear in independent fields. Around its zero-matter branch, its mixed boson/fermion Hessian block vanishes. With q1=0, a twice differentiable sourced family in the local jet topology used by the equations, **if one exists**, has

    x=epsilon v+O(epsilon²),
    q=q0+O(epsilon²),
    y=epsilon Bv+O(epsilon²).                     (6)

For a merely C1 family use x=epsilon v+o(epsilon), q=q0+o(epsilon), y=epsilon Bv+o(epsilon); that already suffices for the necessary linearized identity. The displayed quadratic remainders and cubic feedback estimate require the explicitly stated C2 amplitude expansion, not just C2 regularity of F.

F(q,0)=0 implies D_q F(q,0)=0. Consequently bosonic response cannot contribute a new term to the linear graph relation. Smooth quadratic/higher graph terms also have no linear part. The linearized primal/dual equations are exactly (2) on q0. Their graph tangency must therefore obey (4). For a second-order sourced response q2, changing N(q) or L(q) acts on epsilon v first at cubic amplitude order; arbitrary lower terms at q0 still remain in R_B.

This argument does not presume that the inverse bosonic Hessian or q2 exists. It is a necessary condition for any smooth local coupled family in the declared class. If solvability or boundary compatibility restricts v's jets, that construction exits the unrestricted-tangent premise and must be tested there. Singular/nonperturbative dependence, a condensate, a state law with degenerate quadratic current, a different real carrier or derivative/nonlocal bar is not excluded by this theorem.

**ESTABLISHED transfer:** nonlinear sourced feedback cannot repair the violated *linear principal tangency condition* of this smooth class. This says nothing about whether backreaction stabilizes the finite-rate growing cluster on a genuinely constrained/nonlocal realization. That spectral question remains UNDETERMINED.

## 5. Boundary flux and the limit of separate endpoint repair

The normalized on-shell independent-dual conservation law is

    partial_t j0 + sum_a partial_a ja=0,
    j0=y^T x,  ja=-y^T N^a x.                    (7)

This is D2's weighted Green identity expressed in canonical temporal variables, not a newly selected adjoint. At a spatial conormal nu, set N_nu=sum nu_a N^a. Holding q fixed, the fermion boundary potential and its graph curl are

    theta_nu=-y^T N_nu delta x,
    (graph* dtheta_nu)(v,w)
       =v^T[(N_nu)^T B-B^T N_nu]w.              (8)

For the time face the corresponding matrix is B^T-B, as previously checked. If tangency holds, (8) becomes2K N_nu. Thus temporal graph polarization and spatial zero-flux conditions are distinct obligations; one cannot reuse a temporal Lagrangian identity for every normal face.

When B or N depends on q, (8) also has mixed terms

    -[partial_q((N_nu)^T B)x]_i delta q wedge delta x_i.

They are retained; the exact q-dependent control detects them. With free delta q they already matter for the quadratic fermion boundary problem, as E2 established. On the zero-matter background their pure fermion tangent evaluation vanishes; on a sourced family q-q0=O(epsilon²) their scaling must be evaluated with the actual coupled variation. No universal cancellation of these terms or full bosonic flux is asserted.

Boundary/corner additions supported on external faces have zero first variation for compactly supported interior variations. They cannot alter the necessary local coefficient identity (4). A separate endpoint or side law **retaining the declared unrestricted interior tangent jets** therefore cannot repair this obstruction. If a global admission or boundary-solvability law removes those jets, it is a different domain and a live survivor, not a counterexample to the scoped theorem. We do not claim all boundary realizations leave interior data unrestricted.

No maximal boundary law, charges or differentiable global Hamiltonian is computed here. The fixed-q fermion flux is exact; the joint bosonic/fermion boundary realization remains UNDETERMINED. The local contradiction makes constructing a full boundary law unnecessary for the excluded class, not for its survivors.

## 6. Controls, outcome and next question

| Test / route | Three-state result | Limit |
|---|---|---|
| Smooth local positive graph, full interior tangent jets | RULED OUT | Equations(4)–(5) and native negative squares |
| Smooth quadratic sourced backreaction as a repair of this principal condition | RULED OUT | No linear-order cancellation in the declared perturbative class |
| Separate external boundary correction preserving interior freedom | RULED OUT as a repair of this local condition | No claim on globally constrained admission |
| Symmetric-hyperbolic control N=diag(1,-1), B=I | ESTABLISHED compatible principal/dual control | Not a GU state or bulk-substitution prescription |
| Spatially homogeneous restriction | ESTABLISHED removal of this principal test | Lower transport and coupled stability still required; not adopted |
| Restricted jets, nonlocal bars/domains, singular current at vacuum | UNDETERMINED | Not tested or exhausted |
| D2 full physical realization and backreacted spectrum | UNDETERMINED | No supplied common state/domain/boundary law |

For N=[[0,-1],[1,0]], solving HN=N^T H forces H11+H22=0, contradicting positive diagonals. The positive-control N=diag(1,-1) passes. The homogeneous control drops all x_a and recovers the finite transport possibility; it explains rather than contradicts the preceding positive-graph witness.

The remaining discriminating question is **whether an owned constrained/nonlocal domain removes the offending interior jets and is preserved by the same coupled action**. It is not another pointwise bar or endpoint counterterm search. The owned John/CW results must be applied with their existing closure limits; no new domain is fitted here. D3 remains gated and no additional D/E wave is consumed.

### Verification and power

Two specialists and hostile review accept after the regularity correction; [review record](../../lab/process/hostile-reviews/coupled-local-tangency-2026-12-08.md). All53 exact checks and scoped Lean proof pass. Forecast RULED OUT scores .035 (registered attempt1); this is not a GU posterior.

The probe recomputes native full and toy principal squares, derives general variable-coefficient tangency and Green identities, checks leading nonlinear orders, and retains mixed boundary curl. Lean proves the scalar positive-versus-negative-square contradiction and amplitude-order core; it is not a formal PDE existence theorem. The necessary linearization argument covers the entire declared C2 graph class; it does not construct a higher-order solution. Negative square does not depend on large kappa or lower completion; use of the inherited zero-matter branch retains its local large-|kappa| scope. No power is claimed to detect stability on an unprovided admitted domain. Forecast and acceptance are recorded after internal T1 review; no SOURCE odds change.

### Plain-English closeout

The finite positive graph fails when it is asked to follow the unrestricted native field equations. A negative principal square forces an impossible condition on its positive quadratic current. Smooth backreaction starts too late in amplitude to change that condition, and an external boundary term cannot change an interior identity. This closes the whole declared smooth local full-jet graph family on D2, not all state-selection rules or all coupled realizations. A surviving construction must now change the admitted interior data, use a nonlocal or otherwise out-of-class state relation, or supply a different allowed mechanism explicitly.
