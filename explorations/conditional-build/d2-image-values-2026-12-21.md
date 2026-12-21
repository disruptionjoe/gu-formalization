---
title: Actual homogeneous connection germs realize the full normal-image value at a point
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 4577928f50dafe8093c9cac64b26bb44da7fa1f7
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Full normal-image point-value realization and native first-jet response recipe.
actual_delta: ESTABLISHED point-value realization; four additional integrated metric-response directions UNDETERMINED.
class_covered: Native zero-matter D2 sufficiently-small-h branch, fixed analytic constant-basic-metric geometry, nonnull fibre-only Cauchy surface, fixed base character and finite h-independent analytic auxiliary-data family.
premises:
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
- explorations/conditional-build/d2-normal-kernel-2026-12-16.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-clock-feedback-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native reconstructed action and local solution germs, not SOURCE or a physical boundary law.
kill_condition: No class kill; point-value realization is not arbitrary surface-trace inversion or full metric rank.
---

# The available homogeneous fields are much larger than the six-column bank

**ESTABLISHED:** at a fixed initial point with nonnull fibre normal, every value in the full native normal-symbol image is the image projection of an actual local homogeneous connection solution, for any fixed base character and sufficiently small positive h. The image dimension **122850 is reused**; its realization by these actual germs is the new conclusion. Auxiliary Cauchy data provide a finite parameterization and an exact recipe for the value and first fibre derivatives needed in the full mixed metric response.

**UNDETERMINED:** whether the enlarged family adds the four missing integrated metric-response directions. Point-value surjectivity does not imply metric surjectivity, prescribed analytic traces on a surface, full coupled solutions, constraint preservation or convergence. Eight full U01 obligations remain; U03 deferred and E1 unspent.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held, K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: native homogeneous solution point-value realization
carrier: full real u(H)-valued connection one-forms, faithful complexification for a complex character LAYER=ambient CHIRALITY=N/A
pairing: original native Hodge identification and weak variational trace ON=connection-and-basic-metric-tests
real_structure: primary-minus real connection carrier; conjugate completion for oscillatory characters
grading: normal-image projection and auxiliary jet order, not physical modes
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: actual homogeneous germs and full metric-response inputs MAP-TYPE=kernel
```

program_target: LB-CLASS; tier: T2; expected_delta: point-value realization; actual_delta: ESTABLISHED with metric rank left open.

## 1. Registered target and why it matters

[Preregistration](../../lab/process/d2-image-values-preregistration-2026-12-21.json) was published at `1ad0cee6a` before new checks. E/R/U=.80/.01/.19, readiness-informed; one attempt. Outcome ESTABLISHED at its registered point-value/recipe scope, Brier .0762.

[B452](d2-higher-compatibility-2026-12-21.md) identified a finite-order dimension ceiling and the need to evaluate more homogeneous response freedom. [B438](d2-clock-feedback-2026-12-21.md) supplies six columns but not a classification of all homogeneous fields. [B446](d2-right-multiplier-2026-12-21.md) used zero auxiliary jets to obtain actual forced/nonlinear solutions. This run varies those auxiliary jets. Targeted inspection of these owners found no earlier full-image point-value realization; no exhaustive novelty claim.

The result does not relabel the old six-column response as full rank. It provides actual additional fields on which the missing metric response can be tested.

## 2. Exact native normal-polynomial identity

Use B446's full operator L=D+kappa I+V(h), kappa=1/h, V(h)=O(h), its order34 right multiplier M, and its actual auxiliary operator A=LM. All variable geometry and lower terms are retained. Put m=17, let c range over B446's seventeen positive constants, and write

    Q(X,q)=product_c(X²-cq)=sum[j=0..m] a_j X^(2m-2j) q^j,
    a_m=(-1)^m product_c c !=0,
    B(X,q)=sum[j=0..m-1] a_j X^(2m-1-2j) q^j.

Then exactly

    X B(X,q)=Q(X,q)-a_m q^m I.                          (1)

For P=P(ds), q=G^-1(ds,ds)!=0, the owned normal-kernel theorem gives a semisimple zero, E=ker P direct-sum im P. Let Pi be the image projector. The annihilating polynomial P Q(P,q)=0 implies

    Q(P,q)=a_m q^m (I-Pi),
    B(P,q)|im P=-a_m q^m P_im^-1.                       (2)

The first identity is the leading normal coefficient of M, not of L. Its image projection vanishes, even when applied to a vector with a kernel component. The actual native rank122850 and total real carrier dimension229376 are inherited from [normal-kernel](d2-normal-kernel-2026-12-16.md).

## 3. Free auxiliary jet33 and actual point values

Take analytic coordinates (s,z) with the fibre-only initial surface s=0. Choose a point z0 and a fixed analytic extension b(z) for each vector of a basis of im P at that point. Their linear span is the finite extension family, with exactly122850 basis elements. One may use an analytic image frame; no h-dependent localization is used. For a fixed base character exp(lambda t), impose the same character on b. Solve the **actual** equation

    A a=0,
    a_j|s=0=0 for j=0,...,32,
    a_33|s=0=b,       a_j=partial_s^j a.                 (3)

B446's invertible order34 coefficient supplies the analytic CK solution for sufficiently small h. Let w=M a; right composition gives Lw=0 exactly. Coefficients and the surface are base-translation invariant, so analytic uniqueness preserves the prescribed character. For imaginary lambda, complexify the real equation and adjoin the conjugate solution.

Normal-order M as sum[j=0..34] M_j(s,z,partial_z) partial_s^j. The trace is

    w0=M34 a34+M33 b.                                    (4)

All mixed derivatives with normal order<=32 vanish because those Cauchy data vanish as functions on the surface. M34=Q(P,q), so Pi M34 a34=0 **exactly**; no bound on the unknown a34 is needed for the image value.

In B446's ordered division formula a term with kappa power r has differential order34-r. Thus only r=1 contributes the kappa-dependent part at normal order33. It is -kappa B(P,q). The r=0 terms also contribute geometry derivatives and mixed normal33/tangential1 derivatives. Those terms are independent of h and bounded at z0 on the fixed finite extension family. Terms with higher kappa powers have order<=32 and vanish on(3). Therefore

    Pi w0(z0)=kappa a_m q^m P_im^-1 b(z0)+R b,
    h Pi w0(z0) -> a_m q^m P_im^-1 b(z0).                (5)

R includes derivatives of the chosen extension and is a finite-dimensional bounded map at the point. It is not discarded. Equation(5) holds on the complexification as well, for fixed lambda. The limit is invertible on im P. Hence the finite point-evaluation map is an isomorphism for sufficiently small h. Solving this finite system realizes any prescribed projected value at z0. The corresponding actual fields are linearly independent since their projected point values are.

**What is not proved:** along the whole surface R is a tangential differential operator. A large zeroth-order kappa coefficient alone does not invert it on an unspecified function space. For example kappa+partial_z has the nonzero analytic kernel exp(-kappa z). This blocks the false inference from(5) to unrestricted Cauchy-trace realization. The kernel part of w0 is not freely prescribed either.

The result is local, nonnull and sufficiently-small-h. No numerical h=1/12 threshold, global regulator or norm estimate is supplied.

## 4. Common-domain metric compatibility consequence

For fixed h, lambda and this finite basis, take one common analytic neighborhood for all homogeneous germs. Apply B446's nonlinear connection construction jointly if an actual parameter family is needed. Only afterward choose a fixed ordinary small fibre region V inside the common neighborhood. The original integrated metric map on these homogeneous fields has ten complex rows at a complex character. Therefore its kernel has complex dimension at least

    122850-10=122840.                                    (6)

For real lambda the same statement is real-linear; for imaginary lambda, adjoining conjugates gives real fields. This is a lower bound for **coupled linearized tangents with basic metric variation zero**, not an assertion of nonlinear coupled solutions. No physical degrees-of-freedom count follows. Independence of the fields holds as germs and on every smaller nonempty open region in their connected analytic domain; it does not require a different V for each vector.

Equation(6) is not a reason to keep extending finite-order counts. The rank of the map into the ten metric rows could still be only six or less on an added subfamily. The substantive next question is its image, not its kernel dimension.

## 5. Exact value/first-jet recipe for that response

Normal-order the auxiliary operator, including all tangential differential coefficients:

    A=A34 partial_s^34+sum[j=0..33] A_j partial_s^j.

A34 is an invertible multiplication matrix. On(3), A a=0 and its normal derivative determine

    a34=-A34^-1 A33 b,
    a35=-A34^-1[(partial_s A34+A33)a34
                      +(partial_s A33+A32)b].             (7)

Here A33 and A32 are operators in z, so their action includes tangential derivatives of a34 and b. Coefficient derivatives and products retain order. All lower terms disappear at this particular initial surface because of the zero lower Cauchy data; they have not been removed from the auxiliary equation.

Together with(4), the reconstructed first normal derivative is

    partial_s w|0=M34 a35+(partial_s M34+M33)a34
                         +(partial_s M33+M32)b.            (8)

Tangential derivatives of w0 are obtained by differentiating(4), including every coefficient and projector derivative. Equations(7)–(8) fix the point jet; they do not declare a35 an independent datum.

The original mixed metric variation from [primitive blocks §3](d2-primitive-blocks-2026-12-12.md) and B438 §4 uses w and D_B w. At a fixed character, base integration by parts replaces base derivatives by their character multipliers, with original signs. Thus w and its first fibre derivatives suffice for its pointwise density. Integrating over V requires the actual fields on V, not just their values at z0.

The next test is to evaluate these original densities for the four temporal metric tests h00,h0i and project the full ten-row responses into the cokernel of the existing six-column map. A pointwise nonzero complementary minor could then be transferred to a common small V as in B438. Such a minor is **not computed here**. Pure gauge principal symbols, arbitrary point values or generic covariance do not supply it. Fixed-regulator flux and the full weak variation must remain; no capped Ward classification is reopened.

## 6. Verification and continuation

The [probe](../../tests/program-focus/d2_image_values_probe.py) and [certificate](../../lab/process/d2-image-values-certificates.json) pass42 exact controls: polynomial inversion on all seventeen squared-eigenvalue blocks; both normal-sign companion controls with a zero block; differential-order/kappa bookkeeping; mixed-jet survival; auxiliary and reconstructed first-jet recurrences; and point-versus-surface and metric-rank countercontrols. The scalar variable-coefficient controls verify the recipe, not native moment entries. Native applicability rests on the cited full operator and CK proof. See [independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-image-values-review.md).

Next: evaluate a complementary native metric-response minor using(7)–(8), retaining lower terms and the fixed regulator. Until then the additional four response directions, controlled right inverse, exact nonlinear metric stationarity, full L2 and E1 readiness remain UNDETERMINED. Eight full obligations remain; U03 deferred; E1 unspent; LC455 precedence. Counter453->454 and LB295->296, bets unchanged.
