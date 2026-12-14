---
title: Finite dynamic feedback cannot remove the unrestricted frozen growing approximate spectrum
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T1
expected_delta: Test a whole graph-bounded finite-feedback class against the owned frozen connection growth
actual_delta: RULED OUT C0 evolution on the same unrestricted frozen Hilbert space for the declared finite-feedback class; actual D2 transfer UNDETERMINED
class_covered: Closed connection multiplier on unrestricted normal R10 at fixed base Fourier mode, extended by any finite-dimensional state through graph-bounded observation and bounded actuation on a product domain
premises:
- explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md
- explorations/conditional-build/wedge-retained-symbol-2026-11-28.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
source_bridge:
  status: conditional
  reason: The native frozen connection subsystem supplies L; actual coupled D2 domain and feedback do not automatically belong to the tested class; no SOURCE necessity
kill_condition: Every extension in the declared class retains right-unbounded singular approximate spectrum, excluding a C0 semigroup on that same Hilbert space; no GU or full-D2 kill
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# Finite feedback is not an admission rule

program_target: LB-CLASS

tier: T1

expected_delta: test whether dynamic feedback from finitely many base variables can cure the known unrestricted frozen connection growth, under explicit continuity and domain hypotheses.

actual_delta: **ESTABLISHED** singular approximate-spectrum persistence. **RULED OUT** a C0 semigroup on the same unrestricted Hilbert space for every extension in the declared class. **UNDETERMINED** whether actual D2 coupling has this realization; ordinary whole-fibre forcing/readout need not satisfy its assumptions.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). The feedback theorem is a conditional operator class, not an imported physical state or an identification of D2, W2 and printed operators. Finite controls test reasoning, not physics.

Basis `2c692a2eb5e014edb6235836905c779b31c2a2ea`; [preregistration](../../lab/process/wedge-finite-feedback-preregistration-2026-12-13.json) published as `249f912ef` before proof/checks. Ordinary B357/LB223; LC359 unchanged. Forecast E/R/U=.10/.70/.20 with E meaning a stabilizing counterexample in the declared class; outcome RULED OUT, Brier .14. T1 acceptance requires two specialists, hostile review and the limited Lean check recorded below. No action, domain, norm, boundary realization or physical state is adopted for D2.

```gu-typed-objects
result: singular approximate-spectrum persistence under finite dynamic feedback
carrier: abstract complex Hilbert H plus C^m; application H=L2(R10,C^N) for the frozen native connection range at fixed base Fourier mode LAYER=ambient CHIRALITY=N/A
pairing: auxiliary Hilbert graph topology for estimates, not physical energy or a positive physical state ON=unrestricted-frozen-range-fields
real_structure: complex Fourier amplitudes of held K95 primary-minus connection, real quadratures as in the owned frozen theorem
grading: time-generator blocks and finite auxiliary state dimension; no physical degree-of-freedom count
action_owner: repository-construction -- conditional coupling class attached to existing own-wedge frozen connection subsystem
target: block evolution and its product domain MAP-TYPE=intertwiner
```

## 1. Reuse correction and selection

The proposed next mass-plus-principal inverse calculation is **already owned**, not a new result: [retained wedge symbol §§2–5](wedge-retained-symbol-2026-11-28.md) gives exact source blocks, rational denominators, noncommuting coupling/frequency limits and the actual retained nonnull frozen order bound at sufficiently large coupling. Its source-generated inverse is not the complete native inverse, but its frozen order theorem includes the lower matrix. The later [kernel-constraint owner](wedge-kernel-constraint-2026-11-28.md) proves closed-time algebraic reconstruction and robust frozen normal growth with the native lower terms. Those results must be read alongside the December formal coefficient work; neither pencil inversion nor kernel cancellation should be repeated.

The latest [symbol factorization](d2-symbol-factor-2026-12-13.md) remains a correctly scoped formal identity. Its open regulated/finite-h realization is not a statement that every finite-h fact is uncomputed. This run attaches the November continuation to the current chain without rewriting those scientific results.

The weak-null mechanism itself also has precedent in [K169 §2](k169-neutral-cluster-gap-cap-wave-2026-09-09.md) and the [curvature-end test](bet-mass-gap-curvature-end-test-2026-11-11.md). The delta here is its application to a non-self-adjoint dynamic block extension with graph-bounded observations, linked to the own-wedge frozen growth result. No mathematical novelty claim is made.

The class-level hosting candidates remain gated as recorded in [drift follow-up](../../lab/process/drift-followup-2026-12-11.md). An actual regulator integral needs the declared regulator; a general sample census supplies none. This bounded structural result instead tests a proposed coupling mechanism in one whole operator class. It neither reopens D/E nor consumes the separately authorized exterior follow-up.

## 2. General theorem: the exact hypotheses

Let L be a closed densely defined linear operator on a complex Hilbert space H. Its graph space D(L)_g has norm

    ||x||_g² = ||x||² + ||Lx||².

Suppose a complex number lambda admits a **singular approximate sequence**:

    x_n in D(L), ||x_n||=1, x_n weakly ->0 in H,
    ||(L-lambda)x_n|| ->0.                              (1)

This is the property used; no particular definition of non-self-adjoint essential spectrum is needed.

Fix any finite m, any bounded B:C^m->H, any bounded C:D(L)_g->C^m, and any matrix D:C^m->C^m. Define

    A(x,z)=(Lx+Bz, Cx+Dz),
    D(A)=D(L) direct-sum C^m,  state space H direct-sum C^m. (2)

The letter C in (2) is an observation operator, not action class C. No stability, sign, smallness or self-adjointness assumption is imposed on B,C,D. The observation need only be graph-bounded, not bounded on H.

**Theorem.** Every lambda satisfying(1) also has a singular approximate sequence for A. If the real parts of such lambdas are unbounded above, A cannot generate a C0 semigroup on this state space.

### Proof, including the graph-domain step

Write r_n=(L-lambda)x_n. Then Lx_n=lambda x_n+r_n is weakly zero. Thus (x_n,Lx_n) is weakly zero in H⊕H, and therefore in the closed graph subspace. This is **weak graph convergence**, not convergence to zero in graph norm; the sequence has H norm1. A bounded map from this graph space into finite dimension is compact, so Cx_n tends to zero in norm. Equivalently each scalar component of C extends to a bounded functional on H⊕H and is a sum of one functional of x and one of Lx; each tends to zero, and there are only finitely many components.

Set w_n=(x_n,0). Direct substitution gives

    (A-lambda)w_n=(r_n,Cx_n) ->0,  ||w_n||=1,
    w_n weakly ->0.                                     (3)

No actuator or finite internal dynamics can affect this residual because the auxiliary state is zero. The readout is asymptotically invisible, not assumed exactly zero.

A is closed: if (x_n,z_n) converges and A(x_n,z_n) converges, its first component implies Lx_n converges since Bz_n does. Closedness of L gives convergence in its graph; continuity of C then identifies the second output. Its domain is dense. If lambda were in the resolvent, applying the bounded inverse to(3) would contradict ||w_n||=1. Hence each such lambda is in the spectrum of A.

Every C0 semigroup has some bound ||T(t)||<=M exp(omega t). Its generator has resolvent for Re(lambda)>omega, given by the convergent Laplace integral. In particular on its domain,

    ||w|| <= M/(Re(lambda)-omega) ||(lambda-A)w||.        (4)

Choose an inherited lambda to the right of omega and apply(4) to w_n: contradiction. This excludes generation of any C0 semigroup on the declared same Hilbert space, not merely a contractive or stable one. It does not by itself exclude estimates between different spaces with derivative loss.

## 3. Application to the owned frozen connection subsystem

The [Nov28 kernel-constraint proof §§3–5](wedge-kernel-constraint-2026-11-28.md) retains all connection rows and the actual native lower matrix. At each fixed sufficiently large |kappa|, on the stated nonnull time patch, it reconstructs the kernel variable and gives

    partial_t v_hat=F_k(eta)v_hat,

with a finite matrix polynomial F_k of transverse degree at most2. Its negative-normal ray has exact eigenvalues lambda_rho with

    Re(lambda_rho)>3rho/4

for every sufficiently large positive rho. The threshold is an existence bound in the earlier owner, not an asserted numerical value at kappa12 or1. That proof already sets base spatial covector to zero, so we can hold that base Fourier mode fixed and let eta range over the ten normal coordinates alone. We do not recompute those eigenvalues or replace the lower matrix by zero.

On the **unrestricted constant-coefficient extension R10**, define

    H=L2(R10,C^N),
    D(L)={u in H : F_k(eta) u_hat(eta) is in L2},
    (Lu)^hat=F_k(eta)u_hat.

This maximal multiplier is closed and densely defined; smooth compact Fourier functions form a dense test core for the construction below. N is the finite rank of the time-symbol range; no numerical Clifford rank census is required. This is an auxiliary frozen test category, not the curved metric fibre, a finite product regulator or a proposed physical domain.

Fix rho, eta0=rho nu and one unit eigenvector a of F_k(eta0) with eigenvalue lambda_rho. Choose a smooth compact bump phi with L2 norm1 and define

    uhat_epsilon(eta)=epsilon^-5 phi((eta-eta0)/epsilon) a.

It has norm1 and belongs to D(L). Continuity of the polynomial matrix gives

    ||(L-lambda_rho)u_epsilon||
      <= sup_support ||F_k(eta)-F_k(eta0)|| ->0.          (5)

The shrinking support makes u_epsilon weakly zero: pairing with any fixed L2 test is bounded by its L2 norm on that shrinking support, which tends to zero by absolute continuity. No eigenvector field, semisimple eigenvalue or conditioning estimate is needed. **Fix each rho/lambda first and shrink epsilon; only then vary rho.** No quantitative convergence rate uniform in rho is needed; C remains one fixed graph-bounded map.

Equations(1)–(5) establish the claimed obstruction for every finite-feedback extension(2) of this frozen L. Real systems inherit it by complexification; the native conjugate-quadrature construction is already in the owner. It does not prove that these packets are admitted full coupled D2 histories.

## 4. Why finite base dimension is not enough for native transfer

The actual [D2 primitive blocks](d2-primitive-blocks-2026-12-12.md) do **not** automatically have the realization(2).

| Required bridge | Status and construction obligation |
|---|---|
| Same L and same product domain after coupled time reduction | **UNDETERMINED** for D2: mixed time derivatives, kinetic changes, descriptor constraints or a domain relating x and z must be resolved, not silently put into bounded B/C |
| Finite first-order base-state realization | **UNDETERMINED**: finite primitive metric components do not yet give the full higher-derivative phase realization |
| B maps into the chosen frozen H | **UNDETERMINED** for actual coupling: nonzero constant frozen forcing on R10 is not L2 |
| C is graph-bounded into finite dimension | **UNDETERMINED** for the actual metric row: whole-fibre integration/trace requires a domain and estimate |
| Range-field Hilbert topology equals a full-connection state topology | **UNDETERMINED**: kernel reconstruction can lose one derivative |
| Admission, boundary and variable-coefficient evolution | **UNDETERMINED**: all remain outside the unrestricted frozen theorem |

There is a concrete warning, not just a generic caveat. A constant-in-normal-coordinate injection Bz on all R10 has infinite L2 norm unless it is zero. Likewise an unweighted nonzero integral readout is not graph-bounded for a polynomial differential operator of degree at most2: take u_R(y)=R^-5 phi(y/R)a, R>=1, with compact smooth phi of nonzero integral. Its L2 norm is constant, derivative norms through order2 are bounded (they decrease with powers of R), and therefore its L graph norm is bounded. Its integral grows as R^5. Hence finite component counts cannot authenticate either continuity hypothesis. A finite regulator or localized coupling changes the problem and must be tested on its own domain; none is installed here.

Hard admission constraints, noncompact/unbounded observations, infinite-dimensional coupled fields, a different kinetic realization, weighted domains, compact boundaries or variable coefficients can lie outside this class. These are surviving categories, not demonstrated repairs. This result is **not** “backreaction cannot help GU.”

## 5. Controls, review and accounting

The [exact probe](../../tests/program-focus/wedge_finite_feedback_probe.py) and [certificate](../../lab/process/wedge-finite-feedback-certificates.json) contain56 checks. For controller dimensions1,2,3 and repeated unstable eigenspace dimensions2,4,6, they check the readout rank and the surviving kernel eigenvectors. The guarantee is at least r-m when r>m; a small finite unstable sector can be fully observed. The isolated-mode control

    [[1,1],[-4,-3]]

has characteristic polynomial (z+1)^2: finite feedback **can** stabilize an isolated unstable scalar mode. This catches an overbroad interpretation.

A one-dimensional normalized Fourier-box control for multiplier eta² has exact residual square `4rho² epsilon²/3+epsilon^4/5` and a fixed local observation of size sqrt(2epsilon). Broad-bump scaling checks the whole-fibre readout warning. These are exact controls, not a substitute for the arbitrary-dimensional written proof or fresh native matrix computation.

[Limited Lean](../../Lean/GUFormalization/WedgeFiniteFeedback.lean) checks the embedded block residual, invisible eigenvector identity and the elementary incompatibility of an unbounded sequence with an upper bound. It does not formalize weak graph convergence, Fourier multipliers, the native growth proof or semigroup theory. Two independent specialists and a hostile reviewer examine those steps in the [review record](../../lab/process/hostile-reviews/2026-12-13-wedge-finite-feedback-review.md).

**RULED OUT in the declared class:** C0 evolution restored by arbitrary finite dynamic feedback satisfying(2). **ESTABLISHED:** the inherited approximate-spectrum mechanism. **UNDETERMINED:** actual D2 membership in this feedback class and its coupled physical outcome. No matrix cell, ledger verdict, grade, SOURCE status, cap, bet, priority or physical-choice change. One B credit357->358/LB223->224. Forecast .14 is process calibration, not evidence about GU.

Observer/readout premise: unrestricted range fields are retained; readout C is a continuous finite-dimensional linear map on the graph domain, not a physical detector. No positive conserved physical form or autonomous observed view is assumed. Linkage: the frozen growth class is narrowed against finite continuous dynamic feedback; U01's actual coupled domain/kinetic map remains the missing bridge.

**Next action:** ordinary B358 then due LC359 under the existing cadence. Do not repeat the mass-pencil inverse, closed-time kernel cancellation or pointwise formal-order tests. Before any native use of this exclusion, exhibit the actual same-domain first-order coupling or identify which hypothesis fails. That is the decisive bridge; it does not authorize an extra exterior wave or a new domain.

Plain English: in an unrestricted frozen model, finitely many continuously read base variables cannot detect and suppress every growing connection packet. This rules out that whole feedback class, rather than one chosen controller. But the actual D2 metric coupling may not fit the class—its whole-fibre forcing and readout are especially important exceptions. We now have a precise criterion for what a native backreaction calculation must establish or escape, while D2 stability and the physical-state rule remain UNDETERMINED.
