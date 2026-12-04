---
title: Boundary phase-space requirements from the own-wedge first variation
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Derive boundary potential, test free-trace integrability and state
  exactly what completes constraints and positivity.
actual_delta: Native connection boundary potential and metric chain-rule concomitant
  are identified; unrestricted traces have nonzero symplectic curl, so a boundary
  functional alone cannot cancel them. Full physical phase space remains undetermined.
class_covered: GU* K95 own-wedge action on the held epsilon=1, eta=0 representative,
  fixed compact fibre regulator or declared
  round control, base R times T3; local free connection traces on a nonnull-conormal
  fibre-face patch with nonzero Green form; no boundary state law. Fermion Witten check is a separately typed
  principal feasibility comparator.
premises:
- explorations/conditional-build/boundary-closed-base-2026-12-03.md
- explorations/conditional-build/boundary-regulator-2026-12-03.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/fermion-lower-decomposition-2026-12-03.md
source_bridge:
  status: conditional
  reason: Own-wedge construction is not the printed/completed-fermion system; SC-META-52
    does not supply a boundary prescription.
kill_condition: An exact boundary functional canceling all free traces despite nonzero
  integrated field-space curl defeats the scoped integrability obstruction; positivity
  is not inferred without a reduced common domain.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: No scientific cell, source, ledger or pillar verdict; zero
  adopted physical choices.
---

# Boundary phase-space requirements from the own-wedge first variation

program_target: LB-CLASS
tier: T1
expected_delta: Action-derived boundary structure rather than a chosen boundary rule.
actual_delta: Boundary potential, free-trace integrability obstruction and explicit remaining requirements; no completed physical state space.

**ESTABLISHED at scope:** the own-wedge connection boundary potential below, its nonzero free-trace symplectic curl, and the metric-variation Green-concomitant formula. **RULED OUT in the tested class:** a smooth boundary counterterm alone cancelling this potential on all unrestricted connection traces with no extra fields or trace restriction (corners held fixed). **UNDETERMINED:** compatible native boundary trace space, integrable symmetry charges, actual native Omega/chi ranks/further chain, first-class lapse/tilts, HKT comparison and physical positivity. The boundary packet stops at3/3; these are requirements, not a selected completion.

```gu-typed-objects
result: native boundary potential and physical-state requirements
carrier: own-wedge primitive base metric and ambient connection displacement, K95; distinct completed fermion for necessary-sign comparator LAYER=ambient BRIDGE=own-wedge-canonical-variation CHIRALITY=N/A
pairing: native real trace/form pairing; free boundary traces before any physical reduction ON=bosonic_boundary_fields
real_structure: primary-minus real coefficients
grading: form degree and field-space variation degree, not physical particles
action_owner: repository-construction -- normalized own-wedge first action
target: symplectic potential and boundary differentiability conditions MAP-TYPE=intertwiner
```

**GU-COMPARATOR-ROUTING — scope before inference.** INTERNAL_STRUCTURAL_ONLY; [routing](../../lab/methods/source-native-comparator-routing.md). Iyer–Wald, GHY, Regge–Teitelboim, edge modes and Witten positivity are comparators. No global positive observer, autonomous partial view or unchanged all-mode positive readout is imposed. Property layer is action/boundary phase space; physical quotient and printed/fermion maps remain separate.

## B3.1 Native connection potential: all derivative terms

Use the owned action and ordinary graded matrix wedge, epsilon=1 at the held representative:

    L = −tr[T(Theta C+C Theta)] +(kappa/2)tr(T * T),
    C=F_B +(1/2)D_B T +(1/3)T²,   deg Theta=11.

The trace includes the owner's real normalization. Set K12=Theta T−T Theta. Holding the geometric structures temporarily independent, the only connection-derivative variations are

    delta L |_der = tr[D_B(delta B) K12]
                   +(1/2)tr[D_B(delta T) K12].

Using the graded trace and Leibniz rule gives the13-form potential

    theta_conn(delta)=tr[(delta B+(1/2)delta T) K12].    (1)

Mass, cubic and connection-commutator terms contribute Euler rows, not additional derivatives of delta B/T. Geometry/Hodge variation is **not** discarded: it is restored below. A cyclic-word probe verifies every sign and factor in(1); sparse actual Clifford/exterior controls exhibit nonzero free-trace curl on the9D toy and14D carrier.

The odd-dimensional toy is not assigned the even-dimensional commutator by analogy: in dimension D the same cyclic variation gives K_D = −T Theta−(−1)^(D−1) Theta T. Thus the 9D control uses the negative anticommutator, while the 14D carrier uses (1). Both are checked separately.

For commuting variations and fixed geometry/B, the connection part of the symplectic current (convention omega=delta1 theta(delta2)−delta2 theta(delta1)) is

    omega_T(u,v)=(1/2)tr[v(Theta u−u Theta)
                                −u(Theta v−v Theta)]. (2)

For variable geometry include deltaTheta and deltaB in delta(1); none of these can erase(2) when restricting to variations with delta g=delta B=0. At a nonnull face conormal, (2) is the Green form of the nonzero retained first-order symbol P_normal, up to the fixed orientation convention. The owned nonnull symbol has nonzero range. Nondegenerate trace/form pairing therefore supplies u,v with nonzero face pairing. Choose bump traces on a small face patch away from corners to obtain a nonzero integrated curl. The exact sparse witness checks this directly in an orthonormal adapted frame; it is not a physical norm test.

A round regulator can have null/mixed conormals. This argument needs only one open nonnull-conormal face patch with nonzero Green form, not an inverse or constant-rank claim over its whole boundary. The symbol may have a kernel even there; invertibility is not required or claimed. The box diagonal face supplies such a patch; at diagonal y*=diag(−2,1,1,1), the vertical inverse norm of dy00 is2, hence nonzero. Toy n3 has dy00 null for lambda1/2, so its nonzero algebra witness uses a different nonnull conormal; no3D diagonal-face transfer is claimed.

## B3.2 Primitive metric variation cannot be dropped

The geometric source dictionary says delta B=beta[p]+D_B eta and delta T=alpha+(Id−Ad)beta−D_B eta. At epsilon=1 and eta=0, holding primitive varpi gives deltaT=alpha and deltaB=beta[p]. beta contains up to two base derivatives of p; Theta/Hodge/density depend on g and its first jet. Thus(1) becomes tr[(beta[p]+alpha/2)K12], plus the base-metric chain-rule concomitant. It is NOT the complete primitive potential by itself.

After collecting the geometric Euler contractions into the base variation density, write their derivative portion **before base IBP** as

    integral_V delta L_geom = f_I^(mu nu) partial_mu partial_nu p^I
                              +g_I^mu partial_mu p^I+h_I p^I.

f is symmetric in mu,nu after commuting derivatives. It includes the full E_B beta2 contraction; g includes E_B beta1, Theta, metric/Hodge and density jet variations. The exact primitive base boundary current is

    theta_geom^mu[p]=f_I^(mu nu) partial_nu p^I
                        +(g_I^mu−partial_nu f_I^(mu nu))p^I. (3)

The Euler remainder is (h−partial_mu g^mu+partial_mu partial_nu f^(mu nu))p. This formula keeps all original lower geometry; it does not evaluate f,g or assert E_B=0 on the own-wedge stationary branch. They are owned but uncomputed coefficient contractions. No independent ambient Einstein variation is substituted for the base metric. Spatial torus terms cancel; temporal endpoints and the fibre potential(1) remain. Eliminating K/spatial pairs also retains the previously owned exact temporal corner shift (1/2)<w,MQ2>.

On this held epsilon=1, eta=0 representative, the variational potential is the connection expression pulled to each face plus the base concomitant(3), with consistent intersections counted once. This does not derive a boundary gauge fixing for epsilon: if independent epsilon variations are restored, their chain-rule boundary terms and admissible trace law must also be computed; bulk redundancy alone does not remove that obligation. The potential is defined up to theta -> theta+delta b+dY when L -> L+db, where Y is a field-space one-form of spacetime degree12 in14D. Consequently omega changes by d(delta1Y(delta2)−delta2Y(delta1)); corner integrals change accordingly. These standard ambiguities are part of the boundary data, not a license to erase flux. [Iyer–Wald](https://arxiv.org/abs/gr-qc/9403028) supplies this comparator framework; it does not select b,Y or a GU physical trace domain.

## B3.3 Differentiability is a condition on boundary traces

Let i_B denote pullback to the side boundary and let L_boundary be an allowed trace submanifold, with corners fixed for this test. A boundary functional b can cancel the boundary variation only if

    (i_B theta)|L_boundary + delta b = d(corner potential). (4)

Taking the field-space exterior derivative gives the necessary flux condition that i_B omega vanish on allowed tangent pairs after integration, modulo corners. Equation(2) violates this condition on unrestricted free connection traces, already at fixed g. Since delta²b=0, no smooth functional b of those unrestricted boundary fields can cancel their nonzero integrated curl. Tangential-derivative counterterms do not help this free-trace test: choose compactly supported patch variations so their corner terms vanish. A boundary action with independent dynamical fields or changed evolution is a different class, not covered by this counterterm exclusion.

This is why there is no automatically derived universal “GHY term” here. GHY itself is associated with a specified gravitational boundary-data problem; analogy does not fix the GU one. Options not adopted:

- Fix enough primitive boundary jets (including beta[p]) and connection trace to kill(1) and(3). Compatibility with the stationary branch and evolution still has to be checked.
- Supply an isotropic trace subspace/polarization for the Green form, then an integrable primitive for theta on it, including corners. Isotropy is necessary, not a selected physical constraint or sufficient PDE theorem.
- Permit boundary flux into an extended boundary phase space, with its own action and matching law.

Even natural boundary equations require a declared variation class. For fixed geometry and free deltaT, the unmodified action demands that the boundary covector in(1) annihilate all admitted deltaT (equivalently its contracted P_normal T component vanish). Whether the owned T_w satisfies this is uncomputed; the compact-variation stationarity theorem does not assert it. Selecting “free” versus “fixed” traces is itself additional boundary data.

## B3.4 Charges and the edge-mode test

For a boundary-compatible generator Rxi, a Hamiltonian would satisfy delta H_xi=Omega_phase(delta,Rxi) (sign convention fixed accordingly). Integrability is the closedness of this one-form on the chosen phase space. In a genuinely natural local realization one may further use the Noether surface form delta Q_xi−i_Z theta, with field-dependent-generator corrections if needed; here the allowed natural base lift, constrained primitive g and fibre integration must be retained. We do not assert an unrestricted14D diffeomorphism charge formula or compute a GU charge by importing the GR Komar term. B1's moving-face flux is not H_xi. No charge value is derived without these native contractions and domain conditions.

The minimal **kinematic** compensation test is to promote the regulator embedding X to a transported variable. Cartan's variation of a moving-domain integral gives integral_(partial V) i_(delta X)L; assigning delta_xi X=−Z_xi cancels the domain-motion contribution. It does **not** cancel the independent free-trace omega_T. If X is required to be a natural metric-bundle lift, its fibre action is constrained by the first jet of the base embedding; treating14 embedding coordinates or16 independent frame functions as free edge fields would add unproved structure. Neither a canonical edge action nor a minimal physical edge count follows from the cancellation.

On a finite constant-rank boundary chart with Green rank r, a separate compensating symplectic edge sector whose pullback cancels the whole unrestricted two-form must have rank at least r (at least r/2 canonical pairs). This restricted rank bound does not classify cross-coupled extensions: for example dq∧dp−dq∧dz vanishes on matching z=p without a separate rank-two edge form. It is not a minimum GU edge count; r can vary over conormals, and null faces require their own treatment. The [Donnelly–Freidel](https://arxiv.org/abs/1601.04744) construction is a comparator, not an imported choice. Added fields adopted: **none**. Charges, boundary edge count and full Omega/chi chain remain UNDETERMINED.

## B4: Witten-pattern feasibility, separately typed

[Witten's positive-energy proof](https://doi.org/10.1007/BF01208277) uses a spinorial boundary identity on an appropriate spacelike initial-data problem. GU's held base-time slice in Y has signature(9,4), not a positive Riemannian spatial metric. Its intrinsic Clifford principal square takes both signs and has null covectors. On the completed held operator the owned normal evolution matrices satisfy N_a²=(1/s_a)I, including negative tilt/trace squares; a common positive local Friedrichs form on unrestricted tangential data is already excluded. An unrestricted Riemannian-Witten argument with manifestly nonnegative spatial gradient terms therefore cannot simply be transferred.

This is a feasibility obstruction to that unrestricted **local identity/elliptic pattern**, not to every boundary positive-energy theorem. A constrained/nonlocal/reduced domain could alter the burden. The [lower decomposition](fermion-lower-decomposition-2026-12-03.md) separately splits shape into positive-traceless, tilt and trace contributions with nonzero cross terms; the lower square is not a scalar curvature multiple. No textbook R/4 substitution is authorized. Boundary charges here belong to the bosonic own-wedge action; the completed fermion has no owned common Witten-current/charge intertwiner. B4 remains **UNDETERMINED on an admitted/reduced physical sector**. No positive boundary charge is claimed.

## Three-wave synthesis: exact requirements and stop

| Task | Three-state outcome | Classification / remaining input |
|---|---|---|
| B0 closed base | ESTABLISHED fibre obstruction persists; native bracket evaluation UNDETERMINED | Spatial boundary removed, not native A21/B2/K/L_s computation or fibre realization |
| B1 box symmetries | ESTABLISHED connected translations only | No local lapse/shift family; charges and gauge status UNDETERMINED |
| B2 conical reference | RULED OUT finite unweighted complete-dilation family; compact local rotation control survives | Global torus symmetry not enlarged; moving/asymptotic references UNDETERMINED |
| B3 phase space | ESTABLISHED potential and free-trace counterterm obstruction | Trace domain/corners/edge dynamics, actual ranks and charges UNDETERMINED |
| B4 positivity | Unrestricted local Witten transfer RULED OUT; admitted/reduced route UNDETERMINED | Needs common charge-spinor map, admissible elliptic/coercive domain and sign control |

What must be supplied versus computed:
1. **Compute from owned action:** actual A21 and B2_R on the native branch and the fibre integrals in Omega; K,L_s and chi; normal boundary Euler coefficients on T_w; then the full preserved constraint chain. Calling these absent source formulas would be false. This packet has not completed these calculations.
2. **Specify/derive as new boundary input:** exact regulator or transported embedding, allowed traces/variations at fibre faces and time corners, flux/charge integrability law, and treatment of null faces. If the representative is relaxed, include epsilon variations and their boundary terms. The bulk variational principle supplies constraints on this input, not a unique physical choice.
3. **If edges:** a natural embedding/frame realization with symplectic matching and any added fields counted; kinematic covariance alone is insufficient.
4. **For physical positivity/transfer:** a common reduced bosonic/fermion domain and readout/current/charge map, with propagated constraints, a physical reality/adjoint and an actual nonnegative identity. No norm fitted to the answer.

Lapse and all tilts remain UNDETERMINED; no first-class premise exists for the HKT comparison, and no full bracket rank or physical degree count is reported. Trace remains split as in wave3. Priorities02/03 remain gated; the explicit boundary packet is exhausted, not continued silently. The next decision-relevant calculation is the native A21/B2 contraction and free-boundary covector on T_w for a precisely stated trace realization, not another principal-nullity or positivity-ruler search. Null-boundary work stays deferred: no universal exclusion of compatible timelike/spacelike realizations was proved. The round control has mixed/null normals and is not an example of an everywhere-timelike or everywhere-spacelike boundary. Revive only on its stated stronger evidence.

Linkage: native measure limits symmetry-preserving references; the same first-order action supplies both boundary potential and the obstruction to a free-trace counterterm. No object simultaneously solves constraints and positivity. All physical choices0; SOURCE, ledger and pillar grades unchanged. B4's principal sign is K95-specific; boundary variation/integrability algebra holds for the stated form-degree/action class. Exact toy/full checks, limited Lean lemmas and three internal reviews support only the displayed mathematics. No functional boundary PDE, full Iyer–Wald charge or physical energy theorem is machine-verified.
