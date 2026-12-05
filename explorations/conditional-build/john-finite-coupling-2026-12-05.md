---
title: 'Native John feedback: finite growth, local damping and the remainder obligation'
status: exploration
doc_type: structural-result
created: '2026-12-05'
program_target: LB-CLASS
tier: T2
expected_delta: Certify fixed-sample damping of the previous branch and identify the
  omitted-order transfer bound.
actual_delta: ESTABLISHED a quantitative small-coupling damping window for one simple
  growing branch, a full implicit-G2 enclosure, and growing eigenvalues at epsilon
  .01 and .1. Continued-branch identity at those samples and full native higher-order
  transfer remain UNDETERMINED.
class_covered: Full complex K95 E1920, fixed actual paired John harmonics and all
  owned lower terms; exact reduced generator A+rho G2, rho=epsilon squared.
premises:
- lab/process/work-packets/john-finite-coupling-2026-12-05.md
- explorations/conditional-build/full-john-preservation-2026-12-04.md
- explorations/conditional-build/john-feedback-certification-2026-12-05.md
source_bridge:
  status: conditional
  reason: Repository coefficient construction; no common physical action, state, adjoint,
    boundary or detector transfer.
kill_condition: No physical route is killed; finite-sample branch comparison is U
  without certified branch identification.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Native John feedback: finite growth, local damping and the remainder obligation

program_target: LB-CLASS
tier: T2
expected_delta: Certify fixed-sample branch damping and native omitted-order transfer.
actual_delta: ESTABLISHED local damping window and finite growing eigenvalues; fixed-sample branch tracking and full native transfer UNDETERMINED.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). GU* K95; SOURCE adjudication separate. `observer_readout_premise`: full coefficient carrier, named task maps are not physical detectors. `property_layer`: ambient coefficient dynamics in the fixed frequency construction.

```gu-typed-objects
result: native-John-finite-coupling
carrier: full complex E1920, all lower terms retained LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: induced complex1 maximum norm for computational certificates only ON=coefficient_vectors
real_structure: faithful complex Clifford representation, paired primary-minus connection harmonics; no physical adjoint
grading: harmonic and perturbative order
action_owner: repository-construction -- prescribed printed John connection coupled to completed fermion coefficients
target: reduced spectral continuation and omitted-order residual MAP-TYPE=intertwiner
```

## Main result and fixed-test disposition

| Question | Three-state result |
|---|---|
| Does one simple growing branch damp beyond an infinitesimal derivative? | **ESTABLISHED** on the explicit interval 0<ρ≤10⁻¹¹, with a Taylor remainder bound. It still grows. |
| Is the same branch damped at the fixed ε=.01 or .1 samples? | **UNDETERMINED**: endpoint roots are certified, but the connecting branch has not been certified. |
| Does the second-order generator retain growing modes at those samples? | **ESTABLISHED** by the eigenvalue enclosures below. |
| Does this establish full native finite-coupling stability or instability? | **UNDETERMINED**: omitted-order and evolution-domain bounds are not supplied by the second-order calculation. |
| Does a positive physical state/current or selection rule follow? | **UNDETERMINED**. |

The original fixed-sample forecast is scored **UNDETERMINED**, despite the useful local and endpoint results. No criterion was rewritten to turn partial progress into a forecast pass. There is no assertion that a numerically selected largest eigenvalue is the exact spectral maximum.

## Reuse and selection

Basis `29468566e`; criteria and forecasts were committed as `a35a36a87` before computing. Counter285 did not require LC. This is one integrated LB-CLASS T2 result, not a new physical-state packet or a reset of a consumed budget. The predecessor's negative derivative is reused as context, and the local derivative is independently recertified here.

The uncovered question was finite-strength behavior, not another search for a positive ruler. The competing physical metric/current bridge still lacks a common owned variational family; it is not invented here. Within this continuation, diagonalization, Schur/Sylvester bounds, geometric powers and exact residual controls were compared. A direct eigenbasis scout had condition estimates around10¹² and was unsuitable as a certificate. The selected block-power argument does not assume diagonalizability and retains all1920 coordinates.

Numerical candidates and coordinate similarities are computational tools only. No coupling, norm, subspace, boundary law or background is selected as physics. The fixed samples ε=.01 and .1 are the predecessor's diagnostic values, not an optimization for damping.

## 1. Certifying the complete implicit feedback

Reuse exactly

    i s H_s + H_s A - B_s H_s = V_s,
    G2 = V_+ H_- + V_- H_+.

All native A,B±,V± entries are reconstructed. The invertible slot similarity is the same as the prior certificate. A and B± have two exact960-coordinate support blocks; V± and H± retain all four block maps.

Let D=B_s-isI and S(X)=XA-DX. For any integer m with q=||D^(-m)|| ||A^m||<1,

\[
\|S^{-1}\|\le
\frac{\sum_{j=0}^{m-1}\|D^{-j-1}\|\|A^j\|}{1-q}.
\]

Proof: S(X)=R implies X=D⁻¹XA−D⁻¹R. Iterate m times and invert I−(X↦D⁻ᵐXAᵐ) by its convergent geometric series. No eigenbasis or semisimplicity assumption appears.

For numerical powers P0=I, Pj≈Pj−1 T, let dj bound the exact-input defect ||Pj−Pj−1 T||. If d=Σdj<1 and p=max||Pj||, telescoping gives

\[
\max_{0\le j\le m}\|T^j\|\le p/(1-d),\qquad
\|P_j-T^j\|\le[p/(1-d)]\sum_{k=1}^j d_k.
\]

Apply this to T=A/4 and U=4D⁻¹; the factors4 cancel in q. The certified inverse of D includes native entry errors and the floating diagonal shift. At m=128, all eight block pairs have q<.03, with Sylvester inverse bounds below15400 for s=+1 and54 for s=−1.

A numerical Sylvester solution is then enclosed by

    ||H_exact - H_num|| <= ||S^-1|| ||H_num A - D H_num - V||.

The native residual is computed using exact-entry interval data and compensated binary64 arithmetic. Native scalars have high/low binary parts with a70-decimal interval remainder. Error-free TwoSum and Dekker TwoProd handle the leading operations; low-part operations carry explicit error bounds. Nonzero multiplication inputs are guarded in[10⁻¹⁰⁰,10¹⁰⁰], residual accumulations are bounded by512 per entry, and explicit underflow allowances and upward padding are included. This avoids pretending that this Mac's `longdouble` supplies extra precision: it has binary64 precision here.

The resulting full-matrix G2 error is below10⁻⁵ in the stated induced norm. The actual tighter bound used in each eigenpair test is recomputed on replay. Independent Fraction controls cover cancellation, separated exponents and low-part error bounds. These are arithmetic-model certificates, not Lean or hardware-independent formal proofs.

## 2. Finite-sample eigenvalues

For exact M=A+ρG2, the normalized eigenpair map is F(v,λ)=((M−λI)v,v_p−1). Use the computational coordinate λ/a with a=.001. A bordered inverse R, exact-matrix error and residual give η and δ. A ball of radius r is accepted only if

    q = δ + 2 a ||R|| r < 1,
    η + q r < r.

The final intervals are separately asserted on every replay:

| Exact ε | Re λ | Im λ |
|---|---|---|
|1/100|[.60943,.60945]|[2.76739,2.76742]|
|1/10|[1.22790,1.22794]|[−3.34950,−3.34944]|

Each enclosure proves a simple growing eigenvalue of the exact second-order generator. Selecting a numerical `argmax` only discovers the candidate; it proves neither global maximality nor identity with the zero-coupling branch. The ε=.01 root lies below the base branch's real part, but that scalar comparison is not a certified continuation path. The ε=.1 system has a growing mode with real part above1.2279; it is not stable in this reduced class.

## 3. Explicit local continuation and Taylor bound

The base eigenpair is freshly certified near

    λ0 = .6096825126 + 2.7787947393 i.

The scalar derivative is freshly enclosed in Re λ′(0)∈[−.91,−.90]. We do not identify roots merely because two scalar interval boxes overlap. A derivative residual proves the bounds used below at this run's exact base root.

Write the normalized continuation as (v0+δv,λ0+δλ). With C0 the exact bordered Jacobian,

\[
\binom{\delta v}{\delta\lambda}
=-C_0^{-1}
\binom{\rho G_2v_0+\rho G_2\delta v-\delta\lambda\,\delta v}{0}.
\]

Certified conservative bounds are

    ||v′(0)|| <= K=19000,  |λ′(0)|_1 <= L=110,
    vector-row inverse bound Rv=60000,
    scalar-row inverse bound Rλ=130,  ||G2|| <= g=5630.

On ||δv||≤2Kρ and |δλ|₁≤2Lρ, the fixed-point map is a contraction for0≤ρ≤10⁻¹¹. Its Lipschitz bound is

    ρ (g+4L) max(Rv, Rλ K/L) <= .003642.

The explicit scalar Taylor remainder is

\[
|\lambda(\rho)-\lambda_0-\rho\lambda'(0)|_1
\le 28{,}899{,}000{,}000\,\rho^2.
\]

Therefore, for0<ρ≤10⁻¹¹,

\[
-1.19899\rho\le
\operatorname{Re}[\lambda(\rho)-\lambda_0]
\le-.61101\rho<0.
\]

This is a nonzero finite interval, ε≤√10⁻¹¹≈3.16×10⁻⁶, but a very small sufficient interval. It is not an instability threshold, an optimal radius or a claim that damping ends outside it. The branch's real part remains positive throughout this interval. The fixed ε=.01/.1 branch-tracking question stays open.

## 4. What the owned quadratic graph leaves out

This is a formal identity on the existing second-order construction, not a new connection law. For the truncated connection εV±+ε²W±2 with W0=0, put ψ0=x, ψ_s=ε e^(ist)H_s x, ψ_2s=ε² e^(2ist)H2_s x and xdot=(A+ε²G2)x. The owned Sylvester identities cancel orders0–2. The residual LHS−RHS is

    r0   = -epsilon^4 (W_+2 H2_- + W_-2 H2_+),
    r_s  = epsilon^3 (H_s G2 - V_-s H2_s - W_2s H_-s),
    r_2s = epsilon^4 H2_s G2,
    r_3s = -epsilon^3 (V_s H2_s + W_2s H_s),
    r_4s = -epsilon^4 W_2s H2_s,     s=+/-1.

Exact noncommutative coefficient bookkeeping verifies every harmonic. The central residual starts at fourth order **in this truncated coefficient model**, while side leakage remains third order. Uncomputed connection order3 can change third-order side forcing and fourth-order central feedback. Formal parity is not an all-order existence or domain theorem.

A generic sensitivity control adds cε⁴I to a completion. It preserves A, G2 and even parity, yet shifts every eigenvalue exactly by cε⁴. This is not a proposed native correction; it shows why the second-order jet alone does not settle a finite-strength prediction. Native higher coefficients may constrain c-like effects; they have not been bounded here.

For a claimed bounded remainder R(ε), a sufficient spectral-transfer condition is

\[
\sup_{z\in\Gamma}\|(z-A-\epsilon^2G_2)^{-1}\|\,\|R(\epsilon)\|<1,
\]

with Γ an isolating contour in the desired half-plane and the same operator domain. A remainder norm smaller than a scalar growth margin is not sufficient for a nonnormal operator. A time-evolution error theorem additionally needs a propagator/domain estimate. Neither is supplied by merely writing O(ε³) or O(ε⁴).

## Robustness, requirements and limits

The finite matrices retain all lower terms and both spin blocks. No large-|κ| branch estimate, compact regulator or physical time normalization is used. Results are K95-specific; K77 was not rerun. The power method tolerates Jordan structure, but the local branch argument requires the certified simple eigenpair. Fixed-sample root existence was detectable and certified; root identity along the full parameter path was not established. The omitted-order transfer test had insufficient full-equation/domain input, so its U outcome is not evidence that a native completion cannot damp or stabilize.

Requirements(i)–(iii), physical adjoint/current, common metric-response and state/boundary maps remain UNDETERMINED. The computational norms are not physical pairings. The exact finite reduced spectrum can be investigated further, but it should not substitute indefinitely for the higher-order/domain transfer obligation.

## Verification and scoring

[Probe](../../tests/program-focus/john_finite_coupling_probe.py), [certificate](../../lab/process/john-finite-coupling-certificates.json), [specialist review](../../lab/process/hostile-reviews/john-finite-coupling-2026-12-05.md). Fresh generation and `--verify` reconstruct native inputs and all error bounds, without scratch-cache dependence. Heavy verification is serialized.

Fixed-sample branch-damping forecast [.40,.15,.45] resolves **UNDETERMINED**, Brier .485, named selection-feedback attempt3. Full native omitted-order transfer forecast [.15,.10,.75] resolves **UNDETERMINED**, Brier .095, named attempt1. Historical attempt totals remain unknown. Failed coarse bounds, rejected eigenbasis certification and normalization/rounding corrections are implementation retries inside this attempt.

One scientific run: counter285→286, LB169→170; discovery budgets unchanged. No SOURCE verdict, physics-ledger grade, pillar, priority or physical-choice change. No exhausted packet is reset.

**Plain-language closeout.** The native feedback does reduce one mode's growth on a rigorously bounded, very small coupling interval. It does not make that mode stable. At the two larger diagnostic couplings, the second-order system still has growing modes. We now have a reliable way to bound the entire implicit feedback matrix without diagonalizing it. The full dynamics remain undecided because a formal second-order graph does not provide a controlled all-order remainder or evolution domain. The most informative next test is a bound on the first omitted native feedback, together with the resolvent/domain needed to transfer it; endpoint branch tracking alone would answer only the reduced-system question.
