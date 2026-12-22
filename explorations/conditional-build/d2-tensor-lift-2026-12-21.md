---
title: The tensor response family lifts into the existing nonlinear solution map
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 00c53ca52e5ad997d0346d6e36937a9fc0e134c1
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Authenticate the nonlinear-data bridge for the W196 response family.
actual_delta: ESTABLISHED finite-family tangent lift with rational additional frequency cost; nonlinear convergence UNDETERMINED.
class_covered: Native zero-matter constant-eta sufficiently-small-h system, finite W196 clock-equivariant family, common local collar and fixed ordinary regulator.
premises:
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
- explorations/conditional-build/d2-image-values-2026-12-21.md
- explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md
- explorations/conditional-build/d2-tensor-response-2026-12-21.md
source_bridge:
  status: conditional
  reason: Tangents of a reconstructed-action nonlinear connection map, not a coupled solution or SOURCE identification.
kill_condition: Point-value surjectivity alone cannot establish an unrestricted surface-trace inverse.
---

# The new linear response can be used inside the existing nonlinear construction

**ESTABLISHED:** away from a finite exceptional set of clock frequencies, the B482 tensor-ODE fields are actual tangents of B457's single nonlinear connection-solution map. The additional boundary lift is a rational finite matrix function of frequency, hence costs at most a polynomial at large frequency. The original raw metric output is preserved exactly.

This closes a parameterization bridge, not the nonlinear existence problem. The native integrated response still needs a quantitative inverse estimate; nonstationary inversion and coupled convergence remain UNDETERMINED. Eight full U01 obligations remain. U03 is deferred and E1 remains unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: finite tensor-family lift into a nonlinear connection-map derivative
carrier: real primary-minus D2 connection coefficients and Hom_SO3(W196,im P) LAYER=ambient CHIRALITY=N/A
pairing: original integrated weak basic-metric variation ON=basic-metric-tests
real_structure: real coefficients, complexification for clock character and conjugate completion
grading: normal image/kernel and auxiliary jet order, not physical modes
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: actual homogeneous fields in DS(0) and their original output MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: nonlinear-data bridge; actual_delta: ESTABLISHED finite-pencil lift.

## 1. Registration and the precise gap

[Preregistration](../../lab/process/d2-tensor-lift-preregistration-2026-12-21.json) was published at `2ef82a9ea` before new exact controls. E/R/U=.70/.02/.28, readiness-informed, one attempt, at most45 grouped controls.

[B457](d2-nonlinear-domain-2026-12-21.md) constructs a nonlinear connection map S on an unrestricted analytic auxiliary-data ball. [B482](d2-tensor-response-2026-12-21.md) constructs an alternative finite ODE family with full metric-response rank. Those statements do not identify the two families. [B485](d2-radial-period-2026-12-21.md) studies the latter's integrated response; even a successful inverse estimate there would need a lift into S before it could help B457's nonlinear construction. The present proof supplies that lift. It does not identify the new fields with B457's old fixed ten-column bank.

## 2. Restrict the trace operator before inverting it

Keep the full native operators

    L=D+kappa I+V(h), kappa=1/h, V(h)=O(h), A=LM,

and B446's order34 right multiplier M. Fix the initial orbit rho=1, with normal coordinate tau=rho-1, where rho=-y^-1(dt,dt)>0. Here tau is a normal coordinate, not B485's radial variable sqrt(rho). Use an equivariant analytic normal trivialization and write P=P(d rho), q=G^-1(d rho,d rho), Pi the normal-image projector. Zero is semisimple and q is nonzero.

Let H=SO3 and W=U* tensor U, dim W=196, as in B482. At the orbit representative set

    R_W=Hom_H(W,im P).

This is finite dimensional. Elements b_W extend to the whole local initial orbit by simultaneous transport of the native carrier and W labels. The extension is fixed once, independent of h and lambda. Translation in the three basic spatial directions acts trivially. Multiplication by exp(lambda t) supplies the clock character. An element of R_W is a family of boundary data indexed by W, not a claim that every analytic trace belongs to that finite family.

B446's D and metric wave operator Box, hence the ordered polynomial M and A, are natural under the clock-preserving affine transformations used in B482. The same transformations preserve rho, the zero lower Cauchy jets and the transported jet33 family. Normal derivatives can be taken in the equivariant (rho, orbit) trivialization. Analytic uniqueness then preserves this equivariance for the linear auxiliary solution. This uses affine naturality, not arbitrary-diffeomorphism covariance of the chosen splitting.

Give that auxiliary solution jets0..32=0 and jet33=exp(lambda t)b_W. By B453's exact normal calculation,

    Pi w|rho=1 = Pi M33 b,
    Pi M34=0,
    Pi M33 b = kappa a_m q^m P_im^-1 b + R b.       (1)

Here w=Ma and a_m is the nonzero constant product in B446/B453. The eliminated auxiliary jet34, including its V(h) dependence, is killed by Pi M34 exactly. Higher powers of kappa have total differential order at most32 and vanish on these data. R retains every coefficient, orbit, label and frame derivative.

The remaining tangential differential order in M33 is at most one. On the fixed finite equivariant family, orbit derivatives are finite matrices and the time derivative is multiplication by lambda. Thus (1), as an identity of transported traces rather than only point values, becomes the square finite pencil

    J_h(lambda)=h^-1 C+R0+lambda R1 on R_W,
    C=a_m q^m P_im^-1 on R_W.                      (2)

R0,R1 are real finite matrices independent of h and lambda. Invertibility of C follows because P_im^-1 and its inverse commute with H; both induce inverse maps on Hom_H. q is constant on this initial orbit. No term in R0 or R1 is set to zero and no numerical census of their entries is claimed.

For lambda=0, h J_h(0) tends to C. Therefore J_h(0) is invertible for every sufficiently small positive h. For each fixed such h, det J_h(lambda) is a nonzero polynomial. Its zero set Z_h is finite and excludes0. On its complement,

    J_h(lambda)^-1=adj J_h(lambda)/det J_h(lambda)       (3)

is rational. This argument proves generic-frequency inversion, not inversion at every frequency. The exceptional set and constants may depend on h.

## 3. Equality of actual fields, not just matching point values

B482 prescribes the image trace r0=P² I_y on rho=1. For lambda outside Z_h choose

    b_W(lambda)=J_h(lambda)^-1 r0.                    (4)

For each label w, take the transported boundary function exp(lambda t)b_W(lambda)(w). The derivative DS_h(0) on that datum solves the same linear auxiliary problem, hence Lw=0 and has image trace exp(lambda t)r0(w) on the entire initial orbit.

It lies in B482's equivariant family by the uniqueness argument above. There the full native descriptor equations are

    C_h qker+(D0+lambda D)r=0,
    Aimg partial_rho r+(B0+lambda B)qker+(E0+lambda E)r=0.

For sufficiently small h, C_h=h^-1 I+G_W+V_W(h) is invertible on a common collar, independently of lambda. The kernel component is fixed by r, and the image equation is an ordinary first-order analytic linear ODE. Its initial-value uniqueness identifies DS_h(0) on(4) with B482's actual ODE field. The kernel trace and all derivatives agree; they were not separately prescribed. This is the ingredient that upgrades matching image traces to equality of fields.

## 4. One common nonlinear map and one regulator

Fix h in the shared sufficiently-small interval. B457 supplies an analytic-data Banach space B, a small ball and one common output neighborhood for S_h. Transported finite-dimensional data are holomorphic on a fixed initial chart after one fixed shrink. For each finite lambda outside Z_h, their B norm is finite; being a derivative direction does not require that the unscaled vector itself lie in the small ball. A sufficiently small scalar multiple does.

B482 supplies its linear ODE fields for all finite lambda on a frequency-independent smaller rho disk, with fixed local orbit chart. Intersect these neighborhoods once, before choosing the ordinary regulator V_R. Equality as germs extends throughout the connected common neighborhood by analytic uniqueness. No frequency-dependent shrink or change of regulator is used.

This is an existential common-domain statement in the existing small-h/local-regulator class, not certification that an arbitrary previously chosen larger regulator fits. If the rank-ten choice is required simultaneously, B482's nonzero point minor persists for arbitrarily small R inside this intersection. Generic frequency can also avoid the finitely many zeros of det J_h. For simultaneous harmonic use, choose omega outside the countable set where i j omega belongs to Z_h for some nonzero integer j; it has no interval. This only avoids lift poles, not zeros or small values of the integrated response. It does not certify an unspecified previously selected omega. B457's separate analytic-avoidance conditions can be intersected with these exclusions within its existential parameter class; no physical datum is adopted.

## 5. Raw output and frequency cost

For the ten fixed labels w_l in B482 define the boundary lift

    B_lambda c=exp(lambda t) sum_l c_l b_W(lambda)(w_l).

Let Qraw_ODE be the ten-by-ten matrix obtained by the literal original weak metric integral over the fixed V_R on B482's fields. Then exactly

    DG_h,R(0) B_lambda c = exp(lambda t) Qraw_ODE(lambda) c.   (5)

With B482's volume-normalized convention, Qraw_ODE=v_R Q_ODE, v_R=Vol(V_R). Defining Qraw explicitly keeps that normalization separate from the literal fixed output integral. No fibre integration by parts or boundary deletion occurs. There is no extra factor h in B_lambda: (4) already normalizes the image trace to r0. The old auxiliary bank in B457 did have an extra h; it is a different bank.

For fixed h, (3) has at most polynomial growth as |lambda| tends to infinity beyond a disk containing its finite poles. For fixed omega whose nonzero harmonics avoid Z_h, enlarging the constant to include finitely many small j gives

    ||J_h(i j omega)^-1|| <= C_h,omega (1+|j|)^N.

The B norm of B_lambda also includes the ordinary exp(|lambda| T) cost of the clock character on a fixed complex time neighborhood and a fixed orbit-transport bound. The result is only polynomial *additional* cost over that character norm. It is not a bound for Qraw_ODE^-1 or a tame nonlinear inverse. Real matrices imply conjugation covariance and permit real paired directions.

If a controlled Qraw_ODE inverse is subsequently proved, the linear residual correction inside the existing map is

    -B_lambda Qraw_ODE(lambda)^-1 r_lambda.

The genuinely missing native output estimate is not supplied by (3). Nor does this prove that the derivative at nonzero b has the same inverse. Quadratic terms generally leave the W-linear family; S acts on unrestricted analytic data and requires no finite-W nonlinear closure.

## 6. Verification and continuation

The [exact probe](../../tests/program-focus/d2_tensor_lift_probe.py) and [certificate](../../lab/process/d2-tensor-lift-certificates.json) pass32 grouped controls and check normal-polynomial identities, order bookkeeping, rational-pencil inversion, frequency exceptions, retained lower-block reconstruction, output normalization and planted countercontrols. These finite algebraic checks do not assemble the huge native R0,R1 matrices or formalize the analytic uniqueness/domain proof. Native applicability rests on(1) and the cited native owners.

[Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-tensor-lift-review.md) accepts the finite-family bridge. The first probe execution substituted h=0 before cancelling a removable h/h expression; simplifying that expression before substitution corrected the harness. No native formula changed. Forecast outcome ESTABLISHED, Brier .1688. The next ordinary B continuation is the actual radial-period output estimate or another native nonstationary inverse argument; another finite response cutoff cannot settle coupled convergence. LC487 retains precedence. Counter486->487 and LB320->321 ; Joint17/Merge16 unchanged. Eight full U01 obligations remain; no full obligation is added or closed.
