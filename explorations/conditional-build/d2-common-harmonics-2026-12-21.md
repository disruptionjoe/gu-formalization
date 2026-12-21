---
title: One native local domain supports full metric correction at every nonzero integer harmonic
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: a2917da949fccf28a995db033172a88e015f73ee
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Replace frequency-dependent domain choices by one simultaneous harmonic response realization.
actual_delta: ESTABLISHED a common homogeneous domain and a residual set of parameter triples with rank ten at every nonzero integer harmonic; inverse bounds and nonlinear realization UNDETERMINED.
class_covered: Native D2 zero-matter constant-eta small-positive-h branch, fixed ten rho-normal auxiliary seeds, one ordinary fibre ball and one temporal fundamental frequency.
premises:
- explorations/conditional-build/d2-temporal-response-2026-12-21.md
- explorations/conditional-build/d2-image-values-2026-12-21.md
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
- explorations/conditional-build/d2-higher-compatibility-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native local reconstructed-action response, not a physical domain or SOURCE claim.
kill_condition: No nonlinear existence or controlled inverse follows from nonzero determinants alone.
---

# All nonzero harmonics can share one coupling and regulator

**ESTABLISHED:** there is a connected local parameter region containing a dense residual set of triples (h,omega,R) for which the same ten native homogeneous solution families give rank-ten integrated metric response at **every** frequency i j omega, j a nonzero integer. The coupling h, ordinary fibre ball V_R and solution neighborhood are fixed once, not chosen anew for each harmonic. A forward analytic bound exists locally in h; no corresponding inverse bound is established.

This is an existence statement in the sufficiently-small-h reconstructed class, not an explicit numerical triple or a result at h=1/12. **UNDETERMINED:** continuity of the harmonic correction map on an infinite-frequency function space, a common-domain forced/nonlinear recursion, actual coupled nonlinear convergence and full L1/L2. Eight full U01 obligations remain; U03 deferred and E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: common-domain native harmonic response with simultaneous full rank
carrier: real primary-minus connection fields, complexified for temporal characters LAYER=ambient CHIRALITY=N/A
pairing: original integrated weak metric variation ON=basic-metric-tests
real_structure: real coefficient equations with conjugate harmonic completion
grading: temporal Fourier labels and auxiliary derivative order, not physical modes
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: finite Fourier residuals to actual homogeneous connection corrections MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: common harmonic domain; actual_delta: ESTABLISHED homogeneous simultaneous response, nonlinear domain open.

## 1. What changes from B454

[B454](d2-temporal-response-2026-12-21.md) proves a nonzero degree22 determinant coefficient for a fixed ten-column family. Its order of choices is frequency, then h, then regulator. That alone gives no single choice working for infinitely many harmonics. [B453](d2-image-values-2026-12-21.md) realizes the columns by auxiliary Cauchy data, and [B446](d2-right-multiplier-2026-12-21.md) supplies their full analytic equation A_h=L_h M_h. The new step is to keep the full PDE fixed while placing frequency in its data, then use analytic parameter dependence and countable avoidance. Targeted reuse found no such simultaneous-domain theorem in these owners; no corpus-wide novelty claim.

[Preregistration](../../lab/process/d2-common-harmonics-preregistration-2026-12-21.json) published at `cdd97e680` before controls: E/R/U=.70/.01/.29, readiness-informed including independent review, one attempt. No new seed, regulator shape or frequency scan. Outcome ESTABLISHED, Brier .1742.

## 2. Fixed family and a uniform linear analytic lemma

Fix B454's center y0=diag(-1,4,9,16), its rho-normal initial surface s=0 and its ten seeds in exactly the stated order. Let v_l=P(ds)^2 seed_l. Choose one analytic image-frame extension b_l on the initial surface with

    a17 q^17 P_im^-1 b_l(y0)=v_l.

This is an h-independent finite-dimensional choice at the center, followed by a fixed analytic extension. It is not a frequency-dependent inversion of the actual point-value map. For complex lambda solve

    A_h a_l=0,
    partial_s^k a_l|0=0 (k=0,...,32),
    partial_s^33 a_l|0=exp(lambda t)b_l,
    H_l(lambda,h)=h M_h a_l.                              (1)

The polynomial right multiplier and every native coefficient are retained. B446 supplies noncharacteristic A_h for all h in a sufficiently small positive interval. Its coefficients are analytic in h there and in the local coordinates. Frequency is absent from the PDE coefficients in (1).

**Uniform linear CK lemma.** On any compact h interval inside (0,h0), take a common complex coordinate polydisc where the coefficients and the inverse highest normal coefficient are bounded and analytic. Choose a smaller input polydisc. Reduction of the order34 equation to a first-order system introduces finitely many tangential derivatives of the data, at most33. Subtracting the reduced initial data adds at most one further tangential derivative to the forcing. Cauchy estimates on one further smaller input polydisc bound all these finitely many derivatives by a constant times the original analytic supremum norm.

Normalize that norm to at most1. Subtract the resulting prescribed initial jet polynomial. The zero-data equation has the same linear coefficient matrices and a uniformly bounded analytic forcing on the smaller input polydisc. The linear CK coefficient-majorant recursion therefore gives one output polydisc and one output bound for this entire normalized data ball. Both depend on coefficient bounds, the fixed input radii and finite system size, not on which normalized datum was used. Linearity rescales the solution and its bound without changing this output polydisc. A further fixed shrink controls the finite derivatives used in M_h and in the weak metric density.

LITERATURE: this application uses the first-order majorant construction and higher-order reduction in Gantumur, [Theorems14 and16](https://www.math.mcgill.ca/gantumur/math580f14/analytic.pdf), pp6–9. Their proof bounds the convergence neighborhood using coefficient/forcing bounds and input analyticity radius. Normalization above makes these bounds uniform; separate existence of germs would not suffice.

For exp(lambda t)b_l the input norm is bounded by C exp(a|lambda|). Its finite data derivatives have an additional fixed polynomial factor in |lambda|, absorbed into a larger exponential. Thus on the fixed smaller output polydisc, locally uniformly in h,

    ||H_l(lambda,h)||_C1 <= A exp(B|lambda|),              (2)

with constants depending on the h interval and chosen radii, not lambda. This is a forward bound only. Analytic dependence on h and lambda follows by the same normally convergent majorant series on compact parameter sets; uniqueness identifies overlapping local parameter realizations. Character preservation follows from base translations and analytic uniqueness, as in B446. Negative imaginary frequencies are complex conjugates.

Cover (0,h0) by compact subintervals. Locally uniform output radii admit a positive continuous minorant rho(h). Shrink it once to fit the fixed ordinary ball shape and all derivatives used above. It may tend to zero as h tends to zero. For each fixed h all frequencies share a neighborhood containing every V_R with R<rho(h). There is no claim of a uniform positive radius down to h=0.

## 3. The analytic determinant on a connected parameter region

Define

    U={(h,omega,R): 0<h<h0, omega>0, 0<R<rho(h)}.

This is a nonempty connected open subset of R3. Use the same center and ordinary coordinate unit ball B in the ten-dimensional fibre: V_R=y0+R B. For j>=1 let Q_j(h,omega,R) be the ten-by-ten original integrated metric-response matrix of H_l(i j omega,h), normalized by the coordinate volume of V_R. This common nonzero normalization does not affect rank.

For R>0 substitute y=y0+R z in the integral. The analytic fields and native density are evaluated on a compact fixed z ball inside their common complex neighborhood. Differentiation and locally uniform power-series integration show Q_j is real-analytic in (h,omega,R). Ordinary integration and all boundary-sensitive density terms are retained; no fibre integration by parts occurs. Variable domains of existence have not been identified with variable integration limits without this substitution.

For each j, det Q_j is not identically zero on U. Indeed B454 supplies a generic nonzero imaginary frequency i nu, then sufficiently small h, then arbitrarily small enough R for the same fixed ten-column family. Set omega=nu/j, choosing nu>0 by conjugation if necessary, and shrink R below rho(h). This gives one nonzero point of det Q_j in U. Equivalently the degree22 coefficient has nonzero factor j^22 after lambda=i j omega; a nonzero polynomial has only finitely many roots.

Let f_j=|det Q_j|², a real-analytic function. A nonzero real-analytic function on a connected open set cannot vanish on an open subset: analytic continuation would make it identically zero. Therefore {f_j!=0} is open dense in U. The Baire property of open subsets of Euclidean space makes

    U_good=intersection_(j>=1) {f_j!=0}                  (3)

a dense residual, hence nonempty, set. Choose one triple in U_good. Reality supplies invertibility at negative j too. Countability is essential. This proves simultaneous rank; it gives no algorithmically specified triple, lower singular-value bound or robustness to arbitrary parameter perturbations. The set need not be open.

## 4. What this buys, and the remaining obstruction to using it

At one triple from (3), any **finite** zero-mean Fourier residual b(t)=sum b_j exp(i j omega t) has the homogeneous correction

    w=sum_j H(i j omega,h) [Vol(V_R) Q_j]^-1 b_j.                   (4)

Here b is the raw original integrated residual, while Q_j was normalized by coordinate volume. The displayed volume factor is necessary. The correction solves L_h w=0 and has the prescribed original integrated metric response. For cancellation use -w. All terms are actual native solutions on the same neighborhood and the same V_R. Real data use conjugate coefficients. This is an algebraic right inverse on finite Fourier sums; no extension by completion is asserted.

Nonzero determinants, even with a forward upper bound, do not bound their inverses. For example Q_j=diag(exp(-j²),1,...,1) is invertible with norm<=1, while Q_j^-1 applied to coefficients exp(-j) in its first coordinate produces exp(j²-j), which does not even decay. This abstract countercontrol is not a native small-divisor finding. It explains precisely why (3) cannot establish analytic or Sobolev solvability.

Zero frequency remains outside (4): its mixed metric response vanishes. [B452 §3](d2-higher-compatibility-2026-12-21.md) separately proves finite-order zero-channel cancellation only in the constant-eta, fixed-regulator, character-preserving family.

There is another distinct seam: repeated applications of the **forced** B446 germ solver may consume analytic neighborhoods. Homogeneous common-domain control does not by itself put all nonlinear forced coefficients on V_R. To claim an all-order formal coupled solution there, one must provide a common-domain forced recursion or a uniform nonlinear auxiliary CK solution map on small analytic Cauchy data, then prove consistency of its coefficients and the correction estimates. To claim an actual coupled solution, convergence is additionally required. None is silently supplied by Baire or by the homogeneous linear lemma.

**Next:** obtain quantitative bounds on the original Q_j inverse and a compatible forced/nonlinear analytic map, or prove an actual nonlinear existence theorem avoiding that inverse. This is now a fixed-domain question rather than a new domain choice at each harmonic. No new top-level U01 obligation is added; these are the remaining content of L1/L2.

## 5. Verification and postflight

[Probe](../../tests/program-focus/d2_common_harmonics_probe.py) and [certificate](../../lab/process/d2-common-harmonics-certificates.json) retain the exact B454 determinant, check harmonic rescaling, fixed-ball integration, real conjugation, finite right-inverse algebra and countercontrols for vanishing domains, uncountable avoidance and unbounded inverses. They do not computationally certify Baire category or infinite-dimensional CK; those are the written argument and [independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-common-harmonics-review.md). No Lean or numerical parameter certificate is claimed.

Counter456->457, LB297->298; both bets13/24 unchanged. Eight full U01 obligations remain; U03 deferred; E1 unspent/not ready. No scientific matrix movement. B457 returns to the forced/nonlinear common-domain and inverse-estimate obligation, not another homogeneous rank count.
