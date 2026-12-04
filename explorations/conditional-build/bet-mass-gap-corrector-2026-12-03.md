---
title: Nonresonant quadratic correction on the owned two-phase lattice
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: BET-MASS-GAP
tier: T2
expected_delta: Bound the full-carrier off-shell inverse and quadratic corrector beyond
  the controlled resonant flow.
actual_delta: Full-carrier nonresonant inverse has a uniform polynomial bound of order39
  on the owned integer lattice; the unique off-shell quadratic correction is controlled
  in weighted coefficient spaces. Actual conjugate inputs force a nonzero zero mode;
  no nonlinear CW domain or full PDE approximation follows.
class_covered: Frozen complex K95 low-Phi printed connection equation kappa12; entire
  rank-two integer frequency lattice from owned p,m; nonresonant coefficients Q not
  equal to plus or minus1; fixed coefficient l1 polynomially weighted topology, no
  physical norm.
premises:
- explorations/conditional-build/bet-mass-gap-resonant-feedback-2026-12-03.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
- explorations/conditional-build/cw-fullsystem-domain-2026-11-27.md
- explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md
source_bridge:
  status: conditional
  reason: SC-ACT-02 supplies equation grammar, not this frozen K95 realization, physical
    state/current, transported norm or a quantum mass-gap observable.
kill_condition: An actual failure of the annihilator transfer, invertibility or finite
  polynomial estimate stops this corrector construction; not a physical or bet-wide
  kill.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: LC evidence only; no scientific matrix-cell, source, ledger,
  pillar or physical-choice change.
---

# Result and scope

program_target: BET-MASS-GAP
tier: T2
expected_delta: Full-carrier off-shell corrector bound beyond the leading resonant flow.
actual_delta: Polynomial inverse and quadratic correction with finite regularity loss; strict CW support and nonlinear PDE transfer remain separate.

**ESTABLISHED, conditional GU\*:** a unique nonresonant quadratic correction exists on the entire owned two-phase integer lattice, with a uniform bound losing at most39 polynomial weights (derivatives on the phase torus). This is a deliberately coarse upper bound, not a sharp loss or a uniform unweighted inverse. **UNDETERMINED:** the complementary correction on resonant frequencies, an interaction-stable admitted domain, approximation of the original nonlinear PDE and a physical mass gap. This run makes no new physical exclusion or general novelty claim.

> **GU-COMPARATOR-ROUTING — scope before inference.** INTERNAL_STRUCTURAL_ONLY; [routing](../../lab/methods/source-native-comparator-routing.md). A frozen classical Fourier correction is not a physical particle mass, energy, quantum gap or SOURCE-GU verdict.

```gu-typed-objects
result: nonresonant lattice quadratic correction
carrier: T*Y tensor End_C(S128), frozen K95 low-Phi printed coefficients LAYER=ambient BRIDGE=selected-low-Phi-equation CHIRALITY=N/A
pairing: fixed coefficient l1 norm with declared polynomial phase-frequency weights, auxiliary only ON=phase_coefficients
real_structure: opposite phase characters paired by coefficient conjugation, not a physical adjoint
grading: Q=+-1 resonant shells and their frequency complement, not physical-state or particle grading
action_owner: source-print -- frozen selected printed endpoint, not the distinct own-wedge Euler equation
target: inverse on nonresonant coefficient forcing MAP-TYPE=homomorphism
```

## Preflight, reuse and decision

Fresh basis `2bda55d9edde3264000449a930948e43f8f6a55f`, scientific counter255, LB147. LC is due. MASS-GAP and COSMOLOGY each have8 runs left; choose the explicit off-shell bridge left by [resonant-lattice](bet-mass-gap-resonant-lattice-2026-12-03.md). COSMOLOGY's next meaningful discriminator needs a new state/domain/matter input; another clock or factor scan repeats coverage. The reuse reader returned no literal match for “mass gap off-shell corrector”; targeted reads of the lattice, [feedback](bet-mass-gap-resonant-feedback-2026-12-03.md), [packet-response](bet-mass-gap-packet-response-2026-11-30.md) and temporal-dilation owners identify the uncovered delta. No inference of world novelty from a missing index match.

Forecast published at `d822ea631` before computation: E/R/U=0.7/0.1/0.2 for a finite-loss full-carrier off-shell correction. Attempt1 in the newly tracked `mass-gap-nonlinear-bridge` requirement; older/undocumented total remains UNDETERMINED. Prior resonant and packet calculations are predecessors, not independent retries of this estimate. `observer_readout_premise`: no physical quotient, autonomous observer or positive current assumed. `property_layer`: ambient coefficient histories. No new action, norm selection as physics, boundary prescription or stationary seed. The fixed auxiliary topology is a diagnostic declared before solving.

Success requires a matrix inverse estimate and a convergent convolution, not just scalar spectral gaps. A failed annihilator transfer or inverse bound would stop this route at the precise missing step. One polynomial construction and one actual forced difference-mode control suffice; no lattice census.

## 1. Integer arithmetic separates the off-shell denominators

Reuse the full symbol theorem in [printed-equation-jets-and-symbol](printed-equation-jets-and-symbol-2026-11-27.md) and the lattice owner's conventions:

    p=(27/2,21/2,6), m=(-9,-3,-6) in coordinates0,4,5,
    k(n,l)=np+lm, Q(n,l)=n²−3nl+l², q(k)=−36Q,
    P_k=Phi(i k wedge), L_k=12I+P_k,
    A={1,12,22,30,36,40,42,−1,...,−12}.

For nonnull k the whole carrier is annihilated by

    m_Q(z)=z² product_(a in A)(z²−144 a Q), degree40.       (1)

The z² retains the owned length-two zero Jordan sector. This is not an assumption of normality or a positive spectral decomposition. Q=0 implies n=l=0 because the nonzero roots of n/l are (3+-sqrt5)/2; at that point P_0=0. Thus the nonnull theorem covers every nonzero lattice site. At k=0 the inverse is I/12 directly.

The lattice owner already proves exact resonances occur precisely at Q=+-1. Away from those two values,

    d(Q)=m_Q(−12)=144^20 product_a(1−aQ),
    |d(Q)| >= 144^20.                                    (2)

Every factor is a nonzero integer. Equation(2) is separation of a polynomial denominator, **not** a lower bound on a smallest singular value. A nilpotent control J=[[0,t],[0,0]] has constant eigenvalues of12I+J but inverse I/12−J/144, unbounded as t grows. The full numerator must therefore be controlled.

## 2. Full inverse and a finite regularity loss

Define the polynomial h_Q(z)=(m_Q(z)−d(Q))/(z+12). Since m_Q(P_k)=0,

    L_k^−1 = −h_Q(P_k)/d(Q),  Q != +-1.                   (3)

This is a two-sided inverse; all factors commute because they are polynomials in P. It includes every polarization and the nilpotent sector, not just the force-generated cyclic subspace.

Set N(n,l)=1+|n|+|l|. Use the fixed exterior/Clifford coefficient l1 norm of the existing probe, in which wedge multiplication is submultiplicative. The owned Phi bound is2576. Hence

    ||P_k|| <= 2576 |k|_1 <= 77280 N,
    |Q| <= 2 N².                                         (4)

Write h_Q(z)=sum c_(ij) z^i Q^j. Polynomial division by z+12 leaves i+2j<=39 for every term: a monomial z^(2r)Q^(20−r) of m yields z powers at most2r−1 after division, with constant powers of12. Combining(2)–(4) gives

    ||L_k^−1|| <= C N^39,
    C=144^(−20) sum_(i,j) |c_(ij)| 77280^i 2^j.           (5)

C is a fixed finite rational, stored exactly in the certificate. It also covers k=0 (the numerator constant term alone gives at least1/12). This coarse bound could be improved; no need for such improvement to establish a finite-loss correction. In particular, (5) does not assert that near-null high-frequency matrices are uniformly well conditioned.

An actual native control uses k=p−m=(45/2,27/2,12), Q=5, and force F=B(u_p,conjugate(u_m)), with the existing native seed polarizations and B(u,v)=Phi(u wedge v+v wedge u). Its independently found cyclic polynomial is

    z²(z²−21600)(z²−720)(z²+720).

The probe computes the cyclic inverse, verifies L_k v=F exactly, and verifies that it equals(3) modulo that cyclic polynomial. Both the force and its response are nonzero. The certificate stores their full sparse coefficients. This control is not the proof of the all-carrier/all-lattice estimate; (1)–(5) supply that proof using the owned annihilator theorem.

## 3. Unique off-shell quadratic correction

For s>=0 define X_s by

    ||U||_(X_s)=sum_(z in Z²) N(z)^s ||U_z||_1.

These are coefficient spaces on the two-phase torus, or quasiperiodic fields composed with the two owned phases in Y. They are **not** global spatial L2 on R13 and no physical probability is assigned. Let O delete precisely the frequencies Q=+-1, retaining all other frequencies, including zero. O is a bounded coordinate projection in every X_s. It is a decomposition of a forced correction, **not** a replacement CW admission rule.

Let H(U,V)=Phi(U wedge V), with convolution in the phase indices, so H(U,U) is the native quadratic term. Since N(z+w)<=N(z)N(w),

    ||H(U,V)||_(X_s) <= 2576 ||U||_(X_s)||V||_(X_s).

For any U supported on Q=+-1 with U in X_(s+39), set

    V_off = − L^−1 O H(U,U),
    ||V_off||_(X_s) <= 2576 C ||U||_(X_(s+39))².           (6)

This is the unique correction supported off those frequencies satisfying

    O[L V_off + H(U,U)]=0.

It is locally Lipschitz from X_(s+39) to X_s, with the usual bound2576C (||U||+||W||)||U−W||. The algebra estimate proves convergence of the entire convolution; no finite truncation is imposed. For smooth U it is an ordinary classical Fourier identity. For lower regularity it is first an identity of coefficient distributions with the right side in X_s.

Connection to the existing transported resonant flow: its R bound is D=(97/20)^4 per two-step shift, and N(k_j)<=C_phi phi^|j|. Therefore a resonant flow controlled in sum_j exp(rho|j|)||a_j||_1 supplies X_(s+39) data whenever

    rho >= (s+39) log(phi) + (1/2) log(D).                (7)

Finite-support initial data satisfies every finite rho condition; the existing local-flow theorem applies at each fixed such rho, with its rho-dependent local time. For a declared longer time or smaller rho, the transfer is not claimed. Both opposite characters are included; the fixed reference factors can be absorbed into the constant. This is a compatibility of auxiliary spaces, not selection of a physical regularity class.

At slow time tau=epsilon t, take smooth U(tau) in ker L on the resonant frequencies and V_off from(6). The projection O of the order-epsilon² residual of epsilon U+epsilon² V_off vanishes, since A_t partial_tau U retains resonant frequency support. The remaining off-shell residual is

    epsilon³ O[A_t partial_tau V_off + H(U,V_off)+H(V_off,U)]
      + epsilon⁴ O H(V_off,V_off).                      (8)

The displayed terms are bounded in X_s for C1 slow histories in X_(s+39), using the derivative of(6); additional regularity gives a classical field residual. Equation(8) does **not** cancel the nonresonant polarizations at resonant frequencies. The projected amplitude equation and its complementary correction must still be combined, with stability/error estimates, to establish a full approximation theorem.

## 4. Admission and interpretation limits

The actual conjugate pair u_p,conjugate(u_p) gives **nonzero** B(u_p,conjugate(u_p)) at zero frequency. Its forced response is exactly minus that force divided by12. Thus a forced off-shell correction exists even where the strict homogeneous all19 CW support condition does not admit a free mode. This agrees with the already-owned strict nonlinear support failure; it is not a new physical kill. A nonlinear admitted graph may include forced coefficients, but no such global domain is selected here.

The result removes one specific analytic uncertainty: on this integer two-phase lattice, off-shell quadratic inversion can be bounded with finite loss despite nonnormality. It does not control arbitrary continuous momenta approaching a shell, variable coefficients, higher interactions, resonant complementary polarizations, long-time errors, a physical current or a quantum gap. The continuous packet-response estimate addresses a different topology and remains separate. No preserved positive energy follows from an invertible algebraic operator.

## Verification, robustness and postflight

36 exact controls: symbolic Bezout identity, weighted numerator degree, denominator formula, native annihilator divisibility and response, nilpotent calibration, zero-frequency force, conjugation and bookkeeping. Infinite-lattice bounds and the function-space argument are written mathematics, independently reviewed; no Lean/PDE certification is claimed. Two initial probe implementation errors (parenthesis and Poly substitution type) were corrected before the passing calculation; no class or forecast was changed. These are not additional scientific attempts.

Dependencies: frozen constant coefficients, fixed kappa12, the specific owned p,m and nonnull full-symbol theorem. No large-|kappa| stationary branch, witness-neighborhood or fibre-regulator input is used. The arithmetic separation is specific to this lattice and mass; it is not a theorem for arbitrary perturbations of them. No K77 transfer is claimed. The diagnostic can detect an off-shell pole or failed native polynomial identity, but has no power to decide nonlinear stability or physical admission.

ESTABLISHED: equations(3),(5),(6), including zero frequency and the actual difference-mode control. UNDETERMINED: sharp regularity loss, resonant complementary correction plus long-time error estimate, nonlinear CW class, physical norm and quantum gap. Forecast operational outcome ESTABLISHED, Brier0.14; prospective attempt1 in this newly tracked requirement. Historical total UNDETERMINED. Counter255->256; MASS-GAP16->17 (7 remain); LB147 and other bets unchanged. Zero guessed action variants; no SOURCE, ledger, pillar, choice-budget or priority change.

`linkage`: the same native printed annihilator and vertex supply the controlled resonant flow and now the off-shell correction. No physical readout, adjoint, boundary law or record object is co-delivered. `close_match`: standard polynomial Bezout inversion and weighted convolution estimates; mathematical comparator only. Next uncovered discriminator: the resonant-frequency complementary-polarization correction together with a controlled full residual/error argument. Do not repeat denominator enumeration or treat (6) as a nonlinear solution. Ordinary priority and LC cadence remain unchanged.
