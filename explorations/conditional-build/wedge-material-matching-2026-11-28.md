---
title: "Material matching: finite bodies and the native-current contact target"
status: exploration
doc_type: conditional_response_result
created: "2026-11-28"
program_target: LB-CLASS
tier: T1
expected_delta: Decide exact finite-body Einstein matching and derive the required native-source contact tensor
actual_delta: Positive trace-sign bodies carry an unavoidable scalar matching charge; a precise differential source dressing cancels it
class_covered: Existing leading four-dimensional K95 positive-reference wedge class on de Sitter; static spherical regular-center sources with stationary responses and no surface contacts; separately arbitrary conserved Einstein seed stresses on compatible domains
premises:
- explorations/conditional-build/wedge-static-gravity-2026-11-28.md -- full curved metric operator and minimal-source control
- explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md -- existing coefficients and formal displacement elimination
- lab/active-research/joe-directed/prediction-kickoff/matter-light-reciprocity-2026-10-27.md -- source, detector and contact terms under elimination
- lab/sources/source-claim-register.yaml -- source action and observation grammar, not a selected reduced physical coupling
source_bridge:
  status: conditional
  reason: The source does not select this finite-reference reduced action, ordinary metric matter coupling, physical readout or short-distance validity; the native contact target is derived but not supplied by a source-selected matter packet
kill_condition: Nonzero scalar matching charge excludes an exact Einstein exterior for the stated regular finite-body source class, not approximate Newton correspondence or source GU
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: "INTERNAL_TARGET: exact Einstein exterior for the declared minimally sourced leading wedge class"
canon_verdict_change: none
matrix_or_ledger_effect: Scoped class evidence and pending versionless delta; no source or ledger verdict change
---

# Material matching and the missing source identity

program_target: LB-CLASS
tier: T1
expected_delta: Decide exact finite-body Einstein matching and derive the required native-source contact tensor.
actual_delta: Positive trace-sign bodies carry an unavoidable scalar matching charge; a precise differential source dressing cancels it.

**ESTABLISHED:** the exact curved trace equation gives a nonzero exterior matching charge for a regular finite body with a stationary response and `rho-3p>=0`, nonzero on a set of positive radial measure, at sufficiently small radius. No choice of a regular homogeneous completion removes it. The positive-reference wedge supplies a uniform sufficient radius bound. Separately, substituting an Einstein response into all metric rows gives an explicit differential source operator, including the derivative contacts needed to cancel that charge.

**RULED OUT:** an exactly Einstein exterior for the stated stationary ordinary-source response class in the full linearized reduced equations. This is stronger than the prior point-source control but weaker than an approximate-force or experimental exclusion.

**NOT MODELED / UNDETERMINED:** whether the actual GU matter current, common reference and observation/physical quotient induce that differential operator universally, with the same detector and light response. The source-native route is not ruled out by the minimal-source calculation. Its derivative order is structurally possible through the already-owned displacement elimination.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or borders a conventional particle-physics comparator. Any result about a standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126` Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-mass route binds only that named model. It is not evidence for or against Weinstein's source-native mechanism without an explicit typed bridge. Read `lab/methods/source-native-comparator-routing.md` and follow its source-native pointers before reusing this result.

```gu-typed-objects
result: curved material matching and required differential source operator
carrier: real linear metric perturbations on four-dimensional de Sitter and conserved symmetric source covectors LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: density-dual metric variation with common source/readout and boundary convention ON=reduced_metric
real_structure: Lorentz minus-plus-plus-plus; coefficient owner K95, no K77 transfer
grading: differential order and tensor/scalar decomposition, not chirality
action_owner: repository-construction -- existing finite-reference leading wedge, no new action or adopted coupling
target: material source matching and native-to-reduced stress identity MAP-TYPE=intertwiner
```

## 1. Reuse, source and scope

Basis `e8fb10bad8ac0b4e6506e292497fdcef16ad8595`; counter148 ordinary B; LB-CLASS/T1. The static result already owns the local fourth-order point response and a principal finite-body convolution. Here the new question is exact curved matching for a finite source, followed by the full source operator that would evade the ordinary-source premise. No generic pole or symbol census is repeated.

SC-ACT-01 (draft p43eq9.1,p44eq9.4), ACT-02 (p45eq9.7–10), ACT-05 (p46eq9.16–20) authenticate source grammar; SC-GEO-07 (p21eq3.17,p22) authenticates observation geometry. They do not identify ambient connection current with the reduced four-metric Hilbert stress. Observation is contraction, not a KK scalar projection. Already reconstructed observed K77 Hilbert stress is retained and must not be pulled back a second time. Its physical binding to this K95 wedge remains open. Geometer T02/T03/T04/T09/T10/T11/T15/T16 apply. Source DE is an ad-valued one-form, not automatically this scalar curvature.

Reuse the existing coefficients, not a newly chosen action:

    A R + alpha Ric² + beta R² + c,
    beta=5alpha/2, alpha>0, A<0,
    K=H²>0, Lambda=3K, 3AK+c/2=0,
    B=A+66alpha K, mu²=-A/(17alpha)>0.

The positive moment cone gives `mu²/K<=13068/3995`. The equation convention is `E[h]=tau=kappa T`, kappa>0; this kappa is a source normalization, not the eliminated-connection parameter. A physical Newton constant is not assigned to A, B, F or P merely by their names.

The weak-field reduction and ordinary metric matter/light dictionary are explicit premises. The earlier 2H–3H temporal Einstein-led expansion failure is NOT a proven UV cutoff. Conversely, the formal leading elimination has no owned uniform remainder bound at arbitrarily large spatial momentum. Neither observation settles the parent theory's local response.

## 2. An exact finite-body scalar charge

Let the unperturbed static-patch metric be

    ds²=-f dt²+f^-1 dr²+r²dOmega², f=1-Kr².

Use a body supported in `0<=r<=R<1/H`, a regular center, and a static spherical conserved stress. For a perfect fluid its mixed trace is `t=-rho+3p`. The conclusion needs only a nonzero trace of that sign, not a specific equation of state. A sufficient owned control is rho>=0 and the tension

    p(r)=N(r)^-1 integral_r^R N'(s)rho(s)ds, N=sqrt(f),

which obeys `p'=-(rho+p)N'/N`, p(R)=0 and p<=0. This is a conserved test source, not a physical stellar model or a source-selected GU state.

Assume a stationary linear response. Write `Q(r)` for the spherical angular average of `delta R` (equal to `delta R` for a spherical response), gauge-invariant since background R is constant. Averaging the angular Laplacian gives zero. The exact averaged trace equation is

    (r² f Q')'+mu² r² Q = kappa r² t/(17alpha).       (1)

Assume Q is regular at the center and there are no additional surface delta or derivative-delta stresses. Across the surface, the distributional equation requires Q and r²fQ' to match; otherwise it generates contacts. Let w be the unique regular solution of

    (r²f w')'+mu²r²w=0, w(0)=1, w'(0)=0.            (2)

Existence and uniqueness hold by the regular-center radial ODE (or its Volterra equation). Define

    J(r)=r²f(w Q'-w'Q).

Subtracting w times(1) and Q times(2) and integrating from the regular center gives, for all source-free r>=R within the patch,

    J(r)=kappa/(17alpha) integral_0^R s²w(s)t(s)ds.   (3)

No horizon condition or global Green function enters. The spherical average of a regular stationary homogeneous addition is proportional to w and leaves J unchanged; nonspherical homogeneous pieces do not change this averaged charge. Singular-center or added surface-source completions change the hypotheses.

### Positive test function and explicit radius

Before any first zero, `0<w<=1` and

    w'(r)=-mu²/[r²f(r)] integral_0^r s²w(s)ds,
    |w'(r)|<=mu² r/[3f(r)],
    w(r)>=1-mu² r²/[6f(r)].                         (4)

The last bound follows by integrating the derivative bound and using f(s)>=f(r); a sharper logarithmic bound is unnecessary. If `mu²R²<6f(R)`, a hypothetical first zero at or below R contradicts(4). Thus w stays positive. Writing x=KR² and d=mu²/K, a sufficient condition is x<6/(6+d). Uniformly over the positive moment cone,

    KR²<3995/6173  (HR<sqrt(3995/6173), about0.8045). (5)

For the simpler closed interval HR<=1/2, equation(4) gives

    w>=c0=3269/3995>0.                              (6)

If rho-3p>=0 and its integral is nonzero, (3) is strictly negative. An exact linearized Einstein exterior has Q=Q'=0, hence J=0. This proves the scoped matching obstruction for every source and reference in the stated class, not only one density profile.

For `R<=r<=1/(2H)` the same conserved charge also implies

    r²f |Q'|+(mu² r³/3)|Q|
      >= kappa c0/(17alpha) integral_0^R s²(rho-3p)ds. (7)

This lower bound concerns the spherical average of curvature and its radial gradient. It is not a bound on orbital acceleration, PPN gamma or lensing. Coordinate-weighted mass `4pi integral r²rho dr` is distinct from proper volume mass `4pi integral r²rho/sqrt(f) dr`; no measured mass normalization is inferred.

**Limits.** Approximate Newton behavior on a finite annulus is not excluded by nonzero J alone. Nor are nonlinear interiors/screening, sign-changing effective traces, nonminimal surface contacts, a different source/readout, or failure of this reduction at the tested scales. Trace-free radiation gives no scalar charge but still must satisfy all tensor rows. The alpha=0 Einstein control does not obey(1); it is a different differential-order class and retains ordinary Einstein source matching.

## 3. The exact contact operator an Einstein response needs

Here Q denotes the FULL scalar `delta R`, not its spherical average used in section2. The existing full curved operator is

    E[h]=[B+alpha(box-2K)]S
         +(alpha+2beta)D Q-2alpha K g Q,
    S=delta(G+Lambda g), D=g box-Hess+3K g, tr S=-Q.

Suppose a specified Einstein target solves `S[h_E]=lambda T` for a conserved seed stress T on a compatible local/domain realization. Lambda is background curvature; lower-case lambda here is a constant target coupling, not assumed selected. Direct substitution gives the required source in ALL rows:

    tau_req=lambda L T,
    L T=[B+alpha(box-2K)]T
        -(alpha+2beta)D(tr T)+2alpha K g tr T.       (8)

Equation(8) is necessary and sufficient for this particular h_E to solve E[h]=tau. It is not a necessary condition for every GR-equivalent physical readout after field or contact redefinitions. It is not a uniqueness theorem: independent homogeneous scalar/tensor modes remain unless the state/domain removes them. Equation(8) fixes the source for the prescribed metric INCLUDING its interior; it is not a classification of every source that could share only its exterior. Different interiors can produce other currents with zero matching charge. Conservation follows from E's linearized Bianchi identity on h_E. No flat substitution in the dS coefficients is made. Its trace is

    tr(tau_req)=lambda(A-17alpha box)tr T.            (9)

For a static spherical seed trace, regular at the center and compactly supported with value and normal derivative zero at its support boundary, the radial identity is

    integral_0^R r²w tr(tau_req)dr=0,                (10)

by the self-adjoint radial Green identity and `box w=A w/(17alpha)`. Thus the required contact dressing exactly cancels the charge in(3). Where w>0, any nonzero continuous dressed trace satisfying(10) must take both signs. This shows which premise a native Einstein-restoring current must evade; it does not say the native current is positive or negative physical energy.

### Full static contact control

In the separate flat comparator (K=c=0), take static dust T00=rho, Tij=0 and the Einstein target `Phi=Psi=U`, `Delta U=lambda rho/2`. Equation(8) becomes

    tau00=lambda[A rho-2beta Delta rho],
    tauij=lambda(alpha+2beta)(deltaij Delta-partial_i partial_j)rho,
    tau0i=0.

For the wedge ratio:

    tau00=lambda[A rho-5alpha Delta rho],
    tauij=6alpha lambda(deltaij Delta-partial_i partial_j)rho. (11)

For a point source these are delta and derivative-delta distributions. For smooth sources they are ordinary derivative stresses. The trace equals `lambda[-A rho+17alpha Delta rho]`, matching the previous mismatch with lambda=8pi G. Merely changing the density while keeping spatial stress zero fails the no-slip target: the spatial differential row in(11) is essential for arbitrary rho. Trace matching alone is necessary, not sufficient for Einstein/light matching.

With the original minimal metric readout, h_E has Phi=Psi, so the usual massive-body and null metric responses are the GR pair. If the physical matter coupling is changed to achieve(8), that minimal readout cannot be silently retained: detector/contact terms must be varied from the same action. Universal operator equality on all admitted matter seeds is the target, not cancellation for one chosen packet. No equivalence-principle numerical bound is applied before that observable is supplied.

## 4. Native machinery permits the derivative order, not yet the identity

The user's layer-mismatch concern is substantive. Primitive ambient connection current, observed Hilbert stress, and reduced source after eliminating displacement are different objects. The accepted compact-current result is a particular completed fermion operator and packet, not the stress of this K95 gravity reduction.

The [owned reciprocity result](../../lab/active-research/joe-directed/prediction-kickoff/matter-light-reciprocity-2026-10-27.md) already gives, for a supplied symmetric common realization, with H_gT=H_Tg^dagger and an invertible self-adjoint displacement block C on that domain,

    H_eff=H_gg-H_gT C^-1 H_Tg,
    j_eff=j_g-H_gT C^-1 j_T,
    r_eff=r_g-H_gT C^-1 r_T,
    response=<r_eff,H_eff^-1 j_eff>+<r_T,C^-1 j_T>.    (12)

A retarded realization requires the separate left detector factor/adjoint inverse; the identical column dressings in(12) are not transferred to it. A noninvertible block requires the full system, not a pseudoinverse that drops a constraint. Keeping only H_eff does not keep the physical response.

There is a direct chain-rule version on the already-owned formal stationary branch `T0(g)=-h J_g+O(h²)`. For any supplied differentiable matter functional, at first order in its amplitude, its pullback has metric covector

    j_red=j_g+(D_g T0)^dagger j_T
         =j_g-h(D_g J_g)^dagger j_T+O(h²).           (13)

All density, pairing, section and field-trivialization derivatives belong in these covectors. The formal remainder is not a uniform high-momentum estimate. Stationarity removes the bosonic variation through T0 at this order; finite matter backreaction requires the complete coupled Schur problem. In the wedge construction J_g is minus the ambient Einstein curvature response. Its metric derivative contains two derivatives. Therefore an algebraic primitive j_T can produce second-derivative source contacts after elimination. A zero-derivative-order objection to native rescue is invalid. This is a structural possibility, not proof of(8), nor of the same four-dimensional coefficient owner.

What remains unowned is a same-action, same-reference map taking the source-prescribed ambient matter and independent duals through actual observation and elimination to `j_eff=lambda L T_phys`, together with both physical detector covectors and the last term in(12). The source does not select the completed fermion operator, admitted physical primal/dual/domain, field-to-particle map or universal stress normalization needed here. These are not supplied by the single nonzero compact-current witness. Nor does(13) prove them absent.

A scalar polynomial calibration shows why reciprocity must be checked without prejudging its sign: if `E=q(A+a q)` and both source and detector have factor `A+a q`, the exchange is `(A+a q)/q=A/q+a`, an Einstein-like pole plus a contact term. Thus double dressing does not automatically spoil long-range correspondence, but computing h alone is insufficient. This toy is not an adopted GU matter coupling.

## 5. Decision and next discriminator

The finite-body control closes exact Einstein exterior matching for the ordinary trace-sign source class. The full differential target(8) shows a concrete reduced-source escape target for a native completion that cancels precisely the obstruction, and(12)–(13) identify an owned mechanism capable of its derivative order. Its coefficients, universality and physical readout remain **UNDETERMINED**.

Next compare the actual same-owner Schur source/detector blocks with(8), starting with the lowest curvature-coupled fermion channel and retaining the same finite reference. A range or tensor-coefficient identity could decide the mechanism before a localized physical state is built. Do not select j_T to force the answer, feed a differently completed LC current into the gravity model, or repeat minimal-source matching. If the required native packet cannot be specified from owned objects, record the exact missing tuple and pivot to the actual geometric-current/quotient bridge or retained displacement static response. No source-action construction is silently authorized.

This wave adds no choice family or source-selected prediction; historical10/4/net6/0 is unchanged and is not a parameter dimension. All pillars remain INCOMPLETE. No canon or ledger verdict changes. The scoped result is a new application within this repository, not a world-novel quadratic-gravity claim. [Ferrero–Ripken](https://arxiv.org/abs/2212.08052) already analyze de Sitter quadratic-gravity potentials with nonminimal scalar sources; their adiabatic scattering observable is not our static finite-body domain. The proof here uses the displayed radial identity, not a transfer of their Green prescription.

## 6. Verification boundary

Exact symbolic controls and finite Lean arithmetic certify the Wronskian algebra, moment/radius constants, trace/contact coefficients and mutation controls. Regular-center ODE existence, the first-zero argument, integration by parts, source custody and physical limits are independently reviewed prose, not claimed fully formalized. Acceptance and frozen artifact hashes are recorded in the linked evidence and review after required T1 review.
