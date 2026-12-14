---
title: Fibre mirror identities and the split-reference fermion generator
status: exploration
doc_type: exact-coefficient-probe
created: '2026-12-14'
basis_revision: 1008087c4ebf02e308d179c8777f5e3420edf7d7
program_target: LB-CLASS
tier: T2
expected_delta: Verify corrected geometric identities and test one specified lifted mirror without selecting a state.
actual_delta: Geometric mirror verified with scope corrections; four proposed full-generator relations fail; both mirror sectors leak.
class_covered: Real Lorentz4 metric fibre, chosen timelike axis; completed frozen K95 E1920 zero-mode generator at the split reference with its full shape lower term.
premises:
- explorations/conditional-build/native-ambient-green-2026-12-03.md
- explorations/conditional-build/positivity-gate-2026-12-03.md
source_bridge:
  status: conditional
  reason: Repository-completed frozen operator and coefficient reflection, not a SOURCE physical state or the coupled D2 system.
kill_condition: A nonzero coefficient residual rejects only the specified mirror relation on this fixed generator; missing global maps remain UNDETERMINED.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# A geometric mirror exists; this generator does not preserve its sectors

**ESTABLISHED:** the trace-reversed fibre metric admits the fundamental symmetry `J_u=T_u R` once an unoriented timelike axis is supplied. The trace factor is canonical; the tilt split is observer-relative. **RULED OUT in the tested coefficient class:** its specified tensor–Spin lift `Q` satisfies none of `QLQ=±L, ±L sharp`, and neither Q eigenspace is invariant under the full split-reference generator. The principal symbol does transform correctly; the failure is in the retained shape-induced lower term. **UNDETERMINED:** physical-state/domain realization or exchange of the certified W2-sheet spectral clusters. This run does not test those different backgrounds.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Krein tangent geometry, a positive physical state, gauge reduction and evolution are different objects. K95 held; K77 only existing control. No datum, norm, density, action or boundary realization adopted; no grade, ledger verdict, SOURCE or priority change.

## Fixed question and verification

program_target: LB-CLASS; tier: T2; expected_delta: corrected identities and one specified operator relation; actual_delta: geometric identities verified with corrections, full-generator relations fail, both sectors leak.

[Preregistration](../../lab/process/fibre-mirror-preregistration-2026-12-14.json) was recorded before computation. One attempt contains geometry and one operator question, separately forecast. Geometry's **literal compound claim** was forecast E/R/U=0.10/0.85/0.05 because its claimed equivalence already looked too strong; outcome RULED OUT for that literal statement, not for the corrected identities. Operator relation E/R/U=0.35/0.55/0.10; outcome RULED OUT. Brier scores 0.035 and 0.335. The documentary datum assessment is not a forecast test.

[Exact probe](../../tests/program-focus/fibre_mirror_probe.py), [certificate](../../lab/process/fibre-mirror-certificates.json), [specialist review](../../lab/process/hostile-reviews/2026-12-14-fibre-mirror-review.md). Computation is rational Clifford arithmetic plus symbolic polynomial/trigonometric identities, not floating sampling. Adapted-basis verification is complemented by the tensor proofs below. Planted errors alter trace sign/coefficient, omit T, reverse covariance convention, and omit the form-slot lift. Setting the lower term to zero is a detection-power control: all four zero relations then pass vacuously. An initial implementation assumed a rational normalization; the raw Clifford product squares to32, so projector leakage was corrected to exact Q(sqrt2) arithmetic before acceptance. No operator or test criterion changed.

Reuse: [T01/T03/T10/T15](../../GEOMETER-VS-PHYSICS-OBJECTS.md), [DeWitt normalization](../gimmel-dewitt-normalization-ledger-2026-07-20.md), [configuration assessment](../../lab/process/configuration-space-priority-assessment-2026-12-14.md) already own the trace split, inertia and warning that a tangent map needs an operator lift. They are replicated controls, not new discoveries. New here: explicit conventions, datum ceiling, and the fixed native coefficient test. Target is the reflection-to-operator obligation in LB-CLASS; no matrix cell/intersection changes. One scientific run369→370, no bet credit or cap use.

```gu-typed-objects
result: tangent identities and one exact mirror intertwining probe
carrier: real Sym2(T*X) tangent fibre; separate complex E1920=(T*Y plus scalar) tensor S128 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: F,G,E_u on Sym2; direct primary-minus B0 on E1920 ON=distinct-carriers
real_structure: real tangent reflection; complex-linear even Clifford Spin lift; not November antilinear A
grading: Q plus/minus eigenspaces, not chirality, frequency or physical-state grading
action_owner: repository-completed frozen fermion grammar, split reference; not W2 stationary Jacobian, printed John connection equation or coupled D2 evolution
target: coefficient conjugation of L=-(A0)^-1 C MAP-TYPE=endomorphism-test
```

## A. Geometry, with the hypotheses repaired

Let tau=tr_g h, h0=h−tau g/4. Since F(g,h0)=0 and F(g,g)=4,

    F(h,h)=F(h0,h0)+tau²/4,
    G(h,h)=F(h0,h0)−tau²/4.

In an adapted Lorentz frame, F has four positive diagonal entries, three positive spatial off-diagonal entries and three negative mixed entries. Its inertia is(7,3); the trace-free complement is(6,3), so G has(6,4). Replacing g by−g changes neither F nor G. The raw tilt S0i has square−2; S0i/2 has square−1/2. The raw trace g has square−4; g/4 has square−1/4. These agree with the [owned normalized principal squares](positivity-gate-2026-12-03.md), but tangent squares and normalized differential-symbol squares are different maps: the latter are reciprocal raw Gram entries, not an identification of coefficient fields with derivative directions.

For `X=g^-1 S0i`, X is Euclidean antisymmetric and is not in o(g). Its congruence orbit has the proposed quarter/half-turn values. **Normalization correction:** its tangent at0 is `X^T g+gX=2 S0i`. To represent the original variation h, use `X_h=g^-1 h/2`. Likewise exp(sI) acts by g→exp(2s)g; the orbit g→exp(s)g uses exp(sI/2). Boost `Y=E0i+Ei0` lies in the stabilizer. The displayed boosted-tilt formula is correct. The three compact tilt generators do not commute; these are periodic individual orbits relative to a chosen Euclidean decomposition, not three independent circle coordinates or three conserved integer charges. A boosted tilt need not be a pure tilt in the original frame. The trace line is invariant.

For fixed coefficient1/2 in dimension n,

    R²h=h+(n/4−1)g tr_g h.

Thus R²=id on all Sym2 exactly for n=4 (positive integer dimension). In four dimensions R is F-self-adjoint and F-orthogonal; it reverses the trace and fixes trace-free tensors. This does not select dimension4 physically: coefficient2/n would be a trace reflection in every dimension.

For mostly-plus g and g(u,u)=−1, put `P=I+2u uflat`, `T(h)=P^T h P`. P is a g-isometry, P²=I, and T preserves g and trace. Therefore TR=RT. In the adapted frame T reverses the tilts alone and

    F(h,Tk)=tr(g_E^-1 h g_E^-1 k)=E_u(h,k)>0 for h=k!=0,
    g_E=g+2uflat tensor uflat,
    J_u=TR,  J_u²=I,  G(h,k)=E_u(h,J_u k),  G(h,J_u k)=E_u(h,k).

These are tensor identities, so the adapted computation proves them in every frame. **Mostly-minus correction:** u has norm+1, so use P=I−2u uflat and positive `g_E=−g+2uflat tensor uflat`. Uniformly, with epsilon=g(u,u)=±1, P=I−2epsilon u uflat and g_E=−epsilon g+2uflat tensor uflat. Merely retaining the mostly-plus P formula would not work.

**Covariance convention:** for an active Lorentz L define rho(L)h=L^-T h L^-1. Then

    J_(Lu)=rho(L) J_u rho(L)^-1.

If instead tensors transform by pullback h→L^T h L, the transported axis is L^-1u. The user's bare `L J L^-1` needs this induced tensor representation; J is10×10, not4×4.

**Claim3 narrowed:** each u gives a fundamental symmetry of the finite-dimensional real Krein space(Sym2,G). No positive definite form on the entire Sym2 representation is invariant under all Lorentz transformations: a null covector ell rescales under a boost, so the nonzero tensor ell⊗ell has a nonzero real boost weight; invariance of a positive norm contradicts that scaling. This is about this representation, not all representations of noncompact groups.

It is **not** true that every positive form or every fundamental symmetry is equivalent to a time-axis choice. All J_u send g to−g. A G-orthogonal hyperbolic rotation mixing the normalized trace with a positive trace-free direction conjugates J_u to a valid fundamental symmetry which no longer sends g to−g. The general compatible fundamental-symmetry family has dimension6×4=24; the time-axis subfamily has dimension3. Even arbitrary rescaling2E_u is positive and cannot equal E_v, since E_v(g,g)=4 for every v. The u-family is canonical **relative to an axis**, and u and−u give the same form. It neither selects a time orientation nor supplies a global time function. The complex ranks7 and6 of SO(9,5) and its maximal compact subgroup are separate arithmetic; real rank is5, not1, and no clock follows.

## B. One specified lift, one fixed native operator

Atlas node: completed frozen fermion operator, reference used in [native ambient Green](native-ambient-green-2026-12-03.md) and [native graph preservation](native-graph-preservation-2026-12-01.md). Carrier E1920 is15 slots of S128. Background: same-metric eta, split reference, zero independent connection insertion; shape/bending lower C is retained. No kappa-dependent John background is selected. Test is the exact uniform coefficient generator `L=−(A0)^-1 C` acting on the full complex finite carrier; no PDE boundary or closed Hilbert domain is inferred.

Extend J_u to the ambient tangent by identity on the four base directions. In the owner's raw adapted basis,

    j_a=+1 for a=0,...,9; j_a=−1 for a=10,...,13.
    S=(gamma10 gamma11 gamma12 gamma13)/sqrt32,
    Q=diag(j_0 S,...,j_13 S,S).

The raw negative squares are−2,−2,−2,−4. Thus S²=I, S gamma_a S=j_a gamma_a and Q²=I. Choosing−S only exchanges Q's labels and changes none of the four tested relations. This is a newly written explicit coefficient lift using the owned Clifford representation, not a new physical datum. It requires the specified ambient extension; the tangent identity alone does not specify every possible extension or an automorphism of metric points. No coordinate pullback on Y is silently included.

On a connection-coefficient one-form valued in End(S), the corresponding algebraic action is `(Q_conn Omega)_a=j_a S Omega_a S`. It preserves the pointwise primary-minus reality condition, since S sharp=S and S²=I; this is not a transformed connection including derivative terms when u varies. A local field transformation also requires derivatives of S and an actual base/fibre map.

**Owner distinctions:** primary-minus B0 is an indefinite pairing, not this involution. November A is antilinear and requires an equivariant regular reduction; Q is complex-linear. The real/reflection-fixed59-family is a W2 stationary-coordinate restriction, not E1920. The conventional full ambient Cartan/Clifford fundamental symmetry also reverses base-time0; the present extension leaves0 fixed. It is therefore not automatically the Baum-type positive spinor symmetry. No equality with any of these objects is claimed by matching names.

For every a the probe verifies **ESTABLISHED** `Q A^a Q=j_a A^a`. Principal covariance is exact. It does not mean Q commutes with the full PDE at fixed derivative coordinates: vertical negative derivatives change sign. The test below retains C, instead of declaring zero lower coefficients.

Here star is specifically `sharp`: the finite coefficient adjoint for B0, whose one-form weights are1/s_a and scalar weight−1, and whose blade sign is(−1)^{r(r+1)/2}. It is not an integration-by-parts adjoint or an assumed positive Hilbert adjoint. Residual is QLQ minus the stated right side; blade masks use the owner's raw numbering.

| Proposed relation | Exact nonzero terms | First residual (row,column,blade mask; coefficient) |
|---|---:|---|
| QLQ=+L | 94 | (0,0,1026;11/24) |
| QLQ=−L | 211 | (0,1,20;−11/24) |
| QLQ=+L sharp | 544 | (0,1,20;−11/48) |
| QLQ=−L sharp | 542 | (0,0,1026;11/24) |

The lower generator contains both mirror-odd and mirror-even terms: the (0,0) blade1026=gamma1 gamma10 changes sign, whereas (0,1) blade20=gamma2 gamma4 does not; both have L coefficient−11/48. Thus neither pure commutation nor pure anticommutation can hold. The coefficient certificate is authoritative for these counts. A second implementation obtains conjugation by multiplying each blade and slot by its sign, independently of Clifford multiplication; it agrees exactly. Full-operator equality fails in the shape lower term, despite correct symbol covariance. Erasing C makes every proposed relation vacuous and is explicitly not the tested construction.

With P±=(I±Q)/2, both P−LP+ and P+LP− are nonzero: their rational part at(0,0,1026) is−11/96. Hence neither fixed/positive-eigenvalue sector is invariant. “Q-positive” means an eigenvalue label here, not positivity of B0 restricted to it. No physical positive sector follows.

**Spectral consequences:** none of the proposed pairings is forced by this Q on this L. A complex-linear commuting involution alone would only split invariant sectors; anticommutation would pair lambda with−lambda. Similarity to ±L sharp would pair spectra with ±conjugate(lambda), without by itself forcing reality. The November antilinear A uses different conjugation rules. Whether Q maps particular certified growing/decaying eigenclusters of either W2 sheet remains **UNDETERMINED**: missing adapter is this lifted reflection on those backgrounds and their spectral projectors. Full-generator failure rules out a universal exchange identity here, not every accidental paired eigenspace.

Under a passive change of coefficient frame, transporting the evolution covector and the same uniform sector as well as all coefficients, the generator and Q conjugate, so the residual's nonvanishing and sector leakage survive. A new evolution direction or a different homogeneous sector is not this basis change. Changing u alone while holding the numerical generator fixed is a different test, not performed. No all-u parity exclusion follows, and spacetime-dependent u adds derivative terms. The sign of u makes no difference to J_u; Spin-lift sign exchanges labels only.

## C. What three functions would and would not supply

For one fixed metric field g, locally a unit timelike vector has three continuous components. The positive form needs only its **unoriented line**; a global unit vector additionally requires a time orientation/global section. A local choice is not a global foliation, hypersurface orthogonality or monotone clock. Given g, the special Riemannian metrics `g_E` above correspond to such axes; arbitrary Riemannian metrics do not.

**Full-fibre qualification:** u(x) timelike for the section metric g(x) need not be timelike for every metric y in the fibre. The quarter-turn metric in Part A makes the same e0 spacelike. Positivity throughout the full Lorentz fibre therefore needs a prescription u(x,y), a restriction to metrics for which the chosen axis is timelike, or another proved transport construction. A three-function field on X alone does not supply that extension. None is chosen here.

| Rule-ledger obligation | Contribution from u | Still required |
|---|---|---|
| Positive kinematics | ESTABLISHED positive E_u on ten tangent directions | A physical algebra/star/state on the actual fields; derivative directions are not ten field coefficients |
| Same-action adjoint/current | A test reflection and candidate comparison form | Action-derived conserved/dissipative current and its domain; the selected native parity fails |
| Evolution preservation | None established by choosing an axis | Full operator/interaction and transport identities, including derivatives of u |
| Boundary/interface | None | Admitted solution traces, differentiable charges and exterior estimates |
| Observer/readout | Frame for a local decomposition | Descent, invariant readouts and common state interpretation |

[Rule ledger](../../docs/selection-rule-ledger.md), [physical constraints](physical-state-constraints-2026-12-03.md), [faithful reduction](faithful-reduction-2026-12-08.md) already separate these burdens. A post-hoc moving positive form exists even for unstable finite flows, so u-dependent positivity is not a stability certificate. The section supplies g, not a Lorentz-invariant preferred u. The split fixture supplies e0 as a calculation frame, not a dynamically selected congruence. No cited stationary owner derives a physical u-field. That selection is UNDETERMINED. Its hypothetical continuous three-function cost is not a demonstrated minimum for the full missing rule, and nothing is adopted or charged to the physical-choice budget.

**Coordinate caution confirmed with a qualification:** natural lifts of base diffeomorphisms act on x and y through derivatives of the base vector field; these jets can act nontrivially on the fibre. Counting four functions alone proves neither too few generators nor a quotient. Covariance transforms fields and coefficients; it does not force each solution to be constant along tilts. Actual constraints, charges and reduction remain necessary.

## Closeout and next condition

The corrected geometric identities are **ESTABLISHED**, and the universal equivalence “all positive forms are time-axis choices” is **RULED OUT**. The specified mirror is **RULED OUT as an invariant parity sector for this one full frozen generator**; no broader physical route is excluded. The outstanding physical-state/current/domain requirements remain **UNDETERMINED**. This note is linked from the existing atlas assessment field without retyping its nodes/edges or the rule ledger's statuses.

The most informative continuation of this idea is the **same-action covariant transport/current obligation**, including how u and its Clifford lift vary, rather than another choice of constant parity. This is a dependency pointer, not a reopened cap or a priority change. The separately selected all-clock sign189 continuation remains unchanged. Plain English: the geometry gives a clean way to turn the fibre form positive after choosing a time axis, but the actual lower-order dynamics does not preserve the mirror's two halves. That separates a useful geometric tool from the missing physical selection rule.

## Owner revision pins

- `GEOMETER-VS-PHYSICS-OBJECTS.md` at `2b881a6a633b350aa6f33db22283076c15ebc894`.
- `docs/selection-rule-ledger.md` at `6ab94998e95e568f60d201e3908256badc1bcefd`.
- `explorations/conditional-build/faithful-reduction-2026-12-08.md` at `7c5ab3cb4a50e8b5536be5ab8d98bc8c0bf2b53f`.
- `explorations/conditional-build/native-ambient-green-2026-12-03.md` at `bd06e55bcdf466d04c2edc94fc53fb328a68bef8`.
- `explorations/conditional-build/native-graph-preservation-2026-12-01.md` at `f2ef793840d072836d24136b6e6a4f2d8bddd4da`.
- `explorations/conditional-build/physical-state-constraints-2026-12-03.md` at `17d1d2da00dbe8c5b3ee14bc809fa940fd78fc09`.
- `explorations/conditional-build/positivity-gate-2026-12-03.md` at `bd06e55bcdf466d04c2edc94fc53fb328a68bef8`.
- `explorations/gimmel-dewitt-normalization-ledger-2026-07-20.md` at `43c66e3b5d61bd931462faf2cc11a65cc755ca85`.
- `lab/methods/source-native-comparator-routing.md` at `5a17622fa28b3f8881cd57cb9d7989bcd466eb1d`.
- `lab/process/configuration-space-priority-assessment-2026-12-14.md` at `1008087c4ebf02e308d179c8777f5e3420edf7d7`.
