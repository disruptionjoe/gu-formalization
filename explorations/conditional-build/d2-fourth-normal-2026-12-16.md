---
title: D2 fourth normal Schur coefficient and noncommuting asymptotic limits
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: 30008ff40c93916846ce48db7fb0ef762fac466a
program_target: LB-CLASS
tier: T2
expected_delta: Full formal fourth normal expression and leading large-coupling native coefficient.
actual_delta: ESTABLISHED fourth normal formula and nonzero projected mass coefficient on fixed native off-section controls.
class_covered: D2 compatible geometry, zero-matter own-wedge germ, compact local chart with nonnull foliation conormal, full real connection carrier, small h=1/kappa.
premises:
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
source_bridge:
  status: conditional
  reason: Local linearized D2 equation reduction, not a physical domain or SOURCE system.
kill_condition: Failure of native source matching or exact formal composition invalidates the coefficient claim; no physical-class kill.
missing_object: An admitted coupled reduced domain with well-posedness, current and canonical constraint classification.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The fourth normal coefficient survives locally at large coupling

**ESTABLISHED:** the complete formal fourth-normal metric Schur coefficient has an explicit expression retaining lower blocks and coefficient derivatives. On the owned zero-matter small-h germ its leading large-coupling part is

    S4 = kappa b2^t W Q b2 + O(1),          h=1/kappa -> 0.

At both previously owned off-section diagonal fibre controls it is nonzero. For y=diag(-2,3,5,7), normal covector e0 and metric amplitude p11, the normalized leading coefficient is **-1/576**. Thus the *local formal* fourth normal order survives for sufficiently large positive coupling at this control. No numerical coupling threshold is certified.

**UNDETERMINED:** the full finite-h numerical coefficient, its value after a specified fibre integration, the admitted coupled domain, stable evolution, canonical constraint classification and physical positivity. None is inferred from a coefficient sign or rank.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95, K77 unused existing control. Same D2, not W2 or printed. No scientific matrix cell/intersection, ledger verdict, grade, cap, bet, priority or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: actual fourth normal coefficient structure; actual_delta: ESTABLISHED full formal formula and nonzero native leading large-coupling coefficient.

## 1. Selection, provenance and fixed class

Ordinary B393/LB250 follows [fifth normal cancellation](d2-normal-pencil-2026-12-16.md), basis30008ff40. [Preregistration](../../lab/process/d2-fourth-normal-preregistration-2026-12-16.json)8034a8119 was published before computation; verification-informed E/R/U=.70/.10/.20, not a blind dynamics forecast. The controls are the section y=eta and the same off-section metrics diag(-2,3,5,7), diag(-3,2,4,9), covectors e0,e1, all ten base metric amplitudes. No control was selected for its sign.

The earlier [fixed-T fourth metric coefficient](d2-metric-fourth-2026-12-13.md) is not the coefficient after connection elimination. The [formal inverse-coupling sixth-degree result](d2-schur-leading-2026-12-13.md) is a different asymptotic expansion, compared below. The [field-coordinate bridge](d2-field-coordinate-2026-12-13.md) gives no same-domain inverse. This run reuses those results and the [exact kernel reduction](d2-reduced-symbol-2026-12-16.md); it does not repeat their rank or order claims as new science.

The common admitted-domain bridge remains unprovided for a full characteristic problem and broad class-C hosting. This ready local coefficient calculation supplies the order/hosting prerequisite without promoting a matrix cell. Both active bets remain5/24; LC395 is next due. Tier1 work is complete. No capped packet or exterior work is reopened.

Use the same compatible local geometry, zero-matter own-wedge connection germ Tstar(h)=O(h), smooth nonnull base conormal dt, and fixed compact fibre region inside a chart where the kernel inverse exists. The metric perturbation p=p(x) is basic; connection perturbations live on Y. The germ need not solve the metric equation; retain any metric residual in the forcing. No new clock, regulator, state, pairing or boundary realization is adopted. Observer/readout premise: no physical readout or autonomous observer evolution is assumed.

```gu-typed-objects
result: fourth normal formal Schur coefficient and leading large-coupling projected mass Gram
carrier: basic metric variations and full real u(H)-valued connection one-forms on Y14 LAYER=ambient CHIRALITY=N/A
pairing: native indefinite Hodge mass and real trace/top-form variational dual ON=local-linearized-fields
real_structure: primary-minus real connection carrier, faithful complexification for exact Clifford controls
grading: normal differential order and Clifford parity; not particle chirality or physical quotient
action_owner: repository-construction -- unchanged D2 Sw+SF, own-wedge zero-matter background
target: formal normal Schur coefficient MAP-TYPE=intertwiner
```

## 2. Full fourth-normal formula

Work in a smooth local frame of the image bundle after exact algebraic kernel elimination. Write D=partial_t, with derivatives placed to the right:

    Atilde = A4 D^4 + lower normal orders,
    Ntilde = N3 D^3 + N2 D^2 + lower,
    Mtilde = M3 D^3 + M2 D^2 + lower,
    Etilde = P1 D + E0.

P1 is the invertible restriction of P_n to its image; G=P1^-1 in this frame. The coefficients may themselves be tangential differential operators. E0 includes the full lower connection coefficient, tangential derivatives, frame transport and the exact kernel Schur correction. A4,N2,M2 include the corresponding metric/mixed corrections. All are from the owned reduced equations, not independent fitted parameters. Normal differentiation of these coefficients includes derivatives of the inclusions and frame. The actual metric row retains fibre integration and boundary-supported contributions.

Set

    Etilde^-1_formal Mtilde = T2 D^2 + T1 D + lower.

Matching degrees3 and2 in Etilde times this series gives

    T2 = G M3,
    T1 = G(M2-E0 T2) - partial_t T2.                         (1)

No actual inverse on an admitted function space is asserted. This is formal normal pseudodifferential algebra, with fixed tangential differential operators retained. Multiplication by Ntilde gives

    S5 = -N3 T2 = 0,
    S4 = A4 - N3(3 partial_t T2 + T1) - N2 T2
       = A4 - N3(2 partial_t T2 + G M2 - G E0 T2) - N2 T2.   (2)

The factor3 is the Leibniz coefficient in D^3(T2 D^2). Formula(2) is the requested full fourth-normal expression. It does not numerically evaluate every native subleading coefficient at a finite h. It applies before replacing the tangential operators by any frozen scalar frequencies. Freezing coefficients *before* their compositions would generally change it.

The fifth-order cancellation is the predecessor's parity theorem. In a fixed grading-compatible frame some explicit derivative contractions in(2) can also vanish by parity; that does not justify deleting coefficient derivatives before doing the composition. The exact control below distinguishes a fixed grading from a moving one, and equation(1) still requires the derivative even when its later pairing vanishes.

## 3. Isolate what dominates at large coupling

The [actual kernel row](d2-kernel-lower-2026-12-16.md) has C_h^-1=O(h), with geometry and chosen normal independent of h. The connection mass term is kappa I on both kernel and image, with zero off-diagonal compression. Consequently

    E0 = kappa I + O(1),
    M2,N2 = O(1),                  A4 = O(h).              (3)

These are local coefficient estimates at fixed tangential jets, not uniform estimates over arbitrarily large tangential frequency. Why no hidden kappa term was lost: the metric variation of the Hodge mass map depends at most on j1g and multiplies Tstar=O(h); kappa W_p Tstar therefore contributes below mixed normal degree2. The uneliminated gg degree4 is O(h), as already computed. Kernel corrections have C_h^-1=O(h), bounded mixed normal-degree2 coefficients and no normal derivatives in the connection off-diagonals. Derivatives of C_h^-1 retain O(h) on the fixed compact chart.

Original fibre-face metric terms have degree at most3, and mixed terms degree at most2. After substitution they can contribute at degree4, so they are retained in(2). They do not supply the leading kappa term in(3). This is not a completed boundary law or a claim that boundary effects vanish.

In full carrier notation, extend G as the image inverse with PG=GP=Q, the image projector. The owned leading mixed coefficients are M3=P b2 and N3=-M3^t W. Since P^t W=-WP,

    N3 G T2 = -M3^t W G^2 M3 = b2^t W Q b2.               (4)

Insert(3) into(2) to get the opening formula. W and Q are self-dual in the native indefinite variational pairing, so this is also (Q b2)^t W(Q b2). It is not generally b2^t W b2: dropping the kernel projection is an error. No positive pairing has been selected.

A nonzero component H of this local leading Gram gives S4=H/h+O(1), hence a nonzero component for sufficiently small positive h. This statement follows at a fixed point and fixed tangential jets. A basic p cannot be localized independently in the fibre; integration can cancel coefficients. We do not promote the local witness to a fixed-regulator integrated order theorem.

## 4. Native exact controls

Normalized trace is ReTr/128, with the common nonzero native oriented volume factored out, exactly as in the principal-order and mass-Schur owners. Covectors are e0 and e1 in the existing rational adapted frame, not newly unit-normalized covectors. Inertia counts are of the **leading local coefficient matrix** b2^t W Q b2, not physical modes or energy.

| Fibre point | Normal | Rank | Inertia (+,-,zero) |
|---|---|---:|---|
|eta|e0,e1|0 each|(0,0,10)|
|diag(-2,3,5,7)|e0|6|(0,6,4)|
|same|e1|6|(2,4,4)|
|diag(-3,2,4,9)|e0|6|(0,6,4)|
|same|e1|6|(2,4,4)|

At the first off-section point/e0/p11 the coefficient is -1/576. All four algebraic directions p_ab=xi_a v_b+xi_b v_a lie in each tested matrix kernel. This is an algebraic symbol identity, not a construction of first-class generators. The four negative differentiation directions of the frozen fermion form are not these coefficient amplitudes.

The probe extends the owned orthonormal normal graph to the diagonal metric m: its entry uses -1/(m_tau m_b), not the orthonormal shortcut -m_tau m_b. The trace weight is CliffordScalar(gamma_M^2)/m_a. For every one of60 native metric inputs, P b2 is checked independently against the existing full Theta/wedge/Hodge mixed source. Every used block also checks mass-skewness and the W-self-dual kernel/image projection. Projected Gram and direct Gram of Qb2 agree. This authenticates the normalization without borrowing a physical norm.

[Probe](../../tests/program-focus/d2_fourth_normal_probe.py), [certificate](../../lab/process/d2-fourth-normal-certificates.json):218 exact grouped checks. Variable-coefficient controls verify(1),(2), the large-coupling Gram, and the necessity of derivative terms in reconstruction. A fixed-even-source control suppresses the explicit N3 partial_t T2 contraction; a moving-grading control has S5=0 but that derivative contraction nonzero. The initial proposed omission detector was therefore too strong for its fixed-parity control and was corrected, without changing scientific criteria. Unsimplified rational-matrix equalities also required exact simplification. The native source checks passed unchanged. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-16-d2-fourth-normal-review.md) records acceptance separately; no Lean or external certification is claimed.

## 5. Why the older sixth-degree result is not a contradiction

The older inverse-mass expansion expands in h **first**, at fixed derivative order: L^-1=h I-h^2 P D+..., which can produce an order-h degree6 term. This run expands in high normal frequency **first** on the image, then studies the resulting degree4 coefficient as h->0. Those are different asymptotic regimes; neither result licenses exchange of limits.

An exact two-dimensional control, already motivated by the predecessor, has effective scalar

    f(lambda,h)=h lambda^6/(1+h^2 lambda^2).

For fixed lambda, f/h -> lambda^6 as h->0. For fixed h>0, f/lambda^4 -> 1/h as lambda->infinity. The ratio f/(h lambda^6) tends to1 in the first limit and0 in the second. This is a control of nonuniform asymptotics, not a full D2 transfer function. Both native statements retain their own scopes. Neither counts ghosts or proves instability.

## 6. What continues

Outcome ESTABLISHED; forecast Brier .14. Counter393->394, LB250->251; bets unchanged, next LC395. No cell/intersection/shrinkage or ledger movement. Class-C order/hosting, physical canonical reduction, state/current/boundary realization and SOURCE remain UNDETERMINED.

The next discriminating object is the **fibre-integrated fourth-normal coefficient on the already declared local realization**, with the exact boundary contribution and its regulator specified, or a theorem that decides it without fitting the regulator. First check whether that object is actually supplied. If not, record the construction obligation once and select the next ready class-level question; do not silently create a boundary/domain or run another local rank census. The broader full characteristic and admitted-domain problem remains open.

Plain English: the fifth derivative cancels, but the fourth survives locally in the owned off-section controls at large coupling. Its sign is a coefficient fact, not a physical instability verdict. The earlier sixth-derivative expansion and this result examine different, noninterchangeable limits. The next step is to determine what survives the actual fibre integration.
