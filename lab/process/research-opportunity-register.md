# Research opportunity register

Backlog of candidate research moves, cut by **what each one depends on** rather than
by impact-if-successful. Impact ranking floats the standing blocker to the top and
reads as an instruction to go build it; the dependency cut shows what is actually
runnable. Each entry names its lane owner, what it would move, and its gate. The process
analogue is `lab/process/improvement-register-2026-08-03.md`; this is its
research-side counterpart, which did not exist before 2026-08-13.

**Binds nothing.** Entries are candidate work, not dispositions, not claim-status
changes, and not scheduling commitments. The executing wave and the owning lane
decide what runs. An entry appearing here asserts no verdict about GU.

**Why it exists.** Well-formed candidate agendas were being produced and then lost,
because the only places to put them were a chat message or a system-attention
exploration. Lanes hold *state*; this holds *options*.

## How to use it

- Before proposing new work, read this file and `CURRENT-STATE.yaml`. If the move is
  already an entry, reference its ID rather than restating it.
- Every entry names its **lane owner**. Work is executed under that lane's
  discipline and admission rules, not from this file.
- Entries are killed or completed in place with a dated line, never deleted.
- `tractability` is an estimate of agent-workflow accessibility only. It is not a
  probability of success and carries no scientific weight.

## Standing admission constraints (read before scheduling anything)

- **P-H29 / M-C2 gate:** truth-status research admits no new interior wave until the RB6/RB7/W177
  nulls are recertified with exact derivatives. Several entries below sit behind
  this and cannot simply be started.
- **Multi-writer protocol:** the scheduled cadence owns `NEXT-STEPS.md`, the
  conditional-build ledgers, and `lab/process/CURRENT-RESEARCH-CONTEXT.md`;
  `explorations/` is shared append-only staging. Side runs mount with
  `repo-session-sync.sh --scope`.
- **Trunk rule (2026-08-13):** scheduled progress and stewardship runs commit and
  push to `main`.

---

## Entries

Provenance: Joe direct chat, 2026-08-13, a ranked assessment of moves that would
most raise the assessed likelihood of the Observerse/GU-class picture. Filed
verbatim in substance, re-anchored here against `CURRENT-STATE.yaml`,
`CURRENT-STATE.yaml` and `NEXT-STEPS.md` at `06084deb`.

| ID | Move | Lane | What it would move | Tractability | Gate / status |
| --- | --- | --- | --- | --- | --- |
| **ROR-01** | Physical fermion/BV operator, owned by **the selected action**, producing half-asymmetric cohomology or a fermion projector that discriminates `W` / mirror / random 192s / `H640` / `832` without fitting the large trace-`Hq` fibre | 1 | The whole carrier-selection problem. Would convert connection-arena structure into something that actually *selects* a physical carrier | high effort, well-typed | **This is the live front, not backlog.** Verbatim the repo's `current_question`; `next_condition` prescribes it. Do not rerun `Hq` compatibility; do not apply the bosonic projector to fermion subspaces |
| **ROR-02** | Principal-*changing* action / `Q_B` owner with zero torsion class or controlled absorption through cubic/quartic order | 1 | The open half of the selected action's owner structure. Principal-*preserving* absorption is already universal; the changing case is not | high effort | **Explicitly typed a disjoint fallback in `next_condition`.** Genuinely parallel to ROR-01 by construction, so it is the strongest candidate for a non-colliding second track |
| **ROR-03** | Physical tangent / BV graph with a full Layer-0 fingerprint reset, shown consistent with existing stationary jets and Ward data | 1 | Closes the compositional gate truth-status research names as its next parallel gate | moderate; composition + type checking | Named in truth-status research's own summary. Layer-0 reset is the load-bearing part, not the composition |
| **ROR-04** | Close the remaining Clifford grades and the total residual of the selected action, beyond the exact `Cl2` second-layer pullback | 1 | Tightens the action's uniqueness | moderate; finite rank/linear algebra | Behind the P-H29 gate if it constitutes a new interior wave |
| **ROR-05** | Recover a clean projected Einstein / GR limit, or a controlled residual, from the selected action plus the observation map | 1 | Would connect the construction to the sector everyone checks first | moderate | Project current Euler/preboundary owners onto the metric sector under existing soldering. Note the standing caution: compatibility-on-an-imported-metric is not a derivation (`CORRECTION RFAIL-02/03`) |
| **ROR-06** | Certificate-backed dark-energy sign / no-phantom-crossing prediction tied only to the external orientation bit `sigma`, with no added free coefficients | 2 | A genuine falsifiable, on the lane whose job is falsifiables | moderate | prediction research is `blocked_on_internal_decision`; standing instruction is monitor exact reopen signals and **do not rerun DE-AMP**. Sequence behind that decision |
| **ROR-07** | Shrink the external generation datum (`tau ~ Z/3`) to a short discrete list compatible with anomaly inflow, index theorems, or the 2-primary blindness structure | 1 / 2 | Does not force three; shrinking the external choice set is the credible win | moderate; finite topological / rep searches | Must not be written as forcing three. The count is currently typed **accommodation, not prediction** |
| **ROR-08** | Formalize the newest Cartan-involutivity and torsion-absorption results in Lean, or raise existing Python certificates to machine-checked statements | 3 | Confidence in the construction surface itself | moderate; content is already exact and finite-dimensional | **Runnable now.** result-hardening research is green and operates on frozen results, so it cannot collide with truth-status research |
| **ROR-09** | Exhaustive adversarial hunt for counter-examples to the remaining antilinear / index-conservation claims in the Clifford-RS class, or a clean non-existence proof under stated assumptions | 3 | Solidifies the central located-not-forced structural law; the linear leg is theorem-grade, the antilinear side is only "no counter-example found" | moderate | **Runnable now**, same reason as ROR-08 |
| **ROR-10** | Demonstrate a measurable, certificate-reproducible improvement on the public parsimony ledger versus SM+GR+LCDM, once a candidate source-action packet exists | 2 / 3 | External persuasiveness; a checkable win beats internal claims | low once the ledger is automated | Gated on a candidate source-action packet existing, so downstream of ROR-01/02 |

## Dependency cut (read this before ranking by impact)

**CORRECTION 2026-08-13, Joe direct chat.** The first version of this file ranked by
impact-if-successful, which floats GU's unbuilt source action to the top and reads
as an instruction to go build it. That is the wrong steer and it rested on a
conflation. The register is re-cut by *what a move depends on*.

**`the selected action` is not GU's source action.** They are different objects.
The selected action exists and is what `explorations/conditional-build/` (500 files)
has been working on for months. GU's own source action is unbuilt and gates
*promotion of conditional results to physical claims* — it does not gate the
construction work itself. `CURRENT-STATE`'s `current_question` asks whether **the
selected action** can produce a half-asymmetric cohomology, which is conditional-build
work, not source-action work.

**Standing strategy (Joe, 2026-08-13): do not turn the repo back toward building the
source action.** Build conditionally, accumulate structure that is valid conditional
on it, and let the blocker stay blocked.

### Buildable now, no source action required

| ID | Why it is unblocked |
| --- | --- |
| ROR-01 | Operates on **the selected action** and the physical BV/domain complex, both of which exist. It is the live front for that reason |
| ROR-02 | Principal-changing I2B work is typed a **disjoint fallback** in `next_condition`; it is a second conditional track, not a source-action build |
| ROR-03 | Composition and Layer-0 type checking over existing stationary jets and Ward data |
| ROR-04 | Finite rank / linear algebra on the **selected** action's residual carrier |
| ROR-05 | Projection of existing Euler/preboundary owners under existing soldering |
| ROR-07 | Finite topological and representation searches; touches no action |
| ROR-08 | Lean formalization of results that are already exact and finite-dimensional |
| ROR-09 | Adversarial search over an existing class |

That is eight of ten runnable without the blocker.

### Gated

| ID | Gate |
| --- | --- |
| ROR-06 | prediction research's open internal decision, plus the standing do-not-rerun-DE-AMP instruction. Not a source-action gate |
| ROR-10 | Needs a candidate source-action packet to compare against, so it genuinely sits downstream |

### Remaining honest notes

**ROR-08 and ROR-09 are the safest parallel track**, because result-hardening research hardens frozen
results and by construction cannot contend with truth-status research's live work. ROR-02 is the
strongest *second construction* track, because the repo already typed it disjoint.

**Several of these could produce clean negatives that lower the assessed
likelihood.** That is the point, and a negative filed as a negative is a success of
this register, not a failure.

**What stays blocked is promotion, not construction.** Conditional results remain
conditional until the source action exists. Nothing here licenses promoting a
conditional build to a physical claim, and the P-H29 exact-derivative rule and the
two-phase canon promotion contract both still apply.

## Maintenance

- Add entries with the next `ROR-nn`. Never renumber.
- On completion or kill, append a dated line to the row's Gate/status cell with the
  artifact reference. Do not delete rows.
- Re-anchor the table against `CURRENT-STATE.yaml` and `CURRENT-STATE.yaml` whenever a
  lane's rank-one changes; a stale opportunity register is worse than none, and the
  repo's own audit meta-pattern is honest artifacts with optimistically stale
  coordination surfaces.

## 2026-12-16 — deferred geometry capture

Current selection is governed by CURRENT-STATE program_focus; earlier rankings above are historical. These are retained possibilities, not selected work. All native hypotheses are UNDETERMINED. No scientific or priority change. Detailed premises, owners and trigger/kill conditions: [assessment](deferred-geometry-hypotheses-2026-12-16.md).

| ID | Opportunity | Impact | Difficulty / readiness | Disposition |
| --- | --- | --- | --- | --- |
| ROR-11 | [Covariant fibre integration](deferred-geometry-hypotheses-2026-12-16.md) | High | Medium; domain gated | Attach to the existing integration continuation |
| ROR-12 | [Fibre spectral admission](deferred-geometry-hypotheses-2026-12-16.md) | Medium/high | High; operator/domain gated | Retain a spectral question, correct the normalization claim |
| ROR-13 | [Counterterm freedom and datum cost](deferred-geometry-hypotheses-2026-12-16.md) | Medium | High; prescription gated | Park with H-G1/T-G3 pointers |
| ROR-14 | [Asymptotic classification before resurgence](deferred-geometry-hypotheses-2026-12-16.md) | Medium | Low documentary; high for Stokes data | Retain a cheap prerequisite audit |
| ROR-15 | [Gauge orbit versus readout defect](deferred-geometry-hypotheses-2026-12-16.md) | High | High; full generator/readout gated | Attach to existing admission and relational-readout work |
| ROR-16 | [D2 equivariance including its domain](deferred-geometry-hypotheses-2026-12-16.md) | High | Medium/high; domain gated | Attach to the action-to-operator bridge |
| ROR-17 | [Observer-relative spectral admission](deferred-geometry-hypotheses-2026-12-16.md) | High | High; reduced operator gated | Attach to PL4 and existing CW/transport questions |
| ROR-18 | [State folium as a weaker comparison](deferred-geometry-hypotheses-2026-12-16.md) | Medium | High; state/algebra gated | Park as a state-comparison follow-up |
| ROR-19 | [Anomaly reopening discriminator](deferred-geometry-hypotheses-2026-12-16.md) | Conditional high | High; changed content gated | Reuse existing anomaly work; do not repeat it |
| ROR-20 | [Arithmetic resonance sums](deferred-geometry-hypotheses-2026-12-16.md) | Low now; conditional mathematical value | Unknown; sum identification gated | Retain as a low-priority comparator |

## 2026-12-16 — path-integral and automata comparators

All native identifications UNDETERMINED. No active priority or dispatch change. These entries index existing hypotheses where applicable; full premises, owners and trigger/kill criteria are in the [assessment](path-integral-automata-assessment-2026-12-16.md).

| ID | Opportunity | Impact / difficulty | Disposition |
| --- | --- | --- | --- |
| ROR-21 | Multi-time consistency | High / native generator-domain gated | Attach to existing PL4; no duplicate hypothesis |
| ROR-22 | Fibre measure and path-measure bridge | High clarity / low typing, high construction | Attach to ROR-11/13; reject automatic identification |
| ROR-23 | Reflection-positive correlation kernel | High conditional / kernel gated | Park exact Gram test behind a same-action kernel |
| ROR-24 | Lorentzian thimble prescription | Medium-high conditional / high, cycle gated | Park; convergence is not physical positivity |
| ROR-25 | Quantum automaton continuum adapter | Low immediate / high bridge cost | Park comparator; unitarity already assumes positive quantum structure |

## 2026-12-16 — robust gluing and cryptographic comparators

Native hypotheses UNDETERMINED; no active priority change. [Assessment](robust-gluing-cryptography-assessment-2026-12-16.md) supplies owners, corrections, complete triggers and stopping criteria.

| ID | Opportunity | Impact / difficulty | Disposition |
| --- | --- | --- | --- |
| ROR-26 | Robust positive completion with quotient relations | High / finite theorem medium, native bridge gated | Attach PL3; no duplicate triangle |
| ROR-27 | Instantaneous versus trajectory hiding | Medium / low finite reuse, native gated | Reshape commitment as observability |
| ROR-28 | Resource-bounded observational equivalence | Medium / high definition cost | Park behind tests, encoding and preservation |
| ROR-29 | Native nonlocal-game adapter | Low immediate / high bridge cost | Reuse Bell/algebra gate |
| ROR-30 | Standalone exact certificate verification | Medium tooling / low for named witness | Reuse existing certificates; trigger a specific verifier gap |

## 2026-12-16 — Helly, causality and merge order

[Assessment](helly-causality-merge-assessment-2026-12-16.md) retains three corrected opportunities and exact triggers. Native applications remain UNDETERMINED; no priority change or new scientific dispatch.

| ID | Opportunity | Impact / difficulty | Disposition |
| --- | --- | --- | --- |
| ROR-31 | Helly support bound for fixed convex completion | Medium/high / low typing; native gated | Attach ROR-26/30 and PL3; global affine dimension required |
| ROR-32 | Acyclic admitted characteristic/transport cone | High conceptual / action-domain bridge hard | Attach PL4; negative-plane circle does not exclude every restriction |
| ROR-33 | Semilattice record and protocol-complex adapter | Low immediate / new native map gated | Reuse completed feasible-set associativity; no repeated test |

## 2026-12-16 — quantum unitarity follow-ups

[Assessment](unitarity-followups-assessment-2026-12-16.md) supplies corrections, primary references, owner reuse and exact triggers. Native bridges UNDETERMINED; no active priority or scientific dispatch change.

| ID | Opportunity | Impact / difficulty | Disposition |
| --- | --- | --- | --- |
| ROR-34 | Observer Bogoliubov implementability | High conditional / native polarization-domain gated | Reuse K1896; attach ROR-18/U05; finite HS automatic |
| ROR-35 | Full invariant oscillatory sector | Medium/high / finite algebra low, domain hard | Separate Hamiltonian real from generator imaginary spectrum |
| ROR-36 | Native unstable-resonance S-matrix bridge | High conditional / resummed scattering hard | Reuse November wedge checklist; growing mode is not decay width |
| ROR-37 | Partial-wave consistency scale | Conditional / normalized scattering gated | Park; approximation bound is not parameter-free prediction |

## 2026-12-16 — polarization and invariant-subspace refinement

[Assessment](polarization-refinement-assessment-2026-12-16.md) supplies corrected statements, owners, primary literature and exact triggers. Native bridges UNDETERMINED; no priority change.

| ID | Opportunity | Impact / difficulty | Disposition |
| --- | --- | --- | --- |
| ROR-38 | Relative index versus Fock implementability | High conditional / native domain gated | Attach ROR-34; Hilbert–Schmidt compatibility does not fix index |
| ROR-39 | Invariant nonpositive space versus physical reduction | High clarification / low pair audit, bridge gated | Authenticate (L,K); weighted saddle alone is insufficient |
| ROR-40 | Stable boundary components and equivalence | Medium conditional / response-map gated | Park; component labels need not exhaust continuous data |
| ROR-41 | Cohomology, cone obstruction and certificate type | Medium tooling / low finite reuse | Attach PL3/ROR-26/30/31; distinguish weak infeasibility |

## 2026-12-16 — ROR-39 finite dispatch consumed

[Generator/pairing audit](generator-pairing-audit-assessment-2026-12-16.md): E2 already owns L=diag(A,-A-dagger), its neutral current and the positive-graph transport criterion. Its invariant coordinate halves are null; finite existence is not a new discovery. The cheap audit is consumed. ROR-39 remains UNDETERMINED for a same-action coupled-domain/current/reduction realization; revisit only when that object changes. No new opportunity ID or priority change.

## 2026-12-17 — Hawking–Page comparator extraction

[Assessment and exact reference controls](hawking-page-assessment-2026-12-17.md), basis `5d7883bd9e44ed710515024bca0561917a4aa6f7`. Native hypotheses UNDETERMINED. These pointers add no priority, scientific slot or construction authority.

| ID | Opportunity / lane owner | Impact / difficulty | Disposition and trigger |
| --- | --- | --- | --- |
| ROR-42 | Coupled regularity at a partial-response pole / LB-CLASS U01 | High / finite control complete; local medium, domain high | Attach existing source-span leakage continuation. Full claim requires actual lower blocks, fibre integration and common domain; a partial inverse pole alone does not decide it. |
| ROR-43 | W2 branch action ordering / LB-CLASS existing fold proposal | Medium / bounded after multiplier authentication | Attach December14 action-coefficient proposal; no repeat fold test. Needs actual reduced action/Euler multiplier and common boundary normalization; not thermal preference. |
| ROR-44 | Same-action thermal holonomy comparison / LB-CLASS state bridge | Conditional high / high, currently untyped | Park behind native thermal functional, evolution, holonomy, moment domain and controlled limit. Reuse ROR-22/23; no compactification or datum adopted. |

## 2026-12-19 — causal structure/volume and conformal-ray scope

[Assessment, prior owners and exact reference controls](causal-volume-assessment-2026-12-19.md), basis `9c8e0dc43b791d3a9066f71eba74a60f4ed627e2`. Attachments to W151, ROR-05 and the existing D2 coefficient/solution bridge, not new bets or priority entries. Native solution/readout hypotheses remain UNDETERMINED.

| Existing home | Retained question | Impact / difficulty | Trigger / disposition |
| --- | --- | --- | --- |
| W151 / ROR-05 | Which owned observed readouts provide causal structure and normalized volume separately? | High / standard identities checked; native bridge high | ADAPT: a declared observed Lorentzian solution with theorem hypotheses and same-action readouts; no direct Malament transfer to ambient K95. |
| D2 cone/spectral owners / LB-CLASS U01 | Which conformal and null rank-one leading-coefficient zeros persist in the full same-action operator on admitted solutions? | High / medium-to-high, domain dependent | ATTACH: full finite-h operator/background/domain before testing protection. Kerr–Schild coefficient zeros already have unchanged volume and changed cones; do not rerun unrestricted conformal-only selection. No capped work reopened. |
| Rule ledger / object-routing T03 | Is scale gauge or observable? | High conditional / unresolved generator/readout bridge | REUSE: require a same-action preserved gauge identity or a distinguishing observable. Volume reconstruction is not positive-state construction. |

Cheap dispatch consumed: 35 grouped exact checks, including three complete 210-entry coefficient replays. No scientific counter credit, new opportunity ID, datum, grade, SOURCE, cap or scheduled priority change. LC411 remains due.

December19 consideration-note follow-up: [deferred geometry, causal-volume/horizon addendum](deferred-geometry-hypotheses-2026-12-16.md#2026-12-19--causal-structure-volume-and-horizon-interpretations) preserves the same linked question without a new ID. It adds W122 versus the December three-trace comparison, exact observer-horizon exclusion premises, a bounded kinematic readout table, and the distinction between geometric focusing and stress-tensor energy conditions. Remaining black-hole/gluing interpretations are typed comparators with triggers, not native findings or new priorities. No repeated computation or scientific counter credit.

## 2026-12-19 — class-relative no-go defense and existing U01 continuation

[Scope and escape audit](class-no-go-defense-assessment-2026-12-19.md), basis `61aa0e2b6f0c52e9aad08ef8ca6a9ec5283fbf0e`, recovers the July16 history-audit/three-swing defense rule and maps owned exclusions to surviving controls. No new theorem, opportunity ID, exhaustion decision or priority change. Attach to LB-CLASS coverage and the existing D2 U01/ROR-42 chain. The fixed independent-amplitude symbol sector must have dimension at least 460, while exact local kernel reconstruction remains owned. Recorded finite next predicate: does full leading background multiplication V1 preserve the negative Clifford-conjugation envelope (`Pi_plus V1 Pi_minus=0`)? Full commutation would be sufficient but stronger. Inputs owned; not run; a failed full-envelope test still needs a witness in the actual hull before excluding that hull. Transport, higher terms and the physical domain remain separate. Existing Tier1/LC precedence and caps unchanged.

December19 U01/ROR-42 continuation: [actual background conjugation](../../explorations/conditional-build/d2-background-conjugation-2026-12-19.md) consumes the finite envelope predicate above. ESTABLISHED `cV1=V1c`, hence negative-envelope preservation; prior kernel leakage remains. Next authenticate covariant transport and higher terms, not another leading-multiplier replay. [Due LC channel return](../../explorations/conditional-build/lc-channel-return-2026-12-19.md) independently identifies the hidden-channel norm factor on its existing finite scalar compression; no native absorption. No new opportunity ID, cap, priority or physical choice.

December19 U01/ROR-42 transport follow-up: [actual reference transport](../../explorations/conditional-build/d2-conjugation-transport-2026-12-19.md) establishes nabla c=0 and moving-projector compatibility on the D2 connection coefficient carrier. Reference transport is no longer an unknown threat to this algebraic envelope. Full displaced transport requires T+c(T) central; primary-minus compatibility alone does not ensure it. Next bounded predicate: does the owned stationary recursion preserve c(Tstar)=-Tstar beyond T1? Inputs are the existing germ/recursion; no higher-order computation or new construction here. Full coupled metric/matter/domain/current bridge remains separate. Existing460 lower bound and no-go scopes unchanged; no new opportunity, cap or priority.

December19 topology consideration: [time-axis core addendum](deferred-geometry-hypotheses-2026-12-16.md#2026-12-19--time-axis-core-orientation-and-clock-admissibility) attaches only a conditional global clock–section admissibility check to existing ROR-17/domain work. RP3/half-turn topology and J_u=J_-u are already owned; no new test or ledger requirement. Fixed-metric timelike axes are contractible, whereas the all-clock theorem is a local polynomial identity. Revisit relative kink only with a declared global hypersurface/reference/boundary class. Active D2 background/domain continuation, priorities, counters and caps unchanged.

## 2026-12-19 — positive-merge selection, existing bet attachment

[Documentary assessment](positive-merge-selection-assessment-2026-12-19.md) attaches to BET-POSITIVE-MERGE/PL3 and existing positive-completion opportunities; no new ID or priority. Highest-value candidate inside the frozen coefficient class: decide a common positive conserved form on the already-owned rank-768 N6/C4(T45) closure before asking whether its commutant or view costs select it. Mixed self/skew-adjoint equations are required by the owned evolution convention. Impact high within the toy; exact spectral screen low difficulty, joint feasibility/full classification medium or higher. Inputs for the pair and original two costs are owned; extra view maps/norms are not. Tomography becomes injectivity of view compression on compatible covariance variations, conditional on strict positive feasibility. Closure rank is bounded by 1920; dimensions across different quotients are not automatically decreasing. These are corrected candidate tests, all native implications UNDETERMINED, not a scientific result or a dispatched LC slot. Counter414/LB266, bet criteria/counts, caps and same-action/domain continuation unchanged.

## 2026-12-19 — native observer/scale conjecture, existing bridge attachment

[Native conjecture assessment](deferred-geometry-hypotheses-2026-12-16.md#2026-12-19--native-observer-positivity-and-scale-as-clock), basis `7e896d6d8e42986ab4d32c8cb6fe496650f35da5`. Attach to ROR-12, ROR-34/38 and the existing trace-clock/same-action transport obligations; no new ID. Reuse the mirror's exclusion of “all positive forms are time-axis choices” (axis family 3 versus general compatible real family 24). Preserve a restricted observer-family question, not an automatic gauge equivalence. Shale remains solution-algebra/polarization/domain gated; no universe/horizon criterion follows. For scale, reuse EVE A/B's mixed horizontal/vertical weights and distinguish pure fibre scaling from natural base lifts and printed joint kappa scaling. The surviving high-impact/high-prerequisite question is a fully specified same-action scale intertwiner and positive current, already parked under Mellin separation; its simple geometry screen is answered. The mirror parity failure is a different map and does not settle it. Earlier positive-merge tests remain coefficient controls, with no changed bet criteria, counters, priority, caps or physical choices.

December19 U01/ROR-42 stationary follow-up: [native all-order preservation](../../explorations/conditional-build/d2-stationary-conjugation-2026-12-19.md) identifies the older own-wedge coefficient reality sigma with -c on the declared real connection carrier. Full-background preservation and real metric forcing are already supplied by that native owner; do not rediscover them as gaps. W2 real59 and its two sheets have the same parity separately, with no stationary-solution transfer to D2. Next actual obligation: coupled solution/constraint propagation, current and boundary trace domain. Counter415 makes LC due; no new opportunity, cap or priority.

December19 PositiveMerge due-slot follow-up: [common conserved-form screen](../../explorations/conditional-build/lc-merge-positive-2026-12-19.md) RULED OUT a strictly positive common metric on the rank768 closure of N6 and C4(T45), for all real lambda in -iN-lambda C. Exact projector P has rank256 and C²P=P/8, obstructing positive skew-adjointness before view costs. Consequently commutant uniqueness/tomography on this full pair is moot; no repeated norm search. Original merge/composition classifications and bet criterion survive. Further native use needs on-shell operator/readout/current/domain maps; individual fixed-lambda and smaller-domain variants are not classified. No new priority or cap.

December19 U01/ROR-42 current follow-up: [Schur current/trace transport](../../explorations/conditional-build/d2-schur-current-2026-12-19.md) establishes theta_red=R*theta and omega_red=R*omega for the existing local quadratic algebraic-kernel reconstruction, with boundary relation pulled back through its prolonged jets. Normal-radical components can still carry fibre-face flux; do not drop them or the mixed metric concomitant. Basic metric row remains fibre-integrated, not a pointwise ambient equation. Next actual discriminator is solution extension/compatibility for an already-owned boundary relation; no new boundary candidate or exterior cap reopening. No positivity, matrix movement or new priority.

December19 U01/ROR-42 extension follow-up: [frozen analytic trace graph](../../explorations/conditional-build/d2-frozen-trace-2026-12-19.md) gives a full constrained-pencil linear-frequency root bound and nonnormal propagator control in the native imaginary connection sector. Compatible exponentially Fourier-decaying data extend two-sided locally with shrinking analytic radius. This is the Noether-reduced frozen coupled diagnostic, not actual variable-coefficient propagation or physical admission. Matter CK and generic frozen-domain controls are now covered; next step must address varying coefficients/reconstructed traces, and the real metric block's integrated constraints. No exterior cap, matrix verdict, priority or bet change.

December19 ROR-20 documentary refinement: [local-global resonance assessment](deferred-geometry-hypotheses-2026-12-16.md#2026-12-19--ror-20-local-global-resonance-arithmetic-assessment) preserves per-shell arithmetic-function and typed multi-phase isotropy follow-ups. Key correction: q=0 is absent from the owned massive resonance shells, so Meyer is not a resonance/criticality theorem for that operator. Five independent phases also need an indefinite restricted Gram. Catalog counts are multi-shell orbit totals; no class-number formula, mass-gap identification, new lattice, bet, scientific credit or priority change. Two-sheet growth is already autonomous frozen W2 growth, not an owned periodic-drive mechanism. Existing same-action/domain continuation remains first.

### 2026-12-19 — ROR-15/39 gauge-quotient readiness

[Assessment and exact comparator](deferred-geometry-hypotheses-2026-12-16.md#2026-12-19--gauge-null-quotient-and-light-ray-steelman), basis `3796e883e4b9a3b15775664268f045ac0cba02fe`: retain positive gauge reduction on a declared coupled solution space; no new ID. Impact high if a physical bridge exists; tensor algebra low difficulty and completed, native solution/current/domain bridge high difficulty and not ready. The Einstein N-perp/N benchmark is(2,0), but the owned Kerr-Schild mixed test uses nonnull dt, and its kernel cannot be treated as the radical of the fibre metric. First native step is compatible gauge/constraint/pairing descent, not another leading-zero or fixed-clock computation. Krein signs require a matched Hamiltonian or conserved energy on the same resonant modes. No priority, counter, cap or bet change; active same-action/domain continuation unchanged.

### 2026-12-19 — scale-clock / observer Wick-rotation capture

[Six readings and four test gates](deferred-geometry-hypotheses-2026-12-16.md#2026-12-19--one-scale-clock-and-an-observer-wick-rotation), basis `9dc56cd80a9ccb88c078b42db8d79ab0d8a5b20c`. Attach to existing ROR-12/17 and scale/Mellin continuation; no new ID or priority. Exact Euclidean-base(13,1) signature and real-frame obstruction are owned K708/709 and replayed unchanged. Pointwise one-base/three-tilt sign accounting is not a global analytic or positive-state bridge. Native scale evolution first needs an identified same-action Euclidean operator/real form/domain; OS needs correlators; thermal period needs flow/state normalization. Existing historical ellipticity obstruction is scoped, not a scale-hyperbolicity no-go. Potential impact high, geometric checks consumed, physical transfer high difficulty/gated. No counter, cap, bet, SOURCE or physical-choice effect.

### 2026-12-19 — recent-thread extraction / ROR-12/17 section spectrum

[Capture inventory and exact mass dictionary](deferred-geometry-hypotheses-2026-12-16.md#2026-12-19--recent-thread-extraction-and-the-section-mass-dictionary), basis `98e1e7504096c5aeee3c46a705c807e5a5a693e0`:12 elementary checks confirm M²=-ell² for the owned extra-time scalar relative to its original base; its autonomous alpha-line is not a fixed mass. The literal positive-mass generalized-free-field identification is rejected, not native GU or all Gaussian descriptions. Keep the already-gated observed spectral measure question under ROR-12/17, without reviving the superseded chat ranking. No-normalizable-modes/no-particles and two-jet-failure/time-slice equivalences are corrected. A valid quantum section/readout and same-state two-point distribution are needed before locality/spectrum tests. Gauge and Wick notes are already durable and not re-run. No scientific counter, priority, cap or bet effect.

December19 U01/ROR-42 continuation: [actual variable-coefficient formal jets](../../explorations/conditional-build/d2-variable-jets-2026-12-19.md) establish unique formal extension from arbitrary smooth image-value data with reconstructed kernel value. No further finite-order independent normal constraint appears in the native invariant imaginary connection sector. Convergence and actual solution-domain existence remain UNDETERMINED; frozen estimates do not transfer automatically. Next ordinary step targets that estimate after LC419 precedence. No cap, priority, physical choice or matrix verdict change.

December19 Joint Witness: [full finite-cutoff occupation-space realization](../../explorations/conditional-build/lc-full-cutoff-2026-12-19.md) supplies the closed semibounded form, vacuum operator-domain membership and selfadjoint full excitation block needed for the channel-return identity. This completes finite-cutoff domain typing; no further finite occupation variant. The explicit lower certificate deteriorates with cutoff, without proving ground energy divergence. Actual full-response uniform estimates and K95 transfer remain UNDETERMINED. Existing lane rules and ordinary same-action continuation unchanged.

December19 U01/ROR-42: [native normal prolongation](../../explorations/conditional-build/d2-normal-prolongation-2026-12-19.md) establishes that differentiating the actual algebraic constraint cancels the quadratic kernel self-coupling but retains an exact second-order image term (coefficient11/6 in a native imaginary witness). The witness has nonzero D r and does not exclude factorization through the existing constraint. Next bounded discriminator is an authenticated block rank/kernel test, then mixed-covector and lower-term closure; actual analytic existence remains UNDETERMINED. No generic frozen-root or formal-jet rerun, cap or priority change.

December19 U01/ROR-42: [native constraint factorization](../../explorations/conditional-build/d2-constraint-factor-2026-12-19.md) establishes S=F D on the exact six-dimensional P0/P1-invariant module generated by the previous witness. RankD=rank(D,S)=2; the old11/6 residual is compatible with factorization. This keeps the first-order route open but does not give a native solution sector. Next test needs mixed covectors/common factor and then actual coefficient closure; no rerun of the same block in another basis, no matrix verdict, cap or priority change.

December19 U01/ROR-42: [mixed native factor obstruction](../../explorations/conditional-build/d2-mixed-factor-2026-12-19.md) rules out a common linear residual factor through the existing constraint on the declared mixed-sign plane. Individual axes factor; null combinations have rankD5 and stacked rank6. Next LC423 has precedence; thereafter test an enlarged closure or estimate handling the null set. Analytic existence remains UNDETERMINED; no cap, priority or verdict change.

December20 U01 L1/L2: [principal response closure](../../explorations/conditional-build/d2-response-closure-2026-12-20.md) sizes the mixed-plane enlargement: joint ranks8,9,11,12, null channels5,6. This is finite amplitude closure, not differential first-order closure or actual solutions. No small common response quotient on this diagnostic; next step needs actual lower terms and derivative compatibility or a direct variable-coefficient estimate. Eight U01 obligations remain; E1 unspent; no reprioritization.

December20 U01 L1: [actual clock-mode realization](../../explorations/conditional-build/d2-clock-mode-2026-12-20.md) constructs nonzero analytic tangent germs of actual variable-coefficient D2 on a symmetry-reduced imaginary connection sector, via an ODE in rho=-y^-1(dt,dt). Full residual and kernel traces are reconstructed; this is neither a frozen calculation nor arbitrary base-Cauchy solvability. Next useful restricted step is a common-collar bound or bounded-frequency synthesis. General L1/L2, real-metric coupling, physical domain and exterior remain open; no priorities or caps change.

December20 U01 L1: [common-collar Fourier synthesis](../../explorations/conditional-build/d2-clock-synthesis-2026-12-20.md) extends Gaussian Fourier profiles to actual variable-coefficient tangent fields with exact reconstructed traces. This is an infinite-dimensional restricted solution family. Data are whole time histories on a fibre-normal face, not base-Cauchy states; Gaussian weights are sufficient analytical tools, not physical norms. LC427 next; later B work should compare actual traces to current/boundary obligations or extend domain control. No cap or priority change.

## 2026-12-20 — actual full response floor (LC427)

[Response-floor owner](../../explorations/conditional-build/lc-response-floor-2026-12-20.md): ESTABLISHED B_M>=1/16208678 on the unchanged full cutoff scalar Wick Hamiltonian, all occupation channels retained. No native transfer or bet-wide verdict. The next distinct comparator gate is upper/full-resolvent convergence control, including real self-energy where needed; repeating source divergence or finite compressions is not that gate. Native B428 remains L1/L2.

December20 B428: [actual clock traces](../../explorations/conditional-build/d2-clock-trace-2026-12-20.md) carry a nondegenerate normal image current and extend uniquely through the same face with matching primitive jets. Doubled diagonal maximality is finite and pointwise, not full boundary admission. Next distinct L1 work concerns actual frequency estimates or a larger solution domain; full real-metric L2 and E1 remain separate. No repeat of formal Schur pullback or compact-isotropy algebra.

December20 B429: [clock quadratic coefficient](../../explorations/conditional-build/d2-clock-quadratic-2026-12-20.md) persists at small h, but its leading3D principal block is square-zero. Degree alone does not establish Gaussian necessity or actual growth; next estimate needs actual lower coefficients/mixing. [Tensor amplification tool](arithmetic-tensor-assessment-2026-12-15.md#7-conditional-tool-capture--tensor-power-rank-gap-amplification-december20) captured conditionally at Joe request, with native tensor family/rank-gap trigger and no priority promotion.

December20 B430: [actual clock mixing](../../explorations/conditional-build/d2-clock-mixing-2026-12-20.md) computes exact geometric derivatives and leading V_T1 on the3 clock fields. Geometry closes but background sends b1 outside; scalar-normal cancellation improves F2w to -48h b0+O(h^4). Next native estimate requires actual enlarged mixing or full invariant-carrier control, not the3D principal propagator. LC431 next; no cap or priority changes.

## 2026-12-20 — common invariant admission core (LC431)

[Restriction owner](../../explorations/conditional-build/lc-merge-restriction-2026-12-20.md): C alone has256 oscillatory coordinates, but the maximal N,C invariant core is zero. Static common positive linear restrictions on this frozen pair are closed, alongside the earlier full-form and null-quotient routes. Do not repeat those searches. Proper invariant subquotients, fixed combined generators, moving forms and action-owned domain changes are separate, not adopted successors. Native B432 remains L1/L2; no bet-wide kill or native transfer.

December20 B432: [finite-h nilpotence and actual estimate](../../explorations/conditional-build/d2-clock-nilpotent-2026-12-20.md) settles F2²=0 on the full invariant clock reduction using an inherited kernel identity, regardless of actual lower mixing. Retaining F2 derivative yields a3/2 rather than Gaussian Fourier bound and larger actual local solution class. Do not repeat seed/module tests for this identity. Optimal estimates and full real-metric L2 remain separate. E1 unspent, no priority change.

December20 B433: [actual analytic clock domain](../../explorations/conditional-build/d2-clock-analytic-2026-12-20.md) proves a full principal flag preserved by actual F1, retains moving-frame derivatives and obtains K s exp(M delta s). This settles the sufficient ordinary Fourier-analytic estimate in the existing clock sector; no further seed/module tests for its exponent. General tangential/null-direction data and full real-metric coupled L2 are distinct next obligations. E1 unspent; no priority change.

December20 B434: [native metric-source clock test](../../explorations/conditional-build/d2-clock-metric-2026-12-20.md) gives actual analytic-jet zero/nonzero source on one rho1 orbit, real pairing1/4, top-jet rank6 and gauge4 kernel. Universal fixed-G0 source closure is RULED OUT; no full L2 or gauge-solution exclusion. The completed imaginary clock estimate cannot be reused for arbitrary real metric feedback without a real source-compatible enlargement/transported ansatz. Actual forced solution and fibre-integrated metric constraint remain next objects; general tangential L1 independently open. LC435 due first; no cap or priority change.

## 2026-12-20 — positive subquotient bounded test (LC435)

[Subquotient owner](../../explorations/conditional-build/lc-merge-subquotient-2026-12-20.md): main question UNDETERMINED. Compression obeys (PNP)^2=P/2 despite leakage; a two-coordinate separator excludes I from all129 AHB words through total degree6. No full-ideal or positive-state inference. An actual invariant S/R with positive form and view descent, or an all-degree module/ideal argument, is the remaining discriminator; merely raising the cutoff is not the default. Native B436 returns to L1/L2. Positive11/24, Joint10/24; no original bet kill or priority change.

## 2026-12-21 — constrained-response literature comparator

[arXiv2612.30255 comparator](desitter-constraint-comparator-2026-12-21.md) records the external constrained-Hessian mechanism and links the existing D2 Schur bridge to B434's real-source/domain gap. Native application UNDETERMINED. First distinguish actual constraints from propagating variables, then prove the same-domain real response and bound the reduced correction. Documentary attachment to existing L1/L2 only; no new priority, scientific slot or counter. B436 remains next, E1 unspent.

December21 B436: [real tensor-equivariant response](../../explorations/conditional-build/d2-clock-source-2026-12-21.md) establishes an actual local forced connection solution in a40-label family, retaining complete lower terms, plus sufficient Gaussian synthesis. B434 fixed-source noninvariance remains true. The next discriminator is the same-domain fibre-integrated metric residual, including homogeneous response freedom; this is not yet a coupled inverse or L2 closure. Eight obligations remain, E1 unspent, U03 deferred, LC439 next.

December21 B437: [regulated metric compatibility](../../explorations/conditional-build/d2-clock-compatibility-2026-12-21.md) supplies ten actual weak metric moments on real clock solutions and a33-dimensional native image lower bound. At least23 real p=0 coupled tangents exist. Nonzero metric inputs require -R p0 in im Q within the chosen response family; Q/R remain unevaluated. Next work should constrain this cokernel, not repeat image ranks. Eight full obligations, E1unspent, U03deferred and LC439 unchanged.

December21 B438: [curvature-bearing clock feedback](../../explorations/conditional-build/d2-clock-feedback-2026-12-21.md) establishes native mixed rank6 (det1265/16384) and transfers it through full weak lower terms to integrated rank6 on sufficiently small fixed local balls. Compatible metric dimension>=6, base-curvature image dimension>=2. Radius may depend on h; no numerical held-coupling, nonlinear or unrestricted-domain claim. Next actual U01 discriminator is quantitative common-regulator/temporal-input control; LC439 first. Eight obligations, U03deferred and E1unspent unchanged.

December21 LC439: [common-domain cutoff comparison](../../explorations/conditional-build/lc-cutoff-form-2026-12-21.md) proves exact eventual scalar matrix elements on D_alg, but normalized trial energies<=-M/4027000. No lower-semibounded form extension may retain that domain and those elements. Full actual resolvent limit, changed domains and native transfer remain UNDETERMINED. No new interaction variant or original bet kill. Joint Witness11/24; Positive Merge11/24; B440 resumes U01, E1unspent and U03deferred.

December21 B440: [common-domain coupled profiles](../../explorations/conditional-build/d2-clock-profiles-2026-12-21.md) establishes actual real metric-and-connection Gaussian histories satisfying both native tangent rows on one fixed regulator. Entire moment maps and division-free adjugate generators give at least6 metric channels and2 curvature channels; not physical degrees of freedom or arbitrary metric inputs. General spatial/tangential dependence and nonlinear integration remain open. Eight U01 obligations, U03deferred and E1unspent unchanged; B441 next.

December21 B441: [spatial coupled packets](../../explorations/conditional-build/d2-clock-spatial-2026-12-21.md) establishes actual spatially varying metric-and-connection fields on unchanged V. Native pointwise covariance plus newly imposed fixed-V moments supports an open four-dimensional timelike frequency region; no covariance of the regulator is assumed. At least6 metric and2 curvature channels remain mathematical input counts only. Next meaningful gate: second-order coupled compatibility or general-domain control, not another linear packet variant. Eight obligations, U03deferred and E1unspent unchanged; B442 then LC443.

December21 B442: [native quadratic source](../../explorations/conditional-build/d2-quadratic-source-2026-12-21.md) computes456 output components on33 B437 seeds. Fourteen have rank30; after actual small-h reconstruction and two codimension-ten metric kernels, a scalar pairing retains rank at least10. Nearby clocks with opposite oscillatory frequencies give nonzero spacelike cross forcing. Next ordinary L1/L2 step: type the actual two-clock product receiver, then solve the coupled forced system including metric forcing/cokernel. No automatic transfer of the timelike finite-ODE reduction; no nonlinear or domain kill. LC443 takes precedence; U03deferred, E1unspent.

December21 LC443: [full merge ideal](../../explorations/conditional-build/lc-merge-ideal-2026-12-21.md) establishes dimension64 ideal in algebra68 and quotient M2(C), with an explicit positive simple representation. Faithfulness transfers existence to an invariant S/R of the original module; R is nonzero but S need not be proper. Original F/O/q descent and fixed view costs remain the next discriminator. Do not repeat bounded words, full ideal saturation or assume a physical state. Ordinary B444 resumes native quadratic-source typing/forced correction; eight U01 obligations, U03deferred and E1unspent unchanged.

December21 B444: [two-clock source receiver](../../explorations/conditional-build/d2-two-clock-2026-12-21.md) establishes a three-Gram-variable SO2 family for B442 quadratic forcing. Exact restricted conormal inertia is one positive, one negative, one zero; the null determinant differential is not an eliminated direction. Full forced Schur PDE retains variable inverse/source derivatives, and its quadratic tangential principal symbol squares to zero. Next native test: actual mixed tangential flag/estimate and a forced correction satisfying the integrated metric row. No one-clock ODE transfer or generic CK theorem. U01 count8, E1unspent, U03deferred; ordinary B445 next, LC447 Joint Witness leads if unchanged.

December21 B445: [native mixed tangential symbol](../../explorations/conditional-build/d2-two-clock-symbol-2026-12-21.md) finds a rank4 nonzero leading quadratic coefficient on a real12-dimensional principal module; its declared image input maps to -44 e6 gamma6. It persists with the full actual inverse for sufficiently small nonzero h. The26-dimensional joint module gives rank4 D1U2 and fails the proposed common-flag criterion. No actual lower-term invariant truncation, PDE no-go or physical route kill. Next: actual mixed-direction estimate/prolongation and forced correction with integrated metric compatibility. U01 count8, U03deferred, E1unspent. B446 next, LC447 Joint Witness leads if unchanged.

December21 B446: [native right multiplier](../../explorations/conditional-build/d2-right-multiplier-2026-12-21.md) establishes actual local analytic forced connection responses and nonlinear connection families tangent to owned analytic modes, with fixed basic metric. The order35 native polynomial yields an ordered order34 auxiliary equation with an invertible small-h normal coefficient; geometric commutators and background interaction remain. Integrated metric compatibility is next, with the correction freedom and regulator/domain stated explicitly. No full coupled solution, numerical held-coupling threshold, stability or physical admission is inferred. Eight U01 obligations remain open; U03 deferred, E1 unspent. LC447 Joint Witness leads if unchanged.

December21 LC447: [full-cutoff spectral escape](../../explorations/conditional-build/lc-spectral-escape-2026-12-21.md) uses owned second/fourth moment bounds to exclude every cutoff-diverging selfadjoint strong-resolvent subsequence on the unchanged full Fock space, without retaining D_alg or requiring a lower bound. Fixed escaped vacuum mass at least1/64834708. No repeat of that unchanged limit search; a new test must name a changed moment/identification/admission premise. No original bet or native kill. Joint Witness12/24 and Positive Merge12/24; B448 resumes native U01 integrated quadratic metric compatibility. Eight obligations unchanged, U03deferred, E1unspent.

December21 B448: [quadratic metric source](../../explorations/conditional-build/d2-metric-quadratic-2026-12-21.md) is explicit, with all insertion/reference/Hodge variations and at most two base derivatives of the metric test. The zero-output interaction channel satisfies the metric row with the actual translation-invariant connection correction. Parametric analytic existence before regulator/amplitude selection now supplies a common-domain nonlinear connection family with interacting coupled-compatible first variations. Full nonzero-output cancellation remains UNDETERMINED: evaluate its integrated residual and response image. Rank six is not ten-row surjectivity; capped Ward classification stays closed. Eight full U01 obligations remain; E1 unspent and U03 deferred.

December21 B449: [quadratic amplitude compatibility](../../explorations/conditional-build/d2-quadratic-amplitudes-2026-12-21.md) establishes a nonconstant real sufficient family: actual connection solutions, all ten original integrated metric rows through second order. Character-preserving right solution and zero-output cancellation leave ten holomorphic quadrics on at least23 complex amplitudes; the zero cone has dimension at least13. This is not full coupled realization or a solution of the distinct-clock interaction. Next test third-order compatibility or source-null variety containment. Eight full U01 obligations remain, E1 unspent, U03 deferred; LC451 precedence unchanged.

December21 B450: [cubic metric compatibility](../../explorations/conditional-build/d2-cubic-compatibility-2026-12-21.md) establishes a nonconstant real sufficient family with actual connection solutions and all ten metric equations through cubic order. Native rank-six corrections at k and3k leave a circle-equivariant target of complex dimension18 below the first-order kernel dimension at least23. Mixed conjugation is retained, not treated as holomorphic. Next assess higher-order correction control or an obstruction; no convergence, interaction guarantee or full coupled realization follows. Eight full U01 obligations remain, U03 deferred, E1 unspent; LC451 due next.

December21 LC451: [explicit merge map](../../explorations/conditional-build/lc-merge-map-2026-12-21.md) realizes a positive256-dimensional invariant quotient of all768 original coefficient states, with a native right inverse and kernel512. It factors through original O but does not decode O or q±; a discarded family spans all shared F values. This settles map existence and shows the smaller autonomous compression explicitly, without preserving original fixed view costs. Next needs a declared invariant restriction followed by a radical quotient or changed generator/domain, not another norm or map search. B452 resumes native L1/L2; U03 deferred, E1 unspent.

December21 B452: [recursive native repair](../../explorations/conditional-build/d2-higher-compatibility-2026-12-21.md) establishes actual connection families satisfying all ten integrated metric equations through fourth order. Target dimension20 is below the tangent kernel lower bound23; at order5 target32 is no longer guaranteed smaller. This sufficient-method ceiling is not a no-go. Next evaluate additional homogeneous response directions or a controlled right inverse for the remaining four metric conditions on the actual family. No exact coupled solution, convergence or interaction guarantee. Eight full U01 obligations remain, U03 deferred, E1 unspent; LC455 next due.

December21 B453: [native image-value realization](../../explorations/conditional-build/d2-image-values-2026-12-21.md) supplies actual homogeneous fields spanning all122850 normal-image values at one point and the constrained auxiliary34/35-jet recipe for their original weak metric response. The new target is a complementary metric-response minor, not another tangent count. No arbitrary surface-trace inverse, metric rank-ten result or nonlinear coupled solution follows. Eight full U01 obligations remain; U03 deferred, E1 unspent; LC455 next due.

December21 B454: [full temporal response](../../explorations/conditional-build/d2-temporal-response-2026-12-21.md) completes the native integrated metric map to rank ten on actual homogeneous connection solutions. A fixed784-column exact bank, coframe shear and actual first-jet limit supply the four lower-order rows. Frequency is chosen first, then small h, then a common local regulator. Zero and exceptional frequencies are excluded; B452 separately owns finite-order zero-channel cancellation in its restricted family. Next seek common-domain frequency control or actual nonlinear existence, not another finite rank count. Eight full obligations remain; U03 deferred, E1 unspent; LC455 due next.

December21 LC455: [fixed smoothed quartic](../../explorations/conditional-build/lc-smoothed-witness-2026-12-21.md) supplies an uncutoff closed semibounded Hamiltonian and tight cutoff vacuum measures on the unchanged supplied Fock space. It changes the interaction by one nonlocal multiplier; original spectral escape stands. Next fixed-model test is cutoff form/domain convergence or current/endpoint realization, not another smoothing variant. No native transfer. Joint13/24, Merge13/24; B456 resumes U01, eight obligations unchanged, U03 deferred, E1 unspent.

December21 B456: [common native harmonic domain](../../explorations/conditional-build/d2-common-harmonics-2026-12-21.md) gives one h, clock frequency and ordinary regulator with invertible response at every nonzero integer harmonic, on a common homogeneous neighborhood. Forward analytic bounds and countable parameter avoidance do not bound inverses. Next is quantitative inverse control plus a forced/nonlinear common-domain map; do not repeat homogeneous rank or mistake finite sums for a convergent solution. Eight obligations unchanged; U03 deferred, E1 unspent; B457 next.

December21 B457: [one nonlinear domain](../../explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md) supplies a holomorphic connection solution map and one consistent sequence of all-order formal coupled coefficients on a common neighborhood and regulator. Each finite truncation has an actual connection realization; amplitude radii may depend on truncation order. Next bound the harmonic inverse and prove convergence, or find another actual coupled existence mechanism. Repeating formal cancellation does not close L1/L2. Eight obligations unchanged; U03 deferred, E1 unspent; B458 next and LC459 due afterward.

December21 B458: [quantitative harmonic control](../../explorations/conditional-build/d2-quantitative-harmonics-2026-12-21.md) gives an almost-every-clock inverse bound exp(C j log(j+1)) and formal coefficient bound A^n exp(C n² log(n+1)). This controls finite approximants but proves neither convergence nor divergence. Exact base-independent coupled families are separate controls, not dynamic L1/L2 closure. Next examine additional native response structure or a different actual existence mechanism; an exponential inverse alone still needs an analytic-scale argument. Eight obligations unchanged; LC459 next, U03 deferred and E1 unspent.

December21 LC459: [fixed smoothed cutoff limit](../../explorations/conditional-build/lc-smoothed-limit-2026-12-21.md) establishes norm-resolvent convergence, strong real-time evolution and vacuum spectral/moment convergence, with compact Hamiltonian resolvents and convergent ordered eigenvalues. The cutoff seam is closed for this supplied interaction. Next Joint Witness work is its actual field-current/endpoint law, not another smoothing or convergence variant. Zero new variants; no native transfer. Joint14/24, Merge13/24; B460 resumes U01, eight obligations unchanged, U03 deferred and E1 unspent.

December21 B460: [bounded U03 comparison](../../explorations/conditional-build/u03-shared-residual-2026-12-21.md) authenticates the common homogeneous frame and equality of sources and branch coefficients through h^3. Own-wedge residual on W2 is only O(h^3) because its mass term is T/h. Full identification and finite-h/fold transfer remain open. No U03 follow-ups before checkpoint; B461 returns to native L1/L2 convergence. Eight obligations unchanged; E1 unspent.

December21 B461: [compatible analytic traces](../../explorations/conditional-build/d2-compatible-traces-2026-12-21.md) now have unique actual nonlinear native connection extensions on a common small-data domain. Left regularization alone is insufficient; matched residual jets and the owned right-composed CK uniqueness force the original residual to vanish. Next impose the full integrated metric row on this solution domain. Eight full obligations unchanged, E1 unspent, U03 follow-ups deferred.

December21 B462: [initial metric jets](../../explorations/conditional-build/d2-metric-initial-jets-2026-12-21.md) can vanish exactly through every prescribed finite order on actual nonlinear connection solutions while the next derivative is nonzero. Initial matching alone is insufficient; do not repeat higher finite-jet checks. Next native step: actual coupled extension or an action-owned preserved restriction. LC463 first; eight full obligations unchanged, E1 unspent, U03 follow-ups deferred.

December21 LC463: [original-view descent](../../explorations/conditional-build/lc-merge-view-descent-2026-12-21.md) plus finite predictive observability forces every invisible invariant radical to zero, closing common-static positive invariant subquotients retaining both views on the unchanged frozen pair. Information-losing compression survives. Next test needs a changed owned premise; B464 native coupled preservation first.

December21 B464: [native metric primitive](../../explorations/conditional-build/d2-metric-first-integral-2026-12-21.md) writes the full original homogeneous metric row as J prime, retaining linear curvature variation, mass/Hodge and all temporal endpoint terms. This gives an equivalent constant-level target, not automatic conservation or a convergence result. Next actual constant-J or fully evolving metric/domain construction; no more finite initial matching.

December21 B465: [native quadratic-null seeds](../../explorations/conditional-build/d2-self-null-screen-2026-12-21.md) extracts three single-leg real seeds with zero full quadratic interaction, but a principal image has nonzero interaction. Pointwise nullity is not propagation. Next actual kernel reconstruction and normal derivative, with full metric condition retained; no repeat coefficient census.

December21 B466: [actual null-seed transport](../../explorations/conditional-build/d2-self-null-transport-2026-12-21.md) uses the full homogeneous ODE and reconstructed kernel to transfer nonzero inverse-flow source to three actual small-h connection tangents. Pointwise nullity does not give an exact linear continuation on these fields. Other mixtures and nonlinear corrections remain open; retain the integrated metric equation. LC467 next.

December21 LC467: [fixed smoothed flow](../../explorations/conditional-build/lc-smoothed-flow-2026-12-21.md) proves global energy-space classical evolution, conserved integrated symplectic current and determined endpoint correction for the fixed c-number Wick polynomial. Smoothing makes the force Lipschitz in a norm controlled by conserved energy. Quantum field-current/domain identities remain separate; no native transfer. No new variant. B468 resumes native L1/L2.

December21 B468: [full null-seed family](../../explorations/conditional-build/d2-null-span-2026-12-21.md) has exact negative-definite source derivative and uniform actual small-h transfer. Every nonzero real mixture in this fixed bank fails affine nonlinear continuation. Nonlinear corrections, other banks and metric-compatible families remain open; no source-required or full coupled exclusion. B469 returns to actual nonlinear coupled realization.

December21 B469: [integrated normal coefficient](../../explorations/conditional-build/d2-integrated-normal-2026-12-21.md) retains a nonsingular spatial six-block on ordinary coordinate balls; fixed-radius small-h formal persistence follows. Frobenius balls cancel only the quadratic leading term. No regulator-independent positivity, actual inverse or coupled solution follows. Next same-domain coupled evolution/inverse, not another shape survey.

December21 B470: [partial-row propagation](../../explorations/conditional-build/d2-partial-propagation-2026-12-21.md) supplies actual linearized connection fields with six spatial metric rows zero throughout the local interval and four remaining residuals initially zero to any finite order, then nonzero. Unqualified propagation fails on the B456 common-harmonic domain; B469 uses a different regulator. Full all-ten-row realization or an owned domain restriction remains required.

December21 LC471: [moving metric with fixed costs](../../explorations/conditional-build/lc-moving-merge-2026-12-21.md) fails for each sufficiently large fixed connection amplitude on the unchanged full frozen pair. Positive transport alone remains possible; keeping visible output costs fixed is the obstruction. No numerical threshold, small-amplitude classification or native transfer. B472 resumes native all-ten-row coupled realization.

December21 B472: [shrinking-domain coefficient](../../explorations/conditional-build/d2-shrinking-normal-2026-12-21.md) proves uniform formal spatial-six invertibility including face terms on the same shrinking domain as actual connection solutions. No actual coupled inverse or all-ten-row solution follows. Continue actual solution/control work, not local rank or regulator surveys.

December21 B473: [exact longitudinal lift](../../explorations/conditional-build/d2-longitudinal-lift-2026-12-21.md) supplies arbitrary-time metric-to-connection response entirely in the normal kernel and zero reduced image forcing. Its original metric residual and boundary pairing remain explicit; connection covariance supplies no all-ten-row solution or physical gauge quotient. Next evaluate that residual with spatial coupling.

December21 B474: [longitudinal metric residual](../../explorations/conditional-build/d2-longitudinal-metric-2026-12-21.md) is evaluated through the full native leading curvature density. The lapse input drives three diagonal spatial rows; the exact connection lift alone does not close the metric equations. Next construct compensation with the actual lower terms/domain after LC475.

December21 LC475: [quantum field equations](../../explorations/conditional-build/lc-quantum-fields-2026-12-21.md) hold on the full invariant form domain of the fixed scalar Hamiltonian. Weyl Q-continuity and polynomial form differentiation supply the domain bridge; force remains form-valued. Local quantum composite-current/endpoint and native transfer remain separate. B476 resumes native compensation.

December21 B476: [spatial compensation](../../explorations/conditional-build/d2-spatial-compensation-2026-12-21.md) cancels six spatial rows but leaves the lapse row nonzero in the regular-small-h coefficient. Retain all ten equations; next test actual shift-family metric residual or control homogeneous correction. No physical exclusion.

December21 B477: [actual shift-family residual](../../explorations/conditional-build/d2-shift-residual-2026-12-21.md) has spatial11 coefficient99/2 at order h epsilon². Original all-ten-row stationarity fails on this particular uncompensated family in the sequential small-parameter class; nonlinear/domain-controlled compensation remains open.

December21 B478: [regulator balance](../../explorations/conditional-build/d2-regulator-balance-2026-12-21.md) identifies the exact boundary source in homogeneous temporal metric-row preservation; B470 counterfields have nonzero linearized source. Actual zero-source solution/trace domains remain unproved. LC479 first; no new boundary law or cap change.

December21 LC479: [full conserved merge family](../../explorations/conditional-build/lc-merge-family-2026-12-21.md) completes the retained rank512 classification, with32768 real parameters and exact positive cone. No further norm variants; native transport needs the same-action solution/domain/current adapter. B480 returns to L1/L2; no cap or priority change.

December21 B480: [native linear completion](../../explorations/conditional-build/d2-linear-domain-2026-12-21.md) supplies actual infinite-harmonic coupled linear fields, arbitrary zero-mean ultrarapid basic metric profiles and zero linearized boundary source. Nonlinear integrability remains open; no further weight variants, boundary-law adoption or cap change.

December21 B481: [native nonlinear mixing](../../explorations/conditional-build/d2-nonlinear-mixing-2026-12-21.md) retains forced and direct mixed responses; every finite projected metric problem is locally solvable on actual nonlinear connection fields. Uniform amplitude/tail and nonstationary inverse remain UNDETERMINED. Further derivative-formula or finite-cutoff variants alone are not the convergence test.

December21 B482: [native tensor response](../../explorations/conditional-build/d2-tensor-response-2026-12-21.md) gives an exact finite clock ODE carrying all ten native metric-response rows. Original face terms and singular normal jet retained; no equality with the old finite-h auxiliary bank, inverse lower bound or nonlinear W closure claimed. The ODE/output pair is the concrete spectral continuation.

December21 LC483: [spatial quantum energy domain](../../explorations/conditional-build/lc-quantum-current-2026-12-21.md) excludes only the fixed equal-time composite as continuous form on the full Q. Near-cone two-particle modes, not large occupation, cause the obstruction. Total H survives. Further current work needs an explicit domain/density change; classical endpoint one-form is not a dilation scalar. B484 returns to native finite-ODE response/inverse work.

December21 B484: [native frequency connection](../../explorations/conditional-build/d2-frequency-connection-2026-12-21.md) retains full lower terms and both moving endpoints, yielding holonomic original ball-integrated response. Its nonzero determinant has bounded exact zero multiplicity, removing the unbounded-multiplicity countercontrol for this new response only. No inverse lower bound or nonlinear closure. Next needs actual asymptotic/annihilator output control, not generic entire-type estimates.

December21 B485: [original radial-period output](../../explorations/conditional-build/d2-radial-period-2026-12-21.md) exactly disintegrates the unchanged fibre ball into frequency-independent algebraic-period weights and the native rational frequency kernel. Native bounded-coefficient closure is UNDETERMINED. A Gaussian scalar control proves entire exponential type plus holonomicity is insufficient; it has no authenticated native-weight identification and gives no native no-go. Next: actual finite moment closure with coefficient-degree and endpoint control.

December21 B486: [tensor-family lift](../../explorations/conditional-build/d2-tensor-lift-2026-12-21.md) closes the separately named bridge into the existing nonlinear connection map. The exact finite equivariant trace pencil has a rational inverse outside finite exceptional frequencies, with polynomial additional boundary cost. Qraw=v_R Q_ODE and no extra h. No metric inverse or nonlinear convergence follows. LC487 precedence; next ordinary B targets native radial-period estimate or nonstationary inversion.

December21 LC487: [observable fixed-cost transport](../../explorations/conditional-build/lc-observable-cost-2026-12-21.md) proves moving feasibility equivalent to static positive covariance on the fixed-flow observable quotient. Individual costs may remain fixed while visible cross-correlations move; the theorem supplies a static representative only. No native amplitude classification. B488 resumes native inverse/convergence.

December21 B488: [native radial edges](../../explorations/conditional-build/d2-radial-edge-2026-12-21.md) gives exact support endpoints, only two boundary critical points and analytic delta^(9/2) weights. The leading coefficient is explicit in the original density at each endpoint; it may vanish or cancel. The first Euler boundary term vanishes, but higher distributional edges and original weak terms remain. Next is actual spectral contraction or radial closure, not a generic inverse inference.

December21 B489: [Native frequency clusters](../../explorations/conditional-build/d2-frequency-clusters-2026-12-21.md) proves an analytic similarity-normalized large-coupling limit of K0 with spectrum contained in plus/minus 2sqrt2. Actual small-h eigenvalues lie near those two nonzero values; reality and semisimplicity are not established. Next is endpoint mode visibility and cancellation, not a generic holonomic inverse claim.

December21 B490: [Native radial closure](../../explorations/conditional-build/d2-radial-closure-2026-12-21.md) closes B485 finite bounded-realization gap using regular relative periods, half-integer edge monodromy and a normalized fixed-contour moment system. Original response entries and determinant have bounded index. Next is a quantitative harmonic zero-avoidance/inverse estimate; no nonlinear convergence or full obligation closure. LC491 takes precedence.

December21 LC491: [fixed-flow quotient](../../explorations/conditional-build/lc-fixed-flow-2026-12-21.md) proves observable ranks512 at zero,704 at plus/minus2,768 otherwise on the unchanged six-S128 pair. Exceptional64 hidden states are stationary. This closes LC487 quotient prerequisite but not its positive-cost feasibility. B492 returns to native harmonic inverse/convergence.

December21 B492: [Native harmonic inverse](../../explorations/conditional-build/d2-harmonic-inverse-2026-12-21.md) establishes exponential stationary inverse bounds on all nonzero harmonics for compatible clocks, plus B486 lifted right inverse on a declared analytic-width coefficient space. The quantitative inverse gap is closed at the stationary derivative; cumulative analytic loss and nonstationary/nonlinear control remain. B493 should address that native convergence obligation, not another generic stationary estimate.

December21 B493: [Native mixed tensor response](../../explorations/conditional-build/d2-mixed-tensor-2026-12-21.md) supplies an explicit nonzero coupled tangent and a finite W tensor W driven realization of the entire mixed metric derivative, including forced kernel trace and original weak output. Full analytic data were already owned; removing W was not a new route. Next is the actual input-preconditioned response estimate and higher remainder, not another seed or closure calculation.

December21 B494: [Native leading mixed response](../../explorations/conditional-build/d2-mixed-leading-2026-12-21.md) has an exact zero correction-correction bank and a bounded rank-four input-preconditioned limit in the order R->0, h->0, then large frequency. The coupled-seed subtraction cannot cancel this coefficient. This is a concrete cancellation to test at fixed h and regulator, not a nonlinear inverse. LC495 next.

December21 LC495: [Same-action nonlocal energy](../../explorations/conditional-build/lc-nonlocal-energy-2026-12-21.md) supplies a positive shifted-energy form measure on full Q and a kinematic distributional longitudinal flux. The changed observable avoids LC483's pair-creation obstruction without changing H, admission or smoothing. Native transfer, quantum endpoint and canonical local-current claims remain open. No repeat density-bound/flux-only run; B496 resumes native fixed-parameter estimate.

December21 B496: [Native lower-action assembly](../../explorations/conditional-build/d2-native-lower-2026-12-21.md) supplies exact geometric columns including normal and label derivatives, and an untruncated supplied-background interaction evaluator. Next is transport-aware field closure and full native stationary-background input. A finite point-vector span is not field closure; no fixed-regulator estimate is claimed.

December21 B497: [Native background oracle](../../explorations/conditional-build/d2-background-oracle-2026-12-21.md) supplies full fixed-small-h stationary coefficients to certified accuracy, with error transport into B496. The generic contraction mechanism and native existence were already owned; evaluated own-wedge constants and executable arrays are new. Next is transport-aware field closure and descriptor assembly, not another leading-h substitute.

December21 B498: [Full native label transport](../../explorations/conditional-build/d2-label-transport-2026-12-21.md) supplies the geometric lower action on the entire tensor-equivariant map domain. Fixed-label output differentiation and dilation-frame transport are retained; no eleven-column closure inference. After LC499, assemble controlled kernel/image blocks with the B497 background oracle.

December22 LC499: [fixed-cost feasibility](../../explorations/conditional-build/lc-fixed-feasibility-2026-12-22.md) establishes feasibility iff zero amplitude. A full-carrier quartic spectral factor excludes every nonzero amplitude, including the exceptional observable quotients. No further amplitude or norm variants; a new Merge test needs a specified admitted-state or native domain/current bridge. B500 returns to native descriptor assembly.

December22 B500: [Certified native kernel inverse](../../explorations/conditional-build/d2-kernel-inverse-2026-12-22.md) supplies the executable normal projector/group inverse and full finite-coupling kernel inverse with separate background and series errors. Next use these in actual image blocks and the original fixed-regulator mixed response; no chosen-sample determinant or nonlinear estimate is inferred.

December22 B501: [Native image generator](../../explorations/conditional-build/d2-image-generator-2026-12-22.md) supplies executable frequency coefficients and kernel reconstruction with errors for the full stationary background. Actual-residual bounds improve the kernel error estimate. Propagator, original metric output and nonlinear inverse remain separate; LC503 precedence unchanged.

### December25 deferred interpretation: history as a constrained merge of views

Authority: Joe direct chat 2026-12-25. **UNDETERMINED** native hypothesis; idea capture only, not a new run, priority or physical choice. Joe proposes views first and a constrained shared history, with the future not necessarily fixed. Preserve for later extraction; it does not displace L1/L2 or the December26 checkpoint.

The [explicit compression](../../explorations/conditional-build/lc-merge-map-2026-12-21.md) and [view-descent exclusion](../../explorations/conditional-build/lc-merge-view-descent-2026-12-21.md) are SPECULATIVE frozen lane-C comparators. The former supplies a positive autonomous rank256 quotient of the rank768 realization, with a rank512 kernel, factoring through the rank384 joint readout; it loses original-view data. The latter binds the common-static, all-amplitude view-preserving class, not every shared description. Neither result establishes a native history, an arrow of time, or positive autonomous dynamics for each original view. Noninjectivity alone supplies no monotonicity or past/future asymmetry.

Deferred questions and triggers: (1) distinguish positive per-view costs from an owned positive per-view dynamical realization; (2) classify whether the compression kernel is forced by the declared generator pair or depends on map/target choices; (3) require an actual monotone quantity before interpreting loss as irreversibility; (4) require a same-action solution/domain bridge before relating D2 constraints to a spacetime assembled from slices; (5) reconsider requirements wording only if that distinction changes an owned success criterion. No new test or requirements edit here. QBism, PBR and relational-QM pointers remain Joe-supplied, unverified literature leads; no claim of satisfying or escaping any theorem is adopted. K95 held; K77 control only; SOURCE, grades, matrix, ledger verdicts, caps, bets and priorities unchanged.

## December25 consolidated considerations — captured December27

**Authority and provenance:** Joe direct chat Dec25, resumed explicitly Dec27. This is the consolidated Dec19–25 consideration set, including the shorter history-as-merge entry above. **Disposition: deferred capture; no scientific test selected.** Native conjectures remain **UNDETERMINED**. K95 held; K77 control only. No SOURCE, grade, matrix, ledger verdict, cap, bet, requirements, priority or physical-choice change. L1/L2 and the checkpoint retain their existing place. Judge later candidates by a definite test on owned objects, not conformity to conventional expectations. Simulated lenses are idea generation, not independent evidence.

The numbered groups below preserve the supplied topics, including speculative readings, possible tests, withdrawn claims and publication questions. They are not a new results catalogue. Historical counts, equations, literature attributions and claimed prior assessments are **user-supplied leads unless explicitly authenticated below**. Literature has not been verified in this documentary capture; no theorem is imported as native physics. Reuse existing owners before assigning a run.

### 1. Interpretive frame

Joe's frame: views first; different observer slices constrained into a historic physical state, not necessarily a fixed future; their constrained combination as four-dimensional history. Related conjectures: observers contribute to field computation; light speed measures transfer between observers; the shared universe resembles overlapping observer cones. All remain interpretations needing a readout, combination rule and observable discriminator. A geometric section is not automatically a QBist agent.

### 2. Joe's three highlighted questions

- **Signals and an open future:** locally modifiable data versus analytic clock classes; John-type nonlocal ultrahyperbolic admission and analytic-wavefront propagation (Sato/Hörmander pointers). Compare the characteristic/signal cone of an actual section-restricted operator with that section metric's light cone; retain the scalar control with slice speed squared 3/4. Ask whether an admitted one-time hyperbolic restriction exists. **Correction:** analyticity is a regularity/continuation property, not a metaphysical determination principle; smooth non-analytic hyperbolic data can also determine a unique future. A signal/front requires an owned propagation problem, not the signature alone. Attach only to an existing L1 domain/characteristic test when ready.
- **The 128 visible dimensions lost in compression:** preserve the question whether the discarded family `f=gamma05 s, a=gamma45 s/2, b=s` is intrinsic, whether its dimension is forced by the simple-factor multiplicity, and what varies across the supplied nullity-8 map ansatz. Authenticate the ansatz and family before a new computation. [The explicit map owner](../../explorations/conditional-build/lc-merge-map-2026-12-21.md) does own rank768 source, rank256 positive quotient, rank512 kernel, factorization through rank384 joint readout and loss of shared-F data. Thus distinguish the 384 dimensions invisible to the instantaneous joint readout from the additional 128 lost inside that readout. One selected map does not prove uniqueness of its kernel. Trigger: a classification of admissible maps/targets in the unchanged class, if not already owned.
- **Metastability/finality front:** nonlinear saturation versus blow-up, number of end states, spreading speed from a declared dispersion relation, and symmetry or asymmetry of the two sheets. Frozen growth, kappa/2 and transported self-resonance are proposed hooks, not a nonlinear selection law. Attach to actual coupled nonlinear estimates only; no new finality interpretation follows from a linear instability.

### 3. Views, merges and information — deferred test inventory

- **Price of positivity:** test whether loss of visible information or nonlocal admission is necessary in a specified class, rather than generalizing from tried examples. Reuse merge-map, view-descent, fixed-feasibility and nonlocal-energy owners.
- **Two quotients:** observationally invisible equivalence versus loss of visible data. Neither word “quotient” nor noninjectivity establishes thermodynamic irreversibility. The positive factor's norm-preserving flow can remain reversible; information loss is in the projection.
- **Conserved versus decreasing storage:** test a non-increasing positive form on an owned reduced system only after checking the growth/eigenvector obstruction and passivity prerequisites. Do not treat dissipativity as automatic escape from a positive conserved-form exclusion.
- **Memory and unresolved inputs:** Mori–Zwanzig comparator: projection produces memory and a term depending on hidden initial data. A statistical noise law needs a state/distribution; this is not a derivation of quantum probability.
- **Restrict then quotient:** audit exact classes of earlier exclusions before proposing a subquotient. Gupta–Bleuler, BRST and ordinary graviton reduction remain comparators. A Jantzen-filtration analogy for a parameter-dependent family needs the relevant form/module structure, not merely a parameter lambda.
- **Per-view arenas:** positive local costs versus positive autonomous per-view dynamics, plus maps relating the spaces. Requirements wording stays unchanged until this distinction changes a typed success criterion.
- **Views as ports:** frozen readouts do not supply inputs. A controllable/observable Kalman decomposition requires an owned input map, state equation and output map on the same construction; inspect main-lane response data before drawing the four-way decomposition.
- **Minimal memory:** observable/predictive quotient dimension as required state memory in a declared realization class; retain the reported 512-to-768 closure change as a pointer, not a universal observer capacity.
- **Interleaving:** a product-limit evolution and the commutator of N,C may quantify order dependence; check actual domains and generator conventions. Fixed-cost positivity only at lambda0 is already owned in the frozen class; not a new universal statement.
- **Depth to finality:** maximal word length in a fixed observability construction can quantify reconstruction depth. It is not elapsed time or finality without another bridge.
- **Non-selectivity:** the reported rank512 positive family of dimension32768 may describe multiple compatible structures; interpreting these as histories does not supply equivalence, dynamics or selection.
- **Consensus:** retain agreement/loss and commuting-update analogies, but reject the universal inference that lossless merging requires commuting updates; that depends on the merge semantics and retained information.
- **Record binding:** a kernel leaves the record underdetermined. Calling the hidden freedom an open future requires a time-dependent interpretation and discriminator.
- **Closure/current echo:** compare the 256 additional closure coordinates with native current-carrying trace data only through a typed map; equal dimensions alone supply none.
- **Microcausality:** for a supplied observable algebra and spacelike relation, test commutators of the nonlocal constructions. Standard microcausality asks for spacelike commutation; it is not supplied by choosing an order between noncommuting observables.
- **Selection by commutant/tomography:** reuse LC479–LC491 and fixed-feasibility before testing compatible-form dimension, irreducibility, closure plateaux or added view constraints. Schur-type uniqueness presupposes existence and the relevant representation/adjoint hypotheses; real semisimple spectra term by term alone do not prove a common positive form.
- **Matrix completion/statistics:** chordal positive-definite completion, possible cycle obstructions, unique maximum-determinant completion and the old t=2/3 Schur-factor maximum are unverified comparator leads. State partial-matrix pattern, feasibility, fixed entries and normalization before applying them; no universal “first failure is a 4-cycle.” Extending an optimization criterion to the full 32768-dimensional family would be a new selector, not an owned choice.
- **Signed marginals:** Abramsky–Brandenburger/no-signalling probability-table comparison needs a measurement scenario; Hermitian forms with positive restrictions are not already probability tables.

### 4. Light cones, scale and time

- **Cone plus volume:** keep pointwise quadratic-form reconstruction separate from spacetime causal-order reconstruction and its causality hypotheses. Reuse the Dec19 record; no new test from restating it.
- **Singularities:** specified classical system/domain, stress tensor or equivalent energy condition, actual solution, trapped-surface and global causality hypotheses. A quantum positive-state rule is not a prerequisite to every classical singularity question.
- **Null graviton reduction:** retain ordinary linearized-gravity N-perp/N signature(2,0) as comparator. Cancellation is not nullity; the conformal tangent is not fibre-null; the native control's dt is timelike. Native trigger: action-owned gauge directions and characteristic set on the same construction, then test the quotient. ROR-15/39 are supplied reuse pointers.
- **Null-integrated positivity:** ANEC, Hartman–Kundu–Tajdini, Faulkner and Gao–Wald are literature leads, not a theorem that every QFT quantity integrated over every light ray is positive or that any higher-dimensional model has no shortcut. Require the actual stress observable, state, complete curve, geometric/boundary and energy hypotheses. Check earlier null-energy owners.
- **Euclidean-base scale clock:** retain the assessed signature arithmetic (4,0) base, (9,1) fibre, (13,1) total and simultaneous base/mixed sign change. Reuse K708/K709. Gate: an owned Euclidean-base action with a scale covector noncharacteristic for its full constrained operator; positivity transfer to base time is separate.
- **Tilt period/temperature:** authenticate continuation and normalization before connecting a compact tilt orbit to a 2pi thermal periodicity; periodicity alone is not Hawking/Unruh temperature.
- **Preferred slicing:** none selected by merge results. CMC/York-time or shape-dynamics comparisons need dynamics; mean curvature of a section in Y is not mean curvature of a spatial slice in spacetime.
- **Time-axis topology:** preserve earlier corrections: J_u has no u-to-minus-u orientation obstruction; fixed-metric time-axis choices are contractible; all-clock algebra is not a foliation theorem; observer freedom needs an equivalence theorem. Do not conflate those choices with the full Lorentz-metric fibre's RP3 core.
- **Fibre-dependent spectrum condition:** inspect the proposed Aff(4)/O(3,1), GL(4)-orbit argument before using it; a nonempty invariant subset of nonzero base covectors alone cannot distinguish mass shells under the stated transitive action. A meaningful cone rule may depend on g and time orientation. This is not an owned solution-spectrum result.
- **Ghost/tachyon distinction:** positive scalar L2 norm, indefinite component pairing and the sign of a wave operator's dispersion are different questions. Infinite-component unitary/world-spinor approaches (Majorana, Grodsky–Streater, Ne'eman–Šijački) remain unverified literature leads with separate costs.
- **Extra-time dispersion:** the scalar relation omega²=k²-l² and its admitted cone need a declared frame/symmetry class before a Feinberg-type comparison; no native positive-mass identification.
- **Generalized free field:** retain only the proposed section two-point-function test of spectral support, locality and covariance. A positive full description can have a non-autonomous restricted readout; that fact alone does not identify a generalized free field. “No particles from the fibre” remains withdrawn (supplied ROR-12 pointer).

### 5. Stability, resonance and arithmetic

- **Krein signs:** attach energy signatures to resonant modes only where an owned form and Hamiltonian/Krein hypotheses exist. The claim that negative-energy modes can grow *only* through an opposite-sign collision is too broad without that class and its spectral assumptions.
- **Continuum/phase mixing:** Landau damping and Penrose stability as comparators for a declared measure, coupling and equilibrium; section evaluation is not automatically fibre integration. No automatic dissipation or arrow of time.
- **Parametric growth:** inspect Floquet owners for a periodic drive before classifying the two-sheet growth as Mathieu tongues.
- **Local-global shells:** preserve proposed Meyer, Hasse–Minkowski and binary-character applications with rationality, indefiniteness, rank/nondegeneracy and counting conventions explicit. Five variables alone do not force a nontrivial zero of an arbitrary form. Prime obstructions and the D=5 residue claim require the actual shell/form. Integer null vectors remain kinematic, not nonzero vertices or a common explanation of dynamical resonances/protecting identities. No new arithmetic computation selected.
- **Metamaterial control:** hyperbolic media, nonlocal cutoff and transformation-optics analogies may motivate a laboratory scalar control. Qualify medium constitutive and signature restrictions; no blanket equivalence of any metric to a realizable medium or experimental GU claim.

### 6. Interpretation and obligations

- **QBism / relational QM:** non-unique descriptions and limited global merging are possible interpretive comparisons; positive probabilities/coherence remain obligations. Reuse the no-arbitrage comparison. A geometric observer need not be an agent.
- **PBR, Bell, Kochen–Specker:** future quantum claims must specify which theorem hypotheses their ontological/measurement/preparation model satisfies. **Do not adopt “geometry as record avoids PBR”** without that model. Constraint-induced subtleties of independent preparation are a question, not an exemption. No theorem automatically applies to every classical geometric construction merely by its name.
- **Estimable quotient:** positivity on estimable observables needs an owned estimator/readout and dynamics; reuse the merge-visibility limitations.
- **Cutoff-dependent viability:** distinguish a scoped low-energy effective regime from full-theory health only when a scale and bounds are owned. No new verdict vocabulary adopted.
- **Ghost-cure history:** symmetry reduction is an important comparator, not a verified claim that every successful treatment used the same mechanism or only a special dimension.
- **Black-hole controls:** eternal two-sided geometry is not generic collapse; Euclidean Schwarzschild is a contextual comparator; Dafermos–Luk's C0 extension does not establish physical passage. Traversability/negative energy/no-shortcut statements require separate hypotheses, not a universal package. No native black-hole or wormhole claim.

### 7. Process/publication questions — no action selected

Retain for Joe: review large forecast surprises and their common features without confusing confident easy tests with calibrated frontier odds; symmetry-rigidity draft review; possible self-contained December cone-geometry paper after prior-art checking; currency checks for pre-K95 drafts; and already-gated Shale/implementability work (supplied ROR-34/38 pointers). None changes publication authority or research selection.

### Capture disposition and revival

This entry preserves the complete topic inventory without treating the supplied keyword counts or citations as verified. Already-assessed items remain pointers, not repeat runs. The three highlighted questions survive as **potential** follow-ups: section signal-cone compatibility, compression-kernel classification, and nonlinear fate/front propagation. They become eligible only with their named operator/domain/map prerequisites and the existing selector. No new percentage forecasts, ranking, slot or immediate experiment is assigned. Toy results can also indicate a wrong comparator construction; the interpretation does not choose between that and native relevance.

## December28 usefulness audit — cheap checks and the best survivors

Authority: Joe's request to find promising high-impact/low-effort tests, followed by “Continue.” Basis: freshly fetched `origin/main` at `f70cd59aa5c0093d7de17dd4b20f16bc54631032`. **T3 LB-CLASS reuse/readiness assessment**, not a new scientific run, lane-C dispatch or frontier theorem. Existing exact certificates were replayed without rewriting them. K95 held; no SOURCE, grade, matrix, forecast, counter, bet, cap, requirement or priority change. B502 native and LC503 precedence remain unchanged. Impact below distinguishes relevance to the interpretation from movement of native L1/L2; low effort is not itself a reason to displace native work.

### Highest-value cheap finding: the selected kernel is not arbitrary within the owned ansatz

[LC451's owner](../../explorations/conditional-build/lc-merge-map-2026-12-21.md), section2, already supplies a coefficient algebra B of dimension8, a registered intertwiner space of dimension8 over the same coefficient field, scalar target matrices n,c, and a surjective map Q with QJ=I. These facts give the following explanatory corollary without another map search:

1. For b in B, `diag(b,b) Q` is an intertwiner because the target n,c have scalar entries.
2. This map from B to the intertwiner space is injective: `diag(b,b) Q=0` implies `diag(b,b)=0` after multiplying by J.
3. Equal dimensions therefore make it onto: every map in this **registered coefficient ansatz** has that form.
4. If its target rank is256, `diag(b,b)` is invertible on the target, since Q is onto. Consequently its kernel equals ker Q.

Thus **every full-target-rank map in this family loses the same 512-dimensional state kernel and the same 128-dimensional part of the original joint readout**. The displayed discarded spinor family is not removed merely because the producer picked the first nullspace vector. The coordinates or target norm can vary without changing that kernel. Nonzero b is not enough: B has zero divisors, and lower-rank maps can discard more.

This is a direct extraction from owned facts, confirmed by one read-only mathematical specialist; no new LC credit or unrestricted classification is asserted. It applies only to the fixed generators, fixed target pair, fixed coefficient algebra/ansatz and owned carrier. It does not classify arbitrary intertwiners, alternative admitted restrictions or native solution spaces. It supplies neither original-view preservation nor a canonical physical history. Re-solving the96-variable system as a new scientific run would repeat owned coverage; the owner already warns against doing so.

### Other cheap questions resolved by reuse

- **Per-view positive dynamics:** the [rank512 family](../../explorations/conditional-build/lc-merge-family-2026-12-21.md) fixes positive minimum-quotient costs, not autonomous evolution of q±=(f,a±b). In its displayed zero-amplitude flow, fdot=-i c. Initial data with f=a=b=0 and c nonzero have both current views zero but a nonzero next F derivative. Thus neither instantaneous q± is a closed first-order state for all those admitted data. Adding jets, restricting initial data or supplying hidden information asks a different question. No broad exclusion of every single-view realization follows.
- **“Only non-increasing energy” escape:** [passivity assessment](passivity-assessment-2026-12-15.md), section3, already gives `2 Re(lambda) v*Pv + ||Cv||² <= 0` on an admitted growing zero-input eigenvector. Strictly positive stationary storage cannot satisfy it; semidefinite storage must erase that mode and an output seeing it cannot descend. A new SDP on the unchanged sector is unnecessary. Moving storage, changed domains/terminations and coarser readouts remain distinct.
- **Memory as intrinsic history/instability:** [two-map owner](../../explorations/conditional-build/memory-two-map-2026-12-16.md) already exhibits zero feedback memory with hidden initial forcing, and a growing intermediate memory pole for the same stable full system under another splitting. Only the full reconstructed response is invariant. Neither a memory pole nor disappearance of the memory kernel decides physical instability or observer autonomy.
- **Restrict then divide:** [view-descent](../../explorations/conditional-build/lc-merge-view-descent-2026-12-21.md) already treats arbitrary common invariant R subset S while retaining both original views and one common-static positive form for all real amplitudes. It is not an overlooked step beyond restriction-only work. Its exact scope leaves other hypotheses open; do not repeat it under BRST terminology.
- **Depth/finality:** the same owner gives the identity reconstruction stack `(O,FN,FNC,FNCN)`. Word length3 is a supplied upper bound for this construction, not a proof of a minimal observability index, a propagation time or an irreversible finality depth. A minimum-word exercise would have little native impact unless tied to an actual measurement/time model.
- **Fixed-cost selection and covariance tomography:** [fixed-feasibility](../../explorations/conditional-build/lc-fixed-feasibility-2026-12-22.md) already closes every nonzero real amplitude in its declared class; [the complete family](../../explorations/conditional-build/lc-merge-family-2026-12-21.md) already owns32768 dimensions at zero amplitude. Extra views must be specified with their costs before tomography can select anything. A maximum-entropy/max-determinant choice would be an added criterion requiring justification, not a consequence of existing dynamics.

### Ranking after the owner audit

| Consideration | Potential impact | Effort/readiness | Disposition and decisive next object |
|---|---|---|---|
| Kernel forced versus chosen | High for the merge interpretation; limited direct native impact | Very low; resolved within the fixed ansatz above | Retain the corollary, drop a duplicate search. Native transfer still needs a same-action solution/readout map. |
| Actual native propagation and original metric response | Highest direct L1/L2 impact | Ready continuation but not a cheap matrix substitution | Keep current main-lane direction. [B501](../../explorations/conditional-build/d2-image-generator-2026-12-22.md) supplies coefficients/errors, not a propagator or integrated-output inverse. |
| Section signal cone versus section light cone | High: could test physical propagation | Medium/high; incomplete inputs | First declare the section-restricted, constraint-compatible **full coupled** characteristic/domain problem, including the basic-metric integrated row. Do not use a convenient pointwise square matrix or only the fermion symbol. [Reduced-symbol owner](../../explorations/conditional-build/d2-reduced-symbol-2026-12-16.md) states this boundary. Attach when the native continuation supplies it. |
| Nonlinear fate: saturation, blow-up, fronts | High: distinguishes instability from bounded dynamics | High; not presently a low-effort certified test | Needs an invariant action-owned nonlinear system and declared data/current/domain, or a clearly labelled scout with no proof claim. B501 frequency coefficients alone are insufficient. Preserve as an L1/L2 question, not a separate finality run. |
| Positive per-view spaces with relations | Medium/high for the interpretation | Premise correction is cheap; construction is gated | Current view costs are not autonomous spaces. Specify admitted data or predictive extension before testing a new model. Do not rewrite requirements yet. |
| Passive rather than conserved energy | High if it genuinely changes feasibility | Cheap eigenvector screen already owned; native ports gated | Reuse the screen; no unchanged-sector solver run. Require same-action input/output supply and solution map for the surviving port formulation. |
| Memory/noise, minimal realization, observer depth | Medium for modelling correctness | Cheap replays completed; core facts already owned | Keep both memory and hidden-initial-data maps. No new quantum/noise law; noisy reconstruction needs accuracy and measurement assumptions. |
| Extra-view tomography / entropy selection | Medium in toy; low native reach without bridge | Algebra may be tractable but inputs/selection principle missing | Name actual new views/costs or a justified objective first. Do not invent them to get uniqueness. |
| Krein signs and resonance/continuum analogy | Potentially useful for classifying a mechanism | Not a cheap table annotation | Resonance arithmetic is kinematic; require an energy form and a map to actual modes of the same generator before assigning signatures. Arithmetic resonance alone is not a dynamical Krein collision. |
| Null-energy, scale-time, Shale and topology interpretations | Potentially high eventual reach | Different missing solution/state/continuation objects | Existing gates remain; none outranks the actual native solution/domain bridge on readiness. No new literature theorem or physical claim adopted here. |

**Recommendation:** keep the native L1/L2 order. The best cheap contribution from this audit is to extract the forced-kernel fact and remove the false autonomy/passivity/memory shortcuts. There is no demonstrated new low-effort test here that closes a full U01 obligation. The signal-cone question is the strongest *new physical discriminator* to retain, but only once its same-action restricted problem is typed. This ranking is not a changed priority rule or a claim that every literature lead has received a full prior-art audit.

### Replays, coverage and accounting

Executed without certificate writes on the pinned owner state:

- `tests/program-focus/d2_merge_map_probe.py`: **37 checks**, exact stored-certificate match; rank88/nullity8, rank256 quotient and discarded-view witness authenticated.
- `tests/program-focus/memory_two_map_probe.py --verify`: **39 checks**, exact stored-certificate match; both Laplace channels, split-dependent poles and minimum predictive extension.
- `tests/program-focus/passivity_reference_check.py`: **20 checks**, including growing-state rejection, semidefinite erasure, stable control and signed-transfer/positive-scattering distinction.

Total **96 passing existing exact controls**, not96 discoveries or new forecasts. No unexpected mismatch and no code/certificate change. The kernel corollary uses the owned dimension and right-inverse proof, not a newly sampled rank or an unrestricted numerical search. Specialist review confirmed its precise fixed-ansatz limits and that another solver run would add no scientific coverage.

Coverage was targeted full reads of merge-map, ideal, visibility, view-descent, family, fixed-feasibility, passivity and memory owners plus the relevant native reduced-symbol/image-generator and admission/readout sections. The most actionable clusters received this owner audit; other captured topics remain deferred. This is not a corpus-wide novelty assertion or verification of all cited literature. Owner-native process gates and local-link checks apply to this documentary entry. Eight full U01 obligations, E1 unspent/not ready, all scientific counters, forecasts and bet balances remain unchanged.

## December30 capture — merge-pair computation for verification and one literature lead

**Authority and provenance:** Joe direct chat 2026-12-30, note sections 2 and 3, both marked consider items and non-prescriptive: the agent decides whether, how and when to act and should correct wrong premises. Basis: freshly fetched `origin/main` at `df0185b0f07961a818f7f46ba3e3209bdc33a873`. K95 held; K77 control only. No SOURCE, grade, matrix, ledger verdict, cap, bet, requirement or priority change. Section 1 of the same note is Joe's checkpoint decision and is recorded in the [U01 assessment](u01-convergence-assessment-2026-12-19.md).

### 1. Supplied computation on the frozen merge pair — selected for one bounded exact verification

Supplied status: **unverified.** Done 2026-12-25 by Joe's assistant from the owned `natural_N`, `natural_C` of [the connection-merge certificate](lc-connection-merge-certificates.json) and the multiplication of the joint-view cover probe. Ideal dimensions and minimal polynomials used exact rationals; ranks used a 48-dimensional model (six coordinates times the 8-dimensional regular representation of the even coefficient algebra) modulo one prime; the scaling by 16 to the 768-dimensional carrier was assumed, not checked. An earlier hand check claimed anticommutation only on the positive factor; item (a) is the supplier's corrected statement.

The nine supplied claims (a)–(i) are preserved verbatim in the [preregistration](lc-merge-anticommutator-preregistration-2026-12-30.json): the anticommutator K = NC + CN and its nilpotency; the ideal it generates inside J; a second M2 factor with C² = +1/8; the module decomposition 768 = 384 + 256 + 128; the kernel of the positive map as the invariant closure of the unobserved coordinates; exceptional amplitudes lambda = ±2; the spectrum of C²; dimension, radical and center of the algebra; sign symmetries.

Supplied reading, to accept or reject: in this frozen class the maximal autonomous quotient of the joint readout is exactly the factor on which N and C generate a compact algebra, and what is discarded is a non-compact counterpart. The supplier suggests no native, physical or particle interpretation; these are coefficient dimensions in a SPECULATIVE lane-C class.

**Disposition:** one bounded exact verification, Joe-directed, T2, registered before any computation. It is verification of supplied structure in the unchanged frozen class, takes no bet credit and does not move the LC cadence. **Outcome (2026-12-30):** [verification note](../../explorations/conditional-build/lc-merge-anticommutator-2026-12-30.md). Every supplied number, dimension, inclusion and polynomial is confirmed exactly. One clause of (e) is false in its natural reading and is corrected: the 128 discarded readout dimensions come from the invariant subspace W, not from the second factor, which the joint readout does not see. Under the registered criteria the all-claims question is RULED OUT on that clause; Brier .735. The offered reading is accepted in its first half and corrected in its second. No bet credit and no verdict change.

### 2. Literature lead — 3D Ising "arithmetic construction" (typed comparator only)

Supplied, **not verified and not fetched by the agent** (the identifiers below are as supplied): arXiv:2612.31314 (Li, Li, Qi, Sun; 18 Dec 2026) is said to claim an exact convergent series for the pressure of the simple-cubic ferromagnetic Ising model at all positive temperatures and real fields, with main theorems formalized in Lean 4; "exact" there means each coefficient has a finite formula and the series converges with a proved truncation bound, not a closed form. A companion arXiv:2612.02396 is said to argue non-holonomicity, and an alphaXiv note (Tunguz, 27 Dec) to recover spontaneous magnetization from one normalized coefficient per order. Joe's assistant read abstract and overview pages only. The claim is two weeks old and unreviewed, in a problem with a long history of failed claims. **Do not certify.**

Why Joe notes it, as context only: a symmetry (spin reversal) reorganizes an expansion that stops at zero field into one that converges everywhere; a positivity structure (Lee–Yang zeros as a positive measure) is what makes finite-order data sufficient, a contrast case to this repository's finite-jet non-determination results; and it is an example of "exact but not closed-form".

**Disposition:** deferred capture. No shared object with GU or GU* is claimed, no run is selected, and nothing here is evidence for or against any repository result. Revival condition: the result survives outside review, and a future write-up has a specific place for a contrast case; then cite it as a typed comparator with its hypotheses stated. The Lee–Yang positivity contrast is the one item with a possible later use, and only as an illustration.

## December31 capture — three candidate insights from an outside-method comparison

Authority: Joe direct chat 2026-12-31 ("dig in for novel or profound insights relating these learnings"), following a question about Google DeepMind's D4RT video-reconstruction model (arXiv:2512.08924; read by the agent from search summaries only, not certified). D4RT shares no object with GU or GU*. It is used here only as a source of method: it stores one scene representation and puts the camera into the *query*, never into the representation.

Everything below is **candidate**, T3 documentary capture. Nothing is a result of this repository until it passes a preregistered run with review. No scientific slot, forecast, cap, bet, priority, SOURCE, grade or verdict changes. K95 held; K77 control only. GU-COMPARATOR-ROUTING classification for this section: `INTERNAL_STRUCTURAL_ONLY`.

### 1. Candidate theorem — a Lorentz-invariant fibre measure reads only the section

**Statement.** Use the setting of the [regulator-class note](../../explorations/conditional-build/d2-regulator-class-2026-12-16.md) §2: fibre Y of signature-(3,1) metrics at a point, G₀ the identity component of the Lorentz group of the section metric η acting by y → LᵀyL, and F: Y → V any measurable G₀-equivariant map into a finite-dimensional real representation. Let m be any Borel measure on Y, invariant under G₀, with ∫‖F‖ dm finite. Then for m-almost every y, either y lies on the conformal ray {cη : c > 0} or F(y) = 0. Hence

    ∫_Y F dm = ∫_ray F(cη) dm(c).

Signed measures are covered through their total variation.

**Consequence for the owned leading coefficient.** F vanishes on the conformal ray ([cone-decision note](../../explorations/conditional-build/d2-cone-decision-2026-12-15.md)). So a Lorentz-invariant measure for which the leading D2 coefficient is absolutely integrable is carried by the zero set of F, and the integrated coefficient is exactly zero. Three cases remain for any fibre regulator at this order: it diverges, it gives zero, or it is not Lorentz-invariant.

**What is new relative to owned results.** Theorem 1 of the regulator-class note covers densities only and explicitly leaves singular measures out; this covers every invariant measure, with no restriction to the class A or to a local tube. The owned support classifications ([null support](../../explorations/conditional-build/d2-null-support-2026-12-15.md), [global zero](../../explorations/conditional-build/d2-global-zero-2026-12-17.md)) start from cancellation by a positive measure; this starts from invariance and reaches the same zero set. The statement for a general equivariant F is new and applies at every order in h, not only the leading one.

**Hand proof (agent, unreviewed).**

1. *Boost averaging.* Fix a boost one-parameter group a_t. By invariance of m and equivariance of F, ∫‖F‖ dm = ∫‖a_t·F(y)‖ dm(y) for every t. Average over t in [−T, T], exchange the integrals (Tonelli; {F ≠ 0} is σ-finite because ‖F‖ is integrable), and apply Fatou as T → ∞. Boosts act real-diagonalizably on V, so the time average of ‖a_t·v‖ tends to infinity unless v is fixed by a_t. So F(y) is fixed by a_t for almost every y.
2. *Three boosts.* The boosts along three axes generate the Lie algebra, so F(y) is G₀-invariant for almost every y.
3. *Invariant nonzero values.* The set E_ε where F(y) is invariant and ‖F(y)‖ ≥ ε is G₀-invariant and has finite measure (Chebyshev). By Poincaré recurrence for a_1 on E_ε almost every point is recurrent; a recurrent point of a real-diagonalizable linear flow on symmetric matrices is fixed. Using three boosts again, almost every point of E_ε is fixed by G₀, hence a multiple of η. So off the ray F = 0 almost everywhere.

No Borel-density theorem is needed. The proof uses nothing about F except equivariance and measurability.

**Reading.** Averaging over frames is impossible for a noncompact group; the only finite invariant read-out of fibre data is evaluation at the section, which is GU's pull-back. This answers, in the invariant class, question 1 of the December 16 list ("what is a regulator allowed to be?"). It also recasts Corollary 1 of the regulator-class note: a compact region near the section gives a frame-labelled, covariant coefficient, in the way a depth map is camera-labelled. The live question becomes whether that frame-labelled component drops out of frame-independent quantities, not which regulator class to try next.

**Limits.** At a point, coefficient level, for absolutely integrable measures. Conditionally convergent, analytically continued or otherwise regularized prescriptions are outside it. It does not say F is the right physical integrand or that a physical regulator must be invariant. No physical preferred frame is asserted.

**Dispatch condition.** One T2 run: preregister, write the proof with the measure-theoretic steps in full, add exact probe checks of the three ingredients (equivariance on samples, real-diagonalizable boost action on V, fixed points of G₀ on symmetric matrices), one specialist review. Suggested forecast question: "is the statement true as written for every G₀-invariant Borel measure?" Not selected here.

**Outcome (2026-12-31, Joe-directed):** [ESTABLISHED as registered](../../explorations/conditional-build/d2-invariant-measure-2026-12-31.md), after one specialist review. The proof was simplified (no averaging or recurrence theorem is needed) and a continuity lemma was added. **Erratum to the "Reading" paragraph above:** the claim that a compact region gives a "frame-labelled" coefficient in general is wrong. What is forced to be non-invariant is the measure, not the value: the reviewer exhibited positive rotation-invariant measures whose integrated coefficient is exactly Lorentz-invariant, with either sign of the Weyl-squared coupling. The non-invariant value is specific to open regions near the section (Corollary 1 of the regulator-class note).

### 2. Candidate restatement — the merge lane is one Kalman decomposition, and positivity coincides with autonomy

In the frozen class of the [anticommutator note](../../explorations/conditional-build/lc-merge-anticommutator-2026-12-30.md), take the triple (generator L_λ = −iN − λC, hidden inputs ker O, read-out O). Its certificate already gives the four blocks of the standard decomposition from linear systems theory, for every tested amplitude:

| Block | Carrier dimension | What it is |
|---|---|---|
| Not reachable from the hidden coordinates, observable | 256 | V / ker Q, the first factor |
| Reachable and observable | 512 − dim Z_λ | the rest of ker Q |
| Reachable and unobservable | dim Z_λ = 0, 64 or 256 at generic λ, λ = ±2, λ = 0 | the fixed-flow invisible subspace |
| Not reachable and unobservable | 0 | — |

Two maximal objects defined independently then coincide:

- V / ker Q is the largest quotient of the read-out that evolves on its own (owned, anticommutator note §7).
- V / ker Q is the largest quotient of the state space carrying a positive form with N self-adjoint and C skew-adjoint. Hand argument: such a form makes the module semisimple, so any admissible quotient is a sum of simple modules; the second factor and the six-dimensional simple module each contain an eigenvector of C with real nonzero eigenvalue, so only first-factor summands can occur, and V / ker Q is the largest quotient with only those.

So in this class every non-unitary behaviour is downstream of the unobserved coordinates, and what the read-out sees without them is exactly the unitary part. That is the open-system principle obtained as a property of the frozen pair, not assumed. **Open question, not computed:** is the coincidence forced by how N, C and O were constructed, or is it special to this read-out? A test would vary the read-out among the other natural coordinate triples and recompute the two maximal quotients. This would be a lane-C refinement and would need the bet rules; not selected here.

### 3. Candidate screening rule — check compactness before searching

Items 1 and 2 are the same phenomenon. A finite invariant measure, or a positive invariant form, for a noncompact simple group exists only on the part where the group acts trivially or through a compact quotient. In item 1 that part is the fixed ray; in item 2 it is the factor where iN and C generate the quaternions. Several long searches in the record (regulator classes; positive forms on the whole merge module, on restrictions, on visible quotients) are instances.

Suggested documentary use, not a rule: before a run that searches for a finite, positive or normalizable invariant object, state which group acts, whether it is compact on the search space, and where its fixed or compact part is. If the group is noncompact and the search space avoids that part, the expected outcome is RULED OUT and the forecast should say so.
