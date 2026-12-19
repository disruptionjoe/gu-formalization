---
status: process
doc_type: assessment
created: '2026-12-19'
tier: T3
program_target: LB-CLASS
basis_commit: 9c8e0dc43b791d3a9066f71eba74a60f4ed627e2
claim_effect: none
---

# Causal structure, volume and the corrected conformal-ray hypothesis

Authority: Joe, direct chat 2026-12-19: preserve the connection and corrected hypothesis, check prior owners, execute cheap useful checks without reopening capped work.

program_target: LB-CLASS; tier: T3; expected_delta: deduplicated geometric connection, exact reference controls and scoped continuation; actual_delta: prior causal/volume owner recovered, geometric separation checked, and the owned Kerr–Schild exception attached to the conformal-ray interpretation.

**GU-COMPARATOR-ROUTING:** Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`; [lab/methods/source-native-comparator-routing.md](../methods/source-native-comparator-routing.md). Literature and pointwise geometric controls do not supply GU dynamics. K95 held; K77 only existing control/SOURCE material. No scientific counter, forecast trial, matrix cell/intersection, grade, ledger verdict, SOURCE status, cap, bet, priority or physical choice change. This is a documentary companion with known-answer checks; LC411 remains the next ordinary scientific slot.

**Result first.** Causal structure plus volume is already in W151, not a new proposal. The useful connection is to distinguish three objects: **light-cone shape**, **volume/trace scale**, and **the D2 leading coefficient**. They are not interchangeable. In particular, an already-owned Kerr–Schild zero of that coefficient has unchanged volume but changed light cones relative to the fixed reference metric. Thus even volume plus vanishing of that coefficient does not recover the reference causal geometry. This is a coefficient statement, not a black-hole solution or an admitted state.

## 1. Owner audit: reuse and corrections

All repository pointers are read at the basis commit above; no claim of exhaustive historical coverage.

| Connection | Existing owner and exact scope | Disposition |
| --- | --- | --- |
| Order determines conformal geometry; volume fixes scale | [W151](../../explorations/W151-gr-and-c-emergence-from-records-2026-07-14.md), §§1–2, explicitly imports Malament/BLMS and leaves volume identification conditional | **REUSE.** Do not register it as a newly discovered theorem or repeat its stochastic counting control. |
| Native causal-order and orientation bridge | [Time-orientation assessment](../../explorations/time-orientation-home-for-the-orientation-datum-2026-08-04.md); [object routing T01–T04](../../GEOMETER-VS-PHYSICS-OBJECTS.md) | **ADAPT.** W151's wording that the ambient (9,5) cone itself supplies the causal order does not verify the Lorentzian theorem's hypotheses. Do not transfer that historical sentence to current K95 dynamics. |
| Trace/shape separation and fibre inertia | [Fibre mirror](../../explorations/conditional-build/fibre-mirror-2026-12-14.md), §A; [DeWitt normalization](../../explorations/gimmel-dewitt-normalization-ledger-2026-07-20.md) | **REUSE.** Fixed volume means trace-free tangent variations, whose form still has inertia (6,3). This is not removal of differential directions by a proved gauge constraint. |
| Conformal-only cancellation | [Cone decision](../../explorations/conditional-build/d2-cone-decision-2026-12-15.md), Theorem 2 | **KEEP ONLY ITS CLASS:** integrable positive measures supported on positively co-diagonal metrics. Full-fibre all-clock cancelling regions also exist at leading order. |
| Non-conformal pointwise zeros | [Spectral form](../../explorations/conditional-build/d2-spectral-form-2026-12-15.md), Theorem A; [regulator-class assessment](../../explorations/conditional-build/d2-regulator-class-2026-12-16.md), §6 | **ATTACH decisive countercontrol.** Kerr–Schild metrics have the whole leading coefficient zero. The near-section zero set of one separating functional is larger still; a functional zero is not automatically a whole-coefficient zero. |
| Physical rule and construction transfer | [Selection-rule ledger](../../docs/selection-rule-ledger.md), [construction atlas](../../docs/construction-atlas.md) | **PRESERVE.** No order/volume observation map, solution domain, physical regulator, current or positive state is supplied by this assessment. |

### Primary-source check (LITERATURE)

Read David Malament, [*Classical Relativity Theory*](https://sites.socsci.uci.edu/~dmalamen/bio/papers/GRSurvey.pdf), propositions 1 and 15 (printed pp.5–6 and45), 2026-12-19. Proposition15 assumes temporally oriented, past- and future-distinguishing Lorentzian spacetimes and a bijection preserving chronological precedence in both directions. It yields a conformal diffeomorphism. Proposition1 relates Lorentzian conformal geometry to the timelike curves and unparameterized null geodesics. These results are not statements about a general signature-(9,5) carrier. Positive conformal rescaling alone does not select time orientation. Supplying volume is an additional elementary step, shown below; no counting measure or quantum interpretation is imported.

The existing atlas separates the observed four-dimensional metric from the ambient metric bundle. Apply the theorem to a specified Lorentzian observed spacetime after its relevant hypotheses are established, not directly to Y14. The old W151 inference is retained as history, with this current applicability boundary; no historical ledger status is changed.

## 2. Cheap exact checks: criteria and evidence

Before running: verify the standard cone/scale/volume identities; reject volume-only positivity and coefficient-zero-as-same-cone inferences using fixed examples; replay the old native zero through the existing coefficient implementation. These are known-answer/reference checks, not prospective native scientific trials. No retrospective forecast or Brier score. [Probe](../../tests/program-focus/causal_volume_reference_probe.py), [certificate](causal-volume-reference-certificates.json): 35 grouped exact checks, including all210 curvature-bilinear entries at each of three metrics. Grouped checks and matrix entries are not independent discoveries. Deterministic replay must reproduce the certificate exactly.

```gu-typed-objects
result: known-answer Lorentzian geometry controls and reuse of an owned leading D2 zero
carrier: real Sym2(T*x), dim10, at a fixed four-dimensional Lorentz reference; native replay on 20-dimensional algebraic curvature LAYER=observed+ambient BRIDGE=pointwise-reference-only CHIRALITY=N/A
pairing: trace-reversed fibre tangent form and existing D2 curvature bilinear coefficient, distinct forms ON=stated-carriers
real_structure: real symmetric metrics; exact rational or symbolic arithmetic
grading: pointwise tensors; D2 replay leading order-h metric derivative degree4 only
action_owner: repository-construction -- unchanged D2 coefficient implementation, no varied action or new candidate
target: separate causal shape, volume and coefficient cancellation MAP-TYPE=not-a-map
```

### A. Light cones leave one scale; volume fixes it

**ESTABLISHED, standard geometric identity.** In an adapted frame eta=diag(-1,1,1,1), let b be any symmetric form with the same null cone. Testing b on e0±ei gives b0i=0 and bii=-b00. Testing e0+(3/5)ei+(4/5)ej gives bij=0 for spatial i≠j. Thus b=a eta. With the held signature convention a>0. Nine null-vector equations have rank9 on the ten coefficients; their kernel is exactly the scale line. These finite vectors prove necessity; a multiple of eta supplies sufficiency for the full cone.

For a smooth positive rescaling g'=a g=Omega²g in four dimensions,

    det(g') = a^4 det(g),    dV(g') = a² dV(g) = Omega^4 dV(g).

Given [g] and a strictly positive target volume density nu, the unique representative is

    g_nu = (nu / dV(g))^(1/2) g.

The density ratio is a scalar, so the expression is independent of the initially chosen representative. Absolute scale still depends on the normalization of nu; knowing volume only up to a constant leaves a constant rescaling. This is reconstruction from data, not an action-derived choice of that data.

### B. Fixing volume is not fixing positivity

**ESTABLISHED, standard differential identity and owned inertia replay.** For a tangent h,

    delta log dV_g[h] = (1/2) tr(g^-1 h).

On h=(tau/4)g the result is tau/2. Fixing volume removes that trace tangent; it does not restrict the remaining nine directions to a positive subspace. The owned trace-free fibre form has inertia (6,3), with the three tilt directions still negative. The combined null-cone and volume differential constraints have rank10, whereas volume alone has rank1. Neither calculation is a canonical constraint reduction or a positive state-space construction.

Do not identify dV_g on X with the native fibre density rho(y)d10y, rho(y)=8|det y|^-2. They live on different carriers even though both formulas contain a determinant.

### C. Same volume and zero coefficient can coexist with changed cones

**ESTABLISHED as an owned-coefficient replay plus standard rank-one identities.** Fix a null covector k=(1,1,0,0)^T relative to eta, and set

    y = eta + c k k^T,      c=1/2 for the exact witness.
    K = eta^-1 k k^T,       K²=0,       eta^-1 y = I+cK.

The determinant lemma gives det y=det eta=-1 for every real c. The path remains Lorentzian: it is nondegenerate and connected to eta. But for v=(1,0,1,0)^T,

    eta(v,v)=0,             y(v,v)=c.

Thus the light cones differ in the fixed comparison. At c=1/2 the reference time vector and time covector remain timelike. The relative operator has a nonzero nilpotent part and is not diagonalizable, so the witness is outside the positively co-diagonal hypothesis. Its base volume density and native fibre density agree with eta's respective values, without identifying those two measures.

The spectral-form owner already proves F(y)=0 for these Kerr–Schild metrics. The probe reuses the existing native Form implementation and confirms all210 entries vanish at this witness. The intermediate sharp-curvature matrices are not all zero. Zero quadratic coefficient is not the claim that the full response vanished. A separate equal-volume, positively co-diagonal control diag(-4,1/4,1,1) has nonzero coefficient (20 nonzero entries), so equal volume alone explains neither outcome. The conformal control 2 eta has coefficient zero and changed volume.

This is not a GU Kerr black hole. No x-dependent solution, evolution, horizon or physical equivalence is constructed. At a single point arbitrary Lorentz forms can be related by a frame change; this test compares the ordered pair (eta,y), transporting both under a simultaneous frame change. It does not treat a coordinate relabeling as a new universe.

## 3. Retained hypothesis and first useful test

**ADAPT — UNDETERMINED:** on a declared same-action solution family, which metric changes invisible to the leading D2 coefficient remain invisible to the complete operator and to owned observed readouts? Keep the conformal ray and the already-owned null rank-one family as distinct controls. Do not require the answer to select causal geometry or scale gauge.

| Follow-up | Impact / difficulty | Trigger and deciding evidence |
| --- | --- | --- |
| Observed causal/volume reconstruction bridge, attached to W151 and ROR-05 | High conceptual relevance / low identity checks complete; high native bridge cost | A named same-action observed Lorentzian solution/readout that supplies chronological order and a normalized volume density. Verify the causal hypotheses and reconstruction without importing a state or counting law. Failure of those hypotheses stops that transfer, not GU. |
| Persistence or lifting of conformal and null rank-one coefficient zeros | High discriminatory value / medium-to-high, inputs not yet all owned for the solution claim | Authenticate a full finite-h coefficient or coupled operator on the same background/domain, then compare its action on these fixed families with all dependencies retained. Nonzero terms lift leading blindness; zero terms at one order require a preservation/identity proof before being called a protected sector. This is an existing D2 continuation, not a new packet. |
| Scale as gauge or physical datum | High conditional value / gauge and readout obligations unresolved | A same-action Weyl identity with boundary/domain preservation, or an owned observable that distinguishes scale. Kinematic cone equivalence and a negative trace square alone decide neither. Reuse object-routing T03 and the rule ledger; no parity/constraint retest here. |

No additional unrestricted "conformal only" test is proposed: the owned Kerr–Schild zero and global balances already defeat that extension. No new physical datum, regulator, boundary realization or causal-order rule is adopted. The finite-h/exterior caps stay closed, scientific slots unchanged. Opportunities are indexed as attachments in the [existing register](research-opportunity-register.md), not promoted above the current plan.

## 4. Closeout

The causal/volume insight is preserved with its July owner and correct four-dimensional hypotheses. The cheap checks expose the sharper lesson: volume and light-cone shape are independent, and the leading D2 coefficient is blind to some shape changes as well as conformal scale. The corrected next question is therefore about lifting that blindness in the same action, not declaring the conformal ray to be the physical fibre. Physical positivity, solution-domain existence and finite-coupling protection remain UNDETERMINED; no black-hole or singularity conclusion follows.

Review: a read-only mathematical specialist accepted the scoped identities and reference-code logic, with one section-pointer correction applied (fibre-mirror §A). The reviewer did not rerun the probe or independently authenticate the external PDF; the lead performed both primary-source inspection and exact replay. This is internal review, not external validation or Lean certification. The native calculation is a regression replay of the existing coefficient implementation.

Validation: exact probe/replay and certificate agree; program-focus, frontmatter population, routing, changed-path hygiene, relative links and conditional-evidence checks pass. The typed-carrier scan has exactly the same81 prior defects, with no additions; comparator routing retains its five historical unclassified surfaces. Initial formatting failures (required routing-path text and one map-type token) were corrected. The frontmatter inventory was advanced by exactly one new process document with every previous path/status unchanged. Scientific state, counters, bets, forecast records, rule ledger and atlas were checked unchanged.
