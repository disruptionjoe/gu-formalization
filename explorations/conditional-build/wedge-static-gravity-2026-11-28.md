---
title: Static matter response of the leading wedge gravity class
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: LB-CLASS
tier: T1
expected_delta: Derive Newton and light-response susceptibilities from the same full metric equation,
  with local source and reduction scope explicit
actual_delta: The nondegenerate wedge class has fourth-order short-distance response with fixed principal
  slip 11/23; an ordinary point monopole has a bounded repulsive cusp for positive alpha and kappa, not
  a Newton 1/r field
class_covered: Existing leading positive-reference K95 four-dimensional wedge coefficient family, de Sitter
  background, linear static conserved ordinary source, declared minimal matter metric and local distributional
  source completion
premises:
- explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md -- finite-reference coefficients;
  native integral remains divergent
- explorations/conditional-build/localized-gravity-response-2026-11-28.md -- full constant-curvature metric
  equations and constraints
- explorations/conditional-build/wedge-eft-control-2026-11-28.md -- moment scale bounds, not a physical
  UV cutoff
- explorations/conditional-build/wedge-observable-bridge-2026-11-28.md -- matter/clock convention and
  distinct P,kappa,F
- lab/sources/source-claim-register.yaml -- printed action and observation grammar; physical reduced coupling
  not selected
source_bridge:
  status: conditional
  reason: The source does not select this finite-reference leading metric action, its minimal physical
    matter coupling or its validity at arbitrarily short distances. The result tests the existing repaired
    reduction under those explicit premises.
kill_condition: A non-Newton local sourced response excludes uniform inverse-square correspondence in
  the declared full fourth-order reduced class; it does not exclude a punctured Einstein vacuum exterior,
  nonlinear screening, changed coupling/domain or the parent source theory
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Conditional gravity-class evidence and pending versionless delta only; no source
  or ledger verdict change
---

# Static gravity: a source response, not just a vacuum solution

program_target: LB-CLASS
tier: T1
expected_delta: Test Newtonian force and the relative spatial/time metric response in the same reduced action.
actual_delta: The principal response is proportional to k^-4 with slip 11/23; positive source and positive alpha give an outward finite cusp acceleration in the point-monopole limit.

**ESTABLISHED:** in the declared nondegenerate class the static metric response at high spatial momentum has two fixed coefficients. They imply a bounded linear-in-radius point-source cusp instead of a 1/r singularity. For alpha>0 and kappa>0 its source-determined radial acceleration is outward. The same coefficients fix a local light-response ratio. These are classical linear response statements, not a physical quantum-norm test.

**RULED OUT:** uniform Newton inverse-square correspondence down to arbitrarily short scales for an ordinary minimally coupled monopole in this full fourth-order reduced class. No constant redefinition of Newton's coupling repairs the different momentum dependence. The statement is conditional on the reduction and source/readout remaining valid at the tested scales.

**NOT MODELED / UNDETERMINED:** the physical source-native binding, a cutoff or ultraviolet completion, full nonlinear screening, a globally selected de Sitter static Green function, a measured PPN parameter or a finite-distance experimental bound. A Schwarzschild–de Sitter exterior remains an exact vacuum survivor; its completion through a material source is the separate question tested here.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or borders a conventional particle-physics comparator. Any result about a standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126` Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-mass route binds only that named model. It is not evidence for or against Weinstein's source-native mechanism without an explicit typed bridge. Read `lab/methods/source-native-comparator-routing.md` and follow its source-native pointers before reusing this result.

```gu-typed-objects
result: static source susceptibility and local monopole correspondence
carrier: real linear four-metric perturbations with conserved static stress LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: Lorentz metric variation, classical source coupling, no physical quantum norm ON=reduced_metric
real_structure: minus-plus-plus-plus with K95 coefficient owner; K77 not imported
grading: differential order and scalar/tensor response, not chirality
action_owner: repository-construction -- existing leading wedge class, no new action
target: full metric equation and source-to-force/light response MAP-TYPE=intertwiner
```

## 1. Owner, conventions and decision

Basis `44301c23dee1536b63d6a99cddc18a5664ae93f7`; counter146 ordinary B, LB-CLASS/T1. The prior scalaron/tensor result tested interactions, and the prior localized-response result tested growing retarded response. Neither computed local Newtonian matter response. The strongest executable alternative is the nonzero-output quadratic state graph; the retained physical-current bridge has wider source reach but still lacks an instantiated same-owner tuple. This wave takes the cheap correspondence discriminator first.

SC-ACT-01 (draft p43eq9.1,p44eq9.4), ACT-02 (p45eq9.7–10), ACT-05 (p46eq9.16–20) supply printed grammar, not the selected reduced metric equation or its matter coupling. SC-GEO-07 (p21eq3.17,p22) supplies observation geometry, not clock calibration. Source DE in SC-COS-50/51/52 is an ad-valued one-form, not the curvature scalaron. Existing reconstructed observed K77 Hilbert stress is retained; its identification with this K95 action/current remains unproved. Geometer T02/T03/T11/T15/T16, native versus finite-reference measure, source/GU*, and class-C representativeness remain explicit. No SOURCE or ledger verdict changes.

Use the already-owned density

    A R + alpha Ric² + beta R² + c,
    beta=5alpha/2, A=-99h m1/4, alpha=h m0/2,
    c=2115h m2/16, h,m0,m1>0, m0m2>=m1².

Let K=H²>0, Lambda=3K, A Lambda+c/2=0. Define

    b=beta+alpha/3=17alpha/6,
    B=A+66alpha K, F0=A+68alpha K.

Our source convention is `E_linear[h]=tau=kappa T`, kappa>0. Kappa here is a phenomenological stress normalization, not the eliminated-connection parameter kappa1. If matter is included with the usual convention in the unscaled metric action, kappa=1/2; other declared normalizations simply rescale the response. P is the cosmological reconstruction reference in the previous fluid dictionary, not a coefficient automatically equal to F0 or B.

The GR control `A(G+Lambda g)=kappa T`, A>0, gives `8pi G=kappa/A`. This identity is not imported as the wedge's measured Newton constant. For potentials use a locally orthonormal static frame and

    ds²=-(1+2Phi)dt²+(1-2Psi)delta_ij dx^i dx^j

at leading local order. Slow minimal test bodies respond to -grad Phi; null propagation responds to Phi+Psi. Both identifications are declared matter/readout premises. No particle mass, chirality or source Higgs identification is used.

## 2. Exact curved operator before taking a local limit

Let `S=G_L[h]`, `R_L=delta R`, and `D=g box-Hess+Lambda g`. The owned full linearized equation is

    E[h]=[B+alpha(box-2K)]S
          +(alpha+2beta)D R_L-2alpha K g R_L.            (1)

It is the general constant-curvature identity checked against [Lu–Pope eq6](https://arxiv.org/html/1101.1971v3), without their later scalar-eliminating specialization or AdS boundary assumptions. In particular, div E=0. The trace is `-A R_L+2(alpha+3beta)box R_L=tr tau`.

A useful exact local response decomposition, with inverses understood only after a compatible domain/homogeneous choice, is

    zeta=[3(box+4K)]^-1 tr tau,
    tau_TT=tau-D zeta,
    h=h_TT+phi g, modulo gauge and homogeneous solutions,
    h_TT=-2[(box-2K)(B+alpha(box-2K))]^-1 tau_TT,
    phi=(A-17alpha box)^-1 zeta.                        (2)

Indeed div D zeta=0 and tr D zeta=3(box+4K)zeta; hence tau_TT is transverse and traceless. On TT metrics S=-(box-2K)h_TT/2. On conformal metrics E[phi g]=D[(A-17alpha box)phi]. These identities verify all rows rather than only a trace equation.

Where B,F0 are nonzero, partial fractions give

    h_TT=-(2/B)[(box-2K)^-1
               -(box-2K+B/alpha)^-1]tau_TT,
    phi=(1/(3F0))[(box+4K)^-1
                  -(box-m_s²)^-1]tr tau,
    m_s²=A/(17alpha).                                  (3)

The decomposition inverse box+4K is not a new independently identified physical pole. Equation(2), not an independently chosen collection of inverse prescriptions, owns the conserved-source solution. The positive moment class has B,F0>0; critical and general coefficient comparators must retain (1) without division. Neither (2) nor (3) asserts a globally horizon-regular, retarded-stationary or future-selected solution. Tachyonic dynamics makes those questions substantive.

## 3. Full static principal rows

At the central geodesic of a de Sitter static patch, normal spatial coordinates remove first metric derivatives. For the static principal symbol, replace box by Delta and curvature by its lower-order contribution. This is a local high-frequency limit of (1), NOT replacement of its de Sitter background by a flat vacuum.

At this order, with no anisotropic material stress,

    R_L=2Delta(2Psi-Phi),  G00=2Delta Psi,
    Gij=(partial_i partial_j-delta_ij Delta)(Psi-Phi).

For reference the exact flat comparator, only when its own background has c=Lambda=0, obeys

    2A Delta Psi +2(alpha+2beta)Delta² Phi
                      -2(alpha+4beta)Delta² Psi=kappa rho,
    (partial_i partial_j-delta_ij Delta)
       [A(Psi-Phi)+(alpha+4beta)Delta Phi
                         -(3alpha+8beta)Delta Psi]=0.   (4)

Momentum and static time-space rows vanish. For nonzero spatial momentum q=|k|² the spatial row is a scalar equation; no ignored anisotropic constraint remains. At principal order the coefficient matrix is

    [[2(alpha+2beta), -2(alpha+4beta)],
     [alpha+4beta,    -(3alpha+8beta)]],
    determinant=-4alpha(alpha+3beta).                   (5)

Thus alpha!=0, alpha+3beta!=0 gives an invertible physical static scalar symbol. Solving, in the wedge class,

    Phi_hat = [23 kappa/(34alpha)] rho_hat/q² + lower symbol order,
    Psi_hat = [11 kappa/(34alpha)] rho_hat/q² + lower symbol order,
    (Phi+Psi)_hat = (kappa/alpha)rho_hat/q² + lower order. (6)

The general numerators are `(3alpha+8beta)/(4alpha(alpha+3beta))` and `(alpha+4beta)/(4alpha(alpha+3beta))`. This also checks that the Weyl/light sum is independent of beta at principal order.

Equation(6) is an inverse-symbol statement, not a global Fourier multiplier on a curved static patch. For localized oscillatory sources, conserved stress completion and a chosen elliptic solution yield this leading coefficient. Away from the chosen central normal frame, subprincipal terms need not vanish. We claim the high-frequency asymptotic, not an unproved uniform finite-k error or a physical band of validity. Smooth homogeneous completions do not change the singular/principal response. A global prescription may fail to exist, but cannot give a different local distributional principal inverse while keeping (1) and its source.

Consequences for that principal response:

    Psi_hat/Phi_hat ->11/23,
    (Phi+Psi)_hat/(2Phi_hat) ->17/23.                    (7)

These are **not** measured PPN gamma or a computed deflection angle. Constants and boundary data can dominate raw real-space potential ratios. Use the high-frequency response or the corresponding derivative/cusp coefficients. A deflection angle requires the full matched metric along the light path.

## 4. Local monopole theorem and its domain

Take the central static geodesic, with positive ordinary mass M and distributional stress `T=M u tensor u delta_3` per proper spatial volume. It is conserved as a worldline distribution because the line is geodesic. Assume a static distributional solution of the full linearized metric rows on a neighborhood **including the source**, with this source and no derivative-delta contact stresses. Work in a regular stationary gauge; restrict to the spherical response when discussing a radial force. No static solution existence at the horizon is assumed.

The conclusion is local and a priori: every such solution has the principal point-source cusp

    Phi = smooth + C_Phi r + less singular higher terms,
    Psi = smooth + C_Psi r + less singular higher terms,
    C_Phi=-23 kappa M/(272pi alpha),
    C_Psi=-11 kappa M/(272pi alpha).                    (8)

In a rotation-invariant completion the smooth part has derivative O(r), so the leading radial acceleration is

    -partial_r Phi -> +23 kappa M/(272pi alpha).         (9)

It is outward for the declared alpha,kappa,M>0. Flipping the overall action/source sign changes this sign; the absence of a Newton 1/r singularity does not depend on that sign. Bounded potentials still have curvature of order1/r; this is not a regular-center or nonsingular-gravity theorem.

The invariant curvature discriminator is the linearization of

    Riem_abcd-K(g_ac g_bd-g_ad g_bc),

whose background value is zero. Its 0i0j component has leading term
`C_Phi(delta_ij-n_i n_j)/r`, rather than a Newton1/r³ tide. A singular coordinate redefinition can create misleading potential components but cannot change this linearized invariant.

Proof. In stationary de Donder gauge, the central principal operator on metric components is

    P4 h_mn=-(alpha/2)Delta² h_mn
       -(alpha/4+beta)eta_mn Delta² tr h
       +((alpha+2beta)/2)partial_m partial_n Delta tr h,
    tr P4 h=-(alpha+3beta)Delta² tr h.                 (8a)

For nonzero spatial covector, a zero output first forces tr h=0, then every h_mn=0. Local stationary gauge fixing has an elliptic spatial principal operator where the static lapse is nonzero; we use it only locally. The source background vanishes, so its linearized source is unaffected by infinitesimal gauge. Since delta_3 is in H^(-3/2-epsilon)_loc, fourth-order elliptic regularity gives h in H^(5/2-epsilon)_loc, hence C^(0,gamma)_loc for every gamma<1. This bounded-representative conclusion already excludes a physical Newton pole. The invariant curvature is used to prevent a singular-coordinate counterexample.

The stationary gauge-reduced metric operator has fourth-order elliptic principal symbol on the conserved-source quotient: its spin2 coefficient is nonzero alpha, its scalar coefficient is nonzero alpha+3beta, and gauge directions are fixed by stationary de Donder gauge (or solved in the scalar equations(4)). Local elliptic parametrices determine the singularity modulo smooth homogeneous terms. In three spatial dimensions the inverse fourth-order principal symbol has degree+1. At the central normal frame first derivative coefficients vanish; the subsequent conormal parametrix terms are at worst O(r² log r) plus smooth terms, with differentiated bounds. Their first radial derivatives are o(1) and their second derivatives are o(1/r), apart from the smooth part. Equivalently apply the inverse of(5) and the exact distributional identity `Delta² r=-8pi delta_3` to (6), giving (8). This is the local parametrix/elliptic-regularity argument; the finite probes below certify its algebra, not the PDE theorem.

There is also an elementary obstruction check independent of global inversion. A putative nonzero Newton pair `Phi=c1/r, Psi=c2/r` creates derivative-delta terms through `Delta(1/r)=-4pi delta_3`. The fourth-order rows force the coefficient system(5) on c1,c2 to vanish. Its determinant is nonzero, so both vanish. Lower-order Einstein/curvature terms contribute delta terms, not the required second derivatives of delta. Thus they cannot cancel the contact mismatch.

**Punctured-domain countercontrol.** Every Einstein metric with the chosen Lambda solves the quadratic vacuum equations. Schwarzschild–de Sitter, or its linearized mass perturbation, therefore supplies a 1/r exterior. On a punctured neighborhood the contact equation is never tested. Extending that field through the origin as an ordinary minimal monopole adds derivative-delta stresses. For example the GR-like Phi=Psi=U with Delta U=4pi g M delta has trace

    tr E=-8pi A g M delta
             +16pi(alpha+3beta)g M Delta delta.          (10)

The extra contact cannot be silently discarded. A material interior, nonminimal contact source, nonlinear region or excised boundary can change the problem; none is excluded by (8). This is why finding an Einstein vacuum exterior alone neither proves nor refutes ordinary sourced correspondence.

## 5. Extended sources and scale separation

A smooth body's center is bounded even in GR; boundedness there is not a test. The relevant exterior limit has body radius R much less than r, and Hr much less than1, while the weak linear model and its minimal matter dictionary remain valid.

In the leading flat spatial principal problem, for any positive spherical density supported in radius R,

    integral rho(y)|x-y|d³y=M r+I2/(3r), r>R,
    I2=integral rho(y)|y|²d³y, 0<=I2<=M R².             (11)

This follows by the exact angular average `average |x-y|=r+|y|²/(3r)` for |y|<r. Therefore the exterior cusp contribution has derivative proportional to `M-I2/(3r²)>0`, with the sign of (9). There IS a finite-size1/r term; its relative size is at most R²/(3r²). Do not state that every smooth compact body has literally zero1/r coefficient. Formula(11) is the principal-kernel result, not a global curved metric solution or a bound on arbitrary boundary data.

Finite dust held at rest away from the de Sitter center is not conserved by itself. An actual smooth static source completion is possible with pressure/tension: in areal radius s and lapse N=sqrt(1-H²s²), choose positive rho supported inside R<1/H and

    p(s)=N(s)^-1 integral_s^R N'(v)rho(v)dv.            (12)

Then `p'=-(rho+p)N'/N`, p(R)=0 and the perfect-fluid stress is conserved. For a scaled bounded density profile, |p|/density-scale=O(H²R²); hence its delta-limit has the ordinary monopole stress. Negative pressure here is a diagnostic supporting stress, not a source-selected stellar material model. The exact point source needs no such support. Other equilibria require their own matching. A uniform shrinking-body statement also requires uniform control of the smooth boundary response; formula(11) alone does not supply it.

The existing positive-moment bound is useful but narrower than a physical cutoff. With u=m1²/(m0m2) in(0,1],

    M_quad²=|A/alpha|,
    M_quad²/H²=(13068/235)u<=13068/235,
    |m_s²|/H²=(13068/3995)u,
    B/(alpha H²)=66-(13068/235)u,
    F0/(alpha H²)=68-(13068/235)u.                     (13)

All these normalized coefficients are bounded; no positive-moment tuning opens a parametrically broad H<<k<<M_quad window. As k/H tends to infinity, the reduced equations necessarily enter their fourth-order principal regime. This does not specify how large a finite k is adequate for an experiment, nor prove that the leading reduction can be used there. The prior2H–3H temporal expansion failure is NOT a hard ultraviolet cutoff or an invalidity theorem for this action.

## 6. Calibration, exceptions and remaining physical demand

The exact flat comparator at c=Lambda=0 and A!=0 has, off its poles,

    Phi_hat=-(kappa rho_hat/(2A))[
       1/q+1/(3(q+m0²))-4/(3(q+m2²))],
    Psi_hat=-(kappa rho_hat/(2A))[
       1/q-1/(3(q+m0²))-2/(3(q+m2²))],
    m0²=A/[2(alpha+3beta)], m2²=-A/alpha.              (14)

Direct substitution in all rows(4) verifies it. In the healthy-mass flat comparator A>0,alpha<0,alpha+3beta>0, inverse Fourier transformation gives the familiar Newton+Yukawa residues. Their leading1/q terms cancel; the next coefficients agree with(6). Tachyonic or complex poles require a boundary/Green prescription; equation(14) is not analytically continued into a physical de Sitter potential here. [Burzilla et al. eqs6–17](https://arxiv.org/html/2012.06254v2) checks the flat projector/potential convention. [Ferrero–Ripken](https://arxiv.org/abs/2212.08052) explicitly constructs a de Sitter potential with an adiabatic scattering prescription; we do not import its matter or boundary assumptions. No novelty claim is made.

Controls and ceilings:

- GR alpha=beta=0 gives Phi=Psi and `Phi=-kappa M/(8pi A r)` for A>0. The degenerate limit cannot be taken through formulas dividing by alpha. Order of limits matters.
- Pure f(R), alpha=0, and scalar-eliminated alpha+3beta=0 are outside the nondegenerate theorem. The formal zero-quadratic reference remains a separately tested survivor with its conditional gauge-kinetic cost.
- Reversing source sign reverses both responses; changing the Weyl/spin2 coefficient changes the light response. A scalar-only f(R) calculation misses the cancellation and cannot certify this result.
- B,F0 and P are not interchangeable with measured G. In (6) the leading local response depends on kappa/alpha, and P does not appear. F0 and B control distinct exact factors in (3).
- The coupled future-bounded mean-tensor graph remains a survivor in its declared perturbative problem. It does not supply a globally stationary response to arbitrary matter. A homogeneous prescription cannot alter the local distributional singularity while preserving equation/source, but a changed physical admission or source coupling is a different problem.
- A static fundamental response need not be the late-time limit of a switched source in a tachyonic system. Causal response and static boundary calculations must not be conflated.
- Nonlinear screening, a finite source core, higher derivative corrections, a native finite-reference replacement, a nonminimal physical current or a different Shiab/reduction remain open with their own costs. No such repair is adopted.

The shortest new physical demand is explicit: either demonstrate a scale/domain where a same-owner physical material source recovers Newton and light response, or supply the additional terms/domain/coupling that invalidate this principal test and recheck them against the prior conservation, stability and interaction obstructions. Merely choosing a boundary to name a vacuum1/r metric does not solve source matching.

All pillars and the overall SOURCE/GU* program remain **INCOMPLETE**. This is a scoped correspondence obstruction, not a source-GU falsification, a measured solar-system exclusion, or a DESI fit. Choice budget10/4/net6/0 and scientific ledger verdicts remain unchanged.

[Exact probe](../../tests/program-focus/static_gravity_probe.py), [finite Lean core](../../Lean/GUFormalization/StaticGravity.lean), [evidence and independent reviews](../../lab/process/wedge-static-gravity.json). Finite tests cover row algebra, residues, ratios, source contacts, moment bounds and controls; local elliptic regularity and physical scope receive independent written review.
