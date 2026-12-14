---
title: Whole-space polynomial moment rows do not see frozen growing packets
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T1
expected_delta: Test the unbounded whole-fibre moment-readout exception to the previous finite-feedback theorem
actual_delta: RULED OUT suppression of frozen growing packets by polynomial whole-space moment rows; exact zero-base-response solutions established in the declared linear class; native finite-regulator transfer UNDETERMINED
class_covered: Constant-coefficient frozen own-wedge connection evolution on normal R10 at fixed base Fourier zero, polynomial reconstruction, and homogeneous base equations coupled through finite polynomial whole-space moments
premises:
- explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/wedge-finite-feedback-2026-12-13.md
source_bridge:
  status: conditional
  reason: This whole-space frozen moment extension is not the native finite regulator or curved fibre; no SOURCE-required admission rule is supplied
kill_condition: Exact growing zero-base-response solutions exclude suppression and every fixed finite-loss Sobolev estimate in this declared linear whole-space category, not in full D2
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# An unbounded integral can still be exactly blind

program_target: LB-CLASS

tier: T1

expected_delta: replace a bounded-readout assumption by an exact whole-space moment calculation.

actual_delta: **ESTABLISHED** an invariant packet sector invisible to all polynomial moment rows. **RULED OUT** suppression of the inherited frozen growth by those rows, and any fixed finite-loss Sobolev estimate in the stated category. **UNDETERMINED** transfer to the actual D2 regulator, variable coefficients, nonlinear response or physical admission.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). Whole-normal-space frozen equations are a declared comparator extension, not a new D2 domain. Moment rows are coefficient maps, not physical detectors.

Basis `926513fbefa62948e74e02d1313825a2abf6308b`; [preregistration](../../lab/process/wedge-moment-feedback-preregistration-2026-12-13.json) published as `73ca7475b` before computation. Ordinary B358/LB224, next LC359. Forecast E/R/U=.05/.80/.15, outcome RULED OUT in the declared class, Brier .065. No action, norm, measure, boundary, domain or state law is adopted.

```gu-typed-objects
result: exact frozen growing solutions with vanishing polynomial whole-space moment feedback
carrier: frozen connection range fields on normal R10 at base spatial Fourier zero; reconstructed full connection and zero finite base perturbation LAYER=ambient CHIRALITY=N/A
pairing: ordinary auxiliary Sobolev norms for the packet diagnostic; unweighted whole-space polynomial moments ON=frozen-Schwartz-fields
real_structure: held K95 primary-minus connection, conjugate Fourier bands for real fields
grading: Fourier support, polynomial moments and finite differential order; no physical state count
action_owner: repository-construction -- whole-space frozen extension of existing own-wedge connection and primitive metric mixed-row grammar
target: exact solution-sector and moment-row compatibility MAP-TYPE=intertwiner
```

## 1. Selection and exact reuse boundary

The [previous feedback theorem](wedge-finite-feedback-2026-12-13.md) needed graph-bounded observation and a bounded actuator. It explicitly did not cover an unweighted whole-fibre integral, which can be graph-unbounded, or a constant actuator that is not L2. This is the changed discriminator: an integral need not be bounded to vanish **exactly** on a specified Schwartz solution sector. We test that assertion without choosing a weight that repairs the previous theorem.

The [retained symbol](wedge-retained-symbol-2026-11-28.md) and [kernel constraint](wedge-kernel-constraint-2026-11-28.md) already own the connection reduction and full-lower frozen growth. No mass-pencil inverse, kernel cancellation, coefficient census or native spectral computation is repeated. Targeted reuse search of those owners, the D2 owners and reuse index found no all-polynomial-normal-moment invariant-sector statement. This is a scoped search, not a claim of mathematical novelty. The Fourier-support mechanism is elementary; the new attachment is to the growing native frozen connection sector and the metric moment-row grammar.

The class-level hosting alternatives still need their adapters; this LB-CLASS result narrows a coupling mechanism, not a matrix cell. No capped packet or exterior is reopened. It does not change the earlier correctly scoped formal or finite-feedback results.

## 2. Declare the equations before the conclusion

Fix a native point, the existing epsilon=1 chart, zero matter and independent bars, a nonnull closed base time, and a sufficiently large |kappa| as in the owned kernel theorem. Freeze **all coefficients after deriving the complete linearized local equations**, keeping their evaluated lower terms. Set the base spatial Fourier mode to zero. The connection range equation and reconstruction, at zero metric perturbation, are

    partial_t v = F_k(D_y)v,    tau = R_k(D_y)v,          (1)

where y ranges over R10, F_k is a finite matrix polynomial of normal degree at most2, and R_k reconstructs the full connection, with degree at most1. The range projection of tau is v. These are the owned frozen connection rows, not a small invariant Clifford truncation.

Allow the base perturbation p(t), of any finite dimension, to enter the connection equations through any linear expression that vanishes at p=0. Its homogeneous base equations may have any finite time order, and their connection input is a finite sum of terms

    C_{alpha,beta,j} partial_t^j
       integral_R10 y^alpha partial_y^beta tau(t,y) dy. (2)

The coefficient matrices are arbitrary and fixed; no value is chosen to cancel a term. Pure base terms vanish when p=0. Additional homogeneous rows of the same moment form are covered. This is an equation class, not a claim that an L2 generator with a bounded actuator exists. All integrals are defined on Schwartz tau at each finite time, even though their maps need not be bounded in a Sobolev graph norm.

### Relation to the D2 metric row

The [primitive owner §3](d2-primitive-blocks-2026-12-12.md) gives the metric covector by base integration by parts and fibre integration of the complete weak variation. Because p is a base field, its mixed row is a finite combination of base/time derivatives of fibre integrals of finite jets of tau. First derive this row, including density, frame, geometric response and coefficient-derivative terms; only then freeze their coefficients. Replacing its finite V_y integral by the whole R10 gives a special case of(2), with constant weights. Polynomial weights are a broader comparator class, **not** an authenticated polynomial approximation to native coefficients.

Replacing V_y by R10 is substantive. The wave packets below are Schwartz but not compactly supported in physical y; they do not automatically belong to D2's finite-regulator interior test core. No new regulator is selected, and this extension is not claimed equivalent to D2. We remain in the epsilon=1 chart: no unverified frozen ungaugefixed epsilon/Noether row is silently added. Independent matter and bars can be zero in this linearized bosonic test. Their nonlinear or quadratic sources are outside it.

## 3. All moments vanish, without a boundedness hypothesis

Choose initial Fourier data vhat_0 in C_c^infinity(R10,C^N) supported on a compact K separated from the normal origin. For each finite t,

    vhat(t,eta)=exp(t F_k(eta)) vhat_0(eta).              (3)

The matrix exponential is smooth in eta. It changes neither support nor compactness. Multiplication by the polynomial R_k, by (i eta)^beta, or by F_k(eta)^j also preserves K. Thus tau and all finite time/normal derivatives are Schwartz, and their Fourier transforms vanish on an open neighborhood of eta=0.

With convention fhat(eta)=integral exp(-i eta.y) f(y)dy,

    integral y^alpha f(y)dy = i^|alpha| partial_eta^alpha fhat(0). (4)

All derivatives on the right vanish for every multi-index alpha. Equations(3)–(4) therefore annihilate **every** term(2) at every finite time. Time differentiation under the integral is legitimate because on each bounded time interval the compact spectral support gives uniform bounds for all needed smooth seminorms.

Set p(t)=0 with all its initial derivatives zero. The base rows are exactly zero, and the connection actuation from p is zero. Equation(1) and its reconstruction solve all connection rows. Consequently (p=0,tau) is an **exact solution of the declared moment-coupled linear frozen equations**, not just an approximate eigenvector and not merely a connection solution with the metric equation ignored. We did not choose this sector as a physical admitted domain; it is a surviving test sector inside the unrestricted class.

No bound on C in(2), no bounded constant actuator, and no inverse for the base equation is required to exhibit these solutions. The theorem does not say that arbitrary initial p admits a solution.

## 4. The owned growth survives in this exact sector

The [kernel-constraint owner §§4–5](wedge-kernel-constraint-2026-11-28.md) proves, with the actual native lower matrix retained, that at sufficiently large fixed |kappa| and all sufficiently large rho there is an eigenvalue of F_k at eta_rho=rho nu, nu a negative normal covector, with

    Re(lambda_rho)>3rho/4.                              (5)

Fix any observation time T>0 and rho. Choose one unit eigenvector a_rho at that point. At eta_rho,

    ||exp(T F_k(eta_rho)) a_rho||=exp(T Re(lambda_rho)).

Continuity supplies a sufficiently small Fourier ball, radius at most1, separated from zero, throughout which the amplification of this same vector is at least half that value. A normalized smooth bump times a_rho gives exact data for(3), hence for all rows above. No eigenvector field, diagonalizability or uniform bump width is assumed. This establishes arbitrarily large amplification at each prescribed T, not monotonic growth of every packet.

Every fixed finite set of initial spatial derivatives, time derivatives and reconstruction terms costs at most a polynomial in rho: F_k has degree at most2 and R_k at most1, and the Fourier support lies within radius1 of rho nu. Shrinking the bump does not add a Sobolev frequency weight. The output range norm has an exponential lower bound from(5), and the full connection norm controls it by a fixed projection. Thus **every uniform estimate with any fixed finite Sobolev loss fails** in the declared unrestricted whole-normal-space linear category. The base perturbation remains identically zero.

For real coefficients, pair opposite Fourier bands by conjugation; they are disjoint at large rho, remain separated from zero and give the real primary-minus quadratures described in the owned theorem. No physical positive norm, position-weighted estimate, finite-regulator norm or global curved-fibre state is inferred. The estimate is in the fixed base Fourier sector; we do not claim base-constant fields are L2 over all base space.

## 5. Countercontrols: what can detect the packets

**Finite window.** Whole-space integration is essential. In one dimension the Fourier transform of the window 1_[-1,1] is 2 sin(eta)/eta. Choose an even nonnegative smooth spectral bump on small bands around +/-1 contained where this transform is positive and away from zero. Its inverse Fourier transform is real Schwartz and has all polynomial whole-space moments zero, but its window integral is strictly positive by Fourier pairing. Products with small nonnegative bumps near zero in the other coordinates give the same R10 example while total support stays away from the origin. Thus a finite regulator is not covered.

**Nonpolynomial weights.** A Gaussian has a strictly positive Fourier transform. Pairing it with the same nonnegative spectral bump is nonzero. Such a weight convolves spectral support; it need not read only the jet at zero. No claim is made that actual native weights are Gaussian or polynomial.

**Nonlinearity.** For a nonzero real Schwartz packet tau, a scalar component f has integral f²=||f||_2²>0. Opposite bands create zero frequency under multiplication. Therefore moment invisibility of the linear fields does not eliminate quadratic metric or matter sources, nor prove a nonlinear invariant sector. This is a generic product countercontrol, not a computed D2 quadratic source.

These are genuine limits of the statement, not repairs adopted after seeing its result. Variable coefficients also mix frequencies and require their own computation.

## 6. Verification and next obligation

The [probe](../../tests/program-focus/wedge_moment_feedback_probe.py) and [certificate](../../lab/process/wedge-moment-feedback-certificates.json) check108 finite polynomial jet cases (moments0..8, time powers0..3, normal derivative powers0..2) under a matrix polynomial and reconstruction. The ninth derivative is deliberately nonzero, preventing finite jets from being mistaken for the all-moments proof. Additional finite Fourier-series controls show zero mean, a detectable finite-window integral and quadratic zero-frequency generation. Periodic cosine controls are explicitly comparators, not Schwartz whole-space packets; the Schwartz counterexamples are the arguments above.

[Limited Lean](../../Lean/GUFormalization/WedgeMomentFeedback.lean) verifies finite zero-moment sums, a homogeneous zero-base term, and paired-band quadratic algebra. Fourier support, exact PDE solutions and growth estimates remain written proofs. Two independent specialists and a hostile reviewer assess them in the [review record](../../lab/process/hostile-reviews/2026-12-13-wedge-moment-feedback-review.md). Native November spectral certificates are reused, not reported as rerun.

| Object | Status |
|---|---|
| Invariance and exact invisibility of the support-gap sector | **ESTABLISHED** for polynomial whole-space moments of the declared linear frozen equations |
| Suppression of growing packets by those base rows | **RULED OUT**, with every fixed finite-loss Sobolev estimate failing in that class |
| Actual finite-V D2 metric row, variable fibre geometry, boundary and physical admission | **UNDETERMINED**; the whole-space replacement is not their bridge |
| Nonlinear persistence or second-order metric response | **UNDETERMINED**; linear invisibility does not annihilate quadratic products |

No matrix cell/intersection, ledger verdict, grade, SOURCE status, cap, bet, priority or physical-choice change. One B credit358->359/LB224->225. Forecast .065 is bookkeeping, not a GU posterior. Requirements(i)–(iii) remain separate.

**Next action:** LC359 is due; select an active bet by the existing most-remaining-time-box rule. Later B work should address a genuinely owned variable-coefficient/regulator or nonlinear coupling discriminator; do not repeat whole-space linear moment blindness or the earlier bounded-feedback proof. This statement grants no extra exterior wave and adopts no weighted or compact domain.

Plain English: in the whole-space frozen model, the growing connection packets can have zero values for every polynomial moment the linear metric row reads. They then solve the coupled moment equations with no metric response, even though whole-fibre integration is unbounded. This closes one loophole in the last theorem. A finite boundary, variable geometry or quadratic source can detect them, so actual D2 backreaction remains UNDETERMINED. The next scheduled scientific slot is LC.
