---
title: Actual native normal transport develops interaction from three quadratic-null seeds
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 70c88b6a8091ca308929ba77138330acb52a31d0
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Transfer the native inverse-flow source test to actual reconstructed small-h connection fields.
actual_delta: ESTABLISHED nonzero quadratic interaction on each of three actual connection tangents; full coupled nonlinear realization UNDETERMINED.
class_covered: Three inherited real invariant image seeds, fixed clock exponent1, original D2 small-h stationary branch and actual homogeneous connection ODE on a local fibre collar.
premises:
- explorations/conditional-build/d2-self-null-screen-2026-12-21.md
- explorations/conditional-build/d2-clock-compatibility-2026-12-21.md
- explorations/conditional-build/d2-clock-source-2026-12-21.md
source_bridge:
  status: conditional
  reason: Actual linearized connection fields and their native quadratic source; not a coupled nonlinear solution or SOURCE claim.
kill_condition: No universal exclusion of quadratic-null solution families or nonlinear coupled continuations.
---

# The cancellation at the seed does not persist on these actual fields

**ESTABLISHED:** for each of B465's three named image seeds, its actual reconstructed homogeneous connection tangent develops a nonzero native quadratic source, for sufficiently small positive h. This uses the full connection ODE and its lower terms, not the principal-image inference B465 deliberately withheld.

At the reference point, normalize the fibre coordinate by s=sqrt(2)(rho-1), so P(ds)=P1. Set s=h tau and fix the real time exponent lambda=1. In the limiting inverse-symbol flow, the coefficient of e³ gamma1 gamma3 in **3N** is

| Seed index | P1² on its cyclic span | Source component in the limit |
|---|---|---|
|3|4 I| -8 sinh(tau) |
|4|48 I| -(44 sqrt(3)/3) sinh(tau/(2 sqrt(3))) |
|5|4 I| -8 sinh(tau) |

All are nonzero at, for example, tau=1. The corresponding coefficient of the actual field at s=h is this value plus O(h), hence remains nonzero for sufficiently small h. The thresholds are existential, not certified at h=1/12. The three seeds are tested individually; no conclusion about all their mixtures follows.

**UNDETERMINED:** a nonstationary exact coupled nonlinear solution, a propagated quadratic-null family, the original integrated metric condition, full L1/L2 and E1. These three connection tangents were not selected from the metric-moment kernel. No physical state, regulator or boundary rule is supplied.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix-cell/intersection, ledger verdict, cap, bet or priority change.

```gu-typed-objects
result: native quadratic source on three actual small-h homogeneous connection tangents
carrier: full real SO3-invariant primary-minus connection image/kernel bundle LAYER=ambient CHIRALITY=N/A
pairing: original native ordered wedge/Clifford interaction ON=actual-local-connection-fields
real_structure: real coefficients, real exponent1, real positive h
grading: normal image/kernel and Clifford grade, not physical modes
action_owner: repository-construction -- unchanged D2 own-wedge small-h branch
target: nonlinear residual evaluated on actual linearized solutions MAP-TYPE=restriction
```

program_target: LB-CLASS; tier: T2; expected_delta: actual null-seed propagation test; actual_delta: ESTABLISHED nonzero source on three actual fields.

## 1. Selection and reused objects

B466 follows [B465](d2-self-null-screen-2026-12-21.md), which established only pointwise quadratic-null seeds and a principal-image warning. [B437](d2-clock-compatibility-2026-12-21.md) supplies the same three real invariant image values inside its33-column family and the actual homogeneous connection solution map in the **full** real invariant bundle. [B436](d2-clock-source-2026-12-21.md) and the kernel-lower owner supply the full mass-dominant algebraic row. No new finite-dimensional truncation is made.

[Preregistration](../../lab/process/d2-self-null-transport-preregistration-2026-12-21.json) published at `e4aed90fc` fixes the three seeds, lambda=1, normalized coordinate and rescaling before computation. Forecast E/R/U=.65/.05/.30 concerns at least one actual nonzero source. All three supply witnesses. Existing owner search found no actual propagation test for these seeds; the normal solution theorem and principal algebra are reused, not new.

Preregistration metadata correction: its `class_covered` field retained B465's initial-point wording. Its question, fixed test and acceptance criteria explicitly registered actual reconstructed ODE transfer, as did the admitted scope. The preregistration is unchanged; the actual class is stated in this owner and the reuse/forecast records. No test or forecast was changed.

The first source Taylor derivative is already nonzero, so no higher-order search or alternate ansatz was used. This is a native L1 continuation test; U03 stays deferred and LC467 has next-slot precedence.

## 2. Actual reconstruction and a controlled short-distance limit

Use the B437 full real invariant homogeneous equations in analytic kernel/image frames independent of h. At fixed finite lambda=1,

    C_h q + D_h r=0,
    A(s) r_s + B_h q + E_h r=0,
    C_h=h^-1 I+C0(s)+O(h),
    E_h=h^-1 I+E0(s)+O(h).                              (1)

B_h,D_h and their required coordinate derivatives are bounded on a fixed compact collar as h tends to zero. Geometry, orbit transport and moving-frame terms are included. Tstar(h)=O(h), so its linearized multiplication is bounded and tends to zero. The mass is identity on the connection carrier; its kernel/image off-diagonal blocks vanish. Thus no h^-1 contribution is hidden in B_h or D_h. A is invertible on the whole normal image. This is the actual small-h homogeneous operator, not a principal-plus-mass replacement.

The original clock coordinate has norm squared |d rho|²=rho²/2. At rho=1, s=sqrt(2)(rho-1) has unit positive conormal and its matrix is P1. For nearby s, A(s) and its inverse vary analytically. Choose a fixed analytic trivialization through this point and let G0=A(0)^-1 on the image (equivalently the full native group inverse restricted there).

Elimination in (1) gives exactly

    q=-C_h^-1 D_h r=O(h)r,
    r_s=-h^-1 A(s)^-1 r+R_h(s)r,                        (2)

where R_h and its needed derivatives remain bounded on that collar for sufficiently small h. This bound retains all lower terms; it does not set them to zero. Derivatives of C_h^-1 are O(h), by differentiating its analytic inverse after factoring out h.

For each fixed initial image value r_i, put s=h tau. The actual equation is

    r_tau=[-A(h tau)^-1+h R_h(h tau)]r,
    r(0)=r_i.                                          (3)

On any fixed bounded real tau interval, the coefficient converges uniformly to -G0 with error O(h). Its norm is uniformly bounded. Picard's integral equation followed by the elementary Gronwall estimate gives

    r_h(h tau)=exp(-tau G0)r_i+O(h),
    q_h(h tau)=O(h),                                    (4)

uniformly on that interval. The moving frame is its initial frame plus O(h). The same conclusion for the first tau derivative follows directly from (3) and differentiating (2); it is not obtained by differentiating an uncontrolled error. All constants may depend on the fixed seed set, collar and lambda. No uniform high-frequency estimate or fixed-width h-independent field bound is inferred. Each field is an actual solution of the full linearized connection equation; the compared points lie on a collar of thickness O(h).

The native N is a polynomial in connection coefficients with analytic geometric coefficients. Those coefficients at s=h tau equal their reference values plus O(h). Hence (4) transfers every coefficient of N to the limiting flow with O(h) error, uniformly on bounded tau intervals. In particular a fixed nonzero limiting coefficient persists at small positive h. No assumption about stability of a zero equality under perturbation is made.

## 3. Exact native inverse flow, not the principal image

Retain the B437/B465 adapted frame signs

    (-,+,-,+,+,+,-,-,-,+,+,+,+,+),

and seed vectors r3=2e² gamma0 gamma1, r4=-2e² gamma1, r5=-2e² gamma0. The superscript is an adapted-frame leg. The exact native Clifford calculation gives

    P1² r_i = c_i r_i,          (c3,c4,c5)=(4,48,4).

Each two-dimensional cyclic span span{r_i,P1 r_i} lies in the normal image and is invariant. Since c_i is nonzero, uniqueness of the inverse on the image gives

    G0 r_i=P1 r_i/c_i,  G0² r_i=r_i/c_i,
    u_i(tau)=cosh(tau/sqrt(c_i))r_i
              -sqrt(c_i)sinh(tau/sqrt(c_i))G0 r_i.       (5)

This identifies the restriction of the **full** inverse at the point; no lower-term-invariant cyclic span is assumed for h>0. Equation(4) evolves in the full bundle before taking the limit.

Write B(U,V)=N(U+V,U+V)-N(U,U)-N(V,V), with no half. At the fixed source coordinate (leg3, Clifford mask10), the exact calculation yields

    [3N(r_i,r_i)] = [3N(G0 r_i,G0 r_i)] = 0,
    -[3B(r_i,G0 r_i)] = d_i,
    (d3,d4,d5)=(-8,-22/3,-8).                           (6)

The second equality in the first line is only at this coordinate; N(G0 r4,G0 r4) is not the zero vector. Retaining the full vectors avoids that overclaim. Substitution in (5) gives

    [3N(u_i,u_i)]_(3,10)
       = d_i sqrt(c_i)/2 sinh(2tau/sqrt(c_i)),            (7)

which is the opening table. In particular its first tau derivative at zero is d_i, nonzero. The factors3N and3B are retained consistently with B465; the inherited B442 diagonal tensor was6N.

## 4. Actual implication and limits

Let w_i,h(t,y)=exp(t)v_i,h(y) be B437's actual homogeneous connection tangent with image value r_i and the required reconstructed kernel value. At t=0 and the orbit representative s=h, (4)-(7) give a nonzero original quadratic source for sufficiently small h. The kernel reconstruction may already produce a source at s=0; its O(h) size is immaterial to the nonzero nearby witness.

The original connection residual satisfies exactly

    E_T(Tstar+epsilon w_i,h)=epsilon² N(w_i,h,w_i,h),

because w_i,h solves the complete linearized connection equation. Thus these fields exhibit a genuine second-order source that a nonlinear continuation must address. This is not merely a frozen or formal coefficient. Higher corrections may cancel it; they are not excluded.

No statement about all linear combinations of the three seeds, all quadratic-null initial data, or all invariant domains follows. A special mixture could have additional cancellations. More importantly, these three fields have not been shown to obey B437's ten integrated metric moments even at first order. They cannot stand in for a coupled solution or its obstruction. The exact constant-J realization problem remains open.

Eight U01 obligations remain open, with zero additions or closures. E1 remains unspent/not ready. U03 follow-ups remain deferred. After LC467, further work should target an actual nonlinear coupled realization or a genuinely ready propagation condition; another principal-only null-vector list would not advance the gate.

## 5. Verification

[Probe](../../tests/program-focus/d2_self_null_transport_probe.py), [certificate](../../lab/process/d2-self-null-transport-certificates.json):50 exact controls. Native P1-square and inverse identities, full ordered quadratic outputs, exact hyperbolic-function coefficient, sign/normalization controls and a variable-coefficient kernel-reconstruction control pass. The O(h) actual-field transfer is the argument in section2, not a numerical simulation or a claim that the probe assembles every lower matrix. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-self-null-transport-review.md) checks that seam. No Lean or external certification claimed.

Outcome ESTABLISHED for the actual source-witness question, Brier .215. Counter466 to467, LB305 to306; both bets remain14/24. LC467 is due. No scientific matrix or ledger movement.
