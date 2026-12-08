---
title: Controlled mean-source derivative with genuine polarization feedback
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS
tier: T2
expected_delta: Bound the mean-source derivative along an owned quadratic amplitude flow and measure its actual second jet.
actual_delta: ESTABLISHED a locally bounded epsilon-cubed nilpotent correction; the owned second jet is nonzero and changes receiver direction.
class_covered: Quadratic Banach flows with a continuous bilinear source map; checked specialization to frozen complex K95 kappa12 leading resonant lattice at declared weight rho=half log(frame bound), zero output spatial frequency.
premises:
- lab/process/work-packets/mean-source-2026-12-08.md
- explorations/conditional-build/source-image-2026-12-08.md
- explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md
- explorations/conditional-build/bet-mass-gap-resonant-feedback-2026-12-03.md
source_bridge:
  status: conditional
  reason: The leading resonant coefficient flow is owned; its nonlinear PDE approximation, physical pairing and preparation remain unproved.
kill_condition: A failing bilinear embedding or derivative estimate would stop this scoped mean-source bound; no physical or SOURCE exclusion.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The source derivative is controlled, not canceled

program_target: LB-CLASS
tier: T2
expected_delta: Native mean-source derivative control on the declared weighted amplitude class.
actual_delta: ESTABLISHED local mean-source derivative bound and nonzero second jet; full nonlinear PDE and physical transfer UNDETERMINED.

**GU-COMPARATOR-ROUTING:** `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md).

## Decision and scope

Preregistered at `38f76316a`, basis `6a14a7666`; regular LB-CLASS counter294. The [source-image result](source-image-2026-12-08.md) found a nonzero derivative receiver for the second owned mode. It did not determine the derivative on an actual evolving history. This run uses the **complete leading resonant amplitude flow**, not an independently prescribed scalar envelope.

The [lattice owner](bet-mass-gap-resonant-lattice-2026-12-03.md) supplies a quadratic Banach ODE and a uniform local bound. The [feedback owner](bet-mass-gap-resonant-feedback-2026-12-03.md) supplies the initial nonparallel polarization return. We reuse these owners and compute their mean-source consequence. No guessed action, new class-C member, scientific cell promotion or direct LC-to-C absorption. Leading physical boundary/current gates and exhausted packets are unchanged. The theorem below is structural for every stated quadratic flow and bilinear source map; the GU calculation is a checked specialization.

```gu-typed-objects
result: mean source regularity along quadratic amplitude flow
carrier: weighted transported complex K95 full-polarization resonant sequences and ambient coefficient sources LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: auxiliary coefficient l1 norm, not physical energy ON=amplitude_sequences
real_structure: opposite modes related by coefficient conjugation; no physical adjoint
grading: slow-time derivative order, epsilon order, generalized time-symbol sectors
action_owner: source-print -- frozen low-Phi leading resonant equation, not full PDE or own-wedge action
target: induced continuous real-linear map from X tensor_projective X to the mean-source carrier MAP-TYPE=homomorphism
```

`observer_readout_premise`: no detector/readout map. `property_layer`: ambient coefficient histories on a stronger analytical domain. `close_match`: Banach-space chain rule and nilpotent descriptor inversion, no novelty claim for these methods. The typed linear map is the extension of the bilinear source to the real projective tensor product X tensor_projective X. Its diagonal evaluation is real-quadratic, not a homomorphism.

## 1. General source-regularity lemma

Let a'=F(a) be a quadratic locally Lipschitz flow in a real Banach space X, with

\[
\|F(a)\|\le C\|a\|^2.
\]

Let H:X×X→Y be continuous real-bilinear with norm at most K; set Q(a)=H(a,a). Then along any C1 flow,

\[
\|Q(a)\|\le K\|a\|^2,\qquad
Q'(a(t))=H(F(a),a)+H(a,F(a)),\qquad
\|Q'\|\le2KC\|a\|^3. \tag{1}
\]

This is a chain-rule statement, not a stability theorem. If the owned local flow has ||a||≤2M on |tau|≤1/(8CM), then both estimates hold uniformly there. No assumption that individual polarizations remain parallel to their initial seeds is needed.

## 2. The whole lattice mean has the required continuity

Use the owner's u_j=R^h a_j, h=floor(j/2), and

\[
\|R^{\pm1}\|_1\le R_0=(97/20)^4,\quad
\|B(x,y)\|_1\le2\Phi_0\|x\|_1\|y\|_1,\quad\Phi_0=2576.
\]

Declare, **before computing**, rho*=log(R0)/2 and X=X_rho* with norm sum_j exp(rho*|j|)||a_j||1. This is one of the owner's available weighted sequence spaces, not a selected physical admission or a fitted pairing. Finite-support initial data belong to it. The estimate is not asserted on the weaker rho0 space.

For every integer j,

\[
R_0^{2|\lfloor j/2\rfloor|}\le R_0 e^{2\rho_*|j|}.
\]

Hence the zero-frequency bilinear source

\[
H(a,b)=\sum_j B(R^{\lfloor j/2\rfloor}a_j,
                   \overline{R^{\lfloor j/2\rfloor}b_j})
\]

is absolutely convergent and continuous as a **real-bilinear** map, with

\[
\|H(a,b)\|_1\le K\|a\|_{\rho_*}\|b\|_{\rho_*},\quad K=2\Phi_0R_0. \tag{2}
\]

The sum inequality follows by bounding the sum of products by the product of the weighted l1 sums. The actual mean source is Q0(a)=H(a,a). No cross-mode terms contribute: the positive algebraic lattice representatives have distinct, non-opposite spatial vectors; the two seed spatial vectors are linearly independent. Opposite characters are already included by the coefficient-conjugation convention. B includes both ordered products, so there is no additional factor2.

The owned amplitude bound C_rho=C0 exp(2rho) gives C=C0 R0 at this weight. C0 is the exact rational constant from the owner's certificate (very large, below10^140). Thus

\[
\|Q_0\|_1\le2\Phi_0R_0\|a\|^2,\qquad
\|\partial_\tau Q_0\|_1\le4\Phi_0R_0C\|a\|^3. \tag{3}
\]

The whole source and derivative exist on the infinite lattice; this is not inferred from finite jets or a mode cutoff.

## 3. Consequence for the nilpotent mean response

Let T=P(dt), Pi0 the owned generalized-zero projector, N=T Pi0, and u0 in im Pi0. For the source f(t)=epsilon² Q0(a(epsilon t)), the exact zero-sector equation(12+T Dt)u0=Pi0f has

\[
u_0(t)=\frac{\epsilon^2}{12}\Pi_0Q_0(a(\epsilon t))
       -\frac{\epsilon^3}{144}N\partial_\tau Q_0(a(\epsilon t)). \tag{4}
\]

The derivative-sensitive term is **one order later**, and is locally bounded by the actual amplitude flow, without forcing it to vanish. An explicit conservative bound uses

\[
C_\Pi=\prod_{a\in\mathcal A}(1+2576^2/(4|a|)),\qquad C_N=2576C_\Pi.
\]

For |epsilon t|≤1/(8CM), ||a||≤2M,

\[
\|u_0\|_1\le
\frac{\epsilon^2}{12}C_\Pi K(2M)^2
+\frac{\epsilon^3}{144}C_N(2KC)(2M)^3. \tag{5}
\]

All constants are recorded as exact rationals. They are existence bounds, not useful physical timescale estimates. Equation(4) concerns only the generalized-zero sector. Its algebraic initial trace must satisfy this relation; arbitrary raw initial data or a retarded switch-on is not silently imposed.

**Remaining distinction:** the complementary zero-spatial-frequency sectors include exponentially growing homogeneous/retarded responses. The [prior forcing result](forced-descriptor-2026-12-07.md) already exposes that issue. Controlling the nilpotent term does not control those sectors over time epsilon^-1, select their preparation, or prove approximation of the full nonlinear PDE.

## 4. Actual two-mode jet: nonzero and not scalar polarization evolution

Initialize the owned p and m modes at unit amplitudes, all other resonant modes zero. Denote their full coefficient vectors u_p,u_m and the normalized output u_o. The owned frequencies obey p+m=o. The complete amplitude equation gives at tau0:

\[
u_p'=u_m'=0,\quad u_o'=-180i u_o,\qquad
u_p''=\frac{80}{3}u_p,\quad u_m''=-60R_m. \tag{6}
\]

R_m is the actual projected return force; it is not parallel to u_m. Newly generated outer modes may have nonzero second derivatives, but their initial values and first derivatives vanish, so they contribute nothing to Q0''(0). No invariant three-mode truncation is assumed.

The exact source derivative is Q0'(0)=0. Its second derivative includes all surviving contributions:

\[
Q_0''(0)=B(u_p'',\bar u_p)+B(u_p,\bar u_p'')
+B(u_m'',\bar u_m)+B(u_m,\bar u_m'')
+2B(u_o',\bar u_o'). \tag{7}
\]

Fresh full-projector calculations reproduce the owned forces; an independent polynomial expansion of these jets reproduces(7). Applying N gives

\[
NQ_0''(0)=552960\,\theta^0\gamma_{04}
          -276480\,\theta^0\gamma_{05}\ne0. \tag{8}
\]

The p-return and generated-mode contributions each vanish under N; the full m-return supplies(8). This direction is not parallel to the initial receiver3456 theta0 gamma04+13824 theta0 gamma05: their component ratios are160 and−20. A fixed scalar envelope for u_m would therefore miss the native response.

Locally in slow time, the derivative correction begins as

\[
-\epsilon^4t(3840\,\theta^0\gamma_{04}-1920\,\theta^0\gamma_{05})
+O(\epsilon^5t^2).
\]

This Taylor expansion is near tau0; it is not a uniform remainder statement on arbitrary large t. Signs use the convention(12+P)u=f; a nonlinear term moved to the other side reverses the forcing sign.

## 5. Outcome and limits

| Question | Three-state outcome |
|---|---|
| Is the mean source continuously differentiable with an explicit bound along the declared owned flow? | ESTABLISHED |
| Does the derivative-sensitive nilpotent correction remain locally controlled? | ESTABLISHED at order epsilon³ |
| Does native feedback activate it from the two-mode data? | ESTABLISHED: first source derivative zero, second nonzero |
| Is a scalar intensity equation alone adequate? | RULED OUT for this full polarization jet |
| Are complementary growing modes and the full nonlinear PDE controlled? | UNDETERMINED |
| Does this select a physical state, current or positive energy? | UNDETERMINED |

The next informative comparison is preparation and control of the **complementary mean sectors**, then nonzero-spatial residual estimates. Repeating the source-image rank or testing another arbitrary scalar envelope is unnecessary. The next scheduled LC slot remains due at counter295 and is selected by the existing budget/cadence rule; this note does not override it.

## Verification and accounting

[Probe](../../tests/program-focus/mean_source_probe.py), [certificate](../../lab/process/mean-source-certificates.json), [evidence](../../lab/process/mean-source.json), [review](../../lab/process/hostile-reviews/mean-source-2026-12-08.md). Twenty exact checks include actual39-degree spectral projection of forward/return forces, seed equations, signed resonance support, source receiver, independent polynomial second-jet expansion, weight parity, chain rule and local majorant controls. The infinite-series estimates are written mathematics and reviewed; no new Lean certificate. Frozen K95, kappa12; no stationary branch/regulator or large-kappa argument. No K77 transfer asserted.

Main E/R/U=.80/.05/.15, actual ESTABLISHED, Brier .065. Native second-jet E/R/U=.60/.25/.15, actual ESTABLISHED, Brier .245. One named attempt with two forecast questions, third scientific run in this recent forcing-domain sequence; older/undocumented totals unknown. Counter294→295, LB176→177; bets, SOURCE verdicts, matrix-cell grades, pillars, priorities and choices unchanged. Linkage: the source-regularity obligation is narrowed; full state/preparation/current requirements remain open. This does not merge or resolve requirements(i)–(iii).
