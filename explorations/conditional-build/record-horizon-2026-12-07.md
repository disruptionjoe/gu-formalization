---
title: Fixed-record predictability separates continuity from uniform control
status: exploration
doc_type: structural-result
created: '2026-12-07'
program_target: LB-CLASS
tier: T2
expected_delta: Quantify same-record prediction ambiguity on the owned full John phase evolution.
actual_delta: RULED OUT a positive uniform F prediction horizon on the stated unit-difference class; ESTABLISHED a sufficient horizon under a declared derivative bound.
class_covered: K95 frozen printed nonlinear John connection prescribed into full complex E1920 fermion coefficients on the single-phase Wiener class.
premises:
- lab/process/work-packets/record-horizon-2026-12-07.md
- explorations/conditional-build/john-transfer-domain-2026-12-07.md
- explorations/conditional-build/john-transfer-bounds-2026-12-07.md
source_bridge:
  status: conditional
  reason: Coefficient task record and prescribed connection, not a common coupled physical action or calibrated detector.
kill_condition: Only the fixed uniform prediction estimate is tested; no physical route or SOURCE claim is killed.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Fixed-record predictability separates continuity from uniform control

program_target: LB-CLASS
tier: T2
expected_delta: Uniform same-record prediction estimate on the owned phase class.
actual_delta: RULED OUT uniform initial-F horizon on the full class; ESTABLISHED derivative-controlled sufficient bound.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md).

## Fixed question and reused objects

Preregistered at `d931cad87`, on basis `f31165ffe`, before computation. One T2 LB-CLASS estimate, counter290→291. The next LC slot remains due. No priority change.

```gu-typed-objects
result: record-horizon
carrier: complex E1920-valued single-phase Bloch profiles in Wiener X LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: owned complementary-projector computational norm; no physical energy ON=coefficient_profiles
real_structure: primary-minus real prescribed John connection; complex fermion coefficients without a physical adjoint
grading: harmonic index; exact nonlinear connection rather than finite amplitude truncation
action_owner: repository-construction -- frozen printed connection and completed fermion equation
target: uniform bound on fixed F record ambiguity MAP-TYPE=not-a-map
```

`observer_readout_premise`: only the entire initial F profile is supplied to the predictor; no past time derivatives, extra views or fresh inputs. `property_layer`: ambient restricted coefficient histories, not committed physical records. `close_match`: standard transport through a non-invariant record kernel; no identification with computational irreducibility.

Use the exact profile and domain from [John phase evolution](john-transfer-domain-2026-12-07.md):

\[
u_t=-\omega C u_\theta+A u+V_\epsilon(\theta)u,
\quad C=I+P,\quad P^2=37I.
\]

Here omega is real and nonzero on the small-amplitude family. Define Pi±=(I±P/sqrt37)/2, |w|*=|Pi+w|1+|Pi−w|1 and X=l1(Z;E1920). The native bounds are |w|1≤|w|*≤(23/3)|w|1, ||A||*≤560. Let v=||V_epsilon||_W be the actual insertion norm. The exact nonlinear prescribed connection has v finite and v→0 as epsilon→0, but no numerical epsilon endpoint is owned. All lower terms and all harmonics are retained.

F is the existing rank128 task map, F(u)=3 sum_(a=0..3) gamma_a u_a/s_a−5u14. Its spinor-l1 operator norm is at most5, so ||Fu||_W≤5||u||_X. Neither this norm nor F is a physical measurement or energy.

## 1. Exact native witness and full-evolution bound

Let Z4 inject a spinor into vector slot4. Direct native Clifford computation gives

\[
FZ_4=0,\quad FN_1Z_4=0,\quad FN_4Z_4=\tfrac32\gamma_0,
\quad FPZ_4=9\sqrt2\gamma_0.
\]

The raw gamma0 is a monomial matrix of l1 norm1 (s0=−1; its square is not used as a norm argument). Fix any spinor v0 with |v0|1=1 and w=(3/23)Z4v0. Then |w|*≤1, Fw=0. Let h_n(theta)=exp(i n theta)w. Every h_n is smooth, but their derivative norms are unbounded as n→infinity.

The pure transport T_omega(t) is an isometry in X. Its two exact characteristic phases imply

\[
FT_\omega(t)h_n
=-i e^{in\theta-in\omega t}
\frac{\sin(n\omega\sqrt{37}t)}{\sqrt{37}}FPw.
\]

At t_n=pi/(2n|omega|sqrt37), its output norm is

\[
L=\frac{27\sqrt2}{23\sqrt{37}}>\frac16.
\]

The bounded perturbation B=A+V has norm≤560+v. Duhamel and the convergent Dyson series give, on the full infinite-harmonic class,

\[
\|U_\epsilon(t)-T_\omega(t)\|\le e^{(560+v)t}-1.
\]

Consequently

\[
\|FU_\epsilon(t_n)h_n\|_W
\ge L-5(e^{(560+v)t_n}-1).
\]

For each fixed profile the remainder tends to zero. This proof needs no all-time spectrum, unstable eigenvalue, physical positivity or finite Galerkin approximation.

## 2. Uniform horizon: RULED OUT in the stated class

The preregistered difference class is Fh=0, ||h||_X≤1; window0<t≤1/100 and accuracy eta=1/100. For every proposed positive horizon, sufficiently large n gives t_n within it and the output separation above is >2eta. The two histories initialized at x_n=h_n/2 and y_n=−h_n/2 have exactly identical initial F records and individual norms≤1/2. Their later F records differ by more than2eta. Any predictor supplied only that initial record must therefore err by more than eta on at least one history.

Thus a **positive uniform initial-F prediction horizon is RULED OUT on this class**. This is a quantitative refinement of record-kernel non-preservation, not a new general theorem about observation. It does not assert that a fixed datum jumps: U(t) is strongly continuous and each fixed h has FU(t)h→0. The inputs vary with n. It does not assert explosive dynamical growth: the witness is already present in isometric transport. The prescribed connection is the same in the two histories, so its known value does not resolve their ambiguity.

## 3. Declared regularity control: ESTABLISHED sufficient bound

Now also require ||partial_theta h||_X≤B, fixed before computation (B=1 for the numerical diagnostic). The spectral-projector transport gives

\[
\|(T_\omega(t)-I)h\|_X\le |\omega|(1+\sqrt{37})Bt.
\]

Using Fh=0 and the same full-lower remainder,

\[
\|FU_\epsilon(t)h\|_W\le
5\{ |\omega|(1+\sqrt{37})Bt+e^{(560+v)t}-1\}. \tag{*}
\]

For B=1, |omega|≤2, v≤1, and 0≤t≤10^−6, the right side is <3/1000<eta. The exact certificate uses 2(1+sqrt37)<16 and exp(z)−1≤z/(1−z) for 0≤z<1, z=561/10^6. This is a sufficient, very conservative dimensionless horizon; it is neither optimal nor a calibrated physical time. The v/omega conditions hold in some qualitative small-amplitude neighborhood, without an explicit epsilon radius.

The bound concerns ambiguity among histories in a record fibre, not prediction without knowing the dynamics. A forecast from a representative is controlled only within a hypothesis class whose same-record pairs satisfy both ||x−y||_X≤1 and ||partial_theta(x−y)||_X≤B. Individual bounds ||x||_X≤1/2 and ||partial_theta x||_X≤B/2 supply one sufficient class. Within it the fibre diameter bounds the forecast error; the estimate does not construct an unrestricted predictor, and computing a representative may have a separate cost. Difference-gradient≤1 is not the same as each individual gradient≤1; the latter only implies B≤2.

No gradient cap is adopted. It is one sufficient resource. A hard frequency cutoff is not necessary for (*); bounded first Fourier moment suffices. Larger records or histories may give other routes. Native causal write/memory maps remain UNDETERMINED as in [OA2](oa2-record-update-2026-12-04.md).

## 4. What changed

| Question | Three-state outcome | Scope |
|---|---|---|
| Uniform initial-F prediction at eta=.01 with no derivative cap | RULED OUT | Fixed exact John profile, full unit-difference Wiener class |
| A positive horizon with a declared derivative cap | ESTABLISHED | Bound (*) and conditional dimensionless example |
| Well-defined full phase evolution | ESTABLISHED, reused | Strong continuity per datum is compatible with the negative uniform result |
| What physical admission or detector supplies the needed control | UNDETERMINED | No physical state or measurement map selected |
| Computational irreducibility, Born rule, collapse or a GU verdict | UNDETERMINED | Not tested |

The Wolfram observer/computation framing motivated the question ([primary transcript](https://bigthink.com/the-well/physics-doesnt-explain-the-universe-computation-does/)); it supplies no premise of the proof. The useful learning is precise: exact evolution and exact observability do not themselves bound prediction from a specified record uniformly over arbitrarily fine hidden structure.

Most informative follow-up, within the existing queue: determine whether an **owned admitted domain or richer owned joint record** supplies such control. Do not repeat another unrestricted F-kernel failure. The scheduled LC slot remains next; this suggestion does not reorder it.

## Verification and provenance

[Exact sparse probe](../../tests/program-focus/record_horizon_probe.py) reconstructs the native F,N,P,A operators, checks normalization/bounds and rational inequalities, and hashes reused owners. [Certificate](../../lab/process/record-horizon-certificates.json). The Banach-space/quantifier argument above is a written proof, not a Lean certificate. [T2 specialist review](../../lab/process/hostile-reviews/record-horizon-2026-12-07.md).

The first probe stopped on a guessed FN4Z4 coefficient of1; inspection gave the native3/2. The final witness uses that exact value. Raw s0=−1 is retained. No input class, threshold or forecast criterion changed. Forecast E/R/U=.15/.65/.20 resolves RULED OUT; Brier=.185. Named attempt1, aggregate historical count unknown. No SOURCE/ledger-grade/pillar/choice-budget or priority change.
