---
title: Actual real coupled clock profiles on one fixed regulated domain
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 1a0320d43a91a49ca9286b4104aec2fa8a10fe9d
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Common-domain coupled time-profile solutions, beyond separately selected exponential modes.
actual_delta: ESTABLISHED common-domain real coupled Gaussian histories; full L1/L2 UNDETERMINED.
class_covered: D2 real zero-matter small-h branch, fixed local product regulator, tensor-labelled clock responses and sufficiently Gaussian-decaying Fourier parameter profiles.
premises:
- explorations/conditional-build/d2-clock-source-2026-12-21.md
- explorations/conditional-build/d2-clock-feedback-2026-12-21.md
- explorations/conditional-build/d2-clock-compatibility-2026-12-21.md
- explorations/conditional-build/d2-clock-synthesis-2026-12-20.md
source_bridge:
  status: conditional
  reason: Actual native regulated linearized construction; no nonlinear, physical-domain or SOURCE identification.
kill_condition: Failure of common-domain parameter bounds or compatibility identities defeats this construction only.
---

# Whole time profiles can satisfy both native coupled rows

**ESTABLISHED:** on one fixed permitted small-h background and one fixed ordinary local fibre regulator, the full real D2 coupled tangent equations admit an infinite-dimensional family of actual analytic time profiles. A division-free compatibility construction supplies at least six independent metric-profile channels, including at least two independent curvature channels on suitable frequency intervals.

These are whole-time profiles selected to satisfy the integrated metric equation, not arbitrary prescribed metric histories or initial values at one base-time instant. Fixed h precedes fixed regulator and Gaussian weight. No uniform-in-h radius, numerical held-coupling threshold, nonlinear realization, physical norm/boundary admission, or full L1/L2 theorem follows. K95 held; K77 unused control. E1 unspent and U03 deferred.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. Every native row is from the same D2 action. Finite matrices below are algebra controls, not replacement native dynamics.

program_target: LB-CLASS; tier: T2; expected_delta: actual coupled profile synthesis; actual_delta: ESTABLISHED actual real coupled profile family.

```gu-typed-objects
result: actual common-domain real coupled clock histories
carrier: basic metric perturbations and real primary-minus connection fields LAYER=ambient CHIRALITY=N/A
pairing: original D2 weak Hessian with retained fibre faces ON=basic-metric-and-connection-tests
real_structure: real coefficient fields with Fourier conjugate symmetry
grading: normal kernel/image and tensor labels, not physical degrees of freedom
action_owner: repository-construction -- unchanged D2 zero-matter branch
target: compatible whole-time profile realization MAP-TYPE=kernel
```

## 1. Selection and reuse

B440 follows completed LC439 and B438's local curved-metric tangent result. [B438](d2-clock-feedback-2026-12-21.md) supplied rank-six integrated metric coupling only after fixing a generic real exponent and a sufficiently small ball. [B436](d2-clock-source-2026-12-21.md) supplied Gaussian synthesis for a forced connection row, but not its metric compatibility. [B426](d2-clock-synthesis-2026-12-20.md) supplied common-domain profiles in the decoupled imaginary sector. None of these owners supplies the present full real coupled profile family. This is the new dependent L1/L2 step, not another principal rank census.

[Preregistration](../../lab/process/d2-clock-profiles-preregistration-2026-12-21.json), published at268a32ec7 before execution: E/R/U=.80/.03/.17. Verification-informed by these owners and specialist readiness review; one fixed response construction, cap45 grouped controls. Targeted owner coverage only, not a corpus-wide novelty claim. No scientific matrix movement is forecast.

## 2. Freeze one domain, then allow every complex frequency

Take B438's real stationary Tstar(h), eta basic metric, zero matter, independent bars and epsilon1. Fix a permitted small positive h and one ball V around ydagger=diag(-1,4,9,16) on which its ten-by-six homogeneous moment map Q(lambda0) has rank6 for a nonzero real lambda0. The ball is fixed in the primitive variables, independent of frequency and variation, and contained strictly inside a common clock collar/orbit chart. Shrink it once if necessary before fixing it; the B438 rank condition persists for all sufficiently small balls. Choose a slightly larger complex collar/chart containing its closure.

There are ten particular real metric responses with zero initial image values from B436, and six homogeneous tensor-labelled responses from B438. Both evolve in their full finite real tensor-equivariant families. Their seed spans are not assumed dynamically invariant. The algebraic kernel matrices C and the normal image matrices A are invertible on this common complex neighborhood and **independent of lambda**. This is the owned all-covector kernel compression, not a large-frequency inversion assumption.

For the finite families, the exact reconstructed equations are

    q=C^-1(s0-D_lambda r),
    r'=F_lambda r+g_lambda,
    F_lambda=-A^-1(E_lambda-B_lambda C^-1 D_lambda),
    g_lambda=A^-1(s1-B_lambda C^-1 s0).                  (1)

F has degree at most2 in lambda. For a fixed W label g has degree at most3; embedding the actual metric variation adds one power, so the forced metric response has polynomial forcing of degree at most4. Higher degree polynomial prefactors from reconstruction are harmless below; they are not omitted.

The ordered Picard series on the fixed collar is entire in lambda. On its compact complex subcollars it yields bounds of the form

    ||response(lambda)|| <= C(1+|lambda|)^m
                                exp(B(1+|lambda|²)).     (2)

This includes particular and homogeneous responses. Variation of constants proves the forced bound; one may augment by a constant component to obtain a homogeneous finite system, but does not treat its degree4 forcing as degree4 exponential growth. The degree2 homogeneous propagator controls the exponential; forcing contributes only a polynomial prefactor. Cauchy estimates on a slightly larger neighborhood bound every finite set of normal/orbit derivatives in (2), with changed finite constants. The inherited clock group obeys ell A=ell and ell b=0, so it fixes t exactly. Its local orbit transport and tensor-label representation matrices are independent of lambda; on the compact complex chart they add bounded factors and derivative constants only. Polynomial factors from the metric label are already included. Coefficients and initial data are real-type: response(conj lambda)=conj response(lambda) in real coefficient frames.

## 3. The entire integrated metric matrix

For amplitudes z=(p,a) in C10 plus C6 use p(t)=exp(lambda t)p and the corresponding particular connection response plus the six homogeneous responses with coefficients a. The connection equation is solved exactly. The original weak metric row, after **base integration by parts only**, is

    M_metric(t)=exp(lambda t) M(lambda) z,
    M(lambda)=[R(lambda) Q(lambda)],                    (3)

with ten rows and sixteen columns. R includes the original H_gg second-chain terms. No fibre formal-adjoint boundary term is discarded. This is B437's actual compatibility construction applied to the six B438 responses.

The original weak integrand has finitely many derivatives and polynomial temporal factors. Uniform bounds (2) on compact V justify integration termwise in holomorphic lambda. Thus every entry of M is entire, real-type, and bounded by a polynomial times exp(B_M(1+|lambda|²)). All retained fibre-face content is included in the original density, whether or not one could rewrite it with boundary terms. The compact regulator is unchanged throughout.

Let r be the maximum rank of M over complex lambda. Since Q(lambda0) has rank6, 6<=r<=10. Choose a real witness lambda* at which rank M=r and rank Q=6: a nonzero maximal minor cannot vanish on the real interval where the Q minor stays nonzero. Select r independent columns at that witness, **including all six Q columns**, and r rows giving an invertible square minor B(lambda). Set Delta=det B, an entire real-type function not identically zero. The remaining k=16-r columns are metric columns, and k>=6. This is an existence-based finite selection, not a numerical evaluation of r, lambda* or the minor.

## 4. Compatibility generators without poles

For each free column j let b_j be that column restricted to the selected rows. Define a sixteen-component entire column

    Z_j = Delta e_j - sum_(pivot i) (adj(B)b_j)_i e_i.   (4)

The selected rows of M Z_j vanish by B adj(B)=Delta I. On Delta!=0 all other rows lie in the span of the selected rows because r is maximal. They therefore vanish too. Each entry of MZ_j is entire, so the identity extends across every zero of Delta:

    M(lambda) Z(lambda) = 0 for every complex lambda.    (5)

There is no division by Delta and no pole prescription. Off its discrete zero set, the free-column block of Z is Delta I_k, so Z has rank k. Since the pivot columns include Q, their independence also implies rank Q=6 there. Projection of ker M to its metric component is then injective: p=0 forces Qa=0, hence a=0. The metric block Z_p consequently has rank k>=6 generically.

A metric amplitude with zero spatial block lies in a four-dimensional subspace. Therefore rank of the spatial block of Z_p is at least k-4>=2 generically. Two fixed columns with a nonzero spatial two-minor at lambda* suffice to certify that this minor is a nonzero entire function. Its zeros on the imaginary axis are discrete. For lambda=i xi with xi!=0, curvature multiplies spatial p_ij by -lambda²/2, so its rank is unchanged.

No claim is made that the columns span the full kernel at exceptional frequencies or that all analytic histories can be represented with Gaussian coefficients. They give a sufficient entire family, not a global inverse or exhaustive admission law.

## 5. Actual Fourier synthesis on the fixed regulator

Products in adjugate minors have finite length at most r. Combining (2) with (4), and with the particular/homogeneous reconstruction, supplies finite constants C,m,B_total such that the synthesized metric/connection multiplier and every derivative required in the original weak rows obey

    ||W(i xi)|| <= C(1+|xi|)^m exp(B_total(1+xi²))        (6)

on a common complex neighborhood of V. Fix any a>B_total and take k-component coefficient profiles f with

    integral_R exp(a xi²) ||f(xi)|| dxi < infinity.       (7)

Define (p_hat,a_hat)=Z(i xi)f(xi), reconstruct the full connection response, and take inverse Fourier transform with factor(2pi)^-1 exp(i xi t). The strict Gaussian margin absorbs polynomial derivatives and exp(|Im t||xi|); convergence is locally uniform in complex t and the geometric chart. Cauchy bounds on a larger collar handle all spatial derivatives. Thus these are actual analytic local fields, and all native differential rows and compact fibre integrals pass through the Fourier integral.

Equation(1) makes the connection row zero. Equation(5) makes the full integrated metric row zero at every t. Zero matter solves its linearized rows; epsilon follows from the owned dependent identity. There is no post-synthesis constraint defect. Reality follows by f(-xi)=conj f(xi), since every multiplier has the corresponding conjugate symmetry.

The family has k>=6 independent metric-profile channels: outside a discrete exceptional set Z_p(i xi) is injective, so Fourier uniqueness implies that zero metric profile forces f=0 almost everywhere. Analytic time continuation makes the same conclusion hold if the profile vanishes on any open real time interval. For at least two curvature channels choose the two fixed columns above and profiles supported in a compact frequency interval avoiding xi=0 and the exceptional set, together with its reflected interval for reality. Their spatial two-minor is invertible there, so zero curvature forces both profile coefficients to vanish. These parameter spaces are infinite-dimensional and satisfy(7).

The norm in(7) is an auxiliary sufficient estimate, not a physical state norm. Its threshold depends on fixed h,V, frames and chosen minor. Arbitrarily weak Gaussian decay on the fixed ball is not asserted. No numerical constants or quantitative bound at h=1/12 are supplied.

## 6. Controls, claim ceiling and next gate

[Exact probe](../../tests/program-focus/d2_clock_profiles_probe.py) and [certificate](../../lab/process/d2-clock-profiles-certificates.json) pass29 grouped controls. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-clock-profiles-review.md) accepts the scoped analytic proof and independently replays the controls. Internal review is not external or Lean certification. Finite algebra tests certify the adjugate identities, error controls and majorant manipulations; native applicability comes from the owned full reductions and the analytic proof, not an assembled native M matrix.

B440 supplies one fixed-domain family of real metric-and-connection histories satisfying both coupled tangent rows, rather than unrelated per-frequency kernels. It is not an initial-value theorem for arbitrary tangential dependence, proof that all constraints propagate from an arbitrary slice, nonlinear integrability, a physical boundary realization, a selected positive norm or an exterior estimate. Full L1/L2 remain UNDETERMINED; eight atomic U01 obligations stay open. E1 unspent; U03 remains deferred under its pre-checkpoint one-run readiness condition.

Next work should test a genuine enlargement beyond the homogeneous clock histories or their nonlinear integrability/compatibility. Repeating the same fixed-frequency rank argument or calling these six channels physical degrees of freedom would add no such control. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

Forecast ESTABLISHED, Brier .0698, one attempt. Counter440→441, LB285→286, bets unchanged. All eight full U01 obligations remain; full U01/U03 goal active.
