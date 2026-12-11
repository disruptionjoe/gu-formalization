---
title: Native secular drift as a formal slow mean-corrector jet
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS descriptor-to-state requirements
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test whether the secular mean drift has a native modulation-jet decomposition and whether an owned nonlinear family supports its resummation.
actual_delta: "ESTABLISHED exact formal slow-corrector plus resonant amplitude-graph decomposition. The amplitude correction vanishes in the a=-12 growing block and contributes in a=-1; both contributions reproduce the measured drift. Genuine two-phase resummation with a uniform nonlinear remainder remains UNDETERMINED."
class_covered: Frozen printed K95 kappa12 original signed p/m inputs and owned lower-order jets, cubic resonant residues and formal mean graph through epsilon4; no new phase, action, bank or physical state.
premises:
- lab/process/secular-modulation-preregistration.json
- explorations/conditional-build/full-trace-secular-2026-12-11.md
- explorations/conditional-build/mean-residual-2026-12-09.md
- explorations/conditional-build/mean-source-2026-12-08.md
- explorations/conditional-build/john-nonlinear-family-2026-12-03.md
source_bridge:
  status: conditional
  reason: Formal printed-equation jets and a leading amplitude flow are not a common nonlinear two-phase solution, physical preparation or action-owned current/domain.
kill_condition: A failed residue or mean-slope identity refutes this fixed jet decomposition; the exact single-phase family is not silently substituted for a two-phase family.
---

# Is the drift motion of a corrected profile?

program_target: LB-CLASS

tier: T2

expected_delta: an exact native modulation check rather than a guessed stabilizing frequency shift.

actual_delta: the jet decomposition matches, but does not supply a nonlinear family or uniform approximation.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Basis `9ac60292735cf3f3888150124e9f1b3661f11b73`; preregistration `32c90d603` published before computation. Regular326; LC next327. The [geometry-versus-physics](../../GEOMETER-VS-PHYSICS-OBJECTS.md) distinctions remain: printed coefficients, leading amplitude flow, exact profile family, actual PDE history and physical observer are different objects.

```gu-typed-objects
result: formal native resonant/mean-corrector decomposition of secular drift
carrier: original signed p/m Fourier coefficients and mean of frozen K95 printed E229376 LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: exact coefficient identities; no physical norm or energy ON=coefficient_jets
real_structure: opposite Fourier labels conjugate; mean output real
grading: fast Fourier label, slow-time jet and epsilon order; not particle grading
action_owner: source-print -- fixed low-Phi equation, not an own-wedge action solution
target: cubic resonant residue to mean graph tangent MAP-TYPE=homomorphism
```

## 1. What the previous theorem does and does not close

[Full-trace-secular](full-trace-secular-2026-12-11.md) proves that, with the lower-order history fixed, every consistent cubic preparation leaves the same nonzero secular quartic mean slope. It does not prove nonlinear unboundedness. A formal coefficient proportional to t can arise by Taylor expanding a bounded function of epsilon t. This run asks whether that possibility has an exact native jet interpretation, without adopting it as a state law.

The [mean-residual owner](mean-residual-2026-12-09.md) supplies the complete residual of epsilon U(tau)+epsilon²V(tau), tau=epsilon t, with all needed native lower terms. At the initial amplitude point its cubic mean residual is zero and its slow derivative is R31. The [mean-source owner](mean-source-2026-12-08.md) supplies a leading weighted quadratic amplitude flow and local source bounds, but explicitly leaves complementary growing sectors and nonlinear PDE transfer open. These are the reused objects.

## 2. Cubic resonance determines a jet, not a chosen frequency

For a signed input k, write the error equation

    T e3,k' + A_k e3,k = -exp(i omega_k t) f_k,
    A_k=12I+S_k.

The full inverse R_k(z)=(A_k+zT)^(-1) has a simple pole at z=i omega_k. At the original pair, q=36 and the resonant block is a=1. If Pi_res,k is the full-symbol projector onto ker(A_k+i omega_k T), then

    Res R_k = 3/(i omega_k) Pi_res,k,
    a_k = -Res R_k f_k = (3i/omega_k)Pi_res,k f_k.     (1)

Thus the resonantly forced particular history contains t exp(i omega_k t)a_k. The native engine checks

    (A_k+i omega_k T)a_k=0,
    Pi_res,k(T a_k+f_k)=0,
    Pi_res,k T Pi_res,k f_k=(i omega_k/3)Pi_res,k f_k.

No adjustable phase rate is inserted. Interpreted as a formal amplitude correction, epsilon³t a corresponds to a change of the leading U at rate epsilon²a in physical time, or an order-epsilon correction to its leading slow-time equation. This is the initial cubic modulation jet, not an integrated corrected flow on the infinite lattice.

Results:

- p: a_p=(-1224932186 i/374139)U_p, a phase-only correction at this point.
- m: a_m is **not** a complex scalar multiple of U_m. The certificate records an exact nonparallel component witness; it changes polarization.

Consequently a scalar frequency shift for both inputs would omit native information.

## 3. The complete mean-slope identity

Let B be the owned symmetric quadratic vertex and include the conjugate opposite labels. Define

    Bmean(U,a)=sum_(positive k) [B(conj U_k,a_k)+B(U_k,conj a_k)].

The resonant part of the cubic correction contributes this coefficient to the linear-in-time quartic source. The nonresonant cubic components are bounded oscillations by the previous full-resolvent theorem. Therefore

    source_slope = mathcalG[R31+Bmean(U,a)].           (2)

The probe independently computes the full resonant residues and vertex, then checks every stored growing mean-source coordinate against the previous exact slope certificate. **Equality holds.** More specifically,

    mathcalG_(-12) Bmean(U,a)=0

in the a=-12 block. In a=-1 it contributes -1863240/4619 at(16,32) and(16,33), and the opposite sign at(32,16) and(32,17). All other growing blocks vanish for this amplitude contribution. The raw m contribution is nonzero in nine coefficient coordinates, so this is a projection statement, not a zero interaction. The p phase correction contributes zero raw mean change. At the named output(-12,2,3):

| Contribution | Exact source slope |
|---|---:|
| Slow residual derivative mathcalG R31 | 1805120/403 |
| Resonant amplitude change mathcalG Bmean(U,a) | 0 |
| Total | 1805120/403 |
| Corresponding particular response slope | -451280/1209 |

For output(-1,16,32), the slow and amplitude contributions are respectively -194648832/4619 and -1863240/4619, summing to -196512072/4619. The native cubic amplitude correction therefore does not cancel the growing mean drift. It identifies its origin more precisely.

## 4. Formal graph interpretation: exactly what is matched

The quadratic mean graph is V0(U)=-Q0(U)/12. Its derivative under the amplitude jet a is

    D V0(U)[a]=-Bmean(U,a)/12.                         (3)

Define the **formal** cubic mean-corrector jet by balancing the zero-fast-frequency cubic residual:

    W0=-R3,mean/12,  W0'(0)=-R31/12.                 (4)

At this formal order the fast mean derivative of W0 vanishes; its slow derivative enters the following order and must be retained there. Formula(4) is an algebraic coefficient balance, not a proof of a globally defined nonlinear graph or a selected mean initial trace.

The response slope found earlier is exactly

    mathcalG[W0'(0)+D V0(U)[a]].                       (5)

In a=-12 the second term vanishes, so that block is entirely mathcalG_(-12) W0'(0); in a=-1 both terms contribute. Formally expanding epsilon³W0(epsilon t) produces epsilon4 t W0'(0); the same term looks secular at fixed physical coordinates and like motion of a slow corrected profile in the formal multiple-scale description. Equality of these jets is ESTABLISHED. Their realization by a genuine nonlinear solution is not established.

This does not contradict the fixed-lower-order theorem. Absorbing a secular term into an evolving approximation reorganizes the perturbation expansion; it is not a new cubic initial trace that cancels that term in the old expansion. No bounded preparation or physical rule is adopted.

## 5. Family and remainder custody

The owned [exact eight-dimensional periodic John family](john-nonlinear-family-2026-12-03.md) allows arbitrary profiles of one phase. The present leading history has two independent phase covectors:

    p=(27/2,21/2,6), m=(-9,-3,-6) in components(0,4,5).

Their first two component columns have determinant54. Their rank is2, and invertible frame changes preserve that rank. A single-phase profile has Fourier support on a rank-one line. Thus direct containment of this two-input leading history in that owned single-phase family is RULED OUT. This does not exclude another genuine two-phase family; it says the existing theorem cannot be imported for free.

The leading resonant lattice has a local Banach-flow bound and the mean-source map has local derivative bounds. They do not provide the common nonlinear two-phase graph with a residual and propagator estimate controlling complementary growing mean modes on a nonzero slow-time interval. That is the missing object for uniform resummation here.

Acceptance for a future uniform statement requires those bounds in the **same declared domain**, with constants independent of epsilon on a specified interval 0<=epsilon t<=T. Small fixed-time residuals alone are insufficient: propagation through an uncontrolled growing mean sector can amplify an error over t proportional to epsilon^(-1). The present probe supplies neither a global graph nor that estimate. No norm, future rule or domain is selected to make it hold.

| Question | Outcome |
|---|---|
| Exact resonant cubic jet and its mean contribution | ESTABLISHED in the fixed native coefficient class. |
| Equality of slow-corrector plus amplitude tangent with measured secular slope | ESTABLISHED at the stated jet order. |
| Resonant amplitude correction removes the growing mean slope | RULED OUT at this jet: the a=-12 drift remains and the a=-1 contribution is nonzero, not a cancellation. |
| Existing single-phase exact family contains this two-phase leading history | RULED OUT as direct containment only. |
| Genuine two-phase family, uniform nonlinear resummation, stabilization | UNDETERMINED. |
| Physical state, current, positive energy or SOURCE claim | UNDETERMINED; no bridge added. |

## 6. Verification and next discriminator

The exact probe and certificate are [here](../../tests/program-focus/secular_modulation_probe.py) and [here](../../lab/process/secular-modulation-certificates.json). They retain the full Clifford vertex,39-degree resonant projector, forced source and mean projections. This is not a fitted normal-form coefficient. One internal T2 specialist accepted the residue normalization, order counting, graph interpretation and uniform-remainder limit before acceptance.

The useful next discriminator is whether the formal cubic mean graph can be made into an invariant graph along the **owned full-polarization amplitude flow**, with its defect and derivative bounds controlled in the same space. The growing mean equations must be included in that invariance test, with any preparation condition explicitly typed. A repeated scalar frequency shift or another initial-trace bank would not address this requirement. Cadence is unchanged: the next slot327 is LC.

Verification correction before acceptance: an early summary generalized the zero amplitude contribution at a=-12 to all growing blocks. An explicit all-block assertion failed, revealing the nonzero a=-1 contribution recorded above. The corrected certificate stores those coordinates. The original preregistered decomposition test and its all-coordinate match are unchanged; no forecast was scored on the provisional wording.

## Acceptance and accounting

55 exact assertions pass on generation and replay. [Internal T2 review](../../lab/process/hostile-reviews/secular-modulation-2026-12-11.md) accepts the coefficient decomposition and its limits; no Lean or external certification is claimed. Forecast ESTABLISHED, Brier0.14, first registered native modulation-jet decomposition attempt. Regular326->327; LB200->201; LC next327; all bets and packet caps unchanged. No SOURCE, ledger, action-class, grade, priority or physical-choice change.

Native focus, delta, kill-target, frontmatter, routing, path-hygiene, roadmap-link and whitespace checks pass. The same four inherited typed-carrier defects remain, with no new defect. Protected science, prior forecasts/reuse, bet/packet budgets, local links and the exact13-file footprint were checked against the basis.
