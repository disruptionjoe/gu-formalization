---
title: Certified frequency coefficients of the actual native image evolution
status: exploration
doc_type: structural-result
created: '2026-12-22'
basis_revision: 32c41a96ca29abd1b94da17eab08bef9684a3d19
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Evaluate the native image generator with full lower-term and background errors.
actual_delta: ESTABLISHED image-generator and kernel-reconstruction enclosures with true-background errors.
class_covered: Native zero-matter D2 Hom_SO3(W196,Ereal), B484 dilation frame at rho1 and B500 shared positive small-coupling interval.
premises:
- explorations/conditional-build/d2-frequency-connection-2026-12-21.md
- explorations/conditional-build/d2-label-transport-2026-12-21.md
- explorations/conditional-build/d2-background-oracle-2026-12-21.md
- explorations/conditional-build/d2-kernel-inverse-2026-12-22.md
source_bridge:
  status: conditional
  reason: Reconstructed native connection descriptor; no original regulated metric inverse, SOURCE or full coupled-domain transfer.
kill_condition: A coefficient enclosure does not prove an output inverse or nonlinear convergence.
---

# The actual image generator is now an error-controlled callable operator

**ESTABLISHED in the declared class:** evaluate all three frequency coefficients of the native image generator, together with the kernel reconstruction, with explicit errors for the complete stationary background. The implementation retains the geometric lower map, label transport, mass term and normal group inverse. The computational control uses the full owned W196 initial family, not an eleven-column closure.

**UNDETERMINED:** the original integrated metric-response inverse, fixed-parameter mixed-response estimate, nonstationary inverse and nonlinear L1/L2. Eight full U01 obligations remain. U03 deferred; E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: actual native image-generator coefficient enclosures
carrier: full Hom_SO3(W196,Ereal), normal image and reconstructed kernel LAYER=ambient CHIRALITY=N/A
pairing: original native Hodge mass identification ON=connection-forms
real_structure: primary-minus real coefficients, complex frequency allowed after polynomial evaluation
grading: normal kernel/image, not gauge reduction or particles
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: frequency-polynomial native image generator MAP-TYPE=linear-operator
```

program_target: LB-CLASS; tier: T2; expected_delta: actual image-generator coefficients; actual_delta: ESTABLISHED actual image-generator enclosures.

## 1. Registration and scope

B501, ordinary LB-CLASS after B500, uses [preregistration](../../lab/process/d2-image-generator-preregistration-2026-12-22.json), published at `2f4c5bb79` before computation. E/R/U=.70/.02/.28, readiness-informed; cap55 grouped controls. The fixed recorded input is r=P(n)^2 I on all196 labels, h=hmax/2 from B500. Only approximation orders may increase within the preregistered cap; the physical input, coupling and readout are not fitted.

B484 already gives the formal frequency-polynomial descriptor; B498 supplies actual G_W; B497 the full background with a tail; B500 the normal projectors, group inverse and kernel inverse interval. New here is their executable composition with explicit error propagation and a native full-family control. This does not repeat the formal elimination as a new theorem.

## 2. Actual operator, with conventions fixed

Use P=P(n), Pi the **kernel** projection, J=I-Pi the image projection, and Q=P# the normal group inverse. This Pi convention is explicit because older notes use different projection names. Let

    L=G_W+V_Tstar,  S=P(dt),
    C=h^-1 I+Pi L Pi on ker(P).

All values are in the B498 rational representative and B484 transported dilation frame at rho1. Here mu=lambda; away from rho1 the owned variable is mu=lambda sqrt(rho). For image input r, reconstruct

    q0=-C^-1 Pi L r,   q1=-C^-1 Pi S r,
    q(mu)=q0+mu q1.

The normalized image generator is h times B484's A0+mu A1+mu²A2. Its coefficient actions are

    b0=hA0 r=-Q[r+h L(r+q0)],
    b1=hA1 r=-h Q[S r+L q1+S q0],
    b2=hA2 r=-h Q S q1.                             (1)

Q annihilates the kernel, so writing an additional J before Q makes no difference. The image mass term r is retained; the kernel mass terms vanish under Q, not by omission. Frame derivatives already belong to G_W. No parallel-frame replacement is made.

For a polynomial frequency evaluation the enclosure is

    ||hF(mu)r - sum_j mu^j b_j,approx||
       <= e0+|mu|e1+|mu|²e2.                       (2)

This supplies coefficient evaluation. It does not assert that pointwise errors can be integrated along an arbitrarily long path without a propagator estimate.

## 3. Residual-based kernel errors

Fix an actual Picard approximation T_n and its transported error epsilon. Set L_n=G_W+V_Tn and d=2Bnew epsilon, so ||L-L_n||<=d. Let p0 bound ||Pi||, p# bound ||Q||, and

    c=h/(1-h Rbound),   ell=||G_W||_bound+2Bnew Ctransport,
    s=||S||_bound,

using B500's shared interval and coefficients. Thus c bounds the true kernel inverse and ell bounds the full L, including the true background.

Compute approximate kernel states a0,a1 by a finite Neumann series for L_n, with sources Pi L_n r and Pi S r. Evaluate their actual finite residuals

    eK0,raw=a0/h+Pi L_n a0+Pi L_n r,
    eK1,raw=a1/h+Pi L_n a1+Pi S r.

Then

    eK0=c[||eK0,raw||+p0 d(||a0||+||r||)],
    eK1=c[||eK1,raw||+p0 d||a1||]                    (3)

bound ||q0-a0|| and ||q1-a1||. This follows by applying the true inverse to the true residual. Only one projection factor is needed here: a_j is already a kernel vector. It does not assume the old coarse Neumann-tail bound is sharp.

The source error in eK0 is essential: replacing Tstar changes both the inverse and Pi L r. The Pi S r source is independent of the stationary background. This distinction prevents the common error of carrying only the inverse's uncertainty.

## 4. Image coefficient errors and executable interface

Use (1) with L_n,a0,a1 to obtain approximate b_j. Equations(3) imply

    e0=h p# [ell eK0+d(||r||+||a0||)],
    e1=h p# [ell eK1+d||a1||+s eK0],
    e2=h p# s eK1.                                  (4)

All are explicit rational bounds for rational inputs. No omitted V term is declared zero in the true operator. In particular T0=0 is allowed as a numerical approximation only while its entire certified background error is retained in (3)-(4).

`ImageGenerator.finite(r,h,n,terms)` returns coefficient arrays, kernel arrays, error bounds and exact approximate descriptor residuals. It checks the full image/intertwining input conditions. It factors known scalar powers of h before polynomial native actions, by exact linearity, to avoid performing costly Clifford arithmetic on needlessly large denominators. This does not replace the operator by an asymptotic expansion.

`apply(r,h,tolerance)` increases Picard and Neumann orders until all five bounds are below tolerance. B497 convergence, B500 uniform contraction and finite-dimensional continuity prove termination for rational input in the declared interval. Arbitrary precision need not be cheap. The certificate controls one fixed input; generality follows from the full-domain formulas and bounds, not a sampled basis.

## 5. Native control and remaining work

The registered native input is the full map r=P(n)^2 I that supplies B482's original ten labels and the extra B493 label. All columns and output grades are available. The control checks H-equivariance, reality and image membership for every coefficient, kernel membership of a0,a1, and substitutes the coefficients back into the original approximate image row before claiming the true-background enclosure. The all-covector Pi S Pi=0 identity is reused and checked on the reconstructed states. The original mass term is tested against Q P² I=P I.

A coordinate with |b_j,approx|>e_j certifies a nonzero coefficient of the **actual** operator at the recorded finite coupling. This is not an extrapolation from a leading-h term. The certificate reports separately which degrees pass that discriminator; an error interval containing zero is not a vanishing result.

The fixed coupling remains inside B500's extremely conservative hmax approximately5.42e-564. Nothing here improves that range or reaches h=1/12. The output arrays concern h times the generator; removing the normalization divides their errors by h.

Next: use these actual image coefficients and kernel reconstruction in the original regulated metric-response calculation. The W tensor W forced mixed system requires its own label action and kernel bound; W196 results cannot silently supply them. Its existence is already typed by B493, but its complete numerical implementation and the nonlinear estimate remain open. No propagator, integrated determinant or full U01 obligation is claimed here.

## 6. Acceptance

The producer passed 24 exact checks using the first registered accuracy level: Picard0 with one Neumann term at h=hmax/2. The three coefficient arrays have 21141, 10935 and 3673 nonzero entries respectively. A coordinate in **each** degree 0, 1 and 2 exceeds its complete true-background error bound, so both nonconstant coefficients are certified nonzero. The finite residual bound improves at least one inherited kernel estimate. Picard0 does not discard the actual background: its entire error remains in the certificate.

The [certificate](../../lab/process/d2-image-generator-certificates.json) records the exact rationals, witnesses, supports and dependency hashes. The [probe](../../tests/program-focus/d2_image_generator_probe.py) replays it without rewriting it. The independent [T2 review](../../lab/process/hostile-reviews/2026-12-22-d2-image-generator-review.md) accepted the formulation conditional on execution and validation. Deterministic replay matched the certificate exactly. Forecast, program-focus, routing, frontmatter and changed/public-path gates passed; protected matrix fields and bet bytes are unchanged. No Lean or external-expert certification is claimed.

Validation resumed December25 without changing the preregistered input or criterion. The full U01 obligation count remains eight; this result closes a descriptor implementation step, not a full local solution/domain obligation.
