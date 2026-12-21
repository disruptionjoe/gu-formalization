---
title: Native homogeneous corrections give nonconstant cubic-compatible connection families
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 6b298227a28d5f26a81bd525c3e3709e9acbadbd
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Establish actual nonconstant connection families satisfying all ten integrated metric rows through cubic order.
actual_delta: ESTABLISHED sufficient-family cubic metric compatibility; exact nonlinear coupled realization UNDETERMINED.
class_covered: Native D2 zero-matter sufficiently-small-h branch, constant basic eta, suitable single nonzero imaginary clock frequency and conjugate, fibre-only analytic Cauchy surface and one fixed ordinary local fibre regulator.
premises:
- explorations/conditional-build/d2-clock-feedback-2026-12-21.md
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
- explorations/conditional-build/d2-metric-quadratic-2026-12-21.md
- explorations/conditional-build/d2-quadratic-amplitudes-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native conditional action and finite-order coupled compatibility, not SOURCE or a physical solution domain.
kill_condition: No full U01 or physical-domain exclusion; sufficient-family existence only.
---

# The metric equations can also be satisfied through cubic order

**ESTABLISHED:** for a suitable nonzero temporal frequency and fixed sufficiently small positive h, there are nonconstant real analytic families on one ordinary fixed local regulator such that

    E_T(T(tau),eta)=0 exactly,
    E_g(T(tau),eta)=O(tau^4).                              (1)

All ten original fibre-integrated metric components vanish through cubic order. The proof uses native homogeneous connection corrections and circle-equivariant topology. It retains the full lower terms and the original weak metric equation.

**UNDETERMINED:** exact nonlinear metric stationarity, all-order constraint preservation, a guaranteed interacting member, the distinct-clock spacelike response, a physical boundary/state domain, U03 and E1. This result selects some amplitudes jointly; it does not show that every B449 quadratic-compatible amplitude extends. Eight full U01 obligations remain open.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 unused control. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: sufficient one-clock cubic coupled compatibility
carrier: full native real primary-minus connection fields with basic metric held eta LAYER=ambient CHIRALITY=N/A
pairing: original real D2 weak metric variation integrated over fixed compact fibre region ON=basic-metric-tests
real_structure: complexified real coefficient equations with conjugate mode completion
grading: perturbation degree and auxiliary circle character, not physical quantum charges
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: nonconstant actual connection families with finite-order coupled metric compatibility MAP-TYPE=kernel
```

program_target: LB-CLASS; tier: T2; expected_delta: cubic compatibility; actual_delta: ESTABLISHED at the sufficient-family scope.

## 1. Registered question and reuse

[Preregistration](../../lab/process/d2-cubic-compatibility-preregistration-2026-12-21.json) was published at `27d0bea13` before the new exact tests. Forecast E/R/U=.65/.02/.33, readiness-informed after specialist assessment and a primary theorem check; one attempt. Outcome ESTABLISHED, Brier .2318.

[B449](d2-quadratic-amplitudes-2026-12-21.md) used ten holomorphic quadrics on at least23 complex amplitudes. At cubic order the fundamental harmonic contains a*a*conjugate(a); the same holomorphic height argument does not apply. The new ingredient is the existing [B438](d2-clock-feedback-2026-12-21.md) six-channel homogeneous metric response at each of two output frequencies. Quotienting by those images leaves few enough equivariant constraints for a topological zero theorem. No new action, regulator shape, or physical norm is introduced.

The reuse check covered B437/B438/B440/B446/B448/B449 and their cubic continuations. No previous native cubic family or this equivariant application was found in that targeted set; no corpus-wide novelty claim. The proposed larger auxiliary-jet tangent family is not needed or claimed here. The distinct-clock problem remains open; this is not its replacement by fiat.

## 2. Exact cubic source and correction normalization

Use B448's original weak metric source S2[v;a_test], which is the quadratic coefficient, and define its **full polarization**

    B2(v,w;a_test)=S2[v+w;a_test]-S2[v;a_test]-S2[w;a_test].

Thus B2(v,v)=2 S2[v]. The native connection source similarly has full polarization B_N(v,w)=N(v+w,v+w)-N(v,v)-N(w,w). Put

    T=Tstar+tau v+tau^2 w+tau^3 z+O(tau^4).

At fixed eta the exact connection equation is quadratic, hence

    Lv=0,
    Lw=-N(v,v),
    Lz=-B_N(v,w).                                         (2)

The cubic coefficient of the original weak metric equation is

    H_gT[z;a_test]+B2(v,w;a_test)+S3[v;a_test],
    S3[v;a_test]=(2/3) integral tr(Theta_a v v v).           (3)

Here Theta_a is the actual metric variation of the insertion. It is not an adjustable coefficient. Formula(3) follows by independent ordered expansion of the primitive action: its only degree-three dependence on T is (2/3)tr(Theta T^3). Reference-connection and Hodge-mass variations are at most quadratic in T, so their cubic contributions occur inside B2(v,w) and H_gT z. The mass cross term is kappa/2 tr(v S_a w+w S_a v). No commutation, cyclic cancellation or fibre integration by parts is used. The direct cubic term has at most one base derivative on the metric test; B2 has at most two and the linear Hessian retains its original order. Equation(3) is a coefficient, not a third derivative without its factorial.

Let R be B446's actual character-preserving linear right solution with zero auxiliary jets. For a chosen v define

    w=-R N(v,v),    z_f=-R B_N(v,w).                       (4)

These are Taylor coefficients of the joint actual analytic connection family, not independent formal solutions. The cubic residual before homogeneous repair is b3=H_gT z_f+B2(v,w)+S3[v].

## 3. Both native six-column images on the same domain

Use the fixed clock of B437 and the rational initial point ydagger of B438, with rho=1. B438 proves that the small-h limit of the full pointwise spatial six-by-six metric-response density has determinant D0(lambda), a polynomial of degree18 with nonzero leading coefficient. Its derivation complexifies: all coefficients are real-type; for each fixed complex lambda the same finite-dimensional analytic reconstruction and small-h estimates hold. This also agrees with B440's entire dependence on lambda. Nothing here extrapolates a numerical real-frequency rank to an arbitrary complex frequency.

Choose real omega!=0 such that

    D0(i omega)!=0,    D0(3 i omega)!=0.                   (5)

Only finitely many omega are excluded, because neither substituted polynomial is identically zero. Fix this omega, then choose h sufficiently small for both pointwise rank-six matrices to remain nonsingular. No numerical omega, h threshold or held h=1/12 certificate is asserted.

Include B437's33 complex homogeneous tangents at k=omega dt, the six B438 homogeneous responses at k, the six at3k, and all conjugates in one B446 nonlinear analytic construction: at most90 real passive parameters. Use one fibre-only nonnull analytic Cauchy surface and zero auxiliary jets. These finite families have a common germ; B446 gives a common geometric and parameter neighborhood for their actual nonlinear connection family. The six-column fields are evolved in their full tensor-equivariant carrier, not their seed span alone.

Only now choose an ordinary sufficiently small coordinate ball V about ydagger inside that common domain. B438's normalized integral limit preserves the two pointwise rank-six spatial minors simultaneously. Thus the two fixed integrated maps

    Q1:C6->C10,    Q3:C6->C10                             (6)

both have rank6 on exactly this V. Their fields solve the full homogeneous connection equation. All weak fibre-face content remains retained. There is no requirement for one V to work uniformly as h tends to zero.

On this same V impose the original first-order metric map on the33-mode family:

    K=ker Q33(k,V),    d=dim_C K>=23.                      (7)

This order prevents shrinking V after imposing a different regulator's metric constraints. Select fixed complex quotient maps pi_j:C10->C4 with ker pi_j=im Qj, and fixed left inverses Lj of Qj, j=1,3. These are algebraic proof choices at the fixed frequency/domain, not physical data or positive norms.

## 4. The three remaining harmonic conditions

For a in K, write the real first variation as

    v_a=e^(ik.x)U a+e^(-ik.x)conjugate(U a).

The B449 character-preserving right solver gives w with harmonics2k,0,-2k. Its quadratic metric residual has +2k coefficient b2(a), holomorphic quadratic; its zero coefficient vanishes by B448, including the actual forced correction. The negative coefficient is its conjugate.

At cubic order (3) and (4) have only3k,k,-k,-3k. Write their positive coefficients b31(a), b33(a). They are real polynomial maps of degree3 in a and conjugate(a). The fundamental b31 has bidegree(2,1); b33 has bidegree(3,0). Their precise values are not needed for the topological existence argument. Under phase rotation a->exp(i theta)a,

    b2 -> exp(2i theta)b2,
    b31 -> exp(i theta)b31,
    b33 -> exp(3i theta)b33.                              (8)

The Taylor coefficient maps are finite polynomials defined on all of K, even though the actual nonlinear family is only defined near zero. Their evaluation on an auxiliary unit sphere is legitimate; a selected zero is scaled into the analytic neighborhood afterward.

These are finite polynomial identities from character multiplication, not a requirement for a globally translation-invariant physical domain. The local CK uniqueness argument gives the same identities for its Taylor coefficients. No quantum meaning is assigned to the circle.

Cubic homogeneous corrections can cancel the im Q1 and im Q3 parts independently. The remaining conditions are exactly the sufficient system

    F(a)=(b2(a), pi1 b31(a), pi3 b33(a))=0.                (9)

F is continuous and S1-equivariant from K (weight1) to

    W=C_weight2^10 direct-sum C_weight1^4 direct-sum C_weight3^4.

The target has complex dimension18. No holomorphic claim is made for its weight-one block. No dimensional count alone proves a zero of arbitrary real quadratic/cubic equations: the nonzero circle weights are essential.

## 5. Why a nonzero simultaneous solution must exist

LITERATURE: Komiya, [Equivariant Maps between Representation Spheres of a Torus](https://ems.press/journals/prims/articles/3908), 1998, Proposition1.2 ([primary text](https://ems.press/content/serial-article-files/40691)), supplies a necessary representation-ring divisibility condition for an equivariant map between unit spheres. If F had no zero on the unit sphere of K, normalize F using auxiliary invariant Euclidean norms to get such a sphere map. The proposition would require

    (1-q)^d divides (1-q^2)^10 (1-q)^4 (1-q^3)^4
    in Z[q,q^-1].                                        (10)

The right side has exact vanishing order18 at q=1; its remaining factor there is2^10 3^4, nonzero. The left side has order d>=23. Laurent localization cannot alter this order because q is a unit at1. Thus(10) is impossible. F has a nonzero zero on that sphere.

The norms only normalize a finite coefficient map for this proof. They are not a selected state form. The argument also works if a quotient has smaller dimension. A zero-weight residual would invalidate it; there is none in(9) because the quadratic zero channel already cancels and cubic frequencies are odd. Ordinary antipodal Borsuk-Ulam alone would not treat the even weight-two block.

The selected zero locus need not be complex algebraic, smooth or linear. No complex-dimension lower bound from B449 is assigned to this mixed locus. Existence is all that is used. Each equation is separately homogeneous under positive real scaling, so a can be scaled arbitrarily small while preserving(9).

## 6. Restore corrections inside an actual connection family

At a chosen zero set

    c1=-L1 b31(a),    c3=-L3 b33(a).                       (11)

Since pi_j b3j=0, Qj cj=-b3j. Use the corresponding homogeneous fields and their conjugates as a cubic tangent input. In the90-real-parameter actual B446 family set its independent inputs to

    A=tau a,    B=tau^3 c1,    C=tau^3 c3.                (12)

The auxiliary nonlinear correction begins at quadratic degree in these inputs. Consequently B,C do not affect w or any quadratic metric coefficient. At cubic order they add precisely the homogeneous fields in(11) to z_f. Terms coupling A with B or C start at degree4 in tau. Therefore(2) holds as part of an exact analytic connection family, and all coefficients of the metric equation through degree3 vanish. This proves(1), uniformly on smaller compact subpatches. The original weak regulator remains V.

Under a positive real scaling a->r a, w scales as r² and c1,c3 as r³. This, together with sufficiently small tau, keeps(12) inside the common parameter neighborhood. The nonzero first variation is real and base-dependent by B437's injectivity and independence of the two nonzero conjugate characters. Hence sufficiently small nonzero family members are nonconstant. This says nothing about nonzero metric curvature, since eta stays fixed.

Neither the topology nor the homogeneous repair proves N(v,v)!=0 for the selected a. No explicit amplitudes or native moment entries have been computed. The theorem is existential for a suitable frequency, sufficiently small h and an ordinary local regulator; it is not arbitrary-frequency, arbitrary-domain or all-tangent compatibility.

## 7. Verification and continuation

The [probe](../../tests/program-focus/d2_cubic_compatibility_probe.py) and [certificate](../../lab/process/d2-cubic-compatibility-certificates.json) pass38 grouped exact controls: independent ordered cubic extraction, factorial/polarization conventions, harmonic and conjugate weights, nonholomorphic and zero-weight countercontrols, quotient repair, Euler-polynomial obstruction and parameter embedding. The scalar algebra controls are not native moment evaluations; the native rank/common-domain proof is section3. Komiya's theorem is cited, not formalized by these controls. See [independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-cubic-compatibility-review.md).

This closes a cubic sufficient-family subgate of L1/L2. Full coupled solutions, preservation and domain control remain unproved; eight full U01 obligations remain, with no top-level addition or closure. E1 remains unspent and not justified by this result. U03 remains deferred. The next ordinary scientific discriminator is whether higher-order compatibility has an actual continuing correction mechanism or a nonzero obstruction; finite-order existence alone cannot certify convergence. LC451 takes precedence next. Counter450 to451, LB293 to294, bets unchanged.
