---
title: Actual resonant mean feedback survives quadratic preparation in the growing temporal sector
status: exploration
doc_type: structural-result
created: '2026-12-09'
program_target: BET-MASS-GAP
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test the actual nonlinear mean-source jets against growing temporal sectors and bound the response after owned quadratic-order preparation.
actual_delta: ESTABLISHED growing projection of actual mean and second source jet, with controlled response after quadratic preparation. Full nonlinear PDE remains UNDETERMINED.
class_covered: Frozen complex K95 printed connection at kappa12, zero output spatial frequency, prescribed forcing from the complete owned leading resonant amplitude flow at the fixed two-mode initial datum. Auxiliary coefficient l1 and transported sequence norm only. Zero and owned quadratic mean initial traces; no physical preparation adopted.
premises:
- lab/process/mean-preparation-preregistration.json
- explorations/conditional-build/mean-source-2026-12-08.md
- explorations/conditional-build/bet-mass-gap-corrector-2026-12-03.md
- explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md
source_bridge:
  status: conditional
  reason: Frozen printed K95 and leading resonant approximation are repository constructions. No common physical state/current, backreacted solution or quantum mass observable is established.
kill_condition: Only the stated mean-sector preparation diagnostic; no bet-wide, SOURCE or full nonlinear instability verdict. A missing exact projection or response remainder would be UNDETERMINED.
---

# Quadratic preparation removes one growth term, not the next

program_target: BET-MASS-GAP
tier: T1
expected_delta: Actual mean-source preparation discriminator beyond the nilpotent receiver bound.
actual_delta: Exact growing projections and controlled response; full nonlinear fate UNDETERMINED.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Coefficient norms are not physical energy, coefficient task maps are not detectors, and a homogeneous growing classical response is not a quantum mass gap.

```gu-typed-objects
result: exact growing mean-source projection and preparation sensitivity
carrier: full complex printed E229376 at zero spatial frequency, forced by complete leading resonant lattice flow LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: auxiliary coefficient l1 and owned transported weighted Wiener norm; not energy ON=mean_coefficients
real_structure: opposite phase coefficients conjugated; no physical adjoint selected
grading: slow-time jets, perturbation order and temporal eigensectors; not particle sectors
action_owner: source-print -- frozen low-Phi equation at kappa12, not own-wedge or completed fermion operator
target: native spectral projection followed by prescribed linear mean response MAP-TYPE=homomorphism
```

## 1. Frozen question and reuse

[Preregistration](../../lab/process/mean-preparation-preregistration.json), published `72a9d6b02` before computation, fixes the original p/m input pair, the complete leading amplitude flow, all growing temporal projectors, and two diagnostic initial traces. E/R/U=.75/.10/.15 targets this **prescribed-source preparation** question, not GU or full PDE stability. Counter315 is LC; MASS-GAP and2PLUS1 each have3 runs left, COSMOLOGY2. The executable mean-source question wins the tie against a record-current continuation needing a new common physical map. No new action or packet wave.

The [corrector](bet-mass-gap-corrector-2026-12-03.md) already gives the zero-character quadratic term -Q0/12. The [mean-source result](mean-source-2026-12-08.md) controls the generalized-zero/nilpotent temporal response and computes the actual second slow-time jet. The [forced-lattice estimate](bet-mass-gap-forced-lattice-2026-12-08.md) controls prescribed forcing but does not close nonlinear errors. This run studies the complementary **growing temporal sectors**, not another root census or the arbitrary-source derivative counterexample.

No novelty is claimed for spectral projectors, variation of constants or exponential-dichotomy preparation. The new content is the exact native source projection and its consequence for the owned quadratic correction.

## 2. Exact growing projection of the actual source

Set T=P(dt), with the owned full-carrier annihilator

    T^2 product_(a in A)(T^2+4a I)=0,
    A={1,12,22,30,36,40,42,-1,...,-12}.

For each a, the squared-sector projector is

    Pi_a = T^2/(-4a) product_(b!=a)(T^2+4b I)/(4(b-a)).

For a<0 let r_a=2sqrt(-a), lambda_a=12/r_a=6/sqrt(-a), and

    G_a=(Pi_a - T Pi_a/r_a)/2.

Then T G_a=-r_a G_a, so the homogeneous equation(12+T Dt)u=0 has rate +lambda_a on imG_a. These are algebraic projectors, not positive orthogonal projectors. All19 squared sectors and all12 growing signs are checked on both native source vectors; scalar CRT checks independently certify the polynomial evaluations. The full carrier annihilator is reused from its owner.

Let a(tau) be the complete owned resonant flow at the original p,m initial data, and Q(tau)=Q0(a(tau)) its spatial mean quadratic source. The source owner establishes Q'(0)=0 and supplies Q''(0), including the nonparallel return polarization and the newly generated resonant mode. The probe freshly replays those exact native jet calculations before applying G_a.

| Source jet | Nonzero growing projection | All other growing projections |
|---|---|---|
| Q(0) | a=-12, lambda=sqrt(3) | Zero |
| Q'(0) | Zero | Zero |
| Q''(0) | a=-12, lambda=sqrt(3) | Zero |

Define O=sum_(j=1)^13 theta^j gamma_j and V=sum_(j=1)^13 theta^j gamma_(0j). Here gamma_(0j) means ordered gamma0 gammaj. Exact sparse coefficients give

    q0 := G_-12 Q(0) = -35424/13 O +5904sqrt(3)/13 V,
    q2 := G_-12 Q''(0) = 337920/13 O -56320sqrt(3)/13 V.       (1)

Both are nonzero. The known native identities TO=2V and TV=24O independently give Tq_j=-4sqrt(3)q_j. This is the printed time-symbol trace pair; it is not an identified physical clock or metric fluctuation. All other growing branches may be reached by higher source jets; this computation does not prove their permanent decoupling.

## 3. The prepared forced problem and a controlled remainder

For the rest of the note G=G_-12, lambda=sqrt(3), q(tau)=GQ(tau). The sign convention is the native quadratic source moved to the right:

    (12+T Dt)u=-epsilon^2 Q(epsilon t).

Projecting gives the exact **prescribed-source** ODE

    u_g'=lambda u_g +lambda epsilon^2 q(epsilon t)/12.       (2)

The input q is from the actual complete leading amplitude flow, not a fitted scalar envelope. Equation(2) nevertheless omits the feedback of this mean response and higher correctors into that flow. It is not the full nonlinear mean equation.

### Main control: the owned quadratic preparation

Set u_g(0)=-epsilon^2 q0/12, exactly the projected existing quadratic corrector. Let

    w(t)=u_g(t)+epsilon^2 q(epsilon t)/12.

Integration by parts gives

    w(t)=epsilon^3/12 integral_0^t exp(lambda(t-s)) q'(epsilon s) ds.   (3)

A constant source would give w=0 identically: prepared constant-source growth is canceled. But q'(0)=0 and q''(0)=q2!=0 for the actual flow. If sup||q'''||<=B3 on 0<=tau<=tau*, Taylor's theorem gives

    w(t)=epsilon^4 q2/(12lambda^2) [exp(lambda t)-1-lambda t]+R(t),
    ||R(t)||_1 <= epsilon^5 B3 exp(lambda t)/(12lambda^3),            (4)

for epsilon t<=tau*. The bound uses integral_0^infinity exp(-lambda s)s^2 ds=2/lambda^3. No numerical residual or fixed-time Taylor series is substituted for a time-uniform estimate.

### The remainder bound comes from owned objects

Use precisely the mean-source space rho*=log(R0)/2, its mean bilinear norm K=2Phi0 R0, and amplitude quadratic bound C=C_rho. The owner supplies ||a||<=2M on |tau|<=tau*=1/(8CM), M=||a(0)||>0. The real quadratic map F has a symmetric bilinear representation with norm at most C_F=2C by polarization; this conservative constant avoids assuming a sharper bilinear normalization. Thus, with A=2M,

    ||a'||<=C_F A^2,
    ||a''||<=2 C_F^2 A^3,
    ||a'''||<=6 C_F^3 A^4,
    ||q'''||<=24 ||G|| K C_F^3 A^5 =: B3.                       (5)

All constants are finite and independent of epsilon. For a completely explicit operator majorant, use ||T||<=Phi0=2576 and

    ||G_a|| <= (1+Phi0/r_a)/2 * Phi0^2/(4|a|)
                * product_(b!=a)(Phi0^2+4|b|)/(4|b-a|).

These constants are conservative analytical bounds, not usable physical timescale calibrations. The quadratic Banach vector field is smooth on the owned local ball; no global continuation or infinite-future integral is assumed.

For any fixed c>0 set t_epsilon=(c/lambda)log(1/epsilon), 0<epsilon<1. For sufficiently small epsilon, epsilon t_epsilon<tau*. Equations(4)-(5) prove

    w(t_epsilon)/epsilon^(4-c) -> q2/(12lambda^2) !=0.             (6)

These are crossings for this projected response, not the earliest breakdown times for the whole mean. The error relative to the instantaneous quadratic mean corrector reaches its own epsilon^2 order at c=2, the leading epsilon order at c=3, and order1 at c=4 **in this prescribed-source problem**. The last two scales do not license extrapolation of the full nonlinear approximation. They show precisely why a residual estimate plus finite-order preparation is insufficient evidence for slow-time approximation.

### Secondary control: zero initial mean

Zero u_g(0) differs from the owned preparation by epsilon^2 q0/12. Its exact solution is

    u_g,zero(t)=u_g,prepared(t)+epsilon^2 exp(lambda t)q0/12.

It has the earlier epsilon^2 exponential mismatch. Testing only that mismatch would understate the value of the owned corrector and would miss the genuinely changing-source term(4).

## 4. What a bounded preparation would have to specify

Fix any T_s in(0,tau*] and H=T_s/epsilon. Solving(2) backward from its terminal value gives

    u_g(0)=exp(-lambda H)u_g(H)
      -lambda epsilon^2/12 integral_0^H exp(-lambda s)q(epsilon s) ds. (7)

This is an identity, not an adopted terminal rule. A specified terminal state picks one initial trace; a bound on the terminal state leaves a small ball of initial traces. Two solutions with the same prescribed source differ by

    delta u_g(H)=exp(lambda H) delta u_g(0).                       (8)

Consequently, keeping their final difference at most C epsilon^p requires their initial difference at most C epsilon^p exp(-lambda T_s/epsilon). This is exponential sensitivity in this auxiliary coefficient norm, not a probability or a physical precision claim.

The source integral in(7), expanded using q'(0)=0, begins

    -epsilon^2 q0/12 -epsilon^4 q2/(12lambda^2) +O(epsilon^5),       (9)

up to exponentially small finite-horizon tails. The existing quadratic trace supplies the first term, not the nonzero second term. This does not prove that every finite-order correction fails: higher native terms, exact invariant graphs, cancellations or a different coupled realization remain untested. A rule correlating the preparation with the full future source would have to be justified separately; deterministic prediction from a fixed initial amplitude is not by itself acausality.

## 5. Results and limits

| Question | Three-state outcome |
|---|---|
| Does the actual initial mean reach a growing temporal sector? | ESTABLISHED, a=-12, rate sqrt(3) |
| Does the actual second source jet also reach it? | ESTABLISHED, exact vector(1) |
| Does the owned quadratic preparation eliminate all growth in the prescribed mean problem? | RULED OUT in this declared class by(4)-(6) |
| Is there a controlled remainder on logarithmic time? | ESTABLISHED using the complete local amplitude flow |
| Does this prove the full nonlinear PDE grows, or exclude saturation/stabilization? | UNDETERMINED; omitted source and backreaction terms can change the coefficient |
| Physical energy, state preparation, observable or quantum mass gap | UNDETERMINED; not supplied by this computation |

The precise next discriminator is the **projected omitted mean forcing** from the owned higher correctors: does it cancel, reinforce or alter the epsilon^4 growing-source coefficient when all terms of the same order are retained? A bound or exact cancellation on that same-system projection matters more than another free-root census or a sharper arbitrary-source residue exponent. No stationary seed or new input pair is selected. No LC result enters the scientific matrix/ledger without a separate B rederivation.

Plain English: the quadratic correction does real work—it removes growth caused by a constant mean source and a mismatched initial state. But the owned amplitude evolution changes that source, and its first nonzero change feeds the same growing sector. We can bound the resulting response without claiming to have solved the full nonlinear theory. Keeping this response controlled over a long interval requires more preparation information than the quadratic correction contains. The next useful test is whether omitted feedback supplies the needed cancellation, not whether the free operator has growing eigenvalues again.

## Verification and accounting

[Exact probe](../../tests/program-focus/mean_preparation_probe.py), [certificate](../../lab/process/mean-preparation-certificates.json), [limited Lean](../../Lean/GUFormalization/MeanPreparation.lean), [internal review](../../lab/process/hostile-reviews/mean-preparation-2026-12-09.md). Fresh native source-jet replay and full19-sector projector checks pass; the native full-symbol theorem is reused. Independent rational CRT and scalar exact-forcing controls accompany the written Banach-flow bound. Five limited Lean cores certify scalar/rational algebra and sensitivity implications; no full Banach-flow or GU PDE formalization is claimed.

Forecast ESTABLISHED scores .095, first registered actual growing-mean preparation attempt; no historical count imputed. Counter315→316; MASS21→22/24, streak0. LB and other bets unchanged. No scientific matrix/ledger absorption, SOURCE verdict, pillar, physical-choice, D/E budget or priority change. Next regular dispatch follows existing run_selection.
