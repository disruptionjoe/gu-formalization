---
title: One nonlinear auxiliary map realizes consistent coupled jets on a fixed domain
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: c8e152675fddf787ecc9a474fe4be6fc8c7934f5
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Resolve forced-correction domain shrinkage and test consistent all-order compatibility.
actual_delta: ESTABLISHED one common-domain formal coupled solution with nonzero first variation and actual connection realizations of every finite truncation; coupled convergence UNDETERMINED.
class_covered: Native D2 zero-matter constant-eta sufficiently-small-positive-h branch, one clock, analytic auxiliary jet33 data and one ordinary local fibre regulator.
premises:
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
- explorations/conditional-build/d2-common-harmonics-2026-12-21.md
- explorations/conditional-build/d2-image-values-2026-12-21.md
- explorations/conditional-build/d2-temporal-response-2026-12-21.md
- explorations/conditional-build/d2-higher-compatibility-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native reconstructed zero-matter local class; no physical boundary/state or SOURCE identification.
kill_condition: Divergence of this auxiliary parameterization would not prove physical nonexistence.
---

# Every finite coupled order can use the same domain and the same coefficients

**ESTABLISHED:** on one fixed native small-h system, clock frequency and ordinary fibre regulator, there is a nonconstant formal coupled solution whose coefficients are analytic on a common neighborhood. Its coefficients are consistent across all orders. For every finite r, one actual nonlinear connection solution family on that same neighborhood has those first r coefficients and original integrated metric residual O(tau^(r+1)).

**UNDETERMINED:** convergence of the formal series to an actual coupled solution, quantitative inverse bounds, full L1/L2, physical boundary admission and exterior readiness. The permitted amplitude radius of the actual truncation families may shrink with r. This is not an exact nonlinear metric-stationary family or a result at h=1/12. Eight full U01 obligations remain; U03 deferred and E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: common-domain formal coupled compatibility and actual connection approximants
carrier: native real primary-minus connection fields, zero matter, constant basic eta LAYER=ambient CHIRALITY=N/A
pairing: original integrated weak metric variation ON=basic-metric-tests
real_structure: holomorphic complexification with real conjugate completion
grading: auxiliary Cauchy jets, amplitude order and temporal harmonic, not physical gauge modes
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: analytic boundary-data map and coupled formal residual MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: uniform nonlinear domain; actual_delta: ESTABLISHED formal compatibility on one domain, convergence open.

## 1. Reuse and registered target

[B446](d2-right-multiplier-2026-12-21.md) gives actual nonlinear connection germs. [B456](d2-common-harmonics-2026-12-21.md) supplies one parameter triple with invertible homogeneous response at every nonzero integer harmonic, but explicitly leaves forced-domain shrinkage open. [B452](d2-higher-compatibility-2026-12-21.md) supplies the restricted zero-output cancellation. Reapplying a germ theorem at each order does not prove a common domain. The new construction takes every coefficient from one nonlinear analytic map instead.

[Preregistration](../../lab/process/d2-nonlinear-domain-preregistration-2026-12-21.json) published at `8092af690`: E/R/U=.75/.01/.24, readiness-informed, one attempt, cap60 grouped controls. Fixed B454 correction data and eleven independent B453 image data; no new action or regulator shape. Outcome ESTABLISHED, Brier .1202. Targeted reuse found no prior uniform nonlinear-data map or consistent all-order result on these owners; no exhaustive novelty claim.

## 2. Uniform nonlinear map on an analytic-data ball

Retain the full operators L_h, M_h and A_h=L_h M_h, including all geometric and lower terms. The native fixed-metric connection equation is

    E_T(Tstar+w)=L_h w+N(w,w),

with algebraic quadratic N. Solve the auxiliary equation

    A_h a+N(M_h a,M_h a)=0,
    partial_s^k a|0=0 (k=0,...,32),
    partial_s^33 a|0=b.                                  (1)

This uses unscaled b; the factor h in the B454 normalized homogeneous columns will be retained below. At zero data, the derivative with respect to the highest pure normal jet partial_s^34 a is the invertible A34,h from B446. The finite-dimensional analytic implicit-function theorem solves for that highest jet on a small coordinate/jet neighborhood, uniformly for h in a compact subinterval of (0,h0).

Let B be the closed subspace of bounded holomorphic E-valued functions b on a fixed complex initial polydisc that are invariant under translations in the other three basic spatial coordinates, with supremum norm. This is the declared one-clock sector; the fixed coefficients and uniqueness preserve that invariance. Complexification uses the real coefficient equations, not an added conjugate-dependent interaction. Choose nested smaller polydiscs once. Cauchy estimates control all finitely many tangential derivatives of b entering the initial jet and the reduced forcing. On a sufficiently small ball ||b||_B<epsilon, these jets stay uniformly inside the implicit-function neighborhood. All coefficient and forcing majorants of the nonlinear solved CK equation are then bounded by one analytic majorant, with constants independent of the particular b in that ball.

The nonlinear CK majorant construction gives one output neighborhood and a uniform solution bound for all those data. Reserve another fixed shrink to control M_h a and the finite derivatives in the original weak metric density. This is the quantitative application of the standard nonlinear CK proof already used in B446; the hypotheses are analyticity on a fixed coordinate/jet neighborhood, a uniform highest-jet inverse, bounded normalized initial derivatives and a fixed small data ball. Separate parameter-dependent germ existence would be insufficient.

For every finite-dimensional complex affine family of data inside the ball, the same majorant gives jointly analytic solutions. Local uniform bounds hold in the output supremum norm. Expanding on finite-dimensional slices and applying Cauchy estimates gives compatible bounded homogeneous Taylor polynomials; polarization identifies their bounded multilinear coefficients. Their geometric bound on smaller data balls makes the series converge in the output Banach norm. Thus the map is Banach-holomorphic, not merely pointwise differentiable.

Define

    S_h(b)=Tstar+M_h a(b).                               (2)

It is a holomorphic map on the small B ball, has S_h(0)=Tstar and satisfies E_T(S_h(b))=0 exactly on the fixed output neighborhood. Its derivative at zero is the linear auxiliary solution map with the same jet33 data. No auxiliary inverse or uniqueness among all connection solutions is claimed. Reality follows by uniqueness and conjugation.

The original raw integrated metric residual

    G_h,R(b)=E_g(S_h(b))                                 (3)

is also holomorphic into an analytic basic-time function space on a smaller fixed bounded complex time neighborhood: differentiation is bounded between the reserved nested polydiscs, the primitive products are polynomial/analytic there, and integration is over fixed compact V_R. The restriction to a smaller bounded complex time neighborhood is fixed once, not once per order; no global real-time strip is claimed. No fibre integration by parts or boundary-face cancellation is introduced.

## 3. One parameter triple and a nonzero first tangent

The locally uniform nonlinear output radii admit a positive continuous radius minorant rho_N(h), possibly tending to zero as h->0. Intersect it with B456's homogeneous radius **before** choosing parameters. The connected wedge remains

    0<h<h0,  omega>0,  0<R<rho_N(h).

Every B454 response determinant remains nontrivial on this smaller wedge: at each fixed generic frequency its small-h point limit is nonzero, and the integrated determinant stays nonzero for arbitrarily small positive R. Thus the B456 countable analytic-avoidance argument still supplies a dense residual set with invertible Q_j at every nonzero harmonic.

For a nonzero initial tangent, take eleven fixed data extensions from an independent B453 normal-image frame, using the same rho-normal initial surface and center as the B454/B456 correction bank. They are therefore realized by the derivative of this single S map. Their h-normalized projected point values have independent limits at fixed frequency as h->0. Fix eleven dual evaluation rows detecting that independence. The determinant of this eleven-column minor is analytic in (h,omega), nontrivial for sufficiently small h, and hence adds one more open dense condition in the same wedge. This is an existence use of the owned image-frame theorem, not a numerical evaluation of a new eleven-column bank.

Choose one triple satisfying that condition and all response determinants, then hold it fixed. Its eleven actual complex homogeneous fields are linearly independent. Their raw integrated metric map has ten rows, so it has a nonzero kernel vector. The corresponding boundary direction at frequency i omega, together with its conjugate, is a real direction b1 with

    D G(0)b1=0,    D S(0)b1 !=0.                         (4)

The derivative is base-dependent: distinct nonzero conjugate characters cannot cancel identically unless the complex field vanishes. Neither a physical mode count nor nonzero self-interaction is inferred. The regulator and geometry are chosen before the kernel vector; there is no subsequent change of V to fit that vector.

## 4. The boundary lift of the response, with both normalization factors

B454/B456 use

    H_l(i j omega,h)=h M_h a_l,

where a_l has jet33=exp(i j omega t)b_l. Therefore

    DS(0)[h exp(i j omega t)b_l]=H_l(i j omega,h).

Q_j is the response of these H_l divided by coordinate volume v_R=Vol(V_R). For a raw ten-component residual r_j, its cancelling **boundary datum** is

    C_j(r_j)=-h exp(i j omega t)
               sum_l b_l [v_R Q_j]^-1_lm r_j,m.         (5)

Then DG(0) C_j(r_j)=-exp(i j omega t)r_j. Dropping h changes the field normalization; dropping v_R changes the raw integrated residual. Both are checked explicitly. The datum has finite B norm for each fixed j, but no uniform bound in j has been established.

## 5. One consistent formal correction, rather than unrelated truncations

Set b(tau)=sum_(n>=1) tau^n b_n, initially with b1 from(4). Suppose b1,...,b_(n-1) have already been fixed and the residual vanishes below order n. Expand the single holomorphic map G at the polynomial input sum_(m<n) tau^m b_m. Denote its order-n residual by r_n(t).

Translation covariance and uniqueness imply finite character support at each coefficient. Inductively every b_n has harmonics |j|<=n with j congruent to n modulo2; products add their labels and amplitude degrees. B452's constant-eta, fixed-regulator argument annihilates the zero-character metric coefficient, including forced corrections already present in S. Thus r_n has only finitely many nonzero harmonics. Write it as sum_j exp(i j omega t)r_nj, and define

    b_n=sum_(j!=0) C_j(r_nj).                            (6)

Reality is imposed by conjugate pairs. Adding tau^n b_n changes the nth residual only by DG(0)b_n. Every nonlinear cross term involving b_n has order at least n+1 because the remaining input starts at order1. Hence the nth coefficient vanishes, with earlier coefficients unchanged. This induction works for every n; no dimension-count ceiling remains in this chosen formal class.

Each b_n is defined once and permanently. Formal composition with S gives one sequence T_n of analytic fields on the common output neighborhood satisfying both native equations coefficient by coefficient, with nonzero first variation. Each coefficient is a finite sum of bounded multilinear Taylor coefficients of the same map, so no repeated forced solve consumes a new spatial neighborhood.

For each finite r, the polynomial `b^[r](tau)=sum_(n=1)^r tau^n b_n` lies in the fixed epsilon-ball for sufficiently small |tau|. Therefore

    T^[r](tau)=S(b^[r](tau)),
    E_T(T^[r])=0 exactly,
    E_g(T^[r])=O(tau^(r+1))                              (7)

on the same domain and V_R. The first r Taylor coefficients agree with the single formal sequence. Constants and allowed tau radius may depend on r. No common nonzero amplitude interval for all r is asserted. This distinguishes actual connection approximants from an actual coupled solution.

## 6. The precise convergence gap

A sufficient condition for this construction to give an actual coupled family is

    limsup_(n->infinity) ||b_n||_B^(1/n) < infinity.       (8)

Then the boundary series converges in B for small tau and remains in its epsilon-ball; S and G may be composed with it. Every Taylor coefficient of G vanishes, so analyticity makes G identically zero near tau=0. The connection equation already vanishes by(2). This would be an actual local coupled family in the declared zero-matter class.

Condition(8) is equivalent to positive convergence radius of the **chosen boundary series**, not proved necessary for convergence or existence of connection fields. M_h can lose auxiliary information, and no bounded inverse recovering b from S(b) has been shown. Failure of this parameterization would not be a native no-go.

The owned bounds do not prove(8). S is analytic on its input ball, but the recursive corrections contain [v_R Q_j]^-1. B456 gives invertibility and a forward exponential bound, not lower singular-value estimates. At order n, labels can reach j=n; those inverse norms can defeat an exponential amplitude-coefficient bound. Nor can an arbitrary huge inverse be hidden by choosing a convenient Fourier algebra norm: any finite symmetric submultiplicative weight obeys w(j)<=w(1)^j for j>=1. Superexponential inverse growth would require a separate analytic-scale argument, not a same-space Banach-algebra claim. This is a countercontrol about inference, not a finding that the native inverse actually grows that fast.

**Next decisive test:** obtain lower bounds for the native integrated response determinants/singular values and combine them with this fixed nonlinear map in an actual convergence estimate, or use another existence mechanism. Repeating formal order cancellation will not settle it. L1/L2, E1 readiness and the U03 comparison remain at their prior full scopes.

## 7. Verification and postflight

[Probe](../../tests/program-focus/d2_nonlinear_domain_probe.py) and [certificate](../../lab/process/d2-nonlinear-domain-certificates.json) check ordered nonlinear Taylor composition, triangular repair, frozen coefficient consistency, both response normalizations, harmonic support and convergence countercontrols. They are finite exact controls, not native moment evaluations or a proof-assistant formalization of nonlinear CK. The analytic-data and common-domain bridge is the argument above and [independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-nonlinear-domain-review.md).

Counter457->458, LB298->299; both bets13/24 unchanged. Eight full U01 obligations remain, zero top-level additions or closures. U03 deferred; E1 unspent/not ready. B458 takes the quantitative convergence question; LC459 remains due afterward. No scientific matrix movement.
