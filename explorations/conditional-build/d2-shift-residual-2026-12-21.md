---
title: The actual natural shift family has a quadratic metric residual
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 0e2a5aa9ebd7b665d37c414bede1b3b33ef6ee8f
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test the original metric equations on the actual natural shift connection family.
actual_delta: ESTABLISHED nonzero quadratic shift-amplitude leading coefficient and sequential small-coupling failure of this particular uncompensated family; coupled existence remains UNDETERMINED.
class_covered: Native zero-matter natural shift family with N=1 and b=(epsilon exp(t),0,0), original fixed local fibre regulator, analytic small-h branch, all ten basic metric variations.
premises:
- explorations/conditional-build/d2-longitudinal-lift-2026-12-21.md
- explorations/conditional-build/d2-longitudinal-metric-2026-12-21.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Actual reconstructed-action connection family tested against its original metric row; not SOURCE or physical admission.
kill_condition: No native class kill; compensated families, other shift profiles and singular-small-h corrections remain untested.
---

# A shift can pass the linear test and fail at quadratic order

**ESTABLISHED:** on B473's actual natural connection family with

    N=1, b=(epsilon exp(t),0,0),
    g00=-1+epsilon²exp(2t), g01=epsilon exp(t), gij=deltaij,

the original metric row has a nonzero quadratic-amplitude coefficient. At the existing point y*=diag(-1,4,9,16), the coefficient of h epsilon² in the 11 row is **99/2**, with the whole action normalized -ReTr/128 and the native volume divided out. The other nine rows vanish at this tested order and point.

The connection equation is solved exactly by the natural family. Its metric equation is not: the nonzero coefficient gives actual nonstationarity after fixing a sufficiently small original regulator, then a suitable small nonzero amplitude, then sufficiently small nonzero h. **UNDETERMINED:** a compensated all-ten-row solution and full L1/L2 preservation. No full-native route, physical state or arbitrary shift profile is excluded.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix, ledger, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: original metric residual of an actual natural shift connection family
carrier: native primitive metric and connection fields, zero matter LAYER=ambient CHIRALITY=N/A
pairing: original weak metric variation with -ReTr/128 whole-action normalization ON=coefficient-per-native-volume
real_structure: real native K95, real analytic local shift and own-wedge branch
grading: coupling and shift amplitude, not a canonical or physical mode count
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: actual connection solution to original ten-row metric residual MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: actual-family metric test;
actual_delta: ESTABLISHED nonzero quadratic coefficient and scoped actual consequence.

## 1. Prospective test and the missing question

[Preregistration](../../lab/process/d2-shift-residual-preregistration-2026-12-21.json) was published at `a2e80d1c7` before calculation. E/R/U=.70/.01/.29, one attempt, at most40 grouped controls, one point and profile. This tests an actual family rather than constructing another formal compensation matrix.

[B473](d2-longitudinal-lift-2026-12-21.md) proves E_T(g,T_g)=0 for the finite flat lapse/shift family, with the full affine/spin adapter included. [B474](d2-longitudinal-metric-2026-12-21.md) finds zero linear shift columns in the leading metric coefficient at the selected point/frequency. Those zeros leave quadratic shifts untested. [B476](d2-spatial-compensation-2026-12-21.md) checks a different, leading lapse/spatial compensation and is not repeated here.

## 2. Why the leading coefficient tests the original metric row

On a fixed compact chart, B473's actual field is jointly analytic in h and the finite shift jets, and

    T_g(h)=-h J(g)+O(h²), J=-Einstein_G.

The same-action algebraic leading connection equation vanishes at T1=-J. Hence the order-h first variation of the eliminated density equals the **original partial metric variation**, including tests leaving the flat family. Derivatives of the eliminated field multiply that vanishing leading connection equation. The connection boundary potential is quadratic in T and its variation and starts at h² in this regular substitution. No metric/reference boundary term is dropped.

The order-h density is the owned expression

    L1(g)=(1/2)[Ric_G²+(5/2)R_G²] dmu_G,
    G=Q^t diag(y,K_y)Q, Q=[[I,0],[-C,I]],
    C_mu=Gamma_mu(g)^t y+y Gamma_mu(g).

All ambient coordinate derivatives of G, including fibre derivatives, are retained. det Q=1 makes native volume independent of the basic metric at fixed y. There is no fibre integration by parts. Away from this actual family the inverse-coupling elimination is only formal; actual-family analyticity is what supports the conclusion in section5.

## 3. Cubic jet with the nonlinear metric chain retained

Use three independent square-zero variables a,d,z. The test has character exp(-2t), while the two shift copies each have exp(t):

    g = eta + a exp(-2t) E_alpha
            +(d+z) exp(t) S01 + 2dz exp(2t) E00.

The dz term is required by g00=-1+b²; dropping it computes a different, non-flat family. Extract the a d z coefficient of L1 and divide by2 to obtain the coefficient of a epsilon² for b=epsilon exp(t). Test characters extract the weak temporal differential coefficient; they do not introduce noncompact admissible variations or a boundary prescription. Compact tests can subsequently detect the resulting nonzero local row.

The probe extends the owned coordinate-curvature calculation to eight dual components. Matrix inversion uses every subset partition, including triple mixed terms. It constructs all first and second ambient derivatives, Christoffel coefficients, their derivatives, Ricci and both curvature contractions. Independent inverse, connection-trace, reversed-Ricci and raised-index contraction controls remain active.

Spatial reflections fix eta and y*. A shift in direction1 changes by the sign s1, so its quadratic character is trivial. Only the four diagonal metric tests can pair with it. This covers the six off-diagonal zero rows by naturality, with two of them computed directly as controls. No assumption of restricted metric variation is made.

## 4. Result and discriminating controls

In slot order (00,01,02,03,11,12,13,22,23,33), the coefficient of h epsilon² is

    (0,0,0,0,99/2,0,0,0,0,0).

The mixed a d z derivative in the 11 row is99. If the nonlinear dz E00 chain is incorrectly omitted, it becomes495/8, or495/16 after division by2. The error control therefore changes the answer and is rejected.

Along the untested pure shift directions (no metric-test variable), every computed scalar-curvature and leading-density perturbation vanishes, including the dz coefficient: the base metric is flat and the natural ambient geometry retains its scalar invariants. This is compatible with the nonzero 11 row, because that test leaves the flat family. Stationarity of the action restricted to the flat family does not prove unrestricted metric stationarity.

Publication validation also refreshed the frontmatter population for the B476 and B477 additions. The earlier B476 frontmatter check preceded staging its new note; the staged inventory mismatch was caught here. Exact comparison verified no other status mapping changed.

Eight grouped controls cover noncommuting dual inverse, agreement with the owned two-variable algebra, polarization factor2, reflection characters, four diagonal cubic jets with flat-family invariants, two forbidden off-diagonal coefficients, and omission of the nonlinear chain. The exact certificate is replayed; the geometry/analytic transfer is independently reviewed, not inferred from a finite sample.

## 5. Transfer to the actual family: order of choices

The 11 quadratic coefficient is smooth in y and positive at y*. Its original-volume integral therefore stays nonzero on every sufficiently small ordinary fixed ball V about y*. Normalize only for reporting, not by changing the action. Choose one such V inside a common branch chart.

Let F_V(epsilon) be the leading-h coefficient of the original integrated 11 metric row at a fixed local time. It is real analytic in amplitude. Its quadratic Taylor coefficient is nonzero, so F_V is not identically zero. The zero-amplitude background is stationary. Thus one can choose sufficiently small nonzero epsilon with F_V(epsilon)!=0 (indeed the zero at0 is isolated). Pointwise linear zeros need not persist on an arbitrary finite regulator; their possible contribution does not invalidate this argument.

Now hold V and epsilon fixed. Actual-family analyticity gives

    E_g,11(g_epsilon,T_g(h)) = h F_V(epsilon)+O(h²).

For sufficiently small nonzero h this is nonzero. Smoothness gives a compact local test detecting it. The conclusion is actual failure of this particular uncompensated connection family to satisfy the original metric equation in that order of choices.

There is **no** uniform rectangle of all small (h,epsilon), numerical threshold, held-coupling h=1/12 claim, classification of all shift profiles, or exclusion of compensating connection/metric fields. The original fixed regulator is not preserved by a time-dependent natural shear. No covariance argument is allowed to discard its face contributions.

## 6. Continuation and bookkeeping

[Probe](../../tests/program-focus/d2_shift_residual_probe.py), [certificate](../../lab/process/d2-shift-residual-certificates.json), [independent review](../../lab/process/hostile-reviews/2026-12-21-d2-shift-residual-review.md).

This removes the shortcut from zero linear shift columns to actual coupled solutions. The next useful construction must correct the original nonlinear all-ten-row residual on a controlled common domain; repeating the same natural profile or another pointwise rank is not that construction. B454's homogeneous connection correction remains available, but its frequency/domain control and nonlinear use are still obligations.

Outcome ESTABLISHED, Brier .1742. Counter477->478, LB313->314; Joint16/24 and Merge15/24 unchanged, LC479 next. Eight full U01 obligations remain, zero additions/closures. U03 deferred; E1 unspent/not ready. Shared action/domain object sharpened; physical-state, SOURCE and ledger implications remain UNDETERMINED. No new physical datum or priority effect.
