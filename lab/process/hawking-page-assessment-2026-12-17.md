---
status: process
doc_type: assessment
created: '2026-12-17'
tier: T3
program_target: LB-CLASS
basis_commit: 5d7883bd9e44ed710515024bca0561917a4aa6f7
claim_effect: none
---

# Hawking–Page: coupled elimination, saddle selection and what GU can test

Authority: Joe, direct chat 2026-12-17: read the paper, check owned work, execute cheap tests and preserve useful connections.

program_target: LB-CLASS; tier: T3; expected_delta: primary-source assessment, exact reference controls and gated follow-ups; actual_delta: six connections typed, three reference controls completed, three follow-up pointers retained.

**GU-COMPARATOR-ROUTING:** Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`; [lab/methods/source-native-comparator-routing.md](../methods/source-native-comparator-routing.md). Literature and auxiliary finite controls are not native GU evidence. K95 remains held; K77 only existing control/SOURCE material. No scientific counter, matrix cell/intersection, forecast trial, grade, ledger verdict, SOURCE status, cap, bet, priority or physical choice changes.

**Result:** the strongest usable connection is the distinction between a coupled system and the response obtained by eliminating one block. A response pole need not survive in the coupled system. The fold analogy is useful only after separating branch birth from action comparison and thermal dominance. These sharpen existing work; they do not establish a GU black-hole transition or supply its missing positive state.

## 1. Primary source and credibility boundary

[LITERATURE: *The Hawking–Page transition at weak coupling*, v1, 2026-11-07](https://hexagonmath.org/2611.00175v1), [PDF](https://hexagonmath.org/pdf/2611.00175v1), contributed by Anthropic. The paper reports a negative effective quartic coefficient in weakly coupled, large-N N=4 SU(N) Yang–Mills on S³. It infers a first-order deconfinement transition in that class, compatible with the strong-coupling saddle pattern; it does not establish uninterrupted interpolation at intermediate coupling (§10). The crucial elimination uses a positive massive holonomy mode (§3.1). Scheme-dependent pieces must be combined consistently (§5.5). A pure-Yang–Mills benchmark discrepancy remains (§8.2); the integrability check was not blind and exposed a missing finite counterterm (§8.3). The provenance page reports AI authorship and human special-case checks. This assessment does not reproduce the three-loop calculation or certify it independently.

Read 2026-12-17; PDF SHA256 `9ef46fdb93337018a044e743f6f664136e86d30675da917dc3e5742de5c90a52`. Text extraction and visual inspection of PDF page11 were used. The [announcement](https://www.anthropic.com/research/claude-black-hole-physics) is dated November17, not an observational announcement of quantum black-hole changes. All repository owners below are pinned by this note's basis commit. The paper's claimed numerical coefficient is unnecessary for our exact controls.

## 2. Owner audit and dispositions

The [construction atlas](../../docs/construction-atlas.md) and [selection-rule ledger](../../docs/selection-rule-ledger.md) continue to own the construction and admission obligations. Search coverage includes the named December chains and older thermal controls, not a complete historical census.

| Connection | What already exists | Disposition / impact and difficulty |
| --- | --- | --- |
| Eliminate hidden modes before judging an effective coefficient | [D2 field-coordinate bridge](../../explorations/conditional-build/d2-field-coordinate-2026-12-13.md), [reduced symbol](../../explorations/conditional-build/d2-reduced-symbol-2026-12-16.md), [source resolvent](../../explorations/conditional-build/d2-source-resolvent-2026-12-17.md) | **ADAPT**, high interpretive value / low reference algebra. Do not repeat the Schur theorem. Add the explicit pole-versus-coupled-zero control below. |
| Pair birth versus preferred branch | [Certified fold](../../explorations/conditional-build/stationary-event-2026-12-11.md), [returning sheet](../../explorations/conditional-build/returning-sheet-2026-12-11.md), [fold-action proposal](five-proposals-assessment-2026-12-14.md) | **ATTACH**, medium validation value / bounded only after the action/Euler multiplier is authenticated. The generic fold is already owned. |
| Complete coefficient versus individual scheme pieces | Field-coordinate owner proves conditional full-block Schur invariance, including second-chain and boundary qualifications | **REUSE**, high hygiene value / low audit. No new theorem or permission to change the density. |
| Thermal holonomy and admissible moment domain | [Path-integral/automata assessment](path-integral-automata-assessment-2026-12-16.md), positive-state/domain obligations | **PARK**, potential high value / high construction cost. No owned identification of a current K95 thermal ensemble, compact thermal holonomy and controlled limiting family was found in these chains. |
| Constraint reduction and protected-sector checks | D2 algebraic normal-kernel reduction is owned; a full physical constraint reduction is not. [K2285 thermal control](../../explorations/conditional-build/k2285-thermal-centered-composition-2026-10-30.md) assumes a supplied positive Hilbert model | **ATTACH** to existing source-span/lower-term test. Thermal language in an older control does not build a native Gibbs state. |
| Regulator repair by independent identities | [Slice cocycle](../../explorations/conditional-build/slice-cocycle-2026-12-11.md), ROR-11/13 on integration and counterterms | **RETAIN with trigger**, medium/high conditional value / domain gated. A cutoff correction must follow an independently specified same-action identity, not be fitted to the desired sign. |

### What does not transfer

A group-integral singlet projection is not a positive physical state on the present K95 algebra. A connection stationary root is not a thermal saddle merely because both are called saddles. Coupling h=1/kappa is not temperature. A finite-dimensional branch fold is not a sharp thermodynamic limit. The action-to-operator/domain bridge, quantum state, measure and relevant limit would have to be supplied independently. None is adopted here; the capped exterior is untouched.

## 3. Cheap exact controls completed

Criteria were fixed before the probe: verify the three algebraic identities and reject their stronger, hypothesis-free versions. These are reference checks, not new native scientific trials. No numerical forecast is retroactively assigned. [Probe](../../tests/program-focus/hawking_page_comparator_probe.py), [certificate](hawking-page-comparator-certificates.json): **26 exact checks**, deterministic replay identical. SymPy verifies the polynomial/rational identities; the analytic explanations below specify their scope.

```gu-typed-objects
result: exact elimination and bifurcation reference controls
carrier: real scalar polynomial variables and finite three-component pencil LAYER=toy CHIRALITY=N/A
pairing: ordinary polynomial duality; source-pair W=diag(H,-4qH) ON=declared_carrier
real_structure: real coefficients; complex formal spectral parameter allowed
grading: polynomial order only; no native spinor or particle grading
action_owner: comparator -- reference polynomial, not a GU action candidate
target: elimination and saddle-event distinction MAP-TYPE=evaluation
```

### 3.1 The hidden sign is a real hypothesis

For the reference polynomial

    V(x,y)=a x²+d y²+2g x²y+c x⁴,   d != 0,

stationary elimination gives y=-g x²/d and

    V_eff(x)=a x²+(c-g²/d)x⁴.

For d>0 the correction is nonpositive. For d<0 it is nonnegative, and stationary elimination is not minimization over a stable hidden mode. The fixed controls g=2,d=±1 give corrections ∓4; g=0 gives zero. **ESTABLISHED in this reference class:** knowing the coupling alone does not fix the correction's sign. A general symmetric hidden block replaces g²/d by the associated inverse quadratic form; an indefinite inverse need not have either sign.

Native implication: use the actual source-pair contraction, inverse and domain. Do not infer a stabilizing or destabilizing shift from the word “exchange.” The source-resolvent owner already supplies such a contraction for its limited diagnostic, not a full D2 effective potential.

### 3.2 Three distinct events, exactly

A fixed mathematical normal-form control, not a proposed GU action, is

    F_a(x)=a x²-x⁴+x⁶.

As a decreases: nonzero stationary pairs are born at a=1/3, x²=1/3; their value is 1/27, above F_a(0)=0. Equal potential occurs later at a=1/4, x²=1/2; both that minimum and the origin still have positive Hessians. The origin loses positive Hessian only at a=0. Thus a fold does not certify equal potential or a stability loss at the competing branch. The two signs of x add a reflection degeneracy, not new GU branches.

**ESTABLISHED for the control.** This is neither a fit to GU nor an alternative native action. For W2, the certified fold and two h=1/12 solutions remain exactly what their owners state. [Both frozen sheets have certified growth](../../explorations/conditional-build/lc-two-sheet-spectrum-2026-12-13.md); lower stationary action, if found, would not erase that result or prove a physical vacuum. The earlier action-difference/3/2 proposal remains the appropriate owner, with its variational multiplier prerequisite. No thermal selection test has become ready.

### 3.3 An eliminated pole is not a full-system pole

Use a finite pencil matching the **algebraic pattern** of the source-resolvent diagnostic:

    P=[[0,4q],[1,0]], W=diag(H,-4qH), E=k I+z P,
    M=(0,z³)^T, N=(0,4qH z³),
    K=[[A,0,4qH z³],[0,k,4qz],[z³,z,k]].

Here q,k,H are nonzero, z is a formal derivative parameter, and A is an unspecified scalar entry. This is an auxiliary square matrix, **not the fibre-integrated native metric row**, not a GU action or a domain realization. P²=4qI and P^T W+WP=0. Away from det E=0,

    S=A-N E^-1 M=A-4qkH z⁶/(k²-4qz²),
    det K=A(k²-4qz²)-4qkH z⁶.

At q=1,k=2,H=1,z=1, det E=0 while det K=-8 for every A. The coupled inverse is regular there even though elimination through E fails. Conversely q=1,k=3,H=1,z=1,A=12/5 gives det E=5 and det K=0. Removing both mixed couplings restores the connection zero to the full determinant. These exact controls distinguish a choice of elimination pivot from a singularity of the coupled problem.

**ESTABLISHED for the finite pencil; native application UNDETERMINED.** The actual D2 metric equation integrates over the fibre and includes further terms. No actual coupled determinant has been computed here. In particular, the owned nonzero source with H=0 has a degenerate restricted Gram form; it cannot be treated as a faithful nondegenerate two-dimensional paired sector by substituting H=0 in this control. Extra dual directions and the actual domain must be retained. Formal z, real Fourier frequency and temporal growth are different readings that require the normal direction to be typed.

The generic determinant identity is already owned. The useful addition is its explicit connection to the latest source-pair response: a diagnostic pole is a place to inspect coupling and elimination validity, not a conclusion of physical instability.

## 4. Retained questions, readiness and counterfactuals

These entries are indexed in the existing [research opportunity register](research-opportunity-register.md). They are options, not a new queue or authority.

### ROR-42 — Coupled regularity at a partial-response pole

- **Disposition:** attach to U01 and the source-resolvent continuation; native hypothesis **UNDETERMINED**.
- **Impact/difficulty:** high / low finite audit already completed; medium local lower-term test, high full-domain conclusion.
- **First typable step:** check whether the actual lower background terms preserve the owned source-generated span. This is already the next native candidate, not a new competing direction.
- **Trigger:** specify the same background, complete local blocks and retained subspace; any full-inverse claim additionally requires fibre integration and a common domain.
- **Decision:** nonzero leakage invalidates a closed two-mode inverse for that full block; zero leakage permits a smaller exact calculation but does not alone give a physical resolvent. Once a legitimate coupled operator exists, inspect its kernel/reconstruction at the partial-block pole. A surviving coupled kernel versus a regular coupled solution distinguishes genuine singularity from elimination-pivot failure. Do not require a determinant for an infinite-dimensional operator.

### ROR-43 — Branch action ordering, attached to the existing fold proposal

- **Disposition:** preserve the existing proposal with a sharper interpretation; native ordering **UNDETERMINED**. No duplicate genericity test.
- **Impact/difficulty:** medium / bounded after the W2 reduced action/Euler multiplier, common normalization and boundary terms are authenticated.
- **First step:** use the certified fold null direction to compute the actual action normal-form coefficient and compare branch action values at common h. A nonzero coefficient supports the variational 3/2 law; absent multiplier or cancellation defeats that specific test, not the fold certificate.
- **Limit:** either sign leaves a thermal preference, physical state and dynamical stability unresolved. This does not outrank the current U01 bridge.

### ROR-44 — A genuine native thermal/holonomy comparison

- **Disposition:** park with the state/measure obligations; hypothesis **UNDETERMINED**.
- **Impact/difficulty:** potentially high / high and currently untyped.
- **Trigger:** a same-action physical state space or positive thermal functional, Hamiltonian/thermal evolution, compact holonomy observable, admissible moment domain and a justified limiting family. Reuse ROR-22/23; no new datum or compactification is authorized.
- **First step if triggered:** establish that the proposed order parameter and its effective functional belong to that same construction, then compare complete coefficients under legitimate variable changes. Missing any bridge stops the comparison. A density or regulator change that changes the equations is a different conditional model, not scheme invariance.
- **Counterfactual:** a native thermal functional would materially increase this item's priority. Mere similarity of saddle diagrams, a fitted temperature or another finite toy would not.

## 5. Closeout

Three cheap reference controls are complete; field-coordinate invariance and generic fold claims were reused rather than rediscovered. Six connections were assessed, with three durable continuation pointers. Native thermal identification, full coupled pole behavior and W2 variational action ordering remain **UNDETERMINED**, each behind its named object. No new source theory, physical choice, cell movement or priority promotion follows.

The best next scientific test remains the actual lower-term source-span leakage check under existing selection, not a GU black-hole calculation. Ordinary B406 and subsequent LC407 precedence remain unchanged. This assessment contributes no scientific or bet run credit. No independent three-loop replication, independent specialist review or Lean certification is claimed for this T3 companion.

Validation: forecast, program-focus, frontmatter, canon-frontmatter, comparator routing, changed-path hygiene, routing links, conditional evidence and kill-target gates pass; all assessment links resolve. Typed-carrier audit retains the identical 81 pre-existing defects with no additions. The comparator routing baseline likewise retains its five pre-existing unclassified surfaces. No existing defects were silently repaired or described as a clean global audit.
