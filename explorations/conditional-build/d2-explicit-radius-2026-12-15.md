---
title: Explicit D2 neighbourhood where all-clock leading cancellation is impossible
status: exploration
doc_type: structural-result
created: '2026-12-15'
basis_revision: 3ad11c75ecbfb30f6c33c4295827ee6a7f32de32
program_target: LB-CLASS
tier: T1
expected_delta: Replace the existential local sign neighbourhood with a uniform rational radius.
actual_delta: ESTABLISHED inverse-normalized Frobenius radius1/4 and sufficient metric-relative radius1/6; RULED OUT all-clock leading cancellation by nonempty relatively compact open regions wholly inside them.
class_covered: Same D2 leading order-h all-clock metric coefficient at eta, fixed clock, full Lorentz fibre; auxiliary coordinate norm only.
premises:
- explorations/conditional-build/d2-spectral-form-2026-12-15.md
- explorations/conditional-build/d2-cone-decision-2026-12-15.md
source_bridge:
  status: conditional
  reason: Repository D2 coefficient geometry, no SOURCE identification or full finite-coupling transfer.
kill_condition: Failure of a uniform bound near the null-inclusive zero cone stops radius certification; samples never establish it.
missing_object: A physical regulator and full finite-coupling/current/domain realization; sharp boundary of the sign region is uncomputed.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# A concrete neighbourhood now replaces “sufficiently close”

**ESTABLISHED:** let eta=diag(-1,1,1,1), u=e0 and y be a Lorentzian fibre metric in the held convention. Put

    X=y^-1 eta, tau=tr(X)/4>0, A=X/tau-I.

If ||A||_F <= 1/4, the owned functional ell-star(F(y)) is nonnegative, and is zero exactly on the eta-multiple plus rank-one family y=b eta+c ww^T. This is the same exceptional family as the [qualitative theorem](d2-spectral-form-2026-12-15.md), including null w.

A simpler sufficient condition directly on the metric is

    ||y/b - eta||_F <= 1/6 for some b>0.

**RULED OUT in this class:** a nonempty open region with compact closure wholly in either strict neighbourhood cannot cancel the leading coefficient at all clocks. Measures carried by the exceptional zero family remain possible. These are coefficient bounds, not positive physical energies or selected regulators.

**UNDETERMINED:** the sharp radius, the global sign boundary, finite-h cancellation, physical regulator, current/domain, and state positivity. A failed estimate at a larger radius is not a negative metric example.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held. No SOURCE, grade, ledger verdict, scientific matrix-cell status, cap, priority or physical-choice change. The Euclidean Frobenius norm is an auxiliary distance in the already fixed observer frame, not an adopted physical norm.

program_target: LB-CLASS; tier: T1; expected_delta: quantitative local sign bound; actual_delta: ESTABLISHED rational bound; observer_readout_premise: not applicable.

## 1. Selection and preregistration

Joe's Go selected the explicit-bound continuation after the preceding T1 acceptance. Counter378 was an ordinary B slot; LC is next at379. This is a continuation on owned D2 equations, not a new boundary realization or reopening of a capped packet. It does not decide any class-C matrix cell: it supplies a quantitative support restriction on a leading coefficient.

[Criteria and forecast](../../lab/process/d2-explicit-radius-preregistration-2026-12-15.json) were published at `9aa3296ab` before computation: E/R/U=.40/.00/.60. The qualitative existence theorem was already known; the uncertain target was an explicit uniform bound within this attempt. No numerical search for a physical domain was performed. The radius below is a sufficient proof bound, not an optimum or a fitted parameter.

```gu-typed-objects
result: uniform quantitative neighbourhood for the D2 leading coefficient sign
carrier: real189-dimensional native principal coefficient quotient; real symmetric fibre metrics LAYER=ambient CHIRALITY=N/A
pairing: dual coefficient evaluation; auxiliary Frobenius coordinate norm ON=metric-coordinate-space
real_structure: real Lorentz fibre, rational polynomial certificates
grading: leading order h; metric derivative degree4
action_owner: repository-construction, unchanged D2 primitive metric coefficient
target: local sign and all-clock coefficient noncancellation MAP-TYPE=quotient
```

## 2. Inverse coordinates remove the odd remainder

Use the owned closed form

    ell-star(F(y))=(2/5) N(X)/det X,  N=N0-12N2.

The explicit invariant polynomials N0,N2 are in the predecessor certificate. N is homogeneous degree6. Since X=tau(I+A), its sign for tau>0 is the sign of N(I+A), with positive prefactor tau^2 in the functional. If ||A||_F<1, I+A is invertible and det(I+A)>0 along the straight path from I.

For tr A=0, the exact expansion is

    N(I+A)=N4(A)+N6(A),    N4=(5/2) P4(eta A).

There is no degree5 term. This follows also from the owned resolvent form: eigenvalues alpha_a of A have sum zero, so each complementary-pair sum for I+A is 2+alpha_a alpha_b+alpha_c alpha_d. Differences of these sums are homogeneous degree2. Clock weights are unchanged along a ray. Polynomial continuation includes repeated eigenvalues and Jordan points. The probe verifies the complete polynomial identity without relying on eigenvectors.

This is important for estimates: an absolute fifth-order error could swamp the quartic near its zero cone. We instead control the exact sextic *relative to* the quartic, uniformly up to that cone.

## 3. An explicit sum of squares

Write s=eta A as a symmetric eta-traceless matrix with s00=a, s0i=v_i and spatial block T+(a/3)I, where T is real symmetric traceless. Let

    U=vv^T-(|v|^2/3)I, V=T^2-(tr(T^2)/3)I,
    B=(4a/3)T-V-U, C=[T,J_v],

where J_v is the cross-product skew matrix. The exact identity is

    N4=6(||B||_F^2+||C||_F^2).

It follows by expanding the owned quartic: ||V||^2=(tr T^2)^2/6, ||U||^2=2|v|^4/3, and ||[T,J_v]||^2=4 tr(T^2)|v|^2-6 v^T T^2 v. No division by tr(T^2) is needed, including T=0.

A spatial SO3 rotation diagonalizes T=diag(t1,t2,-t1-t2), preserving eta, the clock, trace and Frobenius norm. Thus this reduction covers every s, not only Lorentz-diagonalizable relative metrics. In these coordinates take the nine quadrics

    Q=(B11,B22,B33,B12,B13,B23,C12,C13,C23),
    N4=6 sum_(j=1..3) Qj^2 +12 sum_(j=4..9) Qj^2.

The diagonal entries of C vanish here. Let x=(a,v1,v2,v3,t1,t2). Then

    ||A||_F^2-|x|^2=a^2/3+|v|^2+(t1+t2)^2 >=0.

## 4. Rational Gram certificate and bound

The [certificate](../../lab/process/d2-explicit-radius-certificates.json) lists 52 distinct selected products g_k=x_i Q_j and a symmetric rational matrix H, encoded as 58 coefficients of products g_k g_l, such that

    N6=g^T H g,    max_k sum_l |H_kl|=63.

Off-diagonal product coefficients are split equally between H_kl and H_lk. This certificate was obtained by exact sparse linear elimination in the polynomial coefficient space; no semidefinite solver or floating inference was used. The verifier reconstructs both sides symbolically and checks their equality coefficient by coefficient. Mere double vanishing on the zero cone would not suffice to assert this representation; the exact identity supplies it.

For any real g, the symmetric row-sum bound gives |g^T H g|<=63|g|^2, using 2|g_k g_l|<=g_k^2+g_l^2. Since the generators are a subset of all products x_i Q_j,

    |g|^2 <= |x|^2 sum Qj^2 <= ||A||_F^2 N4/6.

Consequently, throughout the full trace-normalized perturbation space,

    |N6| <= (21/2)||A||_F^2 N4.

At ||A||_F<=1/4 this yields

    N(I+A) >= (11/32)N4 >=0.

N(I+A)=0 if and only if N4=0. The owned quartic equality classification says s is eta-multiple plus rank one. Conversely the inequality forces N6=0 whenever N4=0, so no extra zero is introduced.

To transfer the zero family back to y, write I+A=beta I+c eta ww^T. Sherman–Morrison gives

    y=eta/(tau beta)-c ww^T/[tau beta(beta+c w^T eta w)].

The denominators are nonzero in the radius1/4 ball, including null w, by invertibility and the repeated eigenvalue beta being near1. Hence the equality family is precisely y=b eta+c' ww^T within the declared neighbourhood.

## 5. A sufficient bound directly in metric coordinates

Suppose y=b eta(I+D), b>0, ||D||_F<=epsilon<1. This is equivalent to ||y/b-eta||_F<=epsilon. Set E=(I+D)^-1-I and tau0=tr(I+E)/4. The Neumann bound gives

    ||E||_F<=epsilon/(1-epsilon),
    |tau0-1|<=||E||_F/2.

Subtracting the trace is an orthogonal projection in the Euclidean Frobenius inner product. Thus, when epsilon<2/3,

    ||(I+E)/tau0-I||_F <= epsilon/(1-3epsilon/2).

For epsilon=1/6 the right side is 2/9<1/4, and tau0>0. This proves the stated sufficient metric-relative radius. Any symmetric y in this tube is Lorentzian with the held signature: the straight symmetric path stays invertible for epsilon<1.

Define N_inv by tau>0 and ||A||_F<1/4, and N_metric by the existence of b>0 with ||y/b-eta||_F<1/6. These are open scale-invariant neighbourhoods of the positive section ray. By the inherited corollary, every nonempty open region with compact closure in either has a nonzero density-weighted all-clock leading coefficient. More generally, the vector coefficient must be integrable; the scalar sign alone does not assert existence of an arbitrary vector integral. The rank-one zero family has empty interior.

## 6. Verification and limits

The [probe](../../tests/program-focus/d2_explicit_radius_probe.py) checks the polynomial numerator, sum of squares, rational Gram identity, norm inequalities and rational margins, with inherited closed-form controls. Planted wrong-Gram and overlarge-radius controls are rejected. The radius1/3 control fails this estimate only; it is **not** evidence of a negative functional there.

[Core Lean](../../Lean/GUFormalization/D2ExplicitRadius.lean) checks denominator-cleared arithmetic margins only. The polynomial identities are exact computer algebra; the norm, symmetry, inversion and integration arguments are reviewed prose, not a full Lean formalization. [Independent review](../../lab/process/hostile-reviews/2026-12-15-d2-explicit-radius-review.md) records two specialists and a hostile reviewer.

Neither radius is sharp or Lorentz invariant with the clock held fixed. Simultaneous frame/clock transport is a different statement. The norm is a coordinate estimate; no physical observer law, region, density or state has been chosen. The global cancellation result remains valid; every admissible cancelling open region must leave the certified neighbourhood. No finite-h or full operator conclusion follows.

## 7. Closeout and continuation

The previous “near the section” exclusion now has an explicit size: normalized inverse distance1/4, or sufficient metric-relative distance1/6. The proof also explains why the bound works near the exceptional metrics: both quartic and sextic are controlled by the same quadratic generators. A same-class cancelling region must leave the certified tube; that supplies a check on an independently specified regulator, not a selection of one.

The most informative subsequent native test is whether a separately owned regulator/support prescription lies wholly in this tube; without one, optimizing the radius has lower reach. Ordinary selection resumes at counter379 with the due LC slot. No priority or cap changes.
