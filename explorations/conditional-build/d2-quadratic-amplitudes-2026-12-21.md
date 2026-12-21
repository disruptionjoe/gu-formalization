---
title: Nonzero real one-frequency families satisfy the coupled metric rows through second order
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: ba7e2ceb6c95e2abb11e47fc5b6d2d96e4a9e9a7
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Establish a nonconstant sufficient family of actual connection solutions with all ten metric rows vanishing through second order.
actual_delta: ESTABLISHED one-frequency second-order coupled compatibility; exact nonlinear metric realization UNDETERMINED.
class_covered: Native D2 real zero-matter small-h branch, constant basic metric, one nonzero timelike base frequency and its conjugate, fibre-only analytic Cauchy surface and one fixed ordinary compact local regulator.
premises:
- explorations/conditional-build/d2-clock-compatibility-2026-12-21.md
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
- explorations/conditional-build/d2-metric-quadratic-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native conditional action and regulated finite-order compatibility; no SOURCE or physical-domain identification.
kill_condition: No full U01 or state-domain exclusion; this is a sufficient family, not all amplitudes or the two-clock problem.
---

# All ten quadratic metric conditions can be met in a nonconstant family

**ESTABLISHED:** for fixed permitted small nonzero h and a nonzero clock frequency, there exist nonconstant real analytic connection solution families T(tau) on one fixed local product regulator such that

    E_T(T(tau),eta)=0 exactly,
    E_g(T(tau),eta)=O(tau^3).                               (1)

Thus every integrated metric component vanishes through second order. The first variation is nonzero and base-dependent. The sufficient amplitude set is an algebraic cone of complex dimension at least13 inside the first-order-compatible amplitude space; it is not asserted to be a linear or smooth family.

**UNDETERMINED:** exact nonlinear metric stationarity, higher-order preservation, guaranteed nonzero self-interaction of the selected amplitudes, the distinct-clock spacelike interaction of B442, physical boundary/state admission, U03 and E1. Equation(1) is not an exact coupled nonlinear solution theorem. Eight full U01 obligations remain open.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 unused control. No scientific matrix-cell/intersection, SOURCE, grade, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: sufficient one-frequency quadratic metric compatibility
carrier: real primary-minus connection fields with basic metric held eta LAYER=ambient CHIRALITY=N/A
pairing: original real D2 weak metric variation and compact fibre integration ON=basic-metric-tests
real_structure: complexification of real coefficient equations followed by conjugate mode completion
grading: base characters and perturbation order, not physical particle labels
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: nonconstant second-order coupled-compatible connection families MAP-TYPE=kernel
```

program_target: LB-CLASS; tier: T2; expected_delta: sufficient-family second-order compatibility; actual_delta: ESTABLISHED at that scope.

## 1. Selection and preregistered ceiling

[B448](d2-metric-quadratic-2026-12-21.md) supplies the exact quadratic weak metric source, common-domain ordering and actual zero-output cancellation. Its nonzero two-clock response remains unevaluated. Instead of inferring ten-row surjectivity from six columns, this run asks whether some nonzero amplitudes satisfy all ten quadratic equations. The single-frequency restriction makes that a holomorphic algebraic question. It is a separate sufficient-family theorem, not a reclassification of B448 or a solution of B442's mixed spacelike output.

[Preregistration](../../lab/process/d2-quadratic-amplitudes-preregistration-2026-12-21.json) published at `8fe3d9e14` fixed this route and ceiling before exact tests. Forecast E/R/U=.80/.03/.17, readiness-informed. Outcome ESTABLISHED, Brier .0698. No native quadratic coefficients or numerical amplitudes are claimed. A targeted reuse check found no earlier height-theorem argument on these native amplitude maps; no corpus-wide novelty claim.

## 2. Fix the actual domain before selecting amplitudes

Take one [B437](d2-clock-compatibility-2026-12-21.md) actual33-complex-dimensional homogeneous connection family at lambda=i omega, omega real and nonzero. Choose a nonzero timelike base covector k from its clock family. In the inherited base-independent trivialization write

    v_a(x,y)=exp(i k.x) U(y,k)a,       a in C33.            (2)

The full actual connection equation gives Lv_a=0; U is injective as a map to fields because its33 independent initial image coordinates are prescribed. No seed-span closure under lower terms is assumed.

Include conjugates and use at most66 real amplitude coordinates. Apply [B446](d2-right-multiplier-2026-12-21.md) jointly to these tangents, with a fibre-only analytic normal coordinate s(y) of nonnull conormal and zero auxiliary jets through order33. Its nonlinear analytic implicit-function/CK argument supplies a common geometric neighborhood and parameter neighborhood before any amplitude selection. Fix a smaller base patch and an ordinary compact fibre ball V inside that neighborhood. Keep V fixed for every variation and amplitude. This is B448's ordering argument with one mode family.

The original integrated first-order metric equation is

    E_g^(1)[v_a]=exp(i k.x) Q(k,V)a,
    Q(k,V): C33 -> Sym²(C4)*.                             (3)

All original weak fibre-face content is retained. Let K=ker Q. Then d=dim_C K>=23. Conjugate coefficients at -k obey the conjugate equation because the real primitive system is being complexified. No positive Hermitian pairing is imposed.

## 3. The forced right solver preserves each character

Let R denote B446's linear right solution construction: solve (LM)A=f with zero auxiliary Cauchy jets, then Rf=MA. Coefficients, normal surface and data are base-translation invariant. For analytic f=exp(i q.x)f_q(y), translation by a small real base vector b transforms its forcing by exp(i q.b). Linearity and analytic uniqueness imply

    A(x+b,y)=exp(i q.b)A(x,y),
    Rf(x,y)=exp(i q.x)R_q f_q(y).                          (4)

The identity is local on overlapping patches and hence an identity of germs; no global translation domain is needed. The solver is complex-linear after complexifying the real equations. Its particular choice is auxiliary, not a physical boundary law. Finite-dimensional quadratic forcing families fit one common smaller neighborhood; using the already joint nonlinear CK family also gives these coefficients by differentiation.

For the real tangent

    v=exp(i k.x)Ua+exp(-i k.x)conjugate(Ua),                (5)

the quadratic forcing has only outputs +2k,0,-2k. Its +2k coefficient is holomorphic homogeneous quadratic in a, the -2k coefficient is its conjugate, and conjugate-mixed terms occur only at0. This follows from ordered bilinearity and character multiplication; it does not assume scalar or commuting fields.

The real trace action is first complexified as a real polynomial differential system. Taking a literal real part after inserting complex amplitudes would obscure this decomposition and is not the operation used here. Equivalently complexify the real/imaginary amplitude parameters, treat a and its conjugate-label parameter independently, and impose the real slice only after selecting a.

## 4. Ten homogeneous quadrics, not a positive sum of squares

The quadratic connection coefficient of the actual family is w=-R N(v,v). Equation(4) gives a +2k coefficient holomorphic quadratic in a. Combining it with B448's exact source and integrating over fixed V gives

    b2(a)=S_{2,+2k}(a)+H_gT w_(+2k),
    b2: K -> C10.                                        (6)

Here S_{2,+2k}(a) means exactly the +2k coefficient of B448's quadratic source S2[v] with v given by(5). It is not the equal-argument full polarization, which would be twice that coefficient. Equivalently use the symmetric bilinear form defined as half polarization. The normalization of w=-R N(v,v) is unchanged.

Every component is a homogeneous degree-two polynomial in the finite coordinates of K. Its coefficients are actual convergent integrals of analytic native responses, though unevaluated. Compact V and the common analytic neighborhood justify taking parameter derivatives under the integral. No term depends on conjugate a in this output. There are at most ten equations, even if their coefficient forms are dependent or vanish identically.

The entire zero-output metric coefficient is zero by B448, including the base-independent actual forced correction. The -2k coefficient is the conjugate of b2. Consequently the full real metric equation through second order holds precisely for the sufficient choice

    a in K,    b2(a)=0.                                   (7)

Only this finite character class is being considered. For multiple unrelated frequencies, conjugate-mixed nonzero outputs need not be holomorphic in a single amplitude; the following argument cannot simply be reused.

## 5. Nonzero solutions and the actual real family

LITERATURE: the height bound in [Stacks Project Lemma10.60.12, tag0BBZ](https://stacks.math.columbia.edu/tag/0BBZ) says that a minimal prime over an ideal generated by r elements in a Noetherian ring has height at most r. Apply it to C[z1,...,zd] and the at most ten homogeneous quadrics in(6). Their ideal is proper because they vanish at the origin. Every component of their affine zero set has dimension at least d-10>=13. Homogeneity makes the set a cone, whose projectivization is nonempty and has dimension at least d-11>=12. In particular it contains a nonzero complex amplitude.

This uses algebraic closure essentially. A real positive sum of squares may have only the origin, and a Hermitian equation sum|z_j|²=0 has only the origin over complex coordinates viewed as real variables. Those are not the holomorphic equations in(6). The zero-output cancellation is what removes the conjugate-mixed obstruction at this order.

Choose a nonzero solution a and scale it into the common amplitude neighborhood. Homogeneity preserves(7). Insert the real tangent(5) into the actual B446 nonlinear family. Its first metric coefficient vanishes by(3), its second by(6) and the zero-output result. Real analyticity gives the O(tau³) remainder in(1), uniformly on smaller compact subpatches. The connection equation remains exact for the entire family; the metric assertion is finite order.

U's injectivity and k!=0 make(5) nonzero and nonconstant on an open base patch. If its real conjugate completion vanished identically, independence of the two distinct characters would force Ua=0. A nonzero base derivative of the first variation then ensures sufficiently small nonzero members of the family remain base-dependent. The basic metric stays eta, so no metric-curvature or physical graviton claim is inferred.

The projective dimension is not a count of physical modes or an assertion that the amplitude cone is smooth. No implicit-function theorem at the origin of that cone is invoked: quadratic equations have zero differential there. No explicit compatible amplitude or full nonlinear metric zero has been computed.

## 6. Fixed native source diagnostic

The optional preregistered diagnostic uses only the first rank30 coordinate of [B442](d2-quadratic-source-2026-12-21.md), the e0 gamma0 component of its stored3B tensor. Exact symmetric congruence elimination gives inertia

    (positive, negative, zero)=(17,13,3).                  (8)

Independent exact characteristic-polynomial factorization and real-root counts agree. This is the fixed algebraic seed matrix and normalization, not an energy form or an inertia theorem for every finite-h reconstructed kernel. It is indefinite, so it does not furnish a definite Hermitian certificate forcing nonzero self-interaction of the selected amplitude. Nor does rank30 show that the zero set of(6) escapes the full source-null variety. Nonzero self-interaction for some selected solution remains UNDETERMINED; the full connection family is nevertheless actual and nonconstant.

## 7. Verification and next test

The [probe](../../tests/program-focus/d2_quadratic_amplitudes_probe.py) and [certificate](../../lab/process/d2-quadratic-amplitudes-certificates.json) pass31 exact grouped controls: character decomposition, holomorphic/conjugate separation, zero-jet response control, real/Hermitian countercontrols, homogeneity and dimension arithmetic, and the fixed native inertia by two exact methods. A SymPy Boolean-to-int conversion was corrected before certification. Controls do not formalize the height theorem or assemble native moment coefficients; applicability is the proof above and its cited owners. Independent T2 review is in the [review receipt](../../lab/process/hostile-reviews/2026-12-21-d2-quadratic-amplitudes-review.md).

Next substantive choices: test the third-order metric residual/available corrections on this family, or determine whether the quadratic-compatible cone contains a genuinely interacting direction. The distinct-clock integrated response remains open; it is not superseded. None of these may be replaced by another generic rank-six or stationary-only argument. Full L1/L2 remain open, eight full U01 obligations unchanged, U03 deferred and E1 unspent. Counter449 to450, LB292 to293, bets unchanged; LC451 retains precedence.
