---
title: Native metric forcing leaves the invariant clock source sector
status: exploration
doc_type: structural-result
created: '2026-12-20'
basis_revision: 654236ca69a55675ab4af75d4740b1016c3ef027
program_target: LB-CLASS
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide whether the actual basic-metric source is closed in the existing clock symmetry sector.
actual_delta: RULED OUT universal G0-invariant metric-source closure; ESTABLISHED rank6 top-jet source with four gauge kernel amplitudes; full coupled L2 UNDETERMINED.
class_covered: Native D2 real zero-matter homogeneous small-h background, real basic metric time profiles, connection Euler source at t0 on rho1, fixed basic eta and clock dt.
premises:
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-clock-mode-2026-12-20.md
- explorations/conditional-build/d2-clock-analytic-2026-12-20.md
source_bridge:
  status: conditional
  reason: A native source-closure obstruction in one auxiliary symmetry sector, not an exclusion of D2 solutions or SOURCE.
kill_condition: A native correction to the mixed Euler source or its primitive-variable typing invalidates the inference; changing the target sector requires a new bridge.
---

# A source test before transferring the clock estimate to metric feedback

**RULED OUT:** arbitrary real basic-metric perturbations cannot be treated as sources in the fixed G0-invariant clock sector. An actual analytic perturbation gives a connection Euler source that is zero at one point and nonzero at another point of the **same** clock orbit. Its first two time derivatives vanish at the test time, so this is an exact source test including all lower terms, not an asymptotic high-frequency guess.

**ESTABLISHED:** at the declared off-section point, the top temporal source map has rank6 on the ten basic metric amplitudes. Its kernel is exactly the four amplitudes with at least one time index. Those are the principal pure-base-gauge amplitudes for dt; this does not show that their full lower-order source vanishes or that they solve the coupled system.

**UNDETERMINED:** a solution of the real forced connection equation, preservation of the fibre-integrated metric row, a larger source-compatible domain, general L1/L2 and E1. The successful imaginary clock solution family is unchanged. No cap, physical choice, matrix cell/intersection, SOURCE status, grade, ledger verdict, bet or priority changes. K95 held; K77 unused control.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. The source and clock target both belong to D2; no transfer from W2 or a standard-gravity comparator is assumed.

program_target: LB-CLASS; tier: T1; expected_delta: native L2 source closure; actual_delta: RULED OUT universal closure in the fixed G0 target, full coupled system UNDETERMINED.

```gu-typed-objects
result: source-sector obstruction and exact top-jet kernel
carrier: real basic symmetric metric variations on X4, native connection-dual 13-forms on Y14 LAYER=ambient CHIRALITY=N/A
pairing: native primary-minus real trace/wedge pairing, common nonzero frame volume suppressed only in rational certificates ON=connection-dual-fields
real_structure: real basic metric amplitudes and real Clifford grade1 Euler source; previous clock solution carrier imaginary
grading: temporal derivative degree3 and G0 invariance, not a physical gauge quotient
action_owner: repository-construction -- unchanged D2 own-wedge zero-matter homogeneous small-h branch
target: primitive metric-to-connection forcing into the invariant clock source space MAP-TYPE=intertwiner
```

## 1. Selection, prior ownership and frozen test

B434/LB282 follows [B433](d2-clock-analytic-2026-12-20.md), which completes the sufficient ordinary Fourier-analytic estimate in the **imaginary** clock sector. Repeating principal seed or exponent tests would not supply L2. The strongest alternative is general tangential L1; the present source test is cheaper and directly tests an unproved input needed to reuse the completed estimate for metric feedback.

[Preregistration](../../lab/process/d2-clock-metric-preregistration-2026-12-20.json) was published at `f8f8b8750` before new evaluation. E/R/U=.05/.80/.15 for universal source closure, explicitly verification-informed by older section/off-section results. One same-orbit pair, all ten amplitudes, fixed spatial-isotropic witness first, at most50 grouped controls. No ready class-hosting cell is decided; the outcome sharpens the domain bridge upstream of the scoreboard.

Reuse query `metric clock source G0 mixed symbol` gave no literal index match; targeted inspection of the clock owners, principal-order owner and path-dependencies supplies the actual coverage boundary. The [principal-order owner §4](d2-principal-order-2026-12-13.md), as held at `654236ca6`, already proves the source formula and section vanishing and computes rank6 at a different off-section point. Those are not new discoveries here. [Clock mode §§1–4](d2-clock-mode-2026-12-20.md), same revision, supplies G0 and actual imaginary-sector closure. No prior clearance was found in that declared search surface for **real metric forcing into this G0 target**. This is not an exhaustive repository-absence claim.

The new delta is (i) a same-rho orbit comparison, (ii) an actual analytic jet isolating the native source, and (iii) the consequent failure of the automatic L2 transfer. The pointwise mixed source is not the fibre-integrated metric row.

## 2. One orbit and the exact native source

Use the same primitive variables and background as the source owner: basic `g0=eta=diag(-1,1,1,1)`, independent fibre metric y, unchanged real homogeneous Tstar(h), zero matter and independent bars. Set t=x0, ell=dt and rho=-y^-1(ell,ell). The connected clock group G0 acts by

    (x,y) -> (A x+b, A^-T y A^-1),
    ell A=ell, ell b=0.

At t=0, x=0, take

    y0=eta,  y1=diag(-1,2,3,4),
    A=diag(1,1/sqrt(2),1/sqrt(3),1/2).

A belongs to G0, sends y0 to y1, and rho=1 at both. It is connected to the identity by positive diagonal scalings. It does **not** preserve the fixed basic eta. The homogeneous fixed-metric geometry has the larger affine symmetry used by the clock construction; it does not follow that its derivative with respect to the primitive basic metric retains that symmetry with the basic perturbation held fixed.

The owned leading connection Euler source is

    M3(y,ell)p = -{H, ell wedge b2(p,ell)},                 (1)

where b2 is the native spin lift of the degree2 primitive reference-connection variation, including the moving-frame term. This is the Euler **anticommutator**, not the curvature commutator. At y0, b2 and M3 vanish for every p. Coefficients of temporal order at most2 retain all geometric, mass and Tstar terms; none is silently dropped below.

Use an actual basic variation

    delta g(t) = f(t) p,  f(t)=t^3 exp(-t^2)/6.             (2)

Then f(0)=f'(0)=f''(0)=0 and f'''(0)=1. Its small multiples preserve Lorentz signature near the background. It is entire and Schwartz on the real line; no nonsmooth or distributional time input is needed. For the complete primitive connection Euler derivative at fixed Tstar and fixed fibre coordinate,

    D_g E_T[delta g](0,y) = M3(y,ell)p.                    (3)

Equation (3) follows from the owned mixed order3 expression and this jet, not from replacing the finite-h equation by its leading h coefficient. The degree3 term is independent of h and Tstar. The conclusion applies wherever the owned homogeneous background exists; it supplies no numerical h interval or h=1/12 assertion.

## 3. Exact evaluation and source-sector verdict

The rational adapted frame is the principal-order owner's: diagonal fibre shapes `(1,-1,0,0),(1,1,-2,0),(1,1,1,-3),(1,1,1,1)`, followed by offdiagonals01,02,03,12,13,23; base slots0–3 and fibre slots4–13. Only a common nonzero volume factor is suppressed.

For the preregistered `p=diag(0,1,1,1)`, write `e^(hat a)` for the ascending wedge of all frame covectors except a. At y1 the source is

    (1/8) e^(hat8) gamma1 - (1/6) e^(hat9) gamma2
      + (3/16) e^(hat10) gamma3
      - (1/8) e^(hat1) gamma8 + (1/6) e^(hat2) gamma9
      - (3/16) e^(hat3) gamma10.                           (4)

The native allowed-real test `e8 gamma1`, with gamma1 squared2, has normalized real trace pairing **1/4**. At y0 the same source is zero. Real grade1 uses the previously owned primary-minus convention; no new adjoint or positivity is introduced.

An invariant dual section transports zero to zero. Equations (3)–(4) therefore refute G0 invariance of this actual source, independently of which spin frame represents the transport. Multiplying by the omitted nonzero volume cannot alter that conclusion. Analyticity also makes this a local obstruction near the orbit representative: vanishing on a neighbourhood in the connected analytic orbit would continue to the displayed point, contradicting (4).

The older solution sector is imaginary while this forcing is real. That is already a reason its solver cannot be applied unchanged. The orbit test is stronger: **even if one provisionally enlarges the target to allow real values with the same G0 symmetry, this source is still outside it.** No existence or invertibility theorem on that real enlargement is asserted.

## 4. Which top-jet amplitudes escape this obstruction?

With amplitude order `00,01,02,03,11,12,13,22,23,33`, the certificate stores the full18-by10 rational source matrix at y1. The first four columns vanish. Six rows on the spatial columns have matrix

    [[0,0,3/8,0,0,0], [0,0,0,0,1/4,0],
     [0,0,0,0,0,3/16], [0,-1/4,0,0,0,0],
     [0,0,0,-1/6,0,0], [1/8,0,0,0,0,0]],

with determinant **3/32768**. Thus the top-jet kernel is exactly

    p = ell tensor v + v tensor ell,  v arbitrary.         (5)

For these pure-base-gauge principal amplitudes the reference curvature and hence b2 vanish on the whole fibre, as the original source owner proves. Consequently (5) is exactly the class with invariant **degree3 source** at rho1: that source is zero. It is only a necessary top-jet filter for the full forcing. Lower jets, compensating connection variation, coupled constraints, time-independent metric deformations and actual gauge reduction remain separate. No physical degree-of-freedom count follows from rank6 or kernel4.

## 5. Defense and surviving constructions

The failed claim is narrowly typed: a fixed basic eta, arbitrary real analytic basic metric forcing, and an unchanged G0-invariant connection-source target. It is not a claim that D2, metric feedback, or L2 is exhausted.

| Proposed escape | What changes and what this run says |
|---|---|
|Retain only the successful imaginary sector|Fixed metric and exact decoupling remain valid; this does not supply real metric L2.|
|Keep only amplitudes (5)|Kills the top source, but full lower-source closure and coupled preservation are UNDETERMINED.|
|Transform eta and the perturbation with the affine map|Changes the fixed-background comparison. Native covariance may then hold; no diffeomorphism anomaly is claimed.|
|Vary the equivariant ansatz together with g0|May produce a jet-dependent transported sector; requires an actual primitive-variable intertwiner and source estimate, not just the fixed clock theorem.|
|Allow non-G0 orbit dependence|Removes the tested target restriction; actual forced local solutions and the integrated metric equation still need proof.|
|Use boundary data to cancel the source|Cannot remove the displayed local differential identity on the unrestricted test core; a newly restricted domain would require its own authority and bridge.|

These distinguish the native fork, alternative sector and boundary-conditioned fork; a standard-GR comparison cannot cancel the native dual coefficient. This run confirms scope and provides a negative control. It does not mark a recovery construction exhausted or consume three defense waves by counting prose.

## 6. Validation and continuation

[Probe](../../tests/program-focus/d2_clock_metric_probe.py) and [certificate](../../lab/process/d2-clock-metric-certificates.json):29 grouped exact controls, including four planted errors; same-orbit mapping, actual jet isolation, ten section zeros, rank/minor, real pairing, cubic homogeneity and commutator-versus-Euler distinction. The proof of the actual-source inference uses the owned differential formula; the controls do not by themselves assemble the full coupled equation.

[Lean lemma](../../Lean/GUFormalization/D2ClockMetric.lean) checks only that zero/nonzero values related by zero-preserving transport cannot be invariant. It does not formalize the native geometry, primitive source or SymPy rank. Required T1 review is recorded in the [review receipt](../../lab/process/hostile-reviews/2026-12-20-d2-clock-metric-review.md).

The next native object is an actual **real** connection response to a basic metric source outside the invariant target, retaining the same primitive variables and the fibre-integrated metric constraint. First type a source-compatible enlargement or transported ansatz; do not assume the imaginary kernel inverse or estimate transfers. General tangential L1 remains independently open. Eight U01 obligations remain; this sharpens L2, adds none and closes none. E1 is unspent and not yet justified. Counter435/LB282; LC435 is due before the next ordinary B slot. December26 checkpoint unchanged.
