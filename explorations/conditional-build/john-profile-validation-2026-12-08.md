---
title: Validated John endpoint profiles and finite-strength packet closeout
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS
tier: T2
expected_delta: Quantify periodic continuation of the exact cubic profile and decide
  the final Packet B transfer criterion.
actual_delta: ESTABLISHED two native periodic endpoint profiles with validated infinite
  Fourier tails and insertion bounds. Connected interval continuation and full finite-strength
  fermion spectral transfer remain UNDETERMINED; Packet B closes at cap3.
class_covered: GU* K95 selected frozen printed8D John closure and its exact6D cubic
  reduction; reversible2pi-periodic profiles with fixed Fourier amplitude, prescribed
  into completed fermion evolution.
premises:
- explorations/conditional-build/packet-bc-dispatch-2026-12-08.md
- explorations/conditional-build/john-nonlinear-family-2026-12-03.md
- explorations/conditional-build/john-transfer-domain-2026-12-07.md
- explorations/conditional-build/john-transfer-bounds-2026-12-07.md
source_bridge:
  status: conditional
  reason: Source does not select the frozen printed completion, periodic-profile class,
    physical amplitude, state or common backreaction/current.
kill_condition: Failure of contraction bounds makes that certificate inconclusive,
  not a nonexistence claim. Full packet needs actual native spectral transfer, not
  only profiles.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Validated John endpoint profiles

program_target: LB-CLASS
tier: T2
expected_delta: Quantify periodic continuation and decide final Packet B transfer criterion.
actual_delta: ESTABLISHED two endpoint profiles with controlled infinite tails; whole interval and full fermion transfer UNDETERMINED.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). K95 held; coefficient norms are not physical energy, and coefficient task maps are not detectors.

## 1. Criteria, reuse and result

Basis `87d613ab425ace16a1458eb72b0b28f6fd4552d9`; [preregistration](../../lab/process/work-packets/john-profile-validation-2026-12-08.md) committed `5ab95c9e0` before computation. B3 is the final wave of the existing3-wave Packet B, not a new packet. B2 already supplied global quadratic h and the cubic6D vector field; that elimination is reused. The uncovered task is quantitative periodic-profile control and its relation to the full spectral transfer.

| Question | Three-state result |
|---|---|
| Native periodic profile at exact Fourier amplitude ε=1/100 | ESTABLISHED by contraction with all omitted harmonics bounded |
| Native periodic profile at exact Fourier amplitude ε=1/10 | ESTABLISHED by contraction with all omitted harmonics bounded |
| Native insertion norms at these endpoints | ESTABLISHED auxiliary upper bounds, below |
| Connected branch across every ε∈[.01,.1], including identity with the earlier local germ | UNDETERMINED; numerical continuation is not a continuation certificate |
| Same exact finite-amplitude coordinate as older reduced A+ε²G2 endpoints | UNDETERMINED beyond the owned leading normalization |
| Persistent or stabilized full E1920 finite-strength spectrum with controlled remainder | UNDETERMINED |
| Common nonlinear backreaction, physical state/current/energy | UNDETERMINED; no identification by this profile calculation |

No tested negative result rules out a native periodic solution or GU. The failed order16 test at .1 is a failure of a sufficient bound and is kept as a control.

```gu-typed-objects
result: native John endpoint periodic-profile enclosure
carrier: real6D cubic profile y and lifted real8D connection coefficients u on a phase circle LAYER=ambient BRIDGE=selected-frozen-printed CHIRALITY=N/A
pairing: weighted coefficient Wiener norm plus scalar frequency error, not energy ON=periodic_profile_and_frequency
real_structure: real sine/cosine coefficients and owned reversal; conjugate Fourier modes, K95 Clifford completion
grading: Fourier harmonics, not particle or physical-sector grades
action_owner: source-print -- selected low-Phi printed connection, not common backreacted own-wedge action
target: exact cubic solution to all8 native closure rows MAP-TYPE=intertwiner
```

## 2. Amplitude chart and computational space

Use the exact same rational split H and u=H(y,h(y)) as B2. The original phase is z=f·x. Normalize a candidate to θ=ωz and solve

\[
 \omega y'(\theta)=g(y(\theta)),\qquad
 6[y_1]_{\cos\theta}=\epsilon.
\]

Components y0,y2,y4 are odd sine series; y1,y3,y5 are even cosine series, exactly the owned reversing symmetry. This fixes phase for the declared symmetric-profile class; it is not a physical admission rule. The amplitude agrees with the old leading profile y0=εsinθ,6y1=εcosθ. Earlier existence proofs specified leading normalization, not an exact finite-amplitude chart. The new explicit Fourier coordinate must not silently identify finite endpoints with every earlier use of ε. It is a coordinate convention for this calculation, not an adopted physical parameter.

Set ν=11/10 before calculation and

\[
 \|(\delta\omega,\delta y)\|=|\delta\omega|+
 \sum_{j=0}^5 d_j\|\delta y_j\|_\nu,
 \quad d=(2,72,2,1552,2,224),\quad
 \|v\|_\nu=\sum_n\nu^{|n|}|\widehat v_n|.
\]

The d_j are the absolute column sums of the fixed first6 columns of H, not fitted weights. The full norm includes the frequency correction. Real sine/cosine coefficient norms equal their paired complex Fourier norms. This Banach algebra controls an analytic strip; derivatives on the real circle are well-defined. No positive physical norm or selected physical class follows. The ambient single-phase lifts are bounded tempered histories, not global ambient spatial L2 states; no common coupled CW-admission or Packet C preparation-domain claim follows.

Numerical Galerkin solves at the19 fixed grid points .01,.015,…,.1 are **scouts only**. Deterministic verification refinement16→32→64 was fixed in advance. The residual certificates below use polynomial convolution rather than FFT aliasing; all degree3 residual harmonics through3N are retained.

## 3. Infinite-dimensional contraction certificate

Let F(y,ω) be the ODE residual and amplitude equation. At a finite polynomial approximation (ȳ,ω̄), precondition by A: an approximate inverse R of the finite Jacobian on modes≤N, and the exact inverse on every tail mode n>N,

\[
 K_n=(n\bar\omega S-G_0)^{-1},\qquad
 S=\operatorname{diag}(1,-1,1,-1,1,-1),\quad G_0=Dg(0).
\]

The signs arise from differentiating sine/cosine rows; they are not a replacement generator. Every entry of K_n is a rational function of nω̄. The code verifies ω̄>0 and numerator degree+1≤denominator degree. Bound the denominator by its leading term minus the absolute lower terms at n=N+1. This lower bound is positive in each tested case. Each resulting positive numerator monomial divided by that denominator majorant decreases with n (or is constant for nK_n). Thus this supplies an **all-tail** entrywise bound for both K_n and nK_n, not a finite tail sample.

Use T=x−AF(x). The certificate encloses:

- Y≥||AF(x̄)||, including every residual harmonic and amplitude residual;
- Z1≥||I−ADF(x̄)||, with finite inverse defect, low→tail, tail→low and tail→tail contributions;
- Z2≥Lip(DT) on the candidate radius-r ball, from the full cubic Hessian and the frequency cross term. A sufficient bound is ||A||H+2||AD||.

The low→tail residual/Jacobian has support at most3N; input tail modes above3N cannot reach the low block because Dg(ȳ) has degree at most2N. The remaining arbitrary tail→tail action is bounded by the Wiener algebra norm and the rational K_n majorant. These support facts are why the finite computation controls every omitted harmonic.

If

\[
Y+Z_1r+\tfrac12Z_2r^2<r,\qquad Z_1+Z_2r<1,
\]

T is a contraction of the closed ball. The finite inverse defect is less than1, hence the finite preconditioner is injective; the tail inverses are injective. A fixed point solves each original Fourier equation, not merely its preconditioned projection. AF is bounded even though differentiation alone is unbounded in the same Wiener norm; the tail nK_n bound supplies this step. The resulting Fourier series is analytic in the open strip and solves the ODE on the real circle. The exact polynomial h lifts it to **all8 native rows**, by the earlier checked identity.

### Numerical enclosure results

Rounded display values only; [certificate](../../lab/process/john-profile-validation-certificates.json) records the full bounds and approximate coefficients.

| ε | N | Y upper | Z1 upper | r | Z1+Z2r upper | Result |
|---:|---:|---:|---:|---:|---:|---|
| .01 |16|1.451×10⁻¹⁶|.062378|3.095×10⁻¹⁶|.062378|ESTABLISHED point profile |
| .1 |16|2.216×10⁻¹²|1.482139|—|—|UNDETERMINED by this sufficient test |
| .1 |32|9.600×10⁻¹⁶|.732624|7.181×10⁻¹⁵|.732624|ESTABLISHED point profile |

The corresponding conservative frequency intervals are

- ε=.01: 1.000967267444332 < ω < 1.000967267444334;
- ε=.1: 1.08726180105497 < ω < 1.08726180105501.

The two successful balls certify a locally unique symmetric periodic profile near each approximate polynomial in this norm/chart. They do **not** certify that the balls lie on the same connected amplitude branch, or connect to ε=0. The19-point scout is not used to fill that gap.

## 4. Actual native profile and insertion budgets

For each endpoint, lift u=H(y,h(y)) exactly. The interval convolution bounds the center's weighted Fourier norm. For each component, the error is bounded by r times max_j(||∂u_i/∂y_j||/d_j) on the ball. This yields8 explicit profile-coordinate upper bounds in the certificate.

Reuse the owned insertion coefficients b=(11,87,34,263,11,302,87,41) and the fixed23/3 projector comparison from `john-transfer-bounds-2026-12-07`:

\[
 \|V_\epsilon\|_{W,*}\le\frac{23}{3}\sum_{j=0}^7 b_j\|u_j\|_\nu.
\]

Thus **v(.01)<26.599** and **v(.1)<351.475**, at the two certified profiles. These are conservative dimensionless computational bounds, not spectral radii, physical energy or smallness claims. In particular they do not meet the old sufficient illustrative v≤1/2000 finite-time test. Failure to meet a sufficient bound proves neither decay nor instability. The new endpoint budgets remove an unquantified profile-norm obligation at these points; they supply no full-phase resolvent/Schur-remainder estimate.

## 5. Arithmetic, controls and reproducibility

[Probe](../../tests/program-focus/john_profile_validation_probe.py): `--scout` writes unverified grid candidates; `--certify` constructs the enclosure; `--verify` replays it against the recorded cases and dependency hashes. Use one BLAS thread. Versions and direct-owner hashes are recorded. Finite inverse matrices are merely approximations; the inverse-defect test supplies the proof obligation.

Polynomial convolutions, coefficients, rational tail bounds and scalar constants use35-decimal interval arithmetic. Candidates and approximate inverses are interpreted as their exact binary floating values; ε is the exact decimal rational .01 or .1, not its binary approximation. Finite matrix products use explicit IEEE754 error bounds proportional to (n+2)2⁻⁵³ times the absolute-product majorant, plus propagated interval radii. Nonnegative products/reductions receive a1e−12 outward inflation and a negligible absolute floor1e−300. For allowed orders≤64, product inner lengths and norm reductions are below1024, so γ1024<1.14×10⁻¹³; inflation dominates these arithmetic errors. Assertions exclude nonfinite values and oversized inner products. The floor covers subnormal roundoff far below any reported margin. This is an enclosure device, not a residual-acceptance tolerance. The actual acceptance inequalities are the contraction conditions above.

The unsuccessful N16/.1 case is retained. Independent T2 review replayed all3 cases read-only and checked reversal, the rational inverse and all20 nonzero tail-entry degree inequalities separately. The polynomial closure/full Clifford realization is reused, not rebuilt. No Lean formalization of the contraction proof or floating arithmetic is claimed.

## 6. Packet disposition and forecasts

Packet B's original target required the **native full infinite-harmonic fermion spectrum** at finite strength, connected branch identity and controlled remainder. Two point-profile certificates do not satisfy it. **UNDETERMINED**, cap3 exhausted: remaining computations are validated connected amplitude continuation (with exact parameter-chart transfer) and full-phase contour-resolvent/remainder bounds. These are eligible mathematical questions in a future authorized investigation, not untyped-operator excuses or a source kill. No fourth wave is silently launched.

The prerequisite diagnostic was preregistered on the whole declared amplitude interval. Conservatively score it **UNDETERMINED** too; do not retrospectively turn the endpoint advance into a full-interval success. Packet B E/R/U .45/.15/.40 → U, Brier .585. Profile diagnostic .40/.05/.55 → U, Brier .365. Each named attempt counted once; prior related work remains and historical aggregate count is unknown. Endpoint existence is an unscored established subresult, not a favorable replacement forecast. No GU posterior follows.

Scientific301→302, LB181→182; no bet increment, LC next due at pre-increment303. C remains at zero waves with its common algebra/star/state-history-boundary gap. SOURCE verdicts, ledger/pillar grades, priorities and choice budget unchanged. `linkage`: exact cubic reduction→quantified endpoint profiles→actual insertion budgets; the final spectrum/current/state bridges remain open. No object here resolves more than the prescribed-connection profile requirement.

## Plain-English closeout

The nonlinear John construction now has rigorously controlled periodic examples at two finite amplitudes, including every omitted harmonic. We also have explicit bounds on how strongly those profiles enter the completed fermion equation. That is stronger than a small numerical residual or an unspecified small-amplitude existence theorem. It still does not show that the examples belong to one certified branch across the whole interval, or that the fermions retain their reduced-model growing spectrum. Packet B therefore closes UNDETERMINED at its fixed cap, with useful new certificates rather than a stability claim. The next informative test is a full-phase spectral enclosure tied to a validated connected profile branch and the exact amplitude coordinate; neither a repeated reduced endpoint spectrum nor another residual census answers it.
