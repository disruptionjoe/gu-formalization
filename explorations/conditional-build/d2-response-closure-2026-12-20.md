---
title: Mixed principal constraint responses close only after retaining all twelve image amplitudes
status: exploration
doc_type: structural-result
created: '2026-12-20'
basis_revision: c3df97c08b10e86dafee62690415929f7f76b013
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Determine minimal principal response enlargement after the mixed null-factor obstruction.
actual_delta: ESTABLISHED joint response ranks 8,9,11,12; each null response ranks 5,6; actual differential closure UNDETERMINED.
class_covered: Native19-dimensional P0/P1/P10 imaginary connection principal module, normal kernel7/image12, real zero-matter D2 small-h germ; fixed point and fixed normal split.
premises:
- explorations/conditional-build/d2-mixed-factor-2026-12-19.md
- explorations/conditional-build/d2-variable-jets-2026-12-19.md
source_bridge:
  status: conditional
  reason: Native principal-module response calculation only; not an actual solution domain or SOURCE identification.
kill_condition: Exact failure of module authentication or closure identities defeats the stated finite response classification only.
---

# One null direction closes cheaply; the mixed plane retains every image amplitude

**ESTABLISHED:** on the already-owned19-dimensional native principal module, the minimal joint row space containing both constraint symbols and closed under the two image principal generators has dimension12, the entire image-amplitude dual. Its ranks are **8→9→11→12→12**. At each of the two null directions separately the corresponding sequence is **5→6→6**. The previously invisible null witness becomes visible in its first response.

**UNDETERMINED:** an enlarged first-order differential formulation, preservation by actual varying/lower coefficients, actual local solution realization (L1), full coupled constraint/domain preservation (L2), and the physical domain. No U01 obligation closes. This is a size and structure result for a proposed enlargement, not a new no-go against enlarged formulations.

Held K95; K77 unused control. No SOURCE, grade, matrix-cell/intersection, ledger verdict, cap, priority, bet or physical-choice change.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. No literature or toy result is transferred.

program_target: LB-CLASS; tier: T2; expected_delta: native response closure; actual_delta: ESTABLISHED finite classification, actual domain UNDETERMINED.

```gu-typed-objects
result: minimal principal response row-space closure
carrier: native P0/P1/P10-invariant imaginary connection module W19 with normal image R12 LAYER=ambient CHIRALITY=N/A
pairing: inherited indefinite trace/form structure; rational coordinate algebra ON=principal-connection-module
real_structure: global i times real Clifford grades0,3 mod4
grading: normal kernel/image, not physical gauge reduction
action_owner: repository-construction -- unchanged D2 own-wedge small-h germ
target: response enlargement for computational constraint readouts MAP-TYPE=intertwiner
```

## 1. Selection and reuse

Ordinary B424/LB273 continues U01 L1/L2 after LC423. The mixed-factor owner already established the obstruction to S(eta)=F(eta)D(eta), including a null vector with D w=0 but S w nonzero. Repeating that test or the separate-axis factor would not advance L1. The ready bounded follow-up asks how much additional principal response must be retained. It does not invent an assembled actual lower matrix on this module, since that invariance is not owned.

[Preregistration](../../lab/process/d2-response-closure-preregistration-2026-12-20.json) was published at `5dbb57da6` before computation; E/R/U=.80/.02/.18. The cap is13 iterations in12 image amplitudes for one joint closure and two fixed null-direction controls. This classification is a prerequisite diagnostic, not a matrix-cell discriminator. Existing action/domain hosting remains required. U03 is deferred and E1 remains unspent.

The new [probe](../../tests/program-focus/d2_response_closure_probe.py) reuses the previous exact certificate; the previous native sparse probe is replayed separately. No new seed, normal, direction, projection, lower matrix, or physical readout was selected after the result.

## 2. Exact objects and closure

Use the mixed-factor owner's bases K and V for the normal kernel and image of A=P0|W. Write Kc,Rc for coordinate extraction in U=[K,V], Pi=K Kc, Q=I-Pi and G for the group inverse of A. Then GPi=PiG=0 and AG=GA=Q. Let P1,P10 be the certified native matrices and define

    Dj = Kc Pj V,          Hj = -Rc G Pj V.                 (1)

Hj is the image-to-image **first-order principal part**, not the full eliminated generator. For eta=x e1+y e10 put Deta=xD1+yD10 and Heta=xH1+yH10. The previous quadratic constraint residual Seta obeys

    Deta Heta = -Kc Peta G Peta V = -Seta.                 (2)

Here V Rc=Q and QG=G; the equality is verified as a polynomial in x,y. This is why the first response detects the previous witness. It does not identify the constraint with a physical observer output.

Let W0=rowspan(D1,D10) in the12-dimensional image dual, and iterate

    W(n+1) = Wn + Wn H1 + Wn H10.                         (3)

Every row in Wn is a linear combination of constraint rows multiplied by words of length at most n in H1,H10. Consequently a stable Wn is the smallest simultaneous invariant row space containing W0. This proves minimality independently of a basis choice. Exact rational row reduction gives

| iteration | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| joint dimension | 8 | 9 | 11 | 12 | 12 |

The certificate records the selected rows and exact induced generators Fj with W Hj=Fj W. Since W has full row rank12, its joint kernel is zero: on this module the joint principal response data determine every image amplitude. This concerns closure under both separate generators, a stronger requirement than closure at one fixed covector; it is not a classification of every possible microlocal formulation.

## 3. The null controls and the quadratic term

For eta=e1±e10, repeat (3) with Deta and Heta alone. Both ranks are5→6→6. Thus only one independent response row is missing at either individual null direction. The plus witness w from the predecessor obeys

    D+ w=0,
    D+ H+ w=(0,240,0,240,240,0,0).

The minus witness is also checked. Omitting the response therefore fails an exact native control, rather than merely losing a numerical rank tolerance. The6-dimensional single-direction closure does not supply a common6-dimensional mixed-plane closure.

In a finite model restricted to this module, a kernel reconstruction matrix M yields the quadratic image term

    T_M(eta)=Rc G Peta K M Deta.                           (4)

Any row space containing Deta has a kernel annihilated by T_M, for **every**7×7 M. Hence this term introduces no additional amplitude visibility beyond the already-retained Deta. The probe verifies all49 matrix-unit cases on the joint kernel (which is zero once closure is complete); the informative general argument is the rightmost factor Deta, not that vacuous final-kernel check. The same49 matrix-unit cases are also verified on each nontrivial6-dimensional null-channel kernel. Equation(4) is not an assertion that the actual C_h inverse preserves W. Actual inverse/frame/lower terms may leave the module; the full system is much larger.

Critically, T_I(e1) is nonzero. Enlarging a row space is not lowering differential order: the retained response variables still carry tangential derivatives, their compatibility equations must still be imposed, and coefficient derivatives have not disappeared. A finite number of amplitudes never by itself proves a Cauchy estimate. No actual M, physical norm or boundary law is supplied here.

## 4. Consequence for the checkpoint

This closes the finite principal-response sizing question on this module. It shows why correcting only a null-channel response does not produce a small joint reduction. It supplies an exact target for an enlarged formulation, but does not build that formulation. The prior mixed-factor obstruction and the unique formal-jet theorem stand unchanged.

The next useful L1 discriminator is a same-action variable-coefficient estimate or a genuine enlarged differential system **with derivative compatibility and lower terms retained**. On this diagnostic, a small common response quotient is unavailable; retaining all12 image amplitudes is an honest starting point. Do not spend another run rediscovering these principal ranks or treating the finite closure as convergence. The full real-metric integrated constraints remain a separate L2 burden. No evidence yet makes E1 attemptable.

## 5. Verification and accounting

The previous15 native checks pass; the new22 exact checks pass generation and deterministic replay. Certificate: [exact row closures](../../lab/process/d2-response-closure-certificates.json). T2 review: [specialist review](../../lab/process/hostile-reviews/2026-12-20-d2-response-closure-review.md). These are exact computational checks and internal review, not a Lean proof or external certification.

Outcome ESTABLISHED for the stated finite classification, with actual domain UNDETERMINED. Forecast Brier .0728. Counter424→425, LB273→274; both active bets9/24 unchanged, nextLC427. Eight open U01 obligations remain. No matrix-cell/intersection/shrinkage, SOURCE or ledger movement.
