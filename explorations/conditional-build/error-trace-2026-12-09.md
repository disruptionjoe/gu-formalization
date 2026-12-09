---
title: The cubic correction needs a nonzero descriptor-compatible initial trace
status: exploration
doc_type: structural-result
created: '2026-12-09'
program_target: LB-CLASS descriptor-to-state requirements
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide zero full cubic-error trace compatibility before computing the same-order mean return.
actual_delta: RULED OUT zero full cubic-error trace at the original minus input and exact two-term initialization at nonzero epsilon. Compatible propagated preparation and actual nonlinear mean return remain UNDETERMINED.
class_covered: Constant finite complex descriptors with a range annihilator, illustrated on the frozen K95 kappa12 printed equation and the owned original p/m two-term resonant approximation. No alternative trace, physical state or action is chosen.
premises:
- lab/process/error-trace-preregistration.json
- explorations/conditional-build/mean-residual-2026-12-09.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
- explorations/conditional-build/bet-mass-gap-resonant-complement-2026-12-04.md
source_bridge:
  status: conditional
  reason: The selected printed coefficient equation and auxiliary prepared approximation are not the source-selected physical action, state or boundary realization.
kill_condition: Only zero full correction trace for this approximation; no exclusion of prepared solutions, physical states, SOURCE or action class C.
---

# Error feedback cannot start from an inconsistent trace

program_target: LB-CLASS
tier: T2
expected_delta: Test descriptor compatibility before a frozen zero-initial-error calculation is transferred to the full operator.
actual_delta: Nonzero exact obstruction at the minus-input pair; no alternative trace selected.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). General descriptor algebra is standard and proved below, with a native illustration. No physical energy, detector, state rule or quantum mass-gap claim.

```gu-typed-objects
result: necessary descriptor initial-trace law and native cubic obstruction
carrier: complex E229376 adjoint-valued one-forms in held K95; original signed p/m Fourier labels LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: none needed for the range test; auxiliary coefficient arithmetic only ON=initial_trace
real_structure: paired opposite Fourier labels by coefficient conjugation; physical star not supplied
grading: Fourier label, Clifford grade and epsilon order, not particle grading
action_owner: source-print -- selected frozen low-Phi equation, not own-wedge Euler equation
target: range annihilator applied to full initial descriptor equation MAP-TYPE=homomorphism
```

## 1. Fixed question

[Preregistration](../../lab/process/error-trace-preregistration.json), published `db38044b9` before computing, fixes the zero **full** cubic-error trace as the first test. E/R/U=.30/.50/.20. Failure stops its feedback calculation; no trace is fitted afterwards. Counter317 is regular LB-CLASS. D3 remains gated, E is exhausted, and LC remains due319. No bet wave is consumed.

The [complete residual](mean-residual-2026-12-09.md) has a nonzero rate6 weighted growing moment, but explicitly leaves the order-epsilon4 return from an order-epsilon3 error open. Its projected mean ODE has invertible time coefficient; the full printed descriptor does not. This distinction is the current discriminator. The [symbol owner](printed-equation-jets-and-symbol-2026-11-27.md) already supplies the rank and length-two nilpotent sector. It does not determine the present source projection, so the answer was not fixed by that owner alone.

## 2. Class-level trace condition

Consider a constant finite-dimensional descriptor

    T e'(t) + A e(t) = -f(t).                              (1)

Let L be any linear range annihilator, LT=0. A C1 solution with initial trace h necessarily satisfies

    L(Ah+f(0))=0.                                         (2)

In particular, h=0 requires Lf(0)=0. This is necessary, not generally sufficient for a solution: derivatives of the algebraic constraints may add obligations. With A invertible, the set of traces admitting a first jet v at t=0 is exactly

    H_first = {h: Ah+f(0) in im T}
            = -A^-1 f(0) + A^-1 im T.                    (3)

Thus H_first is nonempty, affine dimension rank T and codimension dim coker T. Formula(3) describes all first-jet candidates. It selects none and is not a full consistent-initial-data or physical-state theorem.

A useful finite countercontrol is N=[[0,1],[0,0]], A=12I and f=(0,1). The forced equation has the constant solution e=-f/12, but no C1 solution with e(0)=0, since Nf≠0. Solvability of a forced descriptor does not grant freely chosen full initial data.

For the native temporal symbol T=P(dt), its owned minimal-polynomial relation gives the generalized-zero projector

    Z = product_(a in S) (T^2+4a I)/(4a),
    S={1,12,22,30,36,40,42,-1,...,-12}.

Here T²Z=0, Z commutes with T, and L=TZ obeys LT=0. L detects some, not every, component of coker T. A nonzero Lf proves incompatibility; zero Lf does not establish full compatibility. These identities hold on the full complex carrier by the owned exterior decomposition, not a sampled rank calculation. Native controls below independently verify their application to every new source used here.

## 3. Native source, without dropping lower terms

Reuse the same p=(27/2,21/2,6), m=(-9,-3,-6) on legs0,4,5, leading flow U and complete complementary V from the residual owner:

    A_app=epsilon U(epsilon t)+epsilon² V(epsilon t),
    Res(A_app)=epsilon³ R3+epsilon⁴ R4,
    R3=T V'+B(U,V), R4=H(V,V),
    H(X,Y)=Phi(X wedge Y), B(X,Y)=H(X,Y)+H(Y,X).

Temporal Fourier factors equal1 at t=0; the spatial Fourier labels remain distinct (the spatial input determinant is -45). Thus the cubic equation at label k has

    T e3,k'(0)+(12+P(i k_spatial)) h_k = -R3,k(0).           (4)

The probe reconstructs U from the original native seeds, reads the previously certified V and required Vprime, authenticates their dependency hashes, and computes the complete cross-convolutions. In applying L, the term T V' vanishes by LT=0; it is included and checked, not discarded as a lower-order approximation.

| Input label | L R3,k(0) | Meaning |
|---|---|---|
| p | 0 | This annihilator gives no exclusion; full compatibility not established |
| -p | 0 | Same limitation |
| m | theta0 [128364 i gamma1 - (4461476460/4619) gamma01] | Nonzero: h_m=0 impossible |
| -m | theta0 [-128364 i gamma1 - (4461476460/4619) gamma01] | Coefficient-conjugate nonzero obstruction |

The common convention gamma01=gamma0 gamma1 is the ordered blade3; theta0 is form mask1. The two displayed components are linearly independent blades. These are coefficient constraints, not physical current measurements.

The required initial correction therefore obeys at least

    TZ (12+P(i m_spatial)) h_m
      = -theta0 [128364 i gamma1-(4461476460/4619) gamma01], (5)

with the conjugate equation at -m. No homogeneous or inhomogeneous solution of(5) is adopted. A choice also has to pass the other cokernel equations, their time preservation and the declared boundary/preparation law.

## 4. This is an exact trace failure, not just a formal-order warning

At initial slow time, U has odd index parity n+l and V has even parity. Consequently H(V,V) has even parity and cannot reach the original m or -m labels. The exact linear initial constraint vanishes since the input plane waves solve the native linear equation and LT=0; the quadratic term has no original odd-label output. Thus at m the full nonlinear initial constraint for A_app is exactly

    L[12 A_app+P_sp A_app+H(A_app,A_app)]_m
       = epsilon³ L R3,m(0).                              (6)

For every nonzero epsilon, this is nonzero. No C1 solution of the frozen printed nonlinear equation can start with the **entire** trace A(0)=A_app(0). Equivalently, an identically zero full initial error is impossible in this fixed class. This excludes that initialization only. It does not exclude a nearby consistent initial trace, a formal higher corrector, a prepared solution or the native equation itself.

The preparation difference matters at exactly the next requested order: a nonzero cubic trace h changes the subsequent e3, and B(epsilon U,epsilon³ e3) returns to the mean at epsilon4. The previous rate6 calculation concerns the frozen projected response and remains correct at that scope. It cannot be interpreted as the full nonlinear error for an initial trace which violates(6).

## 5. Size and limits of the first-jet requirement

For the original input labels the spatial squared lengths are585/4 and45. The owned polynomial annihilating P(i k_spatial) is

    M(x)=x² product_(a in S)(x²+4a |k_spatial|²).

M(-12)≠0 in both cases, checked exactly. Therefore A_k=12+P(i k_spatial) is invertible. Applying(3) with the owned complex rank122864 and carrier dimension229376 gives, **per complex Fourier label**,

    first-jet-compatible affine dimension122864,
    codimension106512.

These are not physical degrees of freedom, a minimum choice budget, a complete consistent-trace count, or a real u(H) rank. Reality pairing relates opposite labels; it does not remove the nonzero witnesses. Further preservation equations can reduce the affine first-jet family. The rank data are reused from the exact exterior decomposition; no new dense rank claim is made.

This completes the declared compatibility branch. The remaining needed object is a **preserved, descriptor-compatible cubic initial trace on the same boundary/preparation realization**. The printed descriptor supplies the equations for its further constraint reduction; that calculation is owned but uncomputed, not a claim that mathematics must wait for an external input. Selection of a physical boundary/preparation law remains a separate unresolved bridge. Declaring zero error supplies neither. No new trace is chosen, no Laplace response to an inconsistent smooth initial problem is computed, and no distributional impulse is substituted for a C1 history.

## 6. Three-state result and next decision

| Question | Outcome |
|---|---|
| General range-annihilator and affine first-jet theorem | ESTABLISHED in the finite descriptor class |
| Zero full cubic-error trace for the original minus-input pair | RULED OUT by the exact native witness |
| Entire two-term initial trace for nonzero epsilon, on a C1 solution | RULED OUT in the frozen printed class |
| Nearby prepared solutions or higher-corrector traces | UNDETERMINED; first-jet family does not prove propagation |
| Same-order nonlinear return, full instability or saturation | UNDETERMINED; compatible preparation and error realization still needed |

Linkage: this is a preparation/domain requirement for the residual-to-state transfer. It neither supplies nor closes physical positivity, adjoint/current or boundary requirements(i)–(iii). The action owner, carrier and variational altitude remain those of the conditional printed coefficient equation. No scientific ledger row, SOURCE claim, class C, pillar, physical choice or priority changes.

Plain English: before asking whether the error cancels the growing residual, we checked whether that error can start at zero. It cannot: the full operator imposes an algebraic condition that the existing two-term initial trace misses at cubic order. The forced equation may still have solutions with corrected initial data. That correction is not optional for the next calculation, and it can change the mean response at the same order as the previously found growth. The next useful mathematical test is to derive the full constraint-preserving trace family and determine how its free data affect the mean return. Selecting a physical preparation from that family is a separate question.

## Verification and accounting

[Probe](../../tests/program-focus/error_trace_probe.py), [certificate](../../lab/process/error-trace-certificates.json), [limited Lean](../../Lean/GUFormalization/ErrorTrace.lean), [internal T2 review](../../lab/process/hostile-reviews/error-trace-2026-12-09.md). Native generation and replay pass47 checks, including dependency authentication, all four source projectors, conjugation, range-source controls, exact witnesses, Fourier parity, initial linear constraints, lower invertibility and inherited dimension arithmetic. Four Lean cores certify linear-map range necessity, obstruction, affine first-jet equivalence and scalar nonzero control. The full native exterior symbol theorem and C1 analytic transfer are written/reused, not newly Lean-certified.

One specialist accepted the exact scope; the wording now distinguishes temporal phases from spatial Fourier labels. Forecast RULED OUT scores .38, first registered zero-full-trace compatibility attempt for this ansatz. Counter317→318 and LB193→194; all bets, D/E caps, scientific matrix cells, SOURCE, grades, priorities and choices unchanged. The declared conditional feedback branch stops on this trace failure; no new initialization is substituted. Normal dispatch continues, with LC due319.
