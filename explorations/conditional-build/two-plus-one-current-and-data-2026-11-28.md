---
title: "Effective 2+1: normalized currents, family mixing and the first data test"
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: X-P2-P3
tier: T2
expected_delta: Separate the source-required higher-response distinction from normalization and mass-basis artifacts; identify a valid conditional universality test
actual_delta: Conditional current normalization and inclusive-rate formulas established; source-to-physical response remains unselected, so existing universality data do not yet adjudicate source 2+1
class_covered: Finite multiplicity weak-current carriers with an invertible kinetic map and explicitly common minimal gauging; separately a positive three-channel response with two equal singular strengths and one exceptional strength
premises:
- SC-GEN-01..06 and 50..57 with draft pp51,62,63,65 and TOE02:28:46..02:32:57; label and mass/flavor uncertainties retained
- Source geometric weak action and trace-augmented observation from source-weak-action-transport-2026-11-13.md; this is not automatically the primitive varpi current
- Invertible kinetic map and common minimal gauging are conditional premises; physical positive quotient and three-family admission are not derived
- The inclusive-rate comparison assumes all relevant neutrino channels accessible with common kinematics after known corrections, and no additional current/contact structures
source_bridge:
  status: conditional
  reason: The source supplies ambient sectors, observation algebra and a primitive current arrow, but not their complete normalized physical current, admitted three-family quotient, mass/flavor map or quantitative high-energy discriminator
kill_condition: A future source-required quantitative physical relation outside its applicable experimental region would trigger T1 adjudication; neither a raw coefficient nor a missing bridge is a source kill here
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# Effective 2+1: what would actually distinguish the imposter?

program_target: X-P2-P3
tier: T2
expected_delta: Make the source2+1-to-observable bridge precise without replacing its construction.
actual_delta: Normalization and inclusive-rate blind directions are explicit; the measured-current bridge remains conditional.

**ESTABLISHED:** the source asserts two true sectors plus an effective imposter and anticipates a higher-energy difference beyond mass. Existing geometric observation admits a trace-augmented three-spinor injection with identical normal weak action. In the conditional common-minimal-current class, kinetic weights cancel from normalized charges. In a separate conditional three-channel comparison, a two-plus-one singular-strength pattern can coexist with equal inclusive rates.

**RULED OUT:** no new source, physical-family or class-C exclusion is asserted. The algebraic controls show why raw kinetic weights, ambient inequivalence, or an inclusive universality ratio alone cannot supply the claimed physical conclusion.

**NOT MODELED / UNDETERMINED:** the operative physical three-family current, its positive quotient and pole normalization, the geometric-to-mass/flavor map, and a required deviation at a specified scale. No empirical GU exclusion or prediction credit is earned.

Basis: `176c546b49b00d820015b94cdfa2d7ec3d4a0f12`. [Evidence](../../lab/process/two-plus-one-current-data.json), [exact controls](../../tests/program-focus/two_plus_one_current_probe.py), [certificate](../../lab/process/two-plus-one-current-certificates.json).

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or borders a conventional particle-physics comparator. Any result about a standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126` Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-mass route binds only that named model. It is not evidence for or against Weinstein's source-native mechanism without an explicit typed bridge. Read [source-native routing](../../lab/methods/source-native-comparator-routing.md) and follow its source-native pointers before reusing this result.

Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`.

```gu-typed-objects
result: conditional source-to-current bridge and measurement applicability, not a physical generation theorem
carrier: source full complex S128 and observed trace-augmented receiver; conditional multiplicity current carriers separately admitted LAYER=ambient+observed+toy BRIDGE=gamma-contraction-not-projection CHIRALITY=S-FULL-DIRAC
pairing: independent source dual rows; nondegenerate kinetic map for algebra; positive physical Gram only as a separate hypothesis ON=declared-carrier
real_structure: source U(64,64), K95 and K77 distinctions retained; complex representation identities do not select a positive real quotient
grading: total nonchirality, correlated observed grading and physical weak chirality are distinct
action_owner: source-print primitive varpi arrow versus conditional common-minimal-current category, not a new proposed action
target: normalized observable interface MAP-TYPE=intertwiner
```

## 1. The strongest source-grounded conditional

If the source's two true sectors and effective imposter are realized as the observed families, and the higher action distinguishing them is operative on admitted physical states and currents, **the imposter must differ from their common response in at least one non-mass respect in that higher regime**. This is the source's qualitative commitment plus explicit realization premises. It is not a derivation of a tau coupling from a representation label.

| Source | Primary locus and polarity | What must travel with the claim |
|---|---|---|
| SC-GEN-01/02/04/05 | Draft p51 §11.2, p62 §12.10, p65 synopsis; disavows simple repetition, asserts effective imposter | Low-energy effective equivalence and higher inequivalence; no fixed physical scale or amplitude. |
| SC-GEN-03 | Draft p62 eq12.22, ASSERTS | The labeled imposter is the mixed `S(TX) tensor S(N)` summand, not the entire ambient RS kernel, its horizontal spin3/2 cousin, or the partner144. |
| SC-GEN-50/51 | TOE02:28:46–02:32:20, ASSERTS | Spoken zero-form/contraction/kernel description; inequivalent parent representations may restrict equivalently. The first-generation label is tentative. |
| SC-GEN-52 | TOE02:29:18, UNCERTAIN | The second-generation trace/traceless label confusion remains recorded. It is not resolved by this wave. |
| SC-GEN-53 | TOE02:32:57, ASSERTS | Higher-energy two-versus-one behavior beyond mass; preceding universality terminology is tentative. No quantitative onset, channel or lower bound. |
| SC-GEN-54/55/56/57 | TOE01:42:19/01:29:19; UCSD00:32:46/00:36:13, ASSERTS | Inhomogeneous/super-IG and pullback-to-three claims; low-energy effective imposter. UCSD and TOE are distinct sources. |
| SC-META-05 | Draft p63 footnote13, ASSERTS | Explicit mass-versus-flavor caveat. Calling a summand third does not authenticate its map to top, bottom, tau and nu_tau mass eigenstates. |

See [source register](../../lab/sources/source-claim-register.yaml), [TOE transcript](../../lab/sources/transcripts/toe-weinstein-gu-40-years.md), [draft extraction](../../lab/sources/gu-2021-draft-s11-s12-extraction-2026-08-03.md). SC-CHI-01/03/04 and 50–54 retain the nonchiral total, luminous/dark split and VEV/curvature conditions. This wave does not replace them with three ordinary repeated chiral families.

An existential higher-regime distinction does not imply a nonzero lower bound at a finite tested energy. A particular quantitative completion can certainly be excluded; the unspecified qualitative assertion cannot inherit that exclusion without the bridge. This logical limitation is not evidence that every quantitative completion exists or fits data.

## 2. Observation: three slots are not three physical generations

Reuse [weak transport](source-weak-action-transport-2026-11-13.md) and [imposter observation](krein-order3-observation-label-2026-11-20.md), rather than recomputing the Clifford decomposition. Let `j_H=i_H/4`, `j_N=i_N/10`, so their respective contractions are identity. Normalize

    j_Y = ((2/7) j_H, (5/7) j_N),
    I_hat = (j_H, -j_N) = I/40.

For `zeta=j_Y psi+I_hat eta`, put `beta=Gamma_H b` and `tau=Gamma_Y zeta`. The scalar coefficient map is

    (beta,tau) = [[2/7,1],[1,0]] (psi,eta).                 (1)

Its determinant is−1. Appending the independent `nu` gives three algebraically independent spinor slots **only in the trace-augmented receiver q**. Literal section pullback retains just `beta=(2/7)psi+eta` in this subspace and has a kernel. The imposter has `tau=0` but nonzero horizontal gamma trace. Neither the full q receiver nor this injected subspace is a source-certified physical three-family Hilbert space or a family count.

CategoryG's simultaneous normal form-plus-spin action intertwines q and acts by the same normal spin representation on these three slots. CategoryF's frozen spin-only action does not generally descend. This distinction is owned, not a new universal-covariance theorem. The full source current is also not absent: the independent primitive variation has the authenticated NE arrow

    delta_varpi d_A[xi tensor T] nu = xi tensor rho(T) nu.  (2)

[Source prescription](source-prescription-current-2026-11-13.md) isolates this arrow using independent bars and fields. It does not supply a complete physical current merely by naming it. CategoryG gauging on form plus spin and this independently varied parent varpi current must not be identified without their operator, dual, observation and domain maps.

## 3. The normalization-invariant minimal-current statement

Consider a finite carrier E and equation receiver F, with an invertible time/kinetic coefficient `K:E→F` and a vertex `V_a:E→F`. Its kinetic-relative endomorphism is `Q_a=K^{-1}V_a`. Independent invertible row/primal changes `L:F→F'`, `R:E'→E` give

    K'=LKR, V'_a=LV_aR,
    Q'_a=R^{-1} Q_a R.                                  (3)

Thus a raw matrix coefficient is not a basis-independent charge. For **common minimal gauging of that same derivative**, `V_a=K T_a`, so `Q_a=T_a` independently of invertible kinetic weights. This is exact algebra, not a claim that arbitrary interacting W-pole residues equal a tree-level charge.

For the physical positive version, assume an admitted isotypic carrier `E=M tensor W`, with `T_a=I_M tensor t_a`, and invariant positive kinetic Gram `G tensor I_W`. Choose `R=G^{-1/2} tensor I_W`. Then

    R† K R=I,   R† V_a R=T_a.                            (4)

Positive square-root existence and commutation prove (4), including nondiagonal multiplicity mixing. Mass matrices need not commute with G; after canonical normalization, separate unitary diagonalizations of charged and neutral masses may produce a mixing matrix in the charged current. Its inclusive row norm stays common only if the relevant neutral states are complete, accessible, and otherwise meet the comparison assumptions. An indefinite invertible K proves (3) but not a positive probability interpretation; a singular K first requires a specified quotient. Coordinate-dependent normalization produces connection terms and cannot be substituted into a full dynamical action without them.

This elementary normalization result is standard, with no world-novelty claim. Its value here is to prevent the geometric sector weights or W2's unnormalized coefficients from being credited as lepton nonuniversality. W2 also fails printed-endpoint fidelity. The source full operator has independent duals, form action and extra primitive variations; its physical restriction has not been proved to satisfy (4).

There is a concrete reason to keep that premise open: [current grading membership](source-current-grading-membership-2026-11-12.md) records no pure barred-nu/nu current in the printed source alphabet. Inserting a charged minimal SE Dirac term would create one. This wave does not insert that term or infer its coupling from a coordinate change.

**Countercontrol: gauge invariance alone is insufficient.** A separate vertex `V_a=KT_a+Delta_a` retains `K^{-1}Delta_a`. In the conventional SMEFT comparator, the gauge-invariant `Q_Hl^(3)` operator has flavor-dependent coefficients and changes W/Z vertices. Gauge invariance relates the corrections; it does not force their equality. [Grzadkowski et al., table2](https://arxiv.org/abs/1008.4884v3), [Falkowski–González-Alonso–Mimouni, eq2.2 and AppendixA](https://arxiv.org/abs/1706.03783v3). These operators are controls, not additions to GU or assertions about its Higgs owner. No all-orders Ward-identity universality theorem is claimed.

## 4. A genuine 2+1 response can be invisible to inclusive universality ratios

Even if a positive three-channel comparison is supplied, the mass-basis map matters. Assume, solely for this test, a charged-current amplitude with singular strengths `(a,a,b)` and mass-basis matrix

    A=U_e† diag(a,a,b) U_nu.

With unitary U_nu and a complete accessible neutral final-state sum, the inclusive strength is

    S_i=(A A†)_ii
       = |a|²+(|b|²-|a|²) w_i,
    w_i=|(U_e)_(3i)|²,  sum_i w_i=1.                    (5)

The proof is unitary cancellation in `A A†`. Consequently

    S_tau/S_mu = [s+(t-s)w_tau]/[s+(t-s)w_mu],
    s=|a|², t=|b|².                                     (6)

Equal weights make this ratio one even for unequal singular strengths. An exact finite witness is `P=ones(3)/3`, `A=I+P`: P is an orthogonal rank-one projector; A has singular values1,1,2, while `A A†=I+3P` has all diagonal entries2. Every inclusive ratio is one; off-diagonal information remains. This is a countercontrol to an inference, **not a GU construction or a claim that all experiments are blind**. Absolute strengths, neutral currents, flavor-changing effects or other interactions can still distinguish it. Rephasing-only distinctions may be unobservable in an even smaller experiment.

If the exceptional channel aligns with tau and the others with e/mu, (6) instead reduces to `|b/a|²`. If states are missing or differently weighted by phase space, U_nu no longer cancels from the accessible sum. Extra Lorentz structures/contact terms also change the formula.

HE-1 and CB-6 already own rank-one partner mixing and observation-kernel arithmetic. We do not rename partner144 as imposter128 or claim a new derived rank-one GU effect. The added result is the conditional **inclusive-rate blindness** and the exact alignment premise needed to use that older response shape in a physical test.

## 5. The first empirical target, with a usable conditional bound

HFLAV's published pure-leptonic extraction is `g_tau/g_mu=1.0016±0.0014`. With a real positive effective ratio, its decay assumptions and a one-dimensional Gaussian approximation, the nominal95% interval is

    0.998856 <= g_tau/g_mu <= 1.004344,
    -0.001144 <= (g_tau/g_mu)-1 <= 0.004344.              (7)

This is our arithmetic interval from their quoted uncertainty, not a new fit or collaboration limit. Unity lies inside it. Correlated ratios must not be counted as independent. [HFLAV2023, equations3–8](https://hflav-eos.web.cern.ch/hflav-eos/tau/end-2023/lepton-univ.html).

For the simple aligned left-current completion with no extra amplitudes, (7) bounds `|b/a|`. For an unaligned completion, the same extraction concerns the square root of (6), under its additional decay assumptions. It does not bound `b-a` independently of the weights. Low-energy four-fermion amplitudes are not automatically W-pole residues: new contact terms, neutrino content and radiative matching must be included. No GU parameter is fit or selected here.

The next measurements are a Z-tau width/polarization pair, because they separate left/right couplings; scalar/Yukawa comparisons require an admitted physical scalar pole and vertex first. No literal spin3/2 tau test is licensed by the imposter label. A generic high-energy tau-pair benchmark or Higgs anomaly fit would not supply the missing source relation.

## 6. Closed workset, exact missing input and continuation

The bounded source check and conditional current/data comparison are complete at their stated scope. This does not authenticate a physical response or decide the X-P2-P3 intersection. All pillars and overall remain **INCOMPLETE**, with positive geometric covariance retained.

The missing tuple is explicit: source-defined candidate family embeddings; physical dual/positive quotient; operative variational current and its normalization; equation/background/domain and admitted modes; sector-to-mass/flavor map; energy regime; and a forced observable relation. These are not all missing geometry: source representations, observation maps and the primitive arrow (2) already exist. The remaining task is their composition into physical responses. A full early-universe calculation is not required just to state or test that composition.

Useful outcomes for a later supplied tuple are: (i) forced difference, then data; (ii) minimal universal current, then identify the higher source response rather than repeat the charge table; (iii) freely adjustable difference/alignment/threshold, then record the exact freedom and compare another source-level target. An inaccessible or freely vanishing signal is not a prediction. No new choice family or guessed action was introduced by the comparison controls.

The future operator-level test must use the actual primitive current (2), its dual and physical readout, not re-identify CategoryG with it. First require two-sided current descent: annihilation of the hidden primal kernel and the hidden dual kernel. Only then compare the descended vertex with its own kinetic coefficient through `V_a-KT_a`. This is a concrete certificate with failure, equality and nonzero-residual outcomes, not permission to substitute a conventional action. Meanwhile the independent B-lane reconstruction of the completed LC tensor result remains executable under its own premises; the zero-moment gauge question still requires a retained common-owner kinetic carrier. These are separate scientific frontiers, not waiting conditions.

### Verification and relevance

The [probe](../../tests/program-focus/two_plus_one_current_probe.py) checks the exact q coefficient map, non-diagonal normalization with all three weak generators, independent dual transport, indefinite/singular countercontrols, genuine unequal singular strengths with equal inclusive rates, missing-channel and aligned controls, and the rational interval arithmetic. General statements follow the displayed algebra; finite controls alone are not proofs of physical applicability. One independent specialist reviews the frozen report, probe, certificate and scientific evidence payload. No new Lean artifact is required for this T2 bridge; no T1 kill, count or decided cell is claimed.

Class coverage is broad only within the stated minimal-current and amplitude categories. Neither is proved representative of all C; source-native physical admission is the weakest unproved link. The source register and ledger verdicts remain unchanged. An evidence-only versionless delta carries the new interface to the imposter/prediction rows.
