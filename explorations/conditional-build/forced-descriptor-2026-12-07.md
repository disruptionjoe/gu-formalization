---
title: Retarded forcing inverse with finite derivative cost and a native source cancellation
status: exploration
doc_type: structural-result
created: '2026-12-07'
program_target: LB-CLASS
tier: T2
expected_delta: Derive a structural causal forcing operator and inspect the fixed native quadratic source against its derivative-sensitive sector.
actual_delta: ESTABLISHED a finite-loss retarded inverse; the owned quadratic zero-mode source avoids derivative feedthrough and has a stronger C0-in-time estimate.
class_covered: Constant-coefficient pencils obeying the declared full-symbol polynomial with nonzero scalar lower term; quantitative specialization to frozen complex K95 kappa12 and the owned spatial lattice.
premises:
- lab/process/work-packets/forced-descriptor-2026-12-07.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
- explorations/conditional-build/bet-mass-gap-corrector-2026-12-03.md
- explorations/conditional-build/bet-mass-gap-lattice-evolution-2026-12-07.md
source_bridge:
  status: conditional
  reason: Structural operator theorem and checked frozen repository specialization; retarded preparation, physical state, current and nonlinear domain are not source-selected.
kill_condition: Only the fixed inverse/source identities and estimates are tested; no SOURCE or physical-route exclusion.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Retarded forcing and an actual source cancellation

program_target: LB-CLASS
tier: T2
expected_delta: Structural source-to-solution control with declared regularity cost.
actual_delta: ESTABLISHED finite-loss retarded inverse and no derivative feedthrough for the fixed native quadratic zero-mode source; nonlinear closure UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md).

## Scope, selection and reuse

Preregistered at `7efd518e5`, basis `f01ba77ce`, regular B counter292. This is a theorem for **every constant-coefficient pencil with the stated algebraic identity**, followed by a checked native specialization. No guessed action, extension of class C, matrix-cell promotion or direct adoption of a discovery result. The source-selected representativeness of this structural class remains UNDETERMINED. Leading physical boundary/metric gates remain input-gated; their exhausted packets are not reopened.

The [full-symbol owner](printed-equation-jets-and-symbol-2026-11-27.md) already gives the nilpotent time sector and its one-derivative inverse. The [off-shell corrector](bet-mass-gap-corrector-2026-12-03.md) already uses polynomial division at discrete spacetime frequencies. These facts are reused. The new work supplies the **retarded time-domain realization, an explicit forcing estimate, and the exact projection of the fixed native quadratic zero-mode source**. The recent [homogeneous lattice evolution](bet-mass-gap-lattice-evolution-2026-12-07.md) does not itself supply these.

```gu-typed-objects
result: structural retarded descriptor inverse
carrier: finite-dimensional complex coefficient pencils with full-symbol identity; native E229376 K95 specialization LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: coefficient Wiener norms for estimates, no physical energy ON=forced_coefficient_histories
real_structure: complex printed coefficients; source physical sharp/adjoint adapter remains UNDETERMINED
grading: differential order, spatial Fourier label and generalized time-symbol sectors
action_owner: source-print -- native frozen endpoint specialization; general theorem assumes only declared pencil identity
target: retarded source-to-solution operator MAP-TYPE=homomorphism
```

`observer_readout_premise`: no F/M/J or physical detector. `property_layer`: ambient restricted coefficient histories. `close_match`: polynomial adjugate construction and retarded scalar Green operators; no novelty claim for those general methods. Retarded support is a declared analytical prescription, not an adopted physical preparation rule.

## 1. General polynomial identity gives a native inverse

Let P be any constant-coefficient matrix-valued first-order differential operator, and let q be a scalar constant-coefficient second-order operator commuting with P. Assume

\[
m(P,q)=0,\qquad m(z,q)=z^2\prod_{a\in\mathcal A}(z^2-4a q),
\quad \mathcal A=\{1,12,22,30,36,40,42,-1,\ldots,-12\}.
\]

Fix any kappa≠0. Exact division defines the polynomial

\[
h(z,q)=\frac{m(z,q)-m(-\kappa,q)}{z+\kappa}.
\]

Its weighted differential degree is at most39 (z has degree1, q degree2). On a positive spatial Fourier plane q=−Dt²−r², set

\[
d_\kappa=\kappa^2\prod_a4a,\quad
L_k=\prod_a(D_t^2+r^2+\kappa^2/(4a)),\quad
B_k=-h(P,q)/d_\kappa.
\]

The scalar factorization m(−kappa,q)=d_kappa L_k implies the two-sided identity

\[
(\kappa+P)B_k=B_k(\kappa+P)=L_k I. \tag{1}
\]

Thus the scalar consequence has not replaced the native equation. If G_k is the retarded fundamental solution of L_k, then

\[
R_k=G_k*B_k=B_kG_k*
\]

is a retarded inverse of kappa+P. For a smooth source f vanishing at t<0,

\[
u_k=G_k*(B_k f_k),\qquad (\kappa+P)u_k=f_k. \tag{2}
\]

Constant-coefficient operators commute with the scalar convolution. Distributional differentiation includes all terms at switch-on. A retarded homogeneous difference would satisfy L_k u=0 and vanish for t<0; uniqueness for the scalar constant-coefficient ODE gives zero. Hence the retarded inverse is unique in this support class, per label. The finite-order coefficient bounds below justify summing the native Fourier series.

This is a structural statement about the entire declared pencil class. It does not need a positive metric, diagonalizable P, an invertible time coefficient or the lattice's detailed polarization multiplicities.

## 2. Native quantitative estimate with explicit derivative cost

Now specialize to kappa12 and the owned spatial lattice

\[
k_1=(21/2)n-3l,\quad k_4=6(n-l),\quad r^2=k_1^2+k_4^2.
\]

The earlier completed-square argument, also read directly here, gives r²≥45 off zero. The scalar second-order retarded factors g_a solve

\[
(D_t^2+r^2+36/a)g_a=\delta.
\]

They are H(t)sin(omega_a t)/omega_a for an oscillatory branch and H(t)sinh(lambda_a t)/lambda_a for a real branch. Their absolute frequencies are at least sqrt(6/7)>1/2 on the entire lattice, and real growth rates are at most6. Therefore |g_a(t)|≤2exp(6t) for t≥0. Convolution of all19 factors gives

\[
|G_k(t)|\le 2^{19}e^{6t}\frac{t^{18}}{18!}, \tag{3}
\]

uniformly in k. No omitted homogeneous mode or frequency cutoff enters.

Use X_s with norm sum_k (1+|k1|+|k4|)^s |u_k|_1. The native printed symbol has coefficient bound2576 times covector l1, reused from `bet-mass-gap-resonant-lattice` and `tests/program-focus/mass_gap_resonant_lattice_probe.py`. Write the explicit polynomial at kappa12 as

\[
B(z,q)=\sum_{p,j}b_{pj}z^p q^j,\qquad p+2j\le39,
\quad C_B=\sum_{p,j}|b_{pj}|2576^p.
\]

The exact rational C_B is stored in the certificate; it is deliberately conservative. Expanding time derivatives, the sum of norms of B_k's time coefficients is at most C_B(1+|k1|+|k4|)^39. This follows from ||P|| coefficient sum≤2576(1+|k1|+|k4|) and the corresponding q coefficient sum≤(1+|k1|+|k4|)². No commutation of P's individual matrix coefficients is assumed; the product bound covers all words.

Combining (2)–(3), for smooth past-vanishing f,

\[
\boxed{\|u(t)\|_{X_s}\le
\frac{2^{19}C_B}{18!}\int_0^t e^{6(t-\tau)}(t-\tau)^{18}
\sum_{j=0}^{39}\|\partial_t^j f(\tau)\|_{X_{s+39}}\,d\tau.} \tag{4}
\]

In particular the supremum of those source norms on[0,t] gives the upper bound 2^19 C_B exp(6t)t^19/19! times that supremum. The estimate is sufficient, not optimal. It does not assert that39 derivatives are necessary.

**ESTABLISHED:** a native retarded source lift with finite regularity cost on the declared class. It differs from simply applying the homogeneous branch group to raw forcing. For a source merely specified at t≥0 with nonzero initial jets, differentiating H(t)f introduces endpoint distributions. Initial algebraic consistency and corner terms cannot be silently dropped. The smooth past-vanishing class fixes that issue for this test; it is not a source-selected physical law.

## 3. Why a C0 residual bound alone is insufficient in general — reused diagnostic

At homogeneous spatial label let T=P(dt). The owned full time-symbol decomposition has a generalized-zero projector

\[
\Pi_0=\prod_a(I+T^2/(4a)),\qquad T^2\Pi_0=0.
\]

On this sector the exact inverse is

\[
u_0=\Pi_0 f/12-T\Pi_0\dot f/144. \tag{5}
\]

The probe replays an actual native chain w=theta1 gamma_(1...13), T w=2 theta1 gamma_(0...13), T²w=0. Smooth compactly supported sources alpha(t)w with bounded alpha but increasingly rapid oscillations make the second term arbitrarily large. Thus arbitrary source C0 size alone cannot bound the response in the same coefficient norm. This derivative mechanism was already owned; it is a calibration/reuse result, not new credit for another positivity or instability exclusion.

## 4. The fixed native quadratic source avoids derivative feedthrough

The preregistered F0 is exactly the nonzero conjugate-pair force B(u_p,conjugate(u_p)) stored in the corrector owner. No replacement polarization or input pair is chosen. Native evaluation gives

\[
\boxed{\Pi_0 F_0=-2304\,\theta^0\gamma_0,\qquad T\Pi_0 F_0=0.} \tag{6}
\]

So this source has a nonzero algebraic component but no nilpotent derivative component. For every scalar time history alpha, its generalized-zero response is just alpha(t)Pi0F0/12. This is exact for the fixed source line, not the whole quadratic vertex image or the full nonlinear residual.

For completeness, the squared time-symbol projections of this same F0 have only two other nonzero sectors:

| a (T² eigenvalue−4a) | ||Pi_a F0||1 | ||T Pi_a F0||1 |
|---|---:|---:|
| 1 | 101376/13 | 202752/13 |
| −12 | 25344 | 50688 |

All19 projections sum with Pi0 to F0, and the native squared-eigenvalue identities are checked. The a1 sector oscillates with frequency6; the a−12 sector has real rate sqrt3. Consequently the same-source retarded response can be written

\[
u(t)=\frac{\alpha(t)\Pi_0F_0}{12}
+\sum_{a=1,-12}\frac{1}{4a}
\{12g_a*\alpha-Tg_a'*\alpha\}\Pi_aF_0.
\]

The notation in the second term means that T acts on the fixed vector Pi_aF0, while g_a and g_a' are scalar kernels. Since g_a(0)=0, differentiating its convolution introduces no alpha derivative. Using |g_a|≤2exp(sqrt3 t), |g_a'|≤exp(sqrt3 t) gives the explicit stronger bound

\[
\boxed{|u(t)|_1\le192|\alpha(t)|+
64416\int_0^t e^{\sqrt3(t-\tau)}|\alpha(\tau)|\,d\tau.} \tag{7}
\]

This is C0-in-time forcing control for the one owned source line. The local algebraic term is necessary; a nonzero alpha at switch-on need not permit a freely prescribed zero field trace. There is still a growing response channel. No physical preparation or stability conclusion follows.

## 5. Result and remaining obligation

| Question | Three-state outcome |
|---|---|
| Structural retarded inverse for the declared pencil class | ESTABLISHED |
| Native uniform source estimate with finite regularity cost | ESTABLISHED, (4) |
| Fixed quadratic F0 avoids derivative feedthrough | ESTABLISHED, (6) |
| C0 source estimate on that same line | ESTABLISHED, (7) |
| Whole quadratic image/full residual avoids derivative loss | UNDETERMINED |
| Nonlinear solution-error theorem | UNDETERMINED |
| Physical retarded rule, positive state/current or quantum gap | UNDETERMINED; not tested |

The new distinction matters: the generic descriptor penalty need not affect each actual interaction source. The next discriminating computation is the nilpotent-source projection on the **entire owned quadratic/residual image**, with the fixed input pair and domain, rather than another arbitrary forcing counterexample. If the cancellation survives, derive the corresponding spatial-frequency estimate; if it fails, retain the exact derivative-sensitive component.

Equation(4) cannot close an ordinary same-norm nonlinear contraction by itself: applying it to f=−residual−quadratic(error) requests higher time/spatial derivatives of the unknown error. Structural cancellation, a compatible stronger analytic/tame framework, or a different controlled domain would still need proof. Equation(7) alone is not that proof. No boundary/metric-response gate, physical positivity requirement or source verdict is changed.

## Verification and accounting

[Probe](../../tests/program-focus/forced_descriptor_probe.py), [certificate](../../lab/process/forced-descriptor-certificates.json), [review](../../lab/process/hostile-reviews/forced-descriptor-2026-12-07.md):38 exact checks, including symbolic general-kappa division, independent Fraction division controls, native chain, all19 squared-sector checks and fixed-source reconstruction. Polynomial inverse methods and old nilpotent facts are reused; the retarded estimate and source projection are the uncovered delta. No fresh full-symbol theorem replay or Lean certificate claimed.

An intermediate source-majorant accumulator used Python floating zero for empty sectors; corrected to exact SymPy integer zero before the final certificate. No criterion, source or forecast changed. Main E/R/U=.70/.10/.20 resolves ESTABLISHED (Brier .14); source control .50/.25/.25 resolves ESTABLISHED (.375). Named attempts1 for each, historical aggregate unknown. One scientific counter292→293, LB174→175; discovery bets unchanged. No SOURCE, scientific matrix-cell, ledger-grade, pillar, priority or physical-choice change.
