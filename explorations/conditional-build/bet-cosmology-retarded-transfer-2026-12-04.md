---
title: Retarded tensor transfer under homogeneous scalaron roll
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: BET-COSMOLOGY
tier: T2
expected_delta: Compute the retarded tensor growing-mode transfer coefficient with
  fixed initial data and regular logarithmic limit.
actual_delta: ESTABLISHED exact nonzero retarded transfer from the decaying homogeneous
  tensor seed to the extra growing tensor mode under scalaron backreaction, with a
  regular g=1/2 limit and protected constant-waveform control.
class_covered: "Leading K95 positive-reference four-dimensional action, F>0 Einstein-frame\
  \ flat FLRW; homogeneous scalar growing at order epsilon, linear homogeneous traceless\
  \ tensor, scalar backreaction through epsilon\xB2 on compact conformal-time intervals."
premises:
- explorations/conditional-build/bet-cosmology-admission-roll-2026-12-03.md
- explorations/conditional-build/bet-cosmology-clock-constraint-2026-12-03.md
- explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md
source_bridge:
  status: conditional
  reason: Owned leading reduced action; no selected SOURCE one-form cosmology, native14D
    domain or physical detector transfer.
kill_condition: A cancellation or failed exact mapping rules out the proposed nonzero
  transfer in this declared initial-value class; no bet-wide or SOURCE kill is inferred.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: LC nonabsorbed result and counters only.
---

# Fixed retarded-response test

program_target: BET-COSMOLOGY
tier: T2
expected_delta: Quantitative retarded tensor mixing beyond the consumed exact-factor obstruction.
actual_delta: Exact retarded growing coefficient is nonzero; logarithmic limit regular, constant seed protected.

GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY. This is the owned leading four-dimensional wedge reduction, not the source adjoint-one-form dark-energy mechanism. No new action, selected measure, norm or boundary rule. [Routing](../../lab/methods/source-native-comparator-routing.md).

```gu-typed-objects
result: retarded tensor coefficient on the rolling reduced background
carrier: homogeneous traceless metric waveform and scalaron background LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: no physical norm or energy asserted; scalar canonical background only ON=reduced_background
real_structure: real conformal-time background and tensor amplitudes
grading: scalar amplitude order2 and tensor amplitude order1
action_owner: repository-construction -- existing leading K95 positive-reference metric action
target: inhomogeneous tensor initial-value evolution MAP-TYPE=intertwiner
```

## Preflight and fixed criteria

GU21f1b0525, counter259 dueLC; COSMOLOGY8remaining vs7/7. Axiom packet2/5 stays gated. Prior factor and clock results reused, not repeated for credit. Earlier scalaron-to-mean-tensor source involved a spatial scalar wave on exact de Sitter; here a homogeneous rolling scalar modifies the operator acting on a pre-existing tensor seed. No scalar anisotropic stress is inserted.

Use x=−eta>0, tau=−log x and initial x=1. Native g(g+3)=(13068/3995)z,0<z<=1, q=68−17g(g+3),0<g<6/7. Scalar psi=epsilon P x^-g, P nonzero; a_E=(Hx)^-1(1+epsilon²u+...). Fix u(1)=0 using the owned conformal-origin integration constant. This coordinate/data normalization is declared before computing, not a physical reference choice. Retain the complete Q=a_E²F0/alpha and complete fourth-order tensor row L_Q at k=0. The seed h0=x³ is the de Sitter decaying massless tensor. Require h2 and its first three tau derivatives to vanish at tau=0 for h=h0+epsilon²h2+... . No future cancellation imposed. The constant tensor h0=1 and P=0 are controls.

Derive the order-epsilon² forcing directly from L_Q, solve its zero-data retarded response, extract the growing exponential coefficient, and include the g=1/2 logarithmic case rather than divide through it. ESTABLISHED if the exact source, initial data and residue calculation agree with nonzero transfer; RULED OUT if cancellation invalidates the proposed transfer in this class; UNDETERMINED if the native map fails. Only coefficient-level asymptotics: the background perturbation grows, so no uniform infinite-time or nonlinear breakdown claim follows. Quantitative comparison of growth rates is not a physical timescale or energy measurement.

Forecast .85/.10/.05 E/R/U, after analytic setup before exact execution; not blind. Attempt count is recorded by the existing ledger, historical totals incomplete.

## 1. Owned background, with the origin mode retained

The admission-roll owner derives, at scalar amplitude order epsilon²,

    u+x u_x = g P² x^(−2g)/(8F0),
    u = gP²[x^(−2g)−x^(−1)]/[8F0(1−2g)],
    Q = q/x² + epsilon² w + O(epsilon³),
    w = K[x^(−2−2g)−x^(−3)],
    K = qgP²/[4F0(1−2g)].                              (1)

The x^−1 background freedom is fixed by u(1)=0. This holds the initial scale factor fixed while allowing the constraint-determined Hubble correction; it is not a zero-backreaction assumption. In particular w(1)=0 but w_x(1)=qgP²/(4F0)≠0. The zero in the value does not remove the interaction derivative.

At g=1/2 use the smooth, normalized limit:

    u=P² log x/(16F0 x),
    w=qP² log x/(8F0 x³), q=153/4.                    (2)

Both formulas solve the owned Hamiltonian and Raychaudhuri background rows at this order. The normalization is part of the tested initial-data class. Another conformal-origin normalization accompanied by different physical initial tensor data is not covered by an invariance claim here. An additional M/x³ in w changes the tensor source by −3M x² below, which the probe retains as a control; no M is tuned to cancel a growing mode.

## 2. Complete tensor variation and a retarded transfer function

For the homogeneous tensor k=0, D=d/deta=−d/dx, the complete owned row is

    L_Q h = h_xxxx−Q h_xx−Q_x h_x =0.                (3)

Both h0=1 and h0=x³ solve L_(q/x²)h0=0. Take the second, decaying seed and write h=h0+epsilon²h2+... . Its equation is

    L0 h2 = 6x w+3x² w_x,
    Pi(d/dtau)h2=S(tau), tau=−log x,
    Pi(p)=p(p+3)(p²+3p+2−q),
    S=K[3e^(−2tau)−6g e^(−(3−2g)tau)].             (4)

Here multiplication of the x equation by x⁴ produces the constant-coefficient polynomial Pi. No Q derivative is omitted. All four initial values h2,h2_tau,h2_tautau,h2_tautautau vanish at tau=0 by the fixed data. Thus there are no hidden homogeneous additions in the retarded solution.

Let r>0 solve r(r+3)=q−2. The other extra tensor root is −r−3. Define A=3qgP²/(4F0)>0 and d=3−2g>0. Direct Laplace algebra, for transform parameter p in its convergence half-plane, gives

    S_hat(p)=A(p+3)/[(p+2)(p+d)],
    h2_hat(p)=A/[p(p+2)(p+d)(p−r)(p+r+3)].          (5)

This cancellation of p+3 removes a pole of the response, not a degree of freedom by assumption. It is fixed by the owned backreaction and declared initial scale normalization. The large-p term A/p⁵ confirms the four zero initial derivatives and h2''''(0)=A.

An independent finite realization uses five sequential first-order retarded filters, with rates 0,−2,−d,r,−r−3. Their convolution has transform (5), including the repeated rate at d=2. Every exponential kernel is positive for positive tau, so h2(tau)>0 for tau>0 in the unit positive seed convention. This is the sign of a metric coefficient response, **not energy positivity**.

## 3. The growing tensor coefficient is fixed and nonzero

The residue at the simple growing pole p=r is

    C_plus = 3qgP² /
       [4F0 r(r+2)(r+3−2g)(2r+3)] >0.             (6)

It follows that the formal response coefficient has h2(tau)~C_plus exp(r tau). All other poles in (5) have nonpositive real part. This is an explicit retarded transfer amplitude, not another proof that an exact broadband factor fails.

At g=1/2 the two stable poles merge at p=−2. Equation(4) becomes

    S=(3qP²/8F0)(1+tau)e^(−2tau),
    C_plus=3qP²/[8F0 r(r+2)²(2r+3)]>0.             (7)

Thus the apparent 1/(1−2g) singularity in separate background terms is removable; there is no special zero or divergence in the transfer at this native moment ratio. The constant seed h0=1 is an exact zero-response control for arbitrary Q. For h0=c0+c3 x³, the same computation gives c3 C_plus; the sign follows the decaying seed amplitude, and the pure constant waveform remains protected. No universal excitation for all tensor initial states is claimed.

The native moment inequality also orders the rates. Since g(g+3)≤13068/3995<162/49, g<6/7. Therefore

    (q−2)−(2g)(2g+3)=66−57g−21g²
       =12/7+(6/7−g)(21g+75)>0,
    r>2g.                                         (8)

The stronger native moment bound gives q≥2912/235>12 separately; the looser g<6/7 alone does not give q>12. Equation(8) says that the extra tensor coefficient grows faster than the scalar stress exponent2g in these background units. It does **not** prove a uniform finite-epsilon breakdown time: the amplitude expansion has only been justified on compact regular conformal intervals. A quantitative long-time estimate would have to control the omitted nonlinear/higher-order terms and remain in the original F>0 and reduction class.

## 4. What this adds and what remains open

**ESTABLISHED, conditional reduced coefficient scope:** homogeneous scalar roll transfers the decaying homogeneous GR-like tensor seed into the additional growing tensor branch with the exact nonzero coefficient(6), for the fixed four-data retarded problem; (7) covers the logarithmic case. This uses the same background moments and operator as the earlier factor obstruction and clock reduction. It is an interaction calculation, with zero new action variants or adopted choices.

**No new class-level RULED OUT verdict:** the g=1/2 normalized response is ESTABLISHED regular. No class-wide physical exclusion or SOURCE kill is made; the bet-wide CMB/DESI criteria are not evaluated here.

**UNDETERMINED:** full nonlinear future evolution, uniform approximation up to epsilon-dependent times, finite-k or localized detector transfer, full14D/current/physical-state descent, and whether a source-selected admitted class includes these data. A future-stable condition could instead change the initial homogeneous tensor coefficient by −epsilon² C_plus to cancel this term at the tested order; that would be a different initial-data rule, not the fixed retarded experiment and not an adoption. The earlier spatial-scalar forcing result already owns the general future-integral adjustment mechanism; it earns no new credit here.

The formal coefficient result sharpens the physics-facing question: does a derived physical admission rule retain the decaying tensor data, modify them by the forced background-dependent correction, or exclude the scalar roll? Literal common-state OA cannot decide among these: its records glue for every existing common history. This observation does not reopen the stopped ruler search or alter the axiom candidate.

## Verification / scope

[Probe](../../tests/program-focus/cosmology_retarded_transfer_probe.py), [certificate](../../lab/process/cosmology-retarded-transfer-certificates.json):43 exact controls, including direct full-operator variation, both background rows, retarded rational transfer, repeated-pole limit, four initial conditions, independent filter-chain realization and moment inequalities. An initial fixture incorrectly used the loose g upper bound to claim q>12; its exact check failed, and it was replaced by the existing stronger moment inequality, with the failed calculation recorded here. No result was inferred from that failed fixture.

One read-only specialist [review](../../lab/process/hostile-reviews/cosmology-retarded-transfer-2026-12-04.md) accepted the T2 calculation and scope. No new general Green-function or Laplace-transform theorem is claimed. The coefficient method is signature-independent once equations are supplied; the owned coefficients and moment domain are K95 leading-reduction-specific. SOURCE/ledger/pillar/physical choice and priorities unchanged. This LC evidence is not absorbed into scientific matrix cells. No physical energy, quantum mass, observed cosmological fit or readout prediction is supplied.


## Forecast and continuation

Registered at `f9863f4c1` before exact execution, after analytic setup (not blind): E/R/U=.85/.10/.05; outcome ESTABLISHED at reduced coefficient scope, Brier .035. Sixth counted cosmology attempt in the incomplete current inventory; historical total remains UNDETERMINED. Counter259→260; COSMOLOGY16→17 (7remaining), other bets17/24 and LB150 unchanged. No Axiom packet wave consumed. Existing ordinary queue resumes; further cosmology work needs a new finite-k, domain, nonlinear-control or source-transfer input, not another homogeneous-residue calculation.
