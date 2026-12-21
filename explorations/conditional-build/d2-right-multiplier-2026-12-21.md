---
title: A native right multiplier gives actual local analytic connection solutions
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 740b4e2b309a89e8d4b8d5019f64f08f96848f2c
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Prove actual local forced response and nonlinear tangent integration using the full native connection operator.
actual_delta: ESTABLISHED local analytic forced connection response and nonlinear connection family at fixed metric; full coupled L1/L2 UNDETERMINED.
class_covered: Same D2 analytic zero-matter own-wedge branch, fixed constant basic metric, sufficiently small nonzero h, local analytic nonnull hypersurface and full real primary-minus connection carrier.
premises:
- explorations/conditional-build/d2-normal-kernel-2026-12-16.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/d2-quadratic-source-2026-12-21.md
- explorations/conditional-build/d2-two-clock-2026-12-21.md
source_bridge:
  status: conditional
  reason: Actual local solutions of the fixed-metric D2 connection equation, not full coupled solutions or a SOURCE identification.
kill_condition: No full L1/L2 or physical-domain exclusion is sought.
---

# Actual connection solutions, with the integrated metric equation still open

**ESTABLISHED:** for every fixed sufficiently small nonzero h, the full native linearized connection equation has a local real analytic response to each analytic forcing. Every actual analytic homogeneous connection tangent also extends to a local nonlinear connection solution family with that first variation. The proof retains geometric coefficient derivatives and the background interaction. It does not truncate to a principal seed module or require a common tangential flag.

**UNDETERMINED:** satisfaction of the separate fibre-integrated basic metric equation beyond the already-owned tangent order, full coupled constraint preservation, an admitted boundary domain, exterior estimates and physical positivity. This is a connection-only L1 advance. All eight full U01 obligations remain open; U03 remains deferred and E1 unspent.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 unused control. No scientific matrix-cell/intersection, SOURCE, grade, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: local analytic forced connection response and nonlinear integration of an analytic connection tangent
carrier: full real primary-minus End(S)-valued connection one-forms on a local K95 Y14 patch LAYER=ambient CHIRALITY=N/A
pairing: native Hodge identification and real trace/top-form variational dual ON=connection-coefficients
real_structure: primary-minus real connection carrier; faithful complexification only for inherited symbol proof
grading: auxiliary polynomial spectral blocks; no particle or physical gauge grading
action_owner: repository-construction -- unchanged D2 Sw+SF at zero matter and fixed constant basic metric
target: actual local connection solution germs MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: actual analytic connection realization; actual_delta: ESTABLISHED forced and nonlinear existence, coupled metric closure UNDETERMINED.

## 1. Selection, prior work and registered scope

B446 follows [B445](d2-two-clock-symbol-2026-12-21.md), which established actual nonzero quadratic tangential terms and failure of the proposed shared principal flag. That does not exclude a different existence proof. [B444](d2-two-clock-2026-12-21.md) supplies the actual two-clock receiver; [B442](d2-quadratic-source-2026-12-21.md) supplies the exact quadratic source and analytic first-order coupled tangents. The present method works on the full local carrier rather than assuming an invariant finite seed truncation.

[Preregistration](../../lab/process/d2-right-multiplier-preregistration-2026-12-21.json) was published at `8b620c020` before exact computation. E/R/U=.65/.05/.30; readiness-informed, not a blind discovery forecast. Outcome ESTABLISHED, Brier .215. One attempt, maximum100 grouped controls. Auxiliary initial jets below are proof choices, not a physical admission law. No numerical h=1/12 neighborhood is asserted.

## 2. Native polynomial on every covector

Use the differential-symbol convention without Fourier factors of i. Let P(x,xi) be the native Hodge-raised first-order connection symbol, and q(x,xi)=G^{-1}(xi,xi). The [normal-kernel owner](d2-normal-kernel-2026-12-16.md), §3, gives for a unit nonnull normal of sign eta:

    P ~ [[0,A],[eta A,0]],    P^2 ~ diag(eta A^2,eta A^2),

plus a zero normal slot. For each transverse subset size p=0,...,13, A is real symmetric: for even p it is -2 times two clique adjacency matrices, and for odd p it is +2 times a complete bipartite adjacency matrix. Thus its nonzero squared eigenvalues belong to

    C = {4j^2: 1<=j<=12} union {4p(13-p): 1<=p<=12}
      = {4,16,36,48,64,88,100,120,144,160,168,
         196,256,324,400,484,576}.

Some included values are unnecessary; no minimal-polynomial claim is made. There are m=17 distinct constants. With

    F(X,Q)=X product_(c in C)(X^2-cQ),                         (1)

the graph decomposition and semisimple zero give

    F(P(x,xi),q(x,xi))=0.                                    (2)

Both normal signs and nonzero rescalings obey (2). Tensorial frame covariance supplies all nonnull covectors. Polynomial dependence on xi extends the identity to null covectors, including zero; it does not extend the nonnull projector to null normals. The identity on the faithful complexification restricts to the real carrier. No physical positivity is used.

## 3. Exact ordered right composition, retaining geometric terms

For the fixed analytic geometry, the [actual lower-row owner](d2-kernel-lower-2026-12-16.md), equations (2)–(3), writes

    L=D+kappa I+V(h),    D=sum_i P^i nabla_i,
    kappa=1/h,           V(h)=O(h).                           (3)

All frame and connection coefficients are retained in nabla. D is independent of h; the exact algebraic V is linear in the owned analytic Tstar(h)=O(h). Let Box be the induced rough connection Laplacian G^{ij}(nabla_i nabla_j-Gamma^k_ij nabla_k), with differential principal symbol qI. It is real, analytic and independent of h. It is an auxiliary differential operator, not a new action or regularization.

Write F(X,Q)=sum_(j=0)^m a_j X^(2m+1-2j) Q^j. Formal division gives

    M_kappa(X,Q)=sum_j a_j Q^j
                   sum_(r=0)^(2m-2j) X^(2m-2j-r)(-kappa)^r,
    (X+kappa)M_kappa=F(X,Q)-F(-kappa,Q)
                    =F(X,Q)+kappa product_c(kappa^2-cQ).      (4)

Quantize every monomial with the fixed order **D^k Box^j**, Box on the right. Left multiplication by D preserves that order, so (4) is an exact identity of differential operators:

    LM = F_ordered(D,Box)
         + kappa product_c(kappa^2-cBox) + V(h)M.             (5)

This uses no commutation of D and Box. Derivatives of all geometric coefficients remain inside the ordered powers. Equation (2) cancels order35 in F_ordered, leaving order at most34; it does not set that operator to zero. M has order at most34, with top symbol

    M_top(x,xi)=product_c(P(x,xi)^2-cq(x,xi)I),               (6)

independent of kappa. Let R_geom(x,n) be the order34 symbol of F_ordered at n. For a real analytic hypersurface s=0 with n=ds nonnull, the coefficient of the highest pure normal derivative in LM is exactly

    A_h(x,n)=kappa a_m q(x,n)^m I
               +R_geom(x,n)+V(h)M_top(x,n),
    a_m=(-1)^m product_c c != 0.                             (7)

On a fixed compact local nonnull patch the last two terms are bounded O(1)+O(h), whereas kappa a_m q^m is a nonzero scalar of order1/h. Hence h A_h converges uniformly to a_m q^m I and A_h is invertible for sufficiently small nonzero |h|. This is a local qualitative threshold, not a bound on the entire fibre, the exterior or the held h=1/12.

## 4. Forced analytic response

Fix such an h and an analytic real forcing f. Solve

    (LM)a=f,    partial_s^j a|_(s=0)=0, j=0,...,33.          (8)

Equation (7) solves for partial_s^34 a. Every other derivative has total order at most34 and normal order below34. The analytic Cauchy–Kovalevskaya theorem therefore gives a local analytic a. The standard higher-order system version is Theorem33 in T. Gantumur's [Cauchy–Kovalevskaya lecture notes](https://www.math.mcgill.ca/gantumur/math580f14/analytic.pdf), used as LITERATURE, not a native result. Its hypotheses here are analytic coefficients/data, finite rank and a noncharacteristic pure-normal coefficient.

Define w=Ma. Then **Lw=f exactly**, by right composition. This does not solve (ML)w=Mf and discard an unproved residual. It asserts existence of some local response, not uniqueness of w or realization of arbitrary preassigned traces of w. Differentiating the analytic solution a is legitimate; the resulting w may have nonzero trace despite the auxiliary zero jets.

The solution neighborhoods and parameter radii may depend on h and the chosen forcing or tangent. Existence as germs does not show that a solution covers the whole pre-existing fibre regulator.

The two-clock source and metric-forcing families in B444 fit this theorem whenever their prescribed coefficients are analytic; the metric perturbation here is input forcing, not a solved metric equation. For the common affine invariant receiver one may take s=-Q11-1, so the initial surface passes through eta and its conormal is positive there. D, Box and the background are natural under that common group. Invariant data and invariant auxiliary zero jets imply invariant a by local analytic uniqueness, hence an equivariant w on overlapping local patches. For the metric-forcing family, this statement is on the Hom(W,E)-valued tensor family with the B444 W labels transported; it does not make an arbitrary fixed label invariant. Alternatively solve directly on the full local carrier. No removal of the null determinant variable or principal-only module closure is needed.

## 5. Nonlinear connection solution with a prescribed first variation

The exact fixed-metric zero-matter connection equation is quadratic in the displacement:

    E(Tstar+w)=Lw+N(w,w),                                   (9)

with N the algebraic native source from B442. Take any actual analytic tangent v satisfying Lv=0 on the patch and set

    T=Tstar+epsilon v+Ma.

The original connection equation becomes

    LM a+N(epsilon v+Ma,epsilon v+Ma)=0.                     (10)

It has differential order at most34. Products of two order34 jets do not create derivatives of order68. At epsilon=0 and all a-jets zero, its derivative with respect to the highest pure normal jet partial_s^34 a is exactly A_h: the quadratic term has zero derivative there. The analytic implicit-function theorem solves (10) for that highest normal jet locally. The higher-order nonlinear analytic theorem then provides a solution with zero auxiliary Cauchy jets through order33, jointly analytic in epsilon after shrinking the neighborhood. Epsilon is a passive analytic parameter; no epsilon derivatives occur in (10).

At epsilon=0 the zero auxiliary solution is unique. Differentiating (10) at zero gives LM a_epsilon=0 with zero auxiliary Cauchy jets; uniqueness gives a_epsilon=0. Consequently

    T=Tstar+epsilon v+O(epsilon^2),    E(T)=0                (11)

as an **actual local analytic connection family**, not merely a formal series. The same argument works for a finite collection of analytic tangents using several passive parameters. In particular it covers B442's nonzero interacting tangent pair without pretending their quadratic source vanishes.

This theorem fixes the basic metric. Even when v satisfies the integrated metric row at first order, (11) has not been shown to satisfy that row at second or higher order. Auxiliary freedom may be useful for that next task, but it has not been classified or proved sufficient.

## 6. Verification, limitations and next discriminator

[Probe](../../tests/program-focus/d2_right_multiplier_probe.py) and [certificate](../../lab/process/d2-right-multiplier-certificates.json) give76 grouped exact controls: all graph sizes and both normal signs, the universal quotient, its weighted order, noncommuting variable-coefficient composition, a nonzero retained geometric remainder, right reconstruction, a false left-multiplier residual control, and nonlinear highest-jet differentiation. The two-by-two differential control checks the algebraic method, not native numerical coefficients. Native applicability is the proof from the cited native symbol and lower-term owners. A SymPy Boolean conversion was corrected; the auxiliary Box first-order term was changed from xI to2xI because the former accidentally cancelled the very order2 remainder the control was meant to exercise. Neither change alters native inputs or the forecast.

Two read-only specialists and one hostile reviewer accepted the corrected scope; see [review](../../lab/process/hostile-reviews/2026-12-21-d2-right-multiplier-review.md). No Lean certification or numerical integration is claimed. The proof gives existence in the analytic category; it supplies no Sobolev well-posedness, stability, positive state, global continuation or preferred physical boundary data.

The next ordinary L1/L2 discriminator is **the integrated quadratic metric residual of this actual connection correction, and whether the available homogeneous correction/metric-response freedom can cancel it on the same declared regulator and domain**. LC447 retains precedence. B446 advances counter446 to447 and LB290 to291; bets remain unchanged. The full U01/U03 goal remains active.
