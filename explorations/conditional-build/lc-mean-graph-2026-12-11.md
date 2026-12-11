---
title: Local mean graphs exist but do not select their preparation
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: BET-MASS-GAP
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Classify local exact graphs of the owned leading amplitude and growing-mean lift, their preparation freedom and transverse behavior.
actual_delta: "ESTABLISHED local exact mean graphs parametrized by arbitrary transverse trace functions; every retained growing normal sector is repelling. Full nonlinear PDE transfer remains UNDETERMINED."
class_covered: Owned full-polarization quadratic Banach resonant flow on X_rho*, original p/m seed, native mean source and all twelve growing temporal sectors, frozen printed K95 kappa12. Fixed epsilon>0, local flow-tube residence; not full nonlinear PDE.
premises:
- lab/process/lc-mean-graph-preregistration.json
- explorations/conditional-build/mean-source-2026-12-08.md
- explorations/conditional-build/mean-preparation-2026-12-09.md
- explorations/conditional-build/secular-modulation-2026-12-11.md
source_bridge:
  status: conditional
  reason: The leading resonant flow and projected mean equations are owned coefficient constructions, not a common backreacted action/state/domain or physical observer.
kill_condition: A failing characteristic or native nonstationarity identity refutes the local graph construction in the declared triangular model; no bet-wide or SOURCE exclusion.
---

# Existence, selection and stability are three different questions

program_target: BET-MASS-GAP

tier: T2

expected_delta: a local state-space graph classification beyond the known trajectory-wise terminal formula.

actual_delta: exact local graph existence and functional freedom, with repelling normal dynamics; nonlinear physical transfer remains open.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Basis `bf06cda643ce79dd4171524309db4fa9bdf434e5`; criteria and forecast published at `b91fe5fed` before computation. LC327, MASS-GAP22/24 before this run. The equally eligible 2PLUS1 continuation needs a simultaneous current/readout variation; the newly owned secular decomposition makes the local-graph distinction directly testable here. Cosmology has only one remaining slot. No queue override or new guessed action.

```gu-typed-objects
result: local invariant graph classification and transverse dynamics for a leading triangular lift
carrier: real Banach space of conjugation-related full-polarization resonant sequences X_rho* and native growing mean sectors of printed E229376 LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: auxiliary weighted coefficient l1 and finite coefficient norms, not physical energy ON=amplitudes_and_mean
real_structure: opposite Fourier labels conjugate; growing temporal projectors preserve the real mean sector
grading: slow-time and epsilon order, not particle grading
action_owner: source-print -- leading amplitude approximation to frozen low-Phi equation, not own-wedge or full coupled PDE
target: native temporal spectral projection onto growing mean sectors MAP-TYPE=homomorphism
```

The graph is a nonlinear map, **not** the homomorphism in the typed target line. There is no physical detector or positive pairing in this test. The flow-coordinate transversal below is a mathematical chart, not an observer boundary, gauge slice or physical clock.

## 1. Exactly which system is solved

Let a(tau) solve the [owned complete quadratic amplitude flow](mean-source-2026-12-08.md)

    da/dtau = F(a),  a in X_rho*,  rho*=log(R0)/2.

The owner supplies a smooth quadratic Banach vector field with a local norm bound and a continuous real-bilinear mean map Q(a)=H(a,a). Full polarizations and the whole resonant lattice are retained; there is no invariant three-mode truncation.

For j=1,...,12 let G_-j be the native growing projector of the zero-spatial temporal pencil. Set

    q_j(a)=G_-j Q(a),  lambda_j=6/sqrt(j)>0.

The **triangular leading lift** is

    da/dt = epsilon F(a),
    du_j/dt = lambda_j u_j + (lambda_j epsilon^2/12)q_j(a).       (1)

The sign is the native convention (12+T d/dt)u=-epsilon^2 Q. Equation(1) is an exact system in its own stated class, but only a leading, prescribed-source approximation to the full printed PDE: u does not feed back into F here. The new result never identifies those systems.

The previous [preparation note](mean-preparation-2026-12-09.md) already gives the trajectory-wise terminal formula and exponential sensitivity. We reuse them, rather than claim either as new. The uncovered question is whether they assemble into a state-local invariant graph on an **open amplitude neighborhood**, and how much freedom that assembly leaves. The [secular-modulation note](secular-modulation-2026-12-11.md) concerns further native cubic jets; its agreement at a point is not a global vector field for all higher corrections.

## 2. A native nonstationary point supplies a local flow tube

At the original p,m seed a0, the generated label o=p+m has

    F(a0)_o = -180 i u_o,
    (u_o)_(1,4)=1.

The probe checks the actual owned projected force and the nonzero coefficient -180i in the **reconstructed signed** o mode. In the owner's positive-representative lattice, o=-k_1 and floor(1/2)=0; thus J_o(v)=conjugate(v_1), rather than an independent raw a_o coordinate. On the real Banach space define the bounded real-linear functional

    ell(v)=Re((J_o v)_(1,4)/(-180i)),  ell(F(a0))=1.

Coefficient conjugation is real-linear on the conjugation-related amplitude space. The stored positive representative has tangent +180i in this component; the signed reconstruction has -180i.

Let Sigma be the open part of ell(b-a0)=0 near a0. It is an infinite-dimensional codimension-one transversal. For the local amplitude flow Phi_s, the derivative of (s,b)->Phi_s(b) at (0,a0) is

    (ds,db)-> ds F(a0)+db,  db in ker ell.

Its bounded inverse sends v to (ell(v),v-ell(v)F(a0)). The Banach inverse-function theorem therefore supplies a smooth flow chart after shrinking the neighborhood. Restrict to a tube with 0<=s<=L, L>0 inside that chart and the owner's local existence interval; take a slightly larger open tube to discuss derivatives at its faces. Finiteness of the interval is explicit. No global flow, recurrence quotient or infinite-future integral is assumed.

The transverse section and L are chart choices for describing **all** local solutions. They do not select one physical trace function. Changing charts relabels the family of graphs on their common domain.

## 3. All local graphs and their free datum

For fixed epsilon>0, seek C1 graphs u_j=h_j(a). Tangency to(1) requires

    epsilon D h_j(a)[F(a)]
      =lambda_j h_j(a)+(lambda_j epsilon^2/12)q_j(a).            (2)

Let c_j(b) be an arbitrary C1 trace on the exit section Phi_L(Sigma). Writing c_j as a function of its label b in Sigma, every solution is

    h_j(Phi_s b) = exp[-lambda_j(L-s)/epsilon] c_j(b)
      -(lambda_j epsilon/12) integral_s^L
         exp[-lambda_j(v-s)/epsilon] q_j(Phi_v b) dv.           (3)

Differentiation verifies(2); its value at s=L is c_j. Conversely uniqueness of the scalar-coefficient linear ODE on each characteristic forces every C1 solution of(2) to have form(3). Smooth dependence on b follows from the owned smooth local flow and source over a finite interval. These arguments also hold for vector-valued u_j in the finite-dimensional native eigenspace.

**ESTABLISHED:** exact local invariant graphs exist, for every fixed positive epsilon, and are parametrized by arbitrary C1 functions c=(c_1,...,c_12) on Sigma. Invariance holds **while the trajectory stays in the tube**, not for all future time. This is functional freedom, not a finite collection of constants. The result is a classification of this triangular model, not a proved minimal physical choice count or an adopted datum.

If ||q_j||<=M_j throughout the tube and ||c_j||<=B_j epsilon^2, positivity of the exponential kernel gives

    ||h_j(Phi_s b)|| <= epsilon^2[
      B_j exp(-lambda_j d/epsilon)
      +(M_j/12)(1-exp(-lambda_j d/epsilon))]
    <= epsilon^2 max(B_j,M_j/12),  d=L-s.                       (4)

The native source estimate supplies finite M_j on a suitably bounded tube: M_j<=||G_-j|| K(2M)^2 with the owner's auxiliary constants. Every c in this bounded class yields a small mean graph. Selecting c=0 would be one possible mathematical control, **not** an owned preparation law. Thus bare existence is inexpensive here; selection is the unresolved issue.

## 4. Graph tangency does not imply attraction

For any solution of(1) and any graph(3), put z_j=u_j-h_j(a). Then exactly

    dz_j/dt=lambda_j z_j,
    z_j(t)=exp(lambda_j t)z_j(0).                              (5)

All twelve lambda_j are positive, with smallest value sqrt(3). The graph-normal deviation is therefore repelled in each retained growing eigenspace. This is an exact statement in the chart coordinate z, not a physical metric distance or a full PDE stability theorem. For fixed epsilon on a smaller neighborhood it describes the corresponding transverse deviation from the smooth graph.

For a trajectory that remains inside the tube for slow duration T, demanding ||z_j(T/epsilon)||<=C epsilon^p requires and is equivalent to

    ||z_j(0)||<=C epsilon^p exp(-lambda_j T/epsilon).            (6)

This sensitivity was known trajectory-wise;(5) now shows that no choice among these local graphs changes the normal rate. **Attraction of these graphs in this triangular lift is RULED OUT.** This is not a no-go for stability after the omitted feedback changes the equations.

Two graphs differ by

    h_j^(1)-h_j^(2)
       =exp[-lambda_j(L-s)/epsilon](c_j^(1)-c_j^(2)).            (7)

Different O(epsilon^2) transverse data can consequently give exponentially close preparations on any interior strip d>=delta>0, while remaining distinct exact graphs. Finite-order epsilon asymptotic coefficients cannot distinguish that exponentially small freedom. For literal epsilon jets at zero, smooth choices c_epsilon=epsilon^2 c0 give explicit distinct graphs with flat differences on interior strips; bounded epsilon-dependent traces alone need not have epsilon derivatives. Matching asymptotic coefficients does not establish exact uniqueness.

## 5. Formal graph recurrence and its native coefficient

Let L_F denote differentiation along F and write q=q_j, lambda=lambda_j. Formal substitution into(2) fixes the coefficients uniquely order by order:

    h_N(a)=-epsilon^2/12 sum_(k=0)^N
                      (epsilon/lambda)^k L_F^k q(a),
    epsilon L_F h_N-lambda h_N-lambda epsilon^2 q/12
      =-epsilon^(N+3)/(12 lambda^N) L_F^(N+1)q.                 (8)

Uniqueness of this formal recurrence is not convergence or selection of an exact graph. Repeated integration by parts in(3), with bounded derivatives through N+1 on the tube, yields

    h-h_N = exp(-lambda d/epsilon)[c-h_N(Phi_L b)]
      -epsilon^(N+2)/(12 lambda^N) integral_s^L
        exp[-lambda(v-s)/epsilon] L_F^(N+1)q(Phi_v b) dv.        (9)

Thus the last integral has norm at most

    epsilon^(N+3) sup||L_F^(N+1)q||/(12 lambda^(N+1)).

For bounded O(epsilon^2) c, every fixed-order expansion agrees on interior strips, up to this algebraic remainder and an exponentially small endpoint term. No bound uniform in N, convergence in epsilon, or absence of boundary layers is asserted.

At a0 the owned native source jets obey q'_j(0)=0; q0 and q2 are nonzero only in j=12 at the computed orders. With lambda=sqrt(3), O=sum theta^j gamma_j and V=sum theta^j gamma_0j:

    q0= -35424/13 O +5904sqrt(3)/13 V,
    q2= 337920/13 O -56320sqrt(3)/13 V,
    h(a0) ~ -epsilon^2 q0/12 -epsilon^4 q2/36 + ... .           (10)

The probe freshly checks the native temporal eigen-equations and the quartic coefficient -28160/39 on O. It reuses, with dependency hashes, the full leading-flow q2 and generated-mode projector certificates; it does not claim a fresh replay of their entire upstream derivations.

**Important separation:**(10) is the leading triangular graph coefficient, not the complete quartic preparation of the full printed PDE. The secular-modulation owner additionally has R31 and a resonant cubic amplitude correction, including a nonparallel m polarization and a nonzero a=-1 mean contribution. Those terms are **not** incorporated into F by(1). No statement that this graph cancels all full-system secular slopes is made. Its full nonlinear extension remains UNDETERMINED.

## 6. What this changes, and what it leaves open

| Question | Outcome |
|---|---|
| Exact local graph on an open neighborhood of the actual seed | ESTABLISHED for the leading triangular lift and fixed epsilon>0. |
| Small bounded mean values on the graph | ESTABLISHED under the explicit O(epsilon^2) exit-trace bound and tube residence. |
| Unique preparation selected by these equations | RULED OUT in this local C1 graph class; arbitrary transverse trace functions survive. |
| Normal attraction of these graphs | RULED OUT in the same lift by(5). |
| Formal finite-order graph expansion and native first changing-source coefficient | ESTABLISHED; no convergence claim. |
| Invariant graph of the full nonlinear two-phase printed PDE, positive form/current, quantum gap | UNDETERMINED. |

No novelty is claimed for flow coordinates, characteristics, exponential dichotomies or formal slow graphs. The contribution is the scoped native applicability and the separation of local existence, selection and normal stability.

The strongest survivor is a selected, possibly nonlocal or boundary-defined preparation **with feedback included**. The next informative regular test is the graph invariance defect of the same full lower-order hierarchy with that feedback retained, rather than another mean root census or another finite bank. Before claiming nonlinear continuation, the needed object is a common coupled amplitude/mean equation and remainder estimate in one domain; pointwise cubic jets alone do not supply it. Within the present lift, the datum is explicitly a transverse trace function. No statement that GU universally needs that entire function, or that no simpler principle can select it, follows.

Plain English: the leading equations do allow local histories whose growing mean component stays small, provided its preparation is exactly matched. There are many such choices, and nearby mismatched histories move away exponentially. This makes the remaining distinction concrete: finding a graph is easier than deriving a preparation rule or showing that the full interacting theory preserves and stabilizes it. No physical choice, grade or SOURCE claim changes.

## Verification and accounting

[Probe](../../tests/program-focus/lc_mean_graph_probe.py), [certificate](../../lab/process/lc-mean-graph-certificates.json), [internal T2 review](../../lab/process/hostile-reviews/lc-mean-graph-2026-12-11.md). 56 exact assertions on generation/replay check characteristic and remainder identities, wrong-sign detection, polynomial and composition controls, native signed-coordinate and temporal trace identities, all normal rates and formal recurrence. The Banach proof is written and reviewed; no Lean certificate is claimed. Forecast E/R/U=.75/.10/.15, actual ESTABLISHED, Brier .095; first registered local graph-classification attempt, distinct from earlier trajectory preparation and formal secular-jet tests. LC327->328; BET-MASS-GAP22->23/24; LB201, 2PLUS1 22/24, COSMOLOGY23/24 and packet caps unchanged. No SOURCE, ledger, action-class, grade, priority or physical-choice change. Requirements(i)-(iii) remain open; no contradiction with prior fixed-lower-order secular theorem.

Focus, conditional-delta, kill-target, frontmatter, routing, path-hygiene, roadmap-link and whitespace checks pass. The whole-repository typed-carrier check still reports the same four inherited defects, with no new defect. Prior forecasts/reuse entries, other bets, packet caps, scientific grades, local links and the exact fourteen-file footprint are checked against the basis.
