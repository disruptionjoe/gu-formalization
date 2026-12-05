---
title: Certified John feedback on one growing eigenvalue branch
status: exploration
doc_type: structural-result
created: '2026-12-05'
program_target: LB-CLASS
tier: T2
expected_delta: Certify the declared native growth discriminator without choosing an admitted physical
  state.
actual_delta: 'ESTABLISHED: native G2 is nonzero on a certified simple growing input; its eigenvalue branch
  in A+rho G2 has negative real derivative in [-0.906,-0.903] at rho=0. Finite-coupling stabilization
  and physical positivity remain UNDETERMINED.'
class_covered: "Full complex K95 E1920, all owned lower terms; fixed native A,B\xB1,V\xB1 and second-order\
  \ G2 from actual John harmonics, rho=epsilon\xB2."
premises:
- lab/process/work-packets/growth-certification-2026-12-05.md
- explorations/conditional-build/selection-rule-2026-12-04.md
- explorations/conditional-build/bet-mass-gap-resonant-complement-2026-12-04.md
source_bridge:
  status: conditional
  reason: Frozen K95 repository operators; no common physical action, state, current or detector map.
kill_condition: Only the fixed spectral proposition is tested; no physical or SOURCE exclusion.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Certified John feedback on one growing eigenvalue branch

program_target: LB-CLASS
tier: T2
expected_delta: Native growth and feedback certification at fixed coefficient scope.
actual_delta: ESTABLISHED: native G2 is nonzero on a certified simple growing input; its eigenvalue branch in A+rho G2 has negative real derivative in [-0.906,-0.903] at rho=0. Finite-coupling stabilization and physical positivity remain UNDETERMINED.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). GU* K95; SOURCE adjudication remains separate. `observer_readout_premise`: coefficient maps, not physical detectors. `property_layer`: ambient coefficient evolution on the declared frequency class.

## What is now certified

The [previous selection result](selection-rule-2026-12-04.md) exactly determined the common128-dimensional oscillatory vertex kernel, but G2 on growing inputs remained uncertified. This calculation closes that named gap for **one simple growing eigenvalue branch**. It does not construct a physical admitted class.

For the exact fixed matrices, an eigenvalue exists in

\[
\operatorname{Re}\lambda_0\in[0.6096825125,0.6096825127],\qquad
\operatorname{Im}\lambda_0\in[2.7787947391,2.7787947395].
\]

Define ρ=ε² and the second-order central generator A+ρG2. Its simple eigenvalue branch has

\[
\boxed{\operatorname{Re}\lambda'(0)\in[-0.906,-0.903],\qquad
\operatorname{Im}\lambda'(0)\in[-105.255,-105.252].}
\]

The native feedback therefore decreases this branch's growth rate infinitesimally. Since Re λ0>0, the branch remains growing for sufficiently small coupling by continuity. This is not a certified finite-ε threshold, full-spectrum maximum slope, stabilization theorem, all-order Floquet result or physical energy statement.

```gu-typed-objects
result: certified-growing-John-feedback
carrier: full complex E1920; computational slot similarity only LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: auxiliary maximum norm for error bounds, no physical pairing ON=coefficient_vectors
real_structure: faithful complex Clifford representation and paired John connection harmonics; physical adjoint not selected
grading: perturbation order and completed slots
action_owner: repository-construction -- printed John connection driving completed fermion coefficients
target: exact eigenspace and forced second-order feedback MAP-TYPE=intertwiner
```

## Fixed inputs and computational coordinates

Basis `f392f135d`; [forecast and criteria](../../lab/process/work-packets/growth-certification-2026-12-05.md), commit `edb9386c3`, fixed before computation. The due LC result was calculated first. This is named feedback attempt2, following the uncertified full-matrix attempt; no earlier forecast is rescored.

Reuse exactly [full-lower John continuation](full-john-preservation-2026-12-04.md):

\[
isH_s+H_sA-B_sH_s=V_s,\qquad G_2=V_+H_-+V_-H_+,\quad s=\pm1.
\]

All lower terms remain. No physical current, involution, boundary law or stable subspace is fitted. A diagonal slot similarity S=diag(1/√|s_a|), with final slot weight1, improves coordinates; all five matrices transform by S⁻¹MS. This is invertible and not a state restriction or adopted norm. Exact support splits A,B± into two960-dimensional blocks. V± can couple the blocks; **both output blocks are retained**.

The modular characteristic-polynomial scout showed large nontrivial factors; a small exact cyclic reduction was not assumed. The successful path uses certified residuals and inverses directly on the native blocks, avoiding the ill-conditioned full Sylvester inverse.

## Proof certificate

The tight intermediate numbers below are diagnostics from the December5 execution. Replay acceptance uses the conservative stored bounds: eigenpair radius≤1e−10, contraction<1e−4, other-block inverse defect<1e−4, side-resolvent defects<1e−7, G2v error<1e−5 and derivative error<.001. The published eigenvalue, G2v component and derivative intervals are separately asserted on every replay; the theorem uses those guarded intervals.

Use |z|₁=|Re z|+|Im z|, vector maximum norm, and induced matrix maximum row-sum norm. Numerical eigenvectors/inverses are candidate data only. Their residuals are checked against exact native entries.

### 1. Exact-entry eigenpair enclosure

Choose the numerically discovered growing mode in block1 and normalize v_p=1, asserted exactly. Let

\[
F(v,\lambda)=((A_1-\lambda I)v,\ v_p-1),\quad
C=\begin{pmatrix}A_1-\lambda I&-v\\e_p^T&0\end{pmatrix}.
\]

Native entries are reconstructed from the Clifford engine on every run. Their rational/radical values and F at the binary candidate are evaluated with outward interval arithmetic at70 decimal digits. For the numerical inverse R of the bordered matrix, rigorous bounds give

\[
\eta=\|RF(v_0,\lambda_0)\|<3.43\cdot10^{-12},\quad
\delta=\|I-RC_0\|<7.41\cdot10^{-6},\quad \|R\|<38766.
\]

With r=10⁻¹¹, q=δ+2||R||r<8.18×10⁻⁶ and η+qr<r. The map (v,λ)↦(v,λ)−RF(v,λ) is a contraction of that ball. It supplies an exact eigenpair and nonsingular bordered Jacobian. A separate inverse-residual bound below1.18×10⁻⁵ excludes the same eigenvalue from the other A block. Thus the eigenvalue is simple on the full1920 carrier, not just a numerical cluster label.

### 2. Feedback evaluated on the enclosed eigenvector

The exact Sylvester identities imply

\[
G_2v=V_+(\lambda-i-B_-)^{-1}V_-v
     +V_-(\lambda+i-B_+)^{-1}V_+v.
\]

Four960-dimensional resolvent solves retain both blocks and both signs. Each candidate inverse Y satisfies a norm defect below9×10⁻¹⁰ after including native-entry and λ uncertainty. Neumann bounds then enclose the solutions; propagated G2v error is below5.22×10⁻⁶ in the declared auxiliary norm. At zero-based full coordinate1162,

\[
(G_2v)_{1162}\approx-35.3164920451+44.8147283011i.
\]

The certified component box excludes zero by a large margin. This is an actual evaluated growing-sector feedback, not an inference from G2K=0 on the oscillatory kernel.

### 3. Eigenvalue derivative

For A+ρG2 and the normalization v_p(ρ)=1,

\[
C\binom{v'}{\lambda'}=-\binom{G_2v}{0}.
\]

The other block contributes to the vector derivative, but not to this scalar solvability condition: the left eigenvector is supported in block1 and global simplicity was checked. A bordered solve gives λ'≈−0.9047583563−105.2539497204i. With d bounding ||I−RC_true||, the last-row inverse bound

\[
\|e_{last}^TC_{true}^{-1}\|_1
\le \|e_{last}^TR\|_1+\frac{d\|R\|}{1-d}<120.352
\]

propagates the solve residual and G2v enclosure to derivative error below0.000634. The wider stored intervals at the start of this note include this error.

## Arithmetic model and controls

The harness uses conventional IEEE754 binary64 matrix products for candidate arithmetic. Every acceptance bound includes native-entry interval errors and a conservative γ_(16n)=16nu/(1−16nu), u=2⁻⁵³, for complete complex dot products and residual formation. Induced norm calculations are inflated upward by1+10⁻¹⁰ and nextafter; this dominates the rounding bound for at most1920-term nonnegative sums. An absolute10⁻²⁹⁰ allowance covers accumulated gradual-underflow errors. Finite-value/magnitude checks exclude overflow in the products used. This is a stated arithmetic-model certificate, not a Lean or hardware-independent formal proof.

Dense matrices are asserted equal to rounded exact entries; exact support proves the cross-block zeros. The final stored enclosures are guarded by assertions, rather than copied from a numerical scout. A separately written Fraction complex-dot calculation checks the product-error bound on a small control. A known2×2 eigenvalue derivative is−3; a deliberately zero inverse fails the defect test. The scalar computations and inverse inequalities are reviewed independently. No positive physical form is inferred from these auxiliary error norms.

## Interpretation and limits

| Statement | Result |
|---|---|
| Native G2 acts nontrivially on a growing mode | ESTABLISHED |
| One simple branch has negative infinitesimal growth-rate shift | ESTABLISHED for A+ρG2 atρ=0 |
| All growing branches are damped | UNDETERMINED |
| This branch becomes stable at a finite coupling | UNDETERMINED |
| Full nonlinear/analytic John graph is stable | UNDETERMINED |
| Positive physical state/current or boundary selection follows | UNDETERMINED |

The previous ε=.01 and .1 spectral-abscissa scouts stay uncertified. Their changes need not equal this branch's linear slope: finite increments, higher derivatives and branch ordering are separate issues. Do not extrapolate the derivative to a threshold or identify it with the derivative of the largest real part of the whole spectrum.

The calculation depends on the held K95 completion and prescribed input frequencies. It does not use the large-|κ| stationary branch, a compact fibre regulator or a physical time normalization. Common action/state/current and metric-response bridges remain open. The next focused test is a certified finite-coupling continuation with the required higher-order remainder, not selection of a coupling or norm that happens to suppress growth.

## Verification, scoring and continuation

[Probe](../../tests/program-focus/growth_certification_probe.py), [certificate](../../lab/process/growth-certification-certificates.json), [review](../../lab/process/hostile-reviews/growth-certification-2026-12-05.md). Run `python tests/program-focus/growth_certification_probe.py --stage feedback --verify`; matrices and enclosures are reconstructed, not loaded from scratch caches. Heavy verification is serialized.

Forecast E/R/U=.45/.05/.50 resolves ESTABLISHED, Brier .555; named feedback attempt2, historical total unknown. The first conservative max-norm eigen-residual bound failed its radius test; replacing it with the actual outward-interval residual succeeded without changing the eigenpair criterion. This is one implementation retry inside the same attempt, not a new scientific success.

Counter284→285; LB168→169. No physical rule, choice-budget, SOURCE verdict, ledger grade, pillar or priority change. Regular cadence continues; next LC is due when the counter reaches287. The requested certification endpoint is complete, while finite-strength stability and physical selection remain open.
