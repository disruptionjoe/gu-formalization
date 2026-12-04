---
title: Scalaron backreaction obstructs two de Sitter tensor-factor continuations
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: BET-COSMOLOGY
tier: T1
expected_delta: Test the remaining altered-mass admission route against a same-action growing homogeneous scalaron, without choosing a new stress or reference.
actual_delta: Exact perturbative calculation gives a nonzero second-order factor compatibility coefficient for both de Sitter seeds, uniformly over the native positive-moment cone.
class_covered: Leading K95 positive-reference own-wedge vacuum flat FLRW with F positive; local regular small-amplitude growing homogeneous scalaron families about expanding de Sitter, first-order Einstein-frame metric fixed to zero. Unchanged TT waveform, a common positive wavenumber band, real local mode-independent factors B=D²+pD+k²+r, twice amplitude-differentiable into C² of conformal time around either owned de Sitter factor.
premises:
- explorations/conditional-build/bet-cosmology-gr-sector-2026-12-03.md
- explorations/conditional-build/bet-cosmology-onshell-massive-2026-12-03.md
- explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md
- explorations/conditional-build/bet-cosmology-nonlinear-roll-2026-11-28.md
source_bridge:
  status: conditional
  reason: Repository K95 leading wedge and positive-reference reduction are not selected physical SOURCE dynamics. Native matter, physical state/norm and detector transfer remain open.
kill_condition: A nonzero amplitude-order-two coefficient of the full right-factor identities excludes smooth exact continuation of the stated two factors in this class only; vanishing or absorbable residual keeps the route open.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
matrix_or_ledger_effect: Nonabsorbed lane-C evidence only; no source, cell, ledger, pillar or physical-choice change.
---

# A massive term does not preserve these local wave sectors under the native roll

program_target: BET-COSMOLOGY
tier: T1
expected_delta: Decide smooth local factor continuation on a supplied same-action rolling background.
actual_delta: Second-order compatibility mismatch for both specified massless and massive seeds, uniformly over the native positive-moment cone.

| Status | Result at the declared scope |
|---|---|
| **ESTABLISHED** | The same-action pure-growing homogeneous scalaron changes Q first at amplitude order two. The factor compatibility coefficient is uniformly nonzero on the native positive-moment cone, including the logarithmic resonance. |
| **RULED OUT in class** | Smooth continuation of either specified de Sitter factor B=D²+pD+k²+r, with unit k² coefficient and mode-independent p,r, on this growing-scalar family through order two. |
| **UNDETERMINED** | Nonlocal or mode-dependent admission, a physical selected state space, detector/norm transfer, source-native dynamics and observed cosmology. |

The calculation tests a remaining route, not the already-excluded Q12 control. It does not exclude every rolling background or isolated waveform solution.

**GU-COMPARATOR-ROUTING.** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). Ordinary factorization is a mathematical comparator; no GR detector, physical norm or SOURCE identification is supplied.

```gu-typed-objects
result: rolling-background tensor factor compatibility
carrier: reduced K95 FLRW metric and TT Fourier waveforms LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: same-action scalar background kinetic term; no positive full-carrier norm ON=reduced_background_and_tensor_coefficients
real_structure: real smooth perturbations and conjugate Fourier modes
grading: scalar background and TT polarization; amplitude orders
action_owner: repository-construction -- existing leading own-wedge metric action
target: exact second-order solution inclusion under background deformation MAP-TYPE=intertwiner
```

## 1. Selection and exact owner

Basis09b7bab9bdc66fb745b1b6dad94adb3a7a5214cc, counter231 due LC. COSMOLOGY and2PLUS1 each have10 runs left, MASS-GAP9. Choose this supplied background/factor test over the unbuilt physical 2+1 current tuple. No new action, reference, stationary seed, external matter stress or admission rule. The boundary3/3 and extra quotient1/1 budgets remain closed. This is one LC run; T1 acceptance for the scoped continuation exclusion.

Reuse the same action and Einstein-frame dictionary of the scalaron/tensor owner:

    S_E=integral sqrt(-g_E)[F0 R_E+alpha C_E²/2−(dpsi)²/2−V(psi)],
    V(0)=6F0 H², V'(0)=0, V''(0)=−mu²,
    Q=ell_J² F/alpha=ell_E² F0/alpha.

The conformal time is common to the two frames; a homogeneous conformal rescaling leaves the dimensionless TT metric waveform unchanged. This is the owned same-action map, not an action-to-fermion transfer. Let

    x=−eta>0, ell_E0=1/(H x),
    q=F0/(alpha H²)=68−17g(g+3),
    g(g+3)=mu²/H²=(13068/3995)z, 0<z<=1.

Here z is the positive moment ratio m1²/(m0 m2). q>=2912/235>12. The last result is owned; new credit is only its use in the rolling compatibility test. The growing homogeneous scalaron is

    psi=epsilon P x^(−g)+O(epsilon²), P nonzero, g>0.

Work on a compact regular x interval away from0 and small epsilon, not the future singular limit. Constant factors of H are included in P. The first-order Einstein-frame metric is fixed to zero, consistent with V'(0)=0 and quadratic scalar stress. Coordinate/normalization changes are held fixed; the second-order homogeneous freedoms below are retained as a robustness check. The owned constrained smooth FLRW system supplies the local perturbative family. No assertion of global future admission is made.

Observer premise: retain the entire h waveform across a band, not a global positive observer or an autonomous view. Property layer: reduced metric solution inclusion. Smooth amplitude-dependent coefficients are varied freely within this class; no mass term is tuned to obtain stability.

## 2. Backreaction appears only at second order

The exact homogeneous Einstein-frame rows are

    6F0 H_E² = (dot psi)²/2+V(psi),
    dot H_E=−(dot psi)²/(4F0),
    ddot psi+3H_E dot psi+V'(psi)=0.

Weyl curvature vanishes on FLRW, so these are full background rows in this reduction. Dots here are Einstein cosmic time. First-order stress is zero; the first-order scalar equation is solved by the stated growing mode. At order epsilon² its energy is

    rho2=(H²g²−mu²)P² x^(−2g)/2
        =−(3/2)H²g P² x^(−2g),
    delta H_E=−Hg P² x^(−2g)/(8F0).                  (1)

Put ell_E=(Hx)^−1[1+epsilon² u(x)+O(epsilon³)]. Since d/deta=−d/dx,

    H_E=H[1−epsilon²(u+xu')]+O(epsilon³).

The constraint and Raychaudhuri rows respectively give

    u+xu'=g P² x^(−2g)/(8F0),
    xu''+2u'=−g² P² x^(−2g−1)/(4F0).               (2)

For g!=1/2,

    u=g P² x^(−2g)/[8F0(1−2g)]+C/x,
    Q=q/x²+epsilon² w+O(epsilon³),
    w=K x^n+M/x³, n=−2−2g,
    K=qg P²/[4F0(1−2g)] !=0.                       (3)

The C/x term is the conformal-origin freedom. A constant u would solve the differentiated Raychaudhuri relation but is fixed to zero by the Hamiltonian constraint; even allowing the corresponding extra L/x² term in w below cannot repair the obstruction.

At the genuine resonance g=1/2 (z=27965/52272 within(0,1)), q=153/4 and

    u=P² log(x)/(16F0 x)+C/x,
    w=K log(x)/x³+M/x³, K=q P²/(8F0) !=0.          (4)

The second scalar coefficient and cubic potential do not enter this stress order because V'(0)=0. This differs from the earlier inhomogeneous scalar-wave mean-anisotropy test: the background here stays exactly homogeneous/isotropic; the question is deformation of the broadband tensor factor.

## 3. Allow arbitrary smooth local factor deformations

Use the full owned tensor row and right-factor criterion with D=d/deta:

    L_Q=D^4+(2k²−Q)D²−Q'D+k^4−Qk²,
    B=D²+pD+k²+r,
    2p'=p²,
    2(r'−pr)=pQ−Q',
    r''−pr'−(Q+r)r=0.                              (5)

The criterion applies to all solutions of B and all k in an open positive band, with common mode-independent coefficients. At exact de Sitter the two owned factors are

    p0=2/x, r0=d/x², d=0 or d=2−q.                 (6)

Their existence, tachyonic second factor, and opposite canonical weights are already owned; they earn no new credit here. We do not assert these exhaust every conceivable de Sitter restriction.

At any amplitude order whose lower variations vanish, write delta Q=w, delta p=v, delta r=j. Because D=−partial_x, the first two equations in(5) solve without a power-law ansatz:

    v=A/x²,
    j=B0/x²+A(q+2d)/(2x³)−w/2.                     (7)

A,B0 are arbitrary constants on the connected interval. Substitution into the third full identity yields

    R=A q(6−q)/(2x^5) + B0(2−q−2d)/x^4
      −(1/2)[w''+2w'/x−q w/x²].                  (8)

This includes all smooth variations solving the first two linearized equations, not just scale-covariant guesses. At first amplitude order w=0. Since q>12 and d is one of(6), the independent x^−5 and x^−4 terms force A=B0=0. Thus p1=r1=0; second-order products of unaccounted first-order factor changes cannot cancel(8).

At second order put(3) in(8). M/x³ and even an extra L/x² contribute only to the two homogeneous powers already controlled by A,B0. The growing scalar contribution has coefficient

    −K/2 [n(n+1)−q] x^(n−2),
    n(n+1)−q=21g²+57g−66=3(7g²+19g−22).           (9)

For g>0, g!=1/2, the exponent n−2=−4−2g differs from −4 and −5. Its coefficient cannot be canceled by A,B0. The moment bound gives the strict useful estimate

    g(g+3)<=13068/3995<162/49=(6/7)(6/7+3),
    0<g<6/7,
    3(7g²+19g−22)<−12/7<0.                        (10)

The last inequality follows because the quadratic is strictly increasing for positive g and equals−4/7 at6/7. In particular there is no allowed moment ratio making(9) vanish. The uniform bound is on the dimensionless bracket n(n+1)−q, not the full residual amplitude: K may tend to zero as g or P tends to zero.

For g=1/2, apply the same differential operator to(4):

    (partial_x²+2partial_x/x−q/x²)[K log(x)/x³]
        =K[(6−q)log(x)−5]/x^5.                    (11)

A may cancel a nonlogarithmic x^−5 coefficient, but not the log coefficient K(6−q), since q=153/4. The resonance is therefore an included obstruction, not an omitted exceptional case. The same result applies to both choices of d because the w-dependent part of(8) is identical.

## 4. Scope and required next input

By(1)–(11), neither of the two specified second-order factors has an exact continuation twice differentiable in amplitude into C²(I) on every compact regular conformal-time interval on this nonzero growing scalaron family. The failure is at epsilon²; the zero scalar amplitude is the control where both old factors survive. A first-order-only test would miss the obstruction.

This does not exclude an isolated waveform, k-dependent factors, changed speed/readout, nonsmooth or disconnected restrictions, nonlocal admission, a physical selected scalar-free sector, or another matter/reference/action class. It does not decide the fate of every rolling background, including mixed or decaying scalar data. Exact de Sitter remains a solution. This is no claim about observed gravity, a measured mass, the source one-form dark energy, physical energy positivity or the full14D theory.

**Linkage:** the same reference moments determine both the scalar growth exponent and the tensor coefficient, forcing a mismatch that cannot be repaired by freely changing the local friction/mass coefficients within(5). No new ingredient is adopted. The coefficient algebra is signature-independent once supplied; the native moment and scalar/tensor dictionary are K95 leading-wedge scoped. No K77 rerun or cross-sector physical transfer.

Verification: [probe](../../tests/program-focus/cosmology_admission_roll_probe.py) and [certificate](../../lab/process/cosmology-admission-roll-certificates.json) pass47 exact checks and deterministic replay. [Lean](../../Lean/GUFormalization/CosmologyAdmissionRoll.lean) compiles seven finite algebra/inequality lemmas only, not the background ODE, smooth-family existence or full continuation theorem. Two specialist reviews and a hostile review accept the analytic calculation and scope; [review record](../../lab/process/hostile-reviews/2026-12-03-cosmology-admission-roll-review.md). The probe's nonresonant power Wronskian is −2g(2g−1), and the resonant logarithmic Wronskian is1; the arbitrary-q cancellation control shows why the native relation matters.

Postflight: counter231->232, COSMOLOGY14->15 (9 remaining), LB counts unchanged. No matrix/ledger absorption, source/pillar/choice/priority change. Resume highest eligible ordinary queue; this test does not revive closed boundary/quotient or physical02/03/04 gates.
