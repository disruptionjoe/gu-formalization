---
title: Wedge constraints are algebraic but do not select stable normal data
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: LB-CLASS
tier: T1
expected_delta: Resolve the actual normal kernel constraint and test whether it supplies stable native connection evolution
actual_delta: Closed-time theorem transfers exactly; compact-patch algebraic reconstruction; native lower terms preserve arbitrarily fast frozen normal growth
class_covered: Existing own-wedge K95 first action on its native analytic large-absolute-kappa branch; exact local connection constraints and separately the full frozen connection subsystem with metric held
premises:
- Compatible parallel Clifford/Hodge/LC first-order symbol and closed nonnull base time covector
- Semisimple constant-rank nonnull full symbol and nondegenerate kernel from wedge-retained-symbol
- Native stationary displacement T_w is O(kappa^-1) on compact patches
- Frozen connection equations hold the primitive metric fixed; the coupled metric row is not silently removed from the full theory
source_bridge:
  status: conditional
  reason: This wedge realization, physical state space and quotient are not source-selected; frozen connection packets are not yet full coupled or observed states
kill_condition: Remove the normal-differential kernel inversion burden locally; exclude unrestricted finite-loss frozen connection evolution and the claim that algebraic constraints alone implement a CW state restriction
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: versionless evidence and progress-map scope only; verdicts unchanged
---

# Solving the constraint does not select the allowed states

program_target: LB-CLASS
tier: T1
expected_delta: Resolve the actual normal kernel constraint and test stable connection evolution
actual_delta: Exact closed-time algebraic constraint; robust frozen native normal growth

Basis `0ede7ccc372357cf33dccc3d3505c0a9f7548ddb`. Internal review is recorded separately. No action, reference measure, boundary rule or physical choice is added.

**ESTABLISHED:** the earlier closed-time kernel theorem applies to the actual wedge operator. Its full kernel constraint is multiplication, including all moving-projector and connection terms. It is uniformly invertible on compact nonnull patches for sufficiently large absolute kappa. The remaining connection evolution is first order in base time and at most second order transversely.

**RULED OUT in the frozen connection category:** its algebraic constraints alone eliminate the growing negative-normal-frequency modes. A determinant argument includes the actual native lower matrix, without an invariant-small-block assumption, and proves arbitrarily fast growth and failure of every uniform finite-loss Sobolev estimate on unrestricted packets.

**NOT MODELED / UNDETERMINED:** these packets' admission by the full coupled metric equation, variable-coefficient propagation, source-selected state/quotient, kappa1, physical energy or observed gravity. This is not a full GU* instability verdict.

```gu-typed-objects
result: native algebraic connection constraint and frozen normal growth
carrier: TstarY tensor u(H), complexification End_C(S128), native K95; primitive metric held in frozen subsystem LAYER=ambient CHIRALITY=N/A
pairing: original trace/form pairing; auxiliary finite-dimensional norms only for bounds ON=bosonic_adjoint_forms
real_structure: native primary-minus full U64_64 real carrier; complex Fourier amplitudes returned by conjugate quadratures
grading: kernel/range of a time symbol and derivative order; not physical spin or chirality
action_owner: repository-construction -- existing own-wedge first action
target: exact constraint reconstruction and frozen evolution MAP-TYPE=intertwiner
```

## 1. Reuse and applicability, before calculation

The abstract cancellation is **already owned** by [coupling-one constraints](source-action-kappa1-constraints-2026-11-25.md#1-geometric-transport-cancels-rather-than-being-discarded), with a further sandwich identity in [constraint consistency](source-action-constraint-consistency-2026-11-26.md#2-a-stronger-geometric-cancellation). Their W2 applications have a different action. The present delta is the verified transfer to the actual wedge and the robust native-lower-matrix growth result. Generic multi-time instability is not new: [printed differential solvability](printed-differential-solvability-2026-11-27.md) already owns it on a different printed seam.

The [own-wedge action](wedge-shiab-dynamics-2026-11-27.md) owns

    E(T)=kappa T+J+mathcalP T+N(T,T),
    mathcalP=-*^-1{Theta,D_B(.)},
    T_w=-J/kappa+O(kappa^-2).                            (1)

Its compatible spin-LC connection makes metric, Clifford, Hodge and Theta parallel. The torsion-free form connection therefore writes `mathcalP=P^a nabla_a` without deleting lower frame terms. [Retained wedge symbol](wedge-retained-symbol-2026-11-28.md) proves constant rank, semisimple zero and nondegenerate kernel at every nonnull covector. Those are exactly the old theorem's hypotheses.

Source draft pp17–22 eq3.7–3.17 and p44 eq9.4, pp44–45 eq9.7–9.10, p57 eq12.4 motivate the geometry/action grammar; they do not select this corrected wedge realization. K95 is not asserted K77. Displacement is not ordinary torsion. Section contraction is not a fibre integral or this kernel projection. T01–T04, T08–T13 and T15 apply. No source2+1 or physical-family inference is made.

## 2. Exact constraint, including the moving projector

Let tau=dt be a closed nonnull covector, A=P_tau, K=ker A, Pi its original-pairing orthogonal projector, R=1-Pi, and G the inverse on R, zero on K. Linear covariance and the constant-rank neighborhood give

    Pi P_eta Pi=0,
    (d_eta Pi)Pi=-G P_eta Pi,
    Pi(d_eta Pi)=-Pi P_eta G.                            (2)

Differentiating the first identity yields

    Pi P_beta G P_alpha Pi+Pi P_alpha G P_beta Pi=0.      (3)

For a section n of K, differentiating `P_tau n=0` and using parallelism gives

    Pi mathcalP n
      =-sum_ab (nabla_a tau_b) Pi P^a G P^b n
      =-(1/2)sum_ab (d tau)_ab Pi P^a G P^b n.           (4)

It vanishes for closed tau. A rescaling tau=f dt changes neither K nor Pi; its `df wedge dt` contribution also vanishes. A twisting one-form can leave a zeroth-order term. Normal-only and horizontal-only terms need not vanish separately: their sum is what (4) controls.

Consequently the **actual full native connection constraint block**, with `N_Tw` the derivative of the quadratic term, is

    M=Pi(kappa I+N_Tw)Pi|K
     =kappa I_K+Pi N_Tw Pi.                             (5)

It has no derivatives of n. This sharpens the previous report's open normal-differential K burden: the general warning against treating a pointwise inverse as a PDE inverse remains correct, but this particular block is a multiplier once (4) is applied. We reuse rather than re-prove a W2-specific matrix census.

On a compact patch with a uniformly nonnull time cone, all projectors are bounded in any fixed auxiliary bundle norm. Analytic branch control gives `||Pi N_Tw Pi||<=C/|kappa|`. Thus for `kappa²>C`,

    ||M^-1|| <= 1/(|kappa|-C/|kappa|).                  (6)

This is a local estimate, not a chosen physical norm. A changed weighted action must rederive its lower terms; it is not silently covered by (5).

## 3. Exact reduction of the remaining connection equation

For the stationary native background choose a time-independent K/R frame. Write the complete linearized connection equations, with possible metric/matter forcing j left external, as

    A_R partial_t v+Bv+En=j_R,
    Dv+Mn=j_K.                                         (7)

B,D,E contain every spatial/normal and lower term; they have order at most one. The mixed blocks contain no time derivative because A Pi=Pi A=0. Hence

    n=M^-1(j_K-Dv),
    A_R partial_t v+(B-E M^-1 D)v=j_R-E M^-1 j_K.        (8)

This is exact for smooth local fields. Substitution proves both directions: a solution of the reduced equation reconstructs all connection rows, and every full connection solution satisfies (8). There is no further connection-only constraint chain in this invertible-M patch. Any metric, matter or physical-state equations remain additional obligations.

The range equation can have **second spatial/normal derivatives** through `-E M^-1 D`; multiplication in M does not imply first-order spatial evolution or well-posedness. Reconstruction loses at most one spatial derivative in a Sobolev estimate. The finite controls include a nonzero second-order Schur term and a moving-gradient cancellation, plus a twisting countercontrol.

No fixed nonzero pulled-back base clock stays nonnull over the full Lorentzian metric fibre. In coordinates where tau=dx0, the Lorentzian matrix

    y=[[b,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]]

has determinant-1 and `y^-1(tau,tau)=0`. This elementary witness is compatible with the native fibre signature. It prevents promoting the compact-cone bound to all Met(X) without a separate domain/clock argument.

## 4. Native lower terms do not remove frozen normal growth

This section freezes **all** coefficients at one native point in an LC/spin normal frame, holds the primitive metric fixed and tests the complete connection matrix. Thus

    C(k)=P(k)+C0,    C0=kappa I+N_Tw=kappa I+O(kappa^-1). (9)

The proof also tolerates bounded frame-dependent zeroth terms, since only `C0/kappa -> I` is needed. It does not replace the actual lower matrix by zero.

Choose unit orthogonal negative covectors tau and nu, with nu normal to the base. Native K95 supplies negative normal directions in its (6,4) fibre. For the ansatz

    u=exp(rho s t+i rho y_nu) a,
    zeta=s tau+i nu,    q(zeta)=1-s²,                   (10)

let r be the nonnull rank over the complexified full carrier and d its dimension. No numerical census of r is needed. Choose q(e)=1 in the covariance argument; covariance is needed only for the principal symbol, not the native lower matrix.

**Rank and determinant lemma.** All minors of P larger than r vanish on the complex nonnull open set, hence identically. Therefore `det(A0+z P(zeta))` has degree at most r in z for every constant A0. Complex orthogonal covariance gives `P(zeta)` similar to `sqrt(q)P(e)` for q nonzero. The rotation e to-e makes P(e) similar to-P(e), so nonzero eigenvalues occur in pairs and r is even. Semisimplicity at zero makes their product c nonzero; the owned tracefree source block shows r>0. Thus, as a polynomial identity including q=0,

    [z^r]det(I+zP(s tau+i nu))=c(1-s²)^(r/2).           (11)

Set `A_k=C0/kappa` and let p_k(s) be the same top coefficient with I replaced by A_k. It converges coefficientwise to (11) as absolute kappa increases. On each circle `|s-1|=1/4` and `|s+1|=1/4`, the absolute value of (11) is at least

    delta=|c|(7/16)^(r/2)>0.                            (12)

For sufficiently large absolute kappa, `|p_k-p_0|<delta/2` on both circles. Rouché's theorem retains r/2 roots in each disk. Fix such a kappa. As real `z=rho/kappa` tends to positive or negative infinity,

    z^-r det(A_k+zP(s tau+i nu)) -> p_k(s)               (13)

uniformly on the circles. A second Rouché application, with remainder smaller than the remaining boundary margin, proves exact full determinant roots in both disks for every sufficiently large rho. In the positive disk,

    Re(s)>3/4,    growth rate Re(rho s)>3rho/4.           (14)

These are solutions of **all frozen connection rows**, not just a selected source block. M invertibility implies their R component is nonzero; their K component is precisely the constraint reconstruction in (8). Actual `N_Tw` need not preserve the earlier factor4/576 blocks. The required large-kappa and frequency thresholds are existence bounds, not computed physical scales, and say nothing at kappa1.

This uses standard root stability, not a claim of a new complex-analysis theorem; see [Rouché, Stanford complex-analysis notes](https://math.stanford.edu/~ryzhik/STANFORD/STANF215-13/stanf215-notes.pdf). [Craig–Weinstein](https://arxiv.org/abs/0812.0210) is prior art for the importance of nonlocal state constraints in multiple-time equations. Their constraint is not automatically a constraint of this wedge system.

## 5. Actual packets and the finite-loss ceiling

For the constant frozen system, Fourier transformation of (8) gives

    partial_t v_hat=F_k(eta)v_hat,    n_hat=L_k(eta)v_hat,

where F has polynomial degree at most two and L at most one. Roots (14) are eigenvalues of F. Thus its propagator norm at eta=rho nu is at least `exp(3rho t/4)`. Choose a unit amplifying vector at that frequency; continuity preserves at least half that amplification on a sufficiently small neighborhood. A smooth compact Fourier bump there gives a Schwartz packet. No globally smooth eigenvector choice is required.

Normalize the bump in L2 and keep its support in a radius-at-most-one neighborhood of rho nu. On the whole frozen transverse R^13 test problem, any fixed output Sobolev index and any fixed finite extra initial spatial/time derivatives contribute only polynomial frequency weights, because L and F are polynomial multipliers. At each fixed t>0 the output gains an exponential factor. The bump may shrink with rho; this does not change the Sobolev frequency-weight argument. Conjugate bumps at opposite frequencies give real full-u(H) fields. Consequently no uniform estimate with any fixed finite Sobolev loss controls this unrestricted frozen connection evolution. These Schwartz packets are not asserted to be global native-fibre admissible states. This is not a statement about weighted-position norms, the actual variable-coefficient domain or a physical norm.

**Calibration:** an exact three-state pencil

    [[a,-lambda,0],[lambda,b,-i rho],[0,i rho,c]], a,b,c>0,

has determinant `abc-a rho²+c lambda²`. Its algebraic third row reconstructs the kernel variable, yet `lambda²=(a/c)rho²-ab` grows at high normal frequency. Changing the normal sign gives `abc+a rho²+c lambda²` and purely oscillatory roots. This checks that the diagnostic does not condemn every first-order constrained system. It is a comparator, not the native cubic derivative. An independent sparse native mass-pencil witness uses kappa6, growth4, negative-normal frequency5; every wedge connection row vanishes exactly. The determinant proof, not that witness, covers the actual native lower terms.

## 6. Consequences and honest next test

| Object shared with the gravity route | Result | Remaining bridge |
|---|---|---|
| Actual retained wedge displacement | Local kernel is algebraically reconstructible | Native physical state/quotient and full coupled metric row |
| Native normal signature and full lower matrix | Frozen growing packets survive all connection constraints | Variable-coefficient admissibility and propagation |
| Same source/detector/reference | No new choice or reference has been installed | Matter/metric coupling could restrict these packets; it must be computed |
| A CW-type or one-sided state rule | Still needed if this unrestricted frozen category is retained | Same-owner nonlinear closure and observable admission |

The next discriminator is whether the **actual coupled primitive metric row or a declared source-compatible admissibility rule excludes these specific reconstructed packets**. Repeating the kernel inverse or a full Clifford census has no value. No coupled metric failure is inferred from a connection subsystem with that metric held.

43 exact controls and identical replay, plus11 finite Lean algebraic lemmas, support the internal review. The general differential cancellation transfer, determinant/Rouché argument and packet estimate are reviewed prose, not fully formalized. No novelty or publication credit is asserted. SOURCE/GU* and all pillars remain **INCOMPLETE**; historical10/4/net6/0 is unchanged bookkeeping, not a mathematical parameter count.
