---
title: Resonant complementary correction and the full quadratic residual
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: BET-MASS-GAP
tier: T2
expected_delta: Resolve the preregistered coefficient correction or same-system metric-response
  gate without selecting missing physical structure.
actual_delta: 'ESTABLISHED: a full-carrier reduced resolvent with loss at most39 completes
  the quadratic correction on the owned two-phase lattice; the slow-time derivative
  complement is nonzero and required. Full residual is O(epsilon^3), not a solution-error
  theorem.'
class_covered: Frozen complex K95 low-Phi printed connection equation at kappa12;
  owned two-phase integer lattice, Q=+-1 shells and prior off-shell inverse; weighted
  coefficient spaces, auxiliary only.
premises:
- explorations/conditional-build/bet-mass-gap-corrector-2026-12-03.md
- explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md
- explorations/conditional-build/bet-mass-gap-resonant-feedback-2026-12-03.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
source_bridge:
  status: conditional
  reason: GU* K95 repository realization; no source-selected state, physical adjoint,
    metric response or quantum observable.
kill_condition: Failed native identities stop only this declared construction; missing
  same-system action, metric vertex or domain is UNDETERMINED.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Counters/evidence only; no scientific matrix cell, SOURCE,
  pillar, choice or priority change.
---

# Resonant complementary correction and the full quadratic residual

program_target: BET-MASS-GAP
tier: T2
expected_delta: Resolve the preregistered coefficient correction or same-system metric-response gate without selecting missing physical structure.
actual_delta: ESTABLISHED: a full-carrier reduced resolvent with loss at most39 completes the quadratic correction on the owned two-phase lattice; the slow-time derivative complement is nonzero and required. Full residual is O(epsilon^3), not a solution-error theorem.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). Coefficient constructions and action identities are not physical energy, detectors or SOURCE identifications.

```gu-typed-objects
result: Resonant complementary correction and the full quadratic residual
carrier: full T*Y tensor End_C(S128), fixed K95 low-Phi connection coefficients LAYER=ambient BRIDGE=conditional-typed-map-only CHIRALITY=N/A
pairing: auxiliary coefficient l1 norm or independent dual contraction, not a physical positive form ON=declared_coefficients
real_structure: frozen complex carrier with owned primary-minus connection reality where applicable; no physical adjoint selected
grading: perturbation and differential order, no particle grading
action_owner: source-print -- frozen printed endpoint, not the own-wedge Euler equation
target: declared coefficient map and response requirements MAP-TYPE=homomorphism
```

Basis `633f92565556709c2bf2a100fef02124404cb23a`; preregistration/forecasts published at `574b5d524` before computation. [Continuation](../../lab/process/metric-response-continuation.json), [criteria](../../lab/process/work-packets/metric-response-continuation-2026-12-04.md), [probe](../../tests/program-focus/metric_response_continuation_probe.py), [certificate](../../lab/process/metric-response-certificates.json), [review](../../lab/process/hostile-reviews/metric-response-continuation-2026-12-04.md).

`observer_readout_premise`: F/M/J are coefficient task maps, not physical detectors. `property_layer`: declared coefficient histories; physical metric transfer separately gated. This is a bounded continuation, not a reset of OA2 or blind-spot packets.

## 1. What is new

**ESTABLISHED, at the declared scope:** the quadratic correction now includes non-kernel polarizations at resonant frequencies. Combining it with the prior off-shell correction cancels the entire order-epsilon² residual. The native forward triad shows that omitting the slow-time derivative from the complementary forcing changes the answer. **UNDETERMINED:** exact nonlinear solution approximation, a preserved admitted domain, physical energy and a quantum mass gap. No bet-wide exclusion or novelty claim.

LC was due at counter271. MASS-GAP had7 runs remaining, the other bets6. This completes the specifically named next discriminator from the [off-shell owner](bet-mass-gap-corrector-2026-12-03.md); no new lattice census or stationary seed. The result uses the printed equation, not the distinct own-wedge Euler equation.

## 2. Reduced resolvent, including the nilpotent sector

Reuse the full symbol theorem and the lattice conventions:

    p=(27/2,21/2,6), m=(-9,-3,-6), k=np+lm,
    Q=n²−3nl+l², q(k)=−36Q, P_k=Phi(i k wedge), L_k=12I+P_k,
    m_Q(z)=z² product_(a in A)(z²−144 a Q),
    A={1,12,22,30,36,40,42,−1,...,−12}.

For Q=+-1 the root −12 of m_Q is simple. Define

    p_Q(z)=m_Q(z)/(z+12), Pi_Q(z)=p_Q(z)/p_Q(−12),
    G0_Q(z)=(1−Pi_Q(z))/(z+12),
    G_Q(z)=G0_Q(z)−G0_Q(−12) Pi_Q(z).                    (1)

These are polynomials. Modulo m_Q:

    Pi²=Pi, (z+12)G=1−Pi, G Pi=0.                      (2)

Thus Pi(P_k) projects onto ker L_k and G(P_k) is the inverse on its invariant complement, with zero kernel component. This is an algebraic, generally nonorthogonal projector. No positive spectral form or matrix normality is assumed. The z² part is retained: G(z)=1/12−z/144 modulo z². Both Pi and G have degree at most39. The full-carrier proof is (1)–(2) together with the owned annihilator, not the finite control alone.

With N(n,l)=1+|n|+|l| and the owned coefficient l1 norm,

    ||P_k|| <= 77280 N,
    ||G_Q(P_k)|| <= C_Q N^39,
    C_Q=sum_i |[z^i]G_Q| 77280^i < infinity.            (3)

The certificate stores both exact rational C_Q values; these deliberately coarse constants are very large. This is finite loss, not uniform unweighted conditioning or a sharp estimate. Q has only the two values in (3), so max(C_+,C_−) is fixed.

## 3. Full second-order cancellation

Let H(U,V)=Phi(U wedge V), including convolution over phase indices. Let U(tau) be the owned resonant flow, supported on Q=+-1 with L_k U_k=0. Reuse its normalized time-symbol identity and amplitude equation:

    Pi A_t Pi = −i (12 omega/q) Pi,
    U'_k = −i q/(12 omega) Pi_k H(U,U)_k.               (4)

Here tau=epsilon t, A_t=Phi(dt wedge), and omega=k_0. No resonant lattice site has omega=0. Equation (4) makes

    S_k=−A_t U'_k−H(U,U)_k,   Pi_k S_k=0.

Define V_res,k=G_Q(P_k)S_k at Q=+-1, and zero elsewhere. It is the unique solution with Pi V_res=0. Combine with the already-owned correction

    V_off=−L^−1 O H(U,U),   V=V_res+V_off,             (5)

where O removes the resonant frequencies, not polarizations. Then, at every frequency, including zero,

    L V+A_t U'+H(U,U)=0.                               (6)

The A_t U' contribution to S cannot generally be discarded: A_t need not preserve the kernel of L. The correction is not an imposed admission rule.

### Native forward control

Use the owned u_p,u_m seed polarizations and their bilinear force B(u_p,u_m), with both orders included. At k=p+m=(9/2,15/2,0), Q=−1, the resonant residue has component R_(1,4)=270. Set U'=−i q/(12 omega)R. The corrected force S has cyclic polynomial

    z²(z−12)(z²+144)(z²+4320).

It divides the full annihilator and has no −12 factor. Exact evaluation gives a nonzero V with Pi V=0 and L V=S. For example V_(1,4)=−405/4. The difference from the naive correction −G H has component −45/2 at (1,4), so the slow-time contribution is material. Full sparse values are in the certificate. These are coefficient indices, not observable components.

## 4. Convergent bounds and what the residual means

For s>=0 let ||U||_Xs=sum N^s||U_k||_1. The triangle inequality gives N(z+w)<=N(z)N(w); hence ||H(U,V)||_Xs<=2576||U||_Xs||V||_Xs. Equations (3) and the prior off-shell bound give

    ||V||_Xs <= C (||U'||_X(s+39)+||U||_X(s+39)^2),
    ||V'||_Xs <= C (||U''||_X(s+39)
                       +2||U||_X(s+39)||U'||_X(s+39)). (7)

The projections by frequency have norm1; no boundedness of the polarization projector on unweighted space is silently assumed. U' and U'' are bounded separately as part of the declared smooth slow history. The existing analytic Banach-space resonant flow supplies these on a smaller compact local time interval. Its transported exponential weight embeds into X_(s+39) when

    rho >= (s+39)log(phi) + (1/2)log((97/20)^4),

as in the off-shell owner. Finite-support initial data satisfies every fixed finite rho; the local interval depends on rho and on the data. No uniform long interval follows.

For A_epsilon=epsilon U(epsilon t)+epsilon² V(epsilon t), substitution into the frozen printed equation gives the exact residual identity

    epsilon³ [A_t V'+H(U,V)+H(V,U)]
       +epsilon⁴ H(V,V).                               (8)

Thus its X_s norm is bounded by C epsilon³ for 0<epsilon<=1 on a fixed compact slow-time interval satisfying (7). Fourier identities are first coefficient/distribution identities; smooth input supplies a classical field residual. An additional fixed amount of regularity can be required for separate principal derivatives without changing the finite-loss argument.

**UNDETERMINED:** whether an exact nonlinear solution remains close for times of order epsilon^−1. Small residual does not control error without a suitable evolution bound and common admitted domain. The ultrahyperbolic instability makes that missing estimate substantive. The strict CW support failure already owned is not repaired by (5); forced coefficients include zero/off-shell modes.

## 5. Verification, robustness and next question

26 exact controls: full polynomial identities for both Q values, zero Jordan sector, native cyclic divisibility, solvability, complementary correction and complete residual bookkeeping. Infinite-lattice convergence follows from the written bounds, subject to specialist review; no Lean/PDE certificate claimed. The producer and imported engine hashes are recorded. No new action, physical norm, cutoff, boundary law or stationary branch is used.

Depends on frozen K95, kappa12, the specific input pair and owned full-symbol theorem. No large-|kappa| assumption or compact fibre regulator enters. K77 and arbitrary continuous momenta are not covered. The probe detects a failed complement/residue identity; it cannot test physical stability, nonlinear error or a quantum gap. `close_match`: standard reduced resolvent and multiple-scale residual construction, not a new physical principle.

Forecast ESTABLISHED, E/R/U=.75/.05/.20, Brier .105. Attempt2 for mass-gap-nonlinear-bridge; earlier untracked total UNDETERMINED. Counter271→272; MASS-GAP17→18,6 remaining; LB159 unchanged. No SOURCE, scientific ledger, pillar, choice-budget or priority change. The next uncovered analytic question is a nonlinear evolution/error estimate on a justified common domain, not another resonant-denominator calculation.
