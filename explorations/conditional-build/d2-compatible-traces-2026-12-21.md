---
title: Compatible analytic connection traces extend by left regularization and residual propagation
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 4e4d5e31bf7fa6abdcc7c12d580e555cc689f35f
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Actual nonlinear extension and uniqueness for general small analytic connection image traces.
actual_delta: ESTABLISHED connection-only analytic trace extension, uniqueness and constraint preservation; full coupled L1/L2 UNDETERMINED.
class_covered: Same native D2 zero-matter constant-basic-metric small-nonzero-h branch, analytic nonnull normal and full connection carrier with all tangential variables.
premises:
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/d2-reduced-symbol-2026-12-16.md
- explorations/conditional-build/d2-normal-kernel-2026-12-16.md
source_bridge:
  status: conditional
  reason: Local reconstructed fixed-metric connection equation, not full physical domain or SOURCE identification.
kill_condition: No nonlinear coupled metric, physical-state or global boundary conclusion follows from connection trace extension.
---

# Actual nonlinear connection solutions from every small compatible analytic trace

**ESTABLISHED:** at fixed sufficiently small nonzero h, arbitrary sufficiently small analytic image-component data on an analytic nonnull hypersurface determine a unique small analytic solution of the original nonlinear fixed-metric connection equation. The normal-kernel trace is determined by its exact nonlinear constraint. All tangential variables and all native lower terms are retained. On fixed nested analytic neighborhoods the solution map is analytic, with a uniform small-data bound and a local Lipschitz bound after shrinking once.

This goes beyond the right-multiplier construction of selected solutions: it realizes the prescribed compatible trace and proves analytic uniqueness. It does not assert a smooth/Sobolev well-posedness theorem, null-normal extension, an exterior domain, or satisfaction of the integrated basic metric equation. Full L1/L2 remain **UNDETERMINED**; eight U01 obligations remain open, E1 unspent, and U03 follow-ups deferred after its bounded comparison.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: actual compatible-trace connection extension and analytic uniqueness
carrier: full real primary-minus connection one-forms, zero matter, fixed basic eta LAYER=ambient CHIRALITY=N/A
pairing: native Hodge-raised equation and algebraic kernel/image decomposition ON=connection-coefficients
real_structure: real analytic fields with holomorphic complexification for estimates
grading: normal jets and Clifford polynomial regularizer, not physical modes
action_owner: repository-construction -- unchanged D2 Sw at zero matter
target: compatible analytic trace to actual connection solution MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: arbitrary compatible analytic traces; actual_delta: ESTABLISHED connection-only extension and preservation, full coupled domain open.

## 1. Registration and reuse

[B446](d2-right-multiplier-2026-12-21.md) owns an order34 right multiplier and actual connection families, but explicitly does not realize arbitrary preassigned connection traces or prove their uniqueness. [B389](d2-kernel-lower-2026-12-16.md) and the [Schur reduction](d2-reduced-symbol-2026-12-16.md) own the exact linear kernel/image substitution. [B457](d2-nonlinear-domain-2026-12-21.md) supplies the uniform analytic-data argument for its auxiliary parameterization. The new step is a **left** regularized Cauchy problem with enough compatible jets to prove its residual zero. A left solve without this last step would repeat B446's rejected shortcut.

[Preregistration](../../lab/process/d2-compatible-traces-preregistration-2026-12-21.json) published at `ccc751e1a`: E/R/U=.65/.01/.34, readiness-informed by the proposed proof, before controls/review; one attempt, at most60 controls. No new action, regulator, normal law or physical datum is selected. Analytic initial surfaces are local proof choices.

## 2. The same multiplier is noncharacteristic on the left

Write the exact displacement equation at the owned stationary branch as

    E(w)=Lw+N(w,w),  L=D+kappa I+V(h),  kappa=1/h,

where V=O(h) is algebraic, D is the full geometric first-order operator, and N is the owned algebraic quadratic map. Fix an analytic nonnull normal n=ds on a compact local patch. B446 gives the polynomial F(X,Q)=X product_c(X²-cQ), with17 distinct constants, and the ordered differential quotient M of order34. Its monomials are D^k Box^j with Box on the right. The order35 symbol cancels in both LM and ML.

B446 proves

    sigma_34(LM)(n)=kappa a17 q(n)^17 I+R_geom+V M_top,
    a17=(-1)^17 product_c c !=0.

Here q(n) is bounded away from zero and M_top is independent of kappa. To transfer this to ML, decompose M by powers of kappa:

    M=sum_(r=0)^34 kappa^r M_[34-r],
    order M_[j] <= j.

Every degree-j principal symbol of M_[j] is a polynomial in P(x,xi) and the scalar q(x,xi), hence commutes with P. Therefore [M_[j],D] has order at most j, rather than j+1. Only r=0 can contribute to the order34 coefficient of [M,D]. It is independent of kappa. Likewise only M_[34] contributes at order34 in [M,V]; that coefficient is O(h), including its matrix commutator. Derivatives of V occur below this order. Thus

    order ML <=34,
    sigma_34(ML)(n)=kappa a17 q(n)^17 I+R_left+O(h),       (1)

with R_left bounded independently of h on the fixed patch. No commutation of D and Box, or of V and M, is assumed. All lower coefficients are retained. Consequently both LM and ML have invertible highest pure-normal coefficient for sufficiently small nonzero h. The threshold is local and qualitative, not certified at h=1/12.

## 3. Arbitrary image data determine formal compatible jets

Let Pi(s,z) be the analytic projector onto ker P_n and Q=I-Pi onto im P_n; use local analytic frames for these bundles. Write w=r+q0, with r in im P_n and q0 in ker P_n. The name q0 here denotes the kernel field, not the quadratic form q(n).

The owned identity Pi P_xi Pi=0 for every covector removes derivatives of kernel amplitudes from the projected equation, including tangential ones. Moving-frame/projector derivatives remain as algebraic coefficients. Since Pi P_n=0, the kernel row contains no normal derivative of r either. It has the form

    C_h q0+A(s,z,r,partial_z r)+Pi N(r+q0,r+q0)=0,        (2)

where C_h is the **exact** owned invertible kernel coefficient, C_h=kappa I+O(1)+O(h), and A is analytic and linear in its field arguments. At r=q0=0, the q0 derivative is C_h. The finite-dimensional analytic implicit-function theorem therefore gives

    q0=Psi(s,z,r,partial_z r),                            (3)

near the zero jet. This is a nonlinear extension of the owned algebraic constraint, not permission to choose an independent kernel trace.

The image row uses the invertible P_n on its image and has no normal derivative of q0. Substitute(3) and its tangential derivatives to obtain a solved formal normal equation

    partial_s r=H(s,z,r,partial_z r,partial_z² r).         (4)

All coefficients include the original geometric derivatives and V(h). Equation(4) is **not** being called a CK equation: its tangential order can exceed its normal order. Instead, arbitrary small analytic r(0,z)=r_in(z) determines a unique formal normal jet by differentiating(4) recursively. At each normal order, its right side uses only already-determined normal jets and finitely many tangential derivatives. Formula(3) then determines every q0 jet. Every finite jet is analytic on a smaller tangential neighborhood and depends analytically on finitely many derivatives of r_in. No convergence of this recursion is assumed.

## 4. A finite jet lift, followed by residual propagation

Use those formal w jets through order34. Prescribe jets0..33 as initial data for the **different**, regularized equation

    M E(w)=M[Lw+N(w,w)]=0.                               (5)

It has total order at most34. At w=0 its highest pure-normal derivative has coefficient(1). The nonlinear addition has highest coefficient M_top(n) D_w N(w,w), which vanishes at w=0; all other nonlinear differentiated factors have normal order below34. Thus, in a small coordinate/jet neighborhood, analytic implicit inversion solves(5) for partial_s^34 w. Ordinary higher-order nonlinear CK applies. It gives one actual analytic w with the prescribed finite jets.

The formal solution of E=0 also satisfies(5) formally. Because the highest-jet equation in(5) has a unique nearby root, the actual w has the same jet34 as the compatible formal one, not merely the prescribed jets0..33. Hence its original residual e=E(w), an order-one expression in w, satisfies

    partial_s^j e|_(s=0)=0,  j=0,...,33.                 (6)

Equation(5) gives M e=0. Apply the **original linear** L to obtain

    (LM)e=0.                                            (7)

B446's noncharacteristic order34 operator LM and the zero Cauchy jets(6) give e=0 by linear analytic CK uniqueness. This is the missing residual argument: no injectivity of M on arbitrary functions is assumed. Residuals with nonzero initial jets would not be removed by(5).

Thus the constructed w solves the original nonlinear connection equation, realizes r_in, and obeys(2) everywhere in its analytic neighborhood. To prove uniqueness among nearby analytic original solutions with the same image trace, use(2)–(4) to identify their finite jets0..33, then uniqueness for the regularized equation(5). Reality follows from conjugation and uniqueness. This proves connection-constraint preservation on the constructed domain, not the full coupled metric constraint theorem.

## 5. One domain and an estimate for small analytic data

Fix h in the preceding small-h range and nested complex tangential polydiscs. Give r_in the supremum norm on the largest one. The finite jet lift uses only finitely many tangential derivatives (although the required finite number can be large). Cauchy estimates bound them uniformly on a smaller polydisc. Choose the input ball small enough to keep all finite lifted jets and the highest-jet implicit inverse in fixed analytic neighborhoods.

The nonlinear CK majorant for(5) then has uniform coefficient/data bounds, so one normal radius and one smaller tangential polydisc work for the entire input ball. The same finite-dimensional-slice and bounded Taylor-coefficient argument used in B457 gives a Banach-holomorphic solution map into a fixed still-smaller supremum space. On a smaller input ball,

    ||w(r_in)||_out <= C ||r_in||_in,
    ||w(r_in)-w(r_in')||_out <= C ||r_in-r_in'||_in.        (8)

The first bound uses w(0)=0. Constants, input radius and output neighborhood depend on h, the patch and the fixed analytic margins. No uniform limit as h->0, exterior estimate, sharp loss, smooth-data continuity or physical positivity is asserted. Differentiation on additional fixed smaller neighborhoods gives finite-order analytic field estimates if needed.

This uses only finitely many compatibility jets before applying one CK theorem. It does not charge a new neighborhood shrink at every formal order or infer convergence from the B458 harmonic coefficient bound.

## 6. Exact controls and scientific ceiling

The [probe](../../tests/program-focus/d2_compatible_traces_probe.py), [certificate](../../lab/process/d2-compatible-traces-certificates.json) and [independent review](../../lab/process/hostile-reviews/2026-12-21-d2-compatible-traces-review.md) distinguish exact finite algebra from the analytic theorem. A curl-plus-mass system provides a concrete polynomial regularizer and nonlinear compatible-jet control. Noncommuting coefficient controls retain product derivatives; a nonzero residual in ker M checks why zero residual jets are essential. These controls are not substitutions for native coefficients: the native transfer is the polynomial, projector and lower-row proof above.

The basic metric was fixed throughout. A general solution just constructed can have nonzero original integrated E_g. Nothing here proves preservation of E_g, removes the B457 nonlinear metric-matching problem, selects physical traces or supplies E1 data over the exterior. The new result closes the general **connection** compatible-trace realization/analytic-uniqueness subgate beneath L1. Full L1/L2 and eight U01 obligations remain open. U03 stays at its bounded finite-order comparison, with follow-ups deferred. Next native work must impose the integrated metric equation on this actual trace domain or prove an appropriate coupled extension theorem.

## 7. Acceptance and postflight

Outcome ESTABLISHED at the registered connection-only scope; Brier .2382. Twenty-four exact controls generated and replayed, with independent T2 acceptance. The two generic probe repairs (vector accumulator shape and a nonzero coefficient-derivative detector) change no native premise or forecast. No proof-assistant certificate is claimed.

Counter461->462, LB301->302; Joint14/24 and Merge13/24 unchanged. B462 continues the full integrated metric compatibility problem; LC463 retains precedence afterward. No U01 top-level obligation is declared closed merely because the connection subgate now has an actual theorem.
