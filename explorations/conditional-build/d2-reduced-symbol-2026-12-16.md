---
title: D2 algebraic kernel elimination induces tangential second derivatives
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: e7596f22ea7132052b7b1ff6f970c17f70c9f17f
program_target: LB-CLASS
tier: T2
expected_delta: Exact coupled local substitution and derivative structure after kernel elimination.
actual_delta: ESTABLISHED local differential Schur equivalence and nonzero induced tangential quadratic connection symbol at sufficiently small nonzero h.
class_covered: D2 compatible geometry, zero-matter own-wedge germ, compact local chart with nonnull foliation conormal, full real connection carrier, small h=1/kappa.
premises:
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
source_bridge:
  status: conditional
  reason: Local linearized D2 equation reduction, not a physical domain or SOURCE system.
kill_condition: Failure of exact reconstruction or a retained normal derivative in the off-diagonal connection blocks invalidates the claimed reduction.
missing_object: An admitted coupled reduced domain with well-posedness, current and canonical constraint classification.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Algebraic elimination does not leave a first-order system in every direction

**ESTABLISHED:** the owned algebraic connection-kernel relation gives an exact local differential Schur reduction of the coupled D2 metric/connection equations. The reduced image-connection equation is first order in a chosen nonnull normal **on its remaining connection amplitudes r**, but has a **nonzero tangential second-order connection coefficient** for sufficiently small nonzero h. The normal leading connection coefficient remains invertible on its image. The same equation retains metric derivatives of up to third normal order; the coupled system is not asserted first order.

**UNDETERMINED:** well-posedness on an admitted domain, canonical constraint classification, reduced physical signature and positivity. Neither higher tangential order nor the algebraic substitution proves instability or removes a negative differentiation direction. No numerical h radius or fixed kappa12 result follows.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 unused existing control. Same D2, not the W2 sheets or printed system. No scientific matrix-cell/intersection, ledger verdict, grade, cap, priority, bet or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: exact coupled reduction; actual_delta: ESTABLISHED local Schur equivalence and induced tangential quadratic coefficient.

## 1. Selection, reuse and scope

Ordinary B390/LB248 follows [kernel lower row](d2-kernel-lower-2026-12-16.md), which supplies the full C_h and local inverse. That calculation did not substitute into the complementary and metric rows. The earlier [formal Schur calculation](d2-schur-leading-2026-12-13.md) eliminates a formal whole connection block by its mass expansion; the present reduction eliminates only the exact algebraic normal kernel and retains the image dynamics. These are different operations. Broad P-row hosting still needs its common-domain bridge; no newly owned bridge makes a matrix-cell claim ready.

[Preregistration](../../lab/process/d2-reduced-symbol-preregistration-2026-12-16.json) da5033bb2 was published before computation. Verification-informed forecast E/R/U=.75/.05/.20, not a blind dynamics forecast. All output statuses bind the local class below. No new action, regulator, physical norm, state or boundary realization is selected.

Choose a local coordinate t whose conormal is nonnull throughout a compact chart, and normalize it to n. This foliation is a computational normal split, not an admitted physical clock. Geometry and n are smooth and independent of h. The [own-wedge germ](wedge-shiab-dynamics-2026-11-27.md) is the zero-matter background Tstar(h)=O(h), with compatible reference B. It solves the connection equation; a full metric solution is not presumed. If its metric residual is nonzero, retain that residual in the metric forcing below. Metric perturbations p remain basic on X; connection perturbations live on Y.

```gu-typed-objects
result: local coupled differential reduction and induced tangential quadratic connection coefficient
carrier: basic metric variations and full real u(H)-valued one-forms on Y14 LAYER=ambient CHIRALITY=N/A
pairing: native Hodge mass identification and real trace/top-form variational dual ON=local-linearized-fields
real_structure: primary-minus real connection carrier, faithful complexification for Clifford witness
grading: normal kernel/image, not physical gauge or particle grading
action_owner: repository-construction -- unchanged D2 Sw+SF, own-wedge zero-matter background
target: exact differential Schur substitution MAP-TYPE=intertwiner
```

## 2. Exact coupled reduction, including coefficient derivatives

Use [primitive blocks](d2-primitive-blocks-2026-12-12.md) and the predecessor's raised connection row. Write the linearized equations as

    A p + N t = g,                 M p + L t = f.                    (1)

A,N denote the actual metric Euler operators, including native fibre integration and retained fibre-face contributions, not unintegrated matrices. M and L are the pointwise connection row raised by the native W. On compact interior tests N is the variational transpose of W M; this is not a positive adjoint. Nonzero background residuals are retained in g,f as appropriate. No assertion that arbitrary f,g are physically allowed sources is made.

Let Pi project onto ker P_n along im P_n, Q=I-Pi, and i0,i1 be the inclusions of these smooth subbundles. Write t=i0 q+i1 r and define actual differential compositions

    C=Pi L i0, D=Pi L i1, B=Q L i0, E=Q L i1,
    M0=Pi M, M1=Q M, N0=N i0, N1=N i1.                            (2)

C is exactly C_h from the predecessor, including G_n and V00. It is order zero, with C^-1=h I+O(h²) locally. D and B contain tangential derivatives and lower coefficients but no normal derivatives of their input amplitudes: Pi P_n=0 and P_n i0=0. Derivatives of the varying inclusions remain lower-order terms. They are not set to zero.

The kernel row is q=C^-1(Pi f-M0 p-D r). Substitution gives

    (A-N0 C^-1 M0)p + (N1-N0 C^-1 D)r = g-N0 C^-1 Pi f,
    (M1-B C^-1 M0)p + (E-B C^-1 D)r = Q f-B C^-1 Pi f.           (3)

Every product in(3) is **differential composition**. Derivatives in N0 and B act on C^-1, on projector coefficients and on their inputs. Freezing C^-1 before differentiation would change these equations.

Equations(3), together with the displayed reconstruction for q, are locally equivalent to(1) wherever C is invertible, for fields with enough differentiability to evaluate the compositions. Proof: the kernel row becomes an identity; the image and metric rows become(3), and conversely their vanishing plus the kernel identity reconstructs(1). No equation is discarded. This supplies algebraic equivalence of local solution germs, not existence for initial data. Boundary conditions must also be reconstructed through the same differential formula; no simpler boundary law or global solution-space equivalence is inferred.

N0 still integrates the reconstructed q over the original fibre region and retains the boundary terms. No independent fibre-dependent metric is introduced, and q is not averaged before substitution. Compact-chart inversion does not give an inverse over an unspecified whole noncompact fibre; applying(3) to an integrated metric row requires C invertible on the entire declared integration region. On a fixed compact region contained in the chart, small-h uniformity supplies precisely that local conditional instance.

## 3. Derivative bookkeeping

The [principal-order owner](d2-principal-order-2026-12-13.md) gives bulk base orders (A,N,M,L)<=(4,3,3,1), with the actual fibre-face terms retained at lower original order. After substitution safe **total base** bounds are

| Reduced block | Bound | Why |
|---|---:|---|
|metric <- metric|6|max(4,3+3)|
|metric <- image connection|4|max(3,3+1)|
|image connection <- metric|4|max(3,1+3)|
|image connection <- image connection|2|max(1,1+1)|

These are upper bounds, not claims that every leading coefficient survives. Fibre derivatives are retained in the actual compositions; this table counts base derivatives, not all Y derivatives. A fixed smooth fibre regulator introduces no extra base frequency. A moving boundary or a frequency-dependent integration region needs separate typing.

There is a sharper normal statement when the nonnull conormal is a **base** covector and the normal coordinate is lifted from X. The pure normal degree3 mixed symbol is M3(n)=P_n b2(n), so M0 has at most two normal derivatives. N0 has the same bound: the connection principal coefficient W P_n is skew in the real variational dual, hence ker P_n and im P_n are W-orthogonal. Thus

    N3(n)i0 = -M3(n)^t W i0 = 0.                                  (4)

This is only a formal principal transpose, with the minus from third order. Semisimplicity makes the restricted W forms nondegenerate; no physical positivity is claimed. Lower terms and derivatives of the inclusion cannot restore a third pure-normal derivative. D and B have zero normal derivative order. It follows that safe normal derivative counts in(3) are respectively (4,3,3,1). Mixed terms with tangential derivatives still occur. The reduced image normal coefficient is P_n restricted to im P_n and is invertible; neither that fact nor these counts proves hyperbolicity.

For an arbitrary ambient conormal that is not a base conormal, retain the first-normal-order conclusion for the image-connection amplitudes r, but do not transplant the basic-metric normal counts without a coordinate/base bridge. Tangential directions in K95 are not all spatial.

## 4. Native nonzero induced quadratic symbol

At a fixed point, using formal derivative covectors (no Fourier i), the degree2 symbol of the reduced image-connection block is

    S2(xi) = -Q P_xi i0 C^-1 Pi P_xi i1.                            (5)

Projector and inverse derivatives contribute at lower connection order; the full operator still retains them. Both factors involving the normal vanish. Thus S2(n)=0, and the polarized terms with one n also vanish. The correction is purely tangential.

At small h its leading coefficient is

    S2(xi) = -h Q P_xi Pi P_xi i1 + O(h²).                          (6)

An exact native K95 witness fixes eta=(-,+,...,+,-,-,-,-), with nine positive entries, normal n=e^0 and tangent xi=e^1. Let v=e^1 I in the faithful complexified connection carrier and r=P_0 v. In the ordered Clifford-blade convention of the [certificate](../../lab/process/d2-reduced-symbol-certificates.json), r has components

    r_a=2 gamma_0 gamma_1 gamma_a,  a=2,...,13,
    r_0=r_1=0.

The exact normal-kernel projection gives

    Pi P_1 r = -48 e^0 I,
    P_1 Pi P_1 r = 48 r != 0.                                     (7)

The computation constructs the kernel/image projector using the owned 26-dimensional Clifford blocks and includes the independent normal one-form slot. A second witness with positive normal e^1 and tangent e^2 also gives nonzero output. These two controls do not classify every direction or an entire spectrum.

Equation(7) is in the faithful complexification, not an assertion that the unmultiplied scalar I is an allowed real u(H) generator. Since the native real maps and their projector complexify to these maps, nonzero complexification proves the underlying real quadratic coefficient is nonzero. No new real form is chosen.

Therefore a component of S2(e^1)r has a nonzero linear coefficient in h and remains nonzero for sufficiently small nonzero h. The conclusion uses the actual smooth background correction C^-1, not replacing C^-1 by hI at a fixed held coupling. No numerical radius is certified. The frozen-symbol witness gives no dynamical eigenvalue or physical mass.

## 5. What the reduction changes, and what it does not

The kernel row now supplies a usable reconstruction and the remaining equations have an explicit form. Their added tangential second derivative is genuine. Calling the remaining system simply “first order” would hide this term. Conversely, elimination introduces no independent new solutions where the exact reconstruction is valid; the higher tangential order is a consequence of eliminating auxiliary amplitudes, not by itself evidence of extra physical modes.

A small coefficient h does not make the correction uniformly small at high tangential frequency: h k² can be large. Thus the normal coefficient's invertibility and the small-h algebraic inverse do not justify dropping the correction or importing a standard first-order energy estimate. Metric feedback and its higher derivatives remain in(3).

A separate constant-coefficient cross-product control has Pi P_xi Pi=0 but P_xi Pi P_xi nonzero. It catches the false inference “kernel compression zero implies zero Schur correction.” Variable-coefficient scalar controls verify exact reconstruction and detect omission of derivatives of C^-1. They are controls, not alternate D2 actions.

The remaining object is an **admitted coupled reduced domain with well-posedness, current and canonical constraint classification**. Algebraic preservation of the eliminated equation holds whenever the exact reconstructed reduced equations have a sufficiently regular solution; existence, admissible initial/boundary data and canonical constraint propagation are separate. The four negative differentiation directions are not the eliminated connection coefficient amplitudes. Requirements(i)-(iii), physical tilt/trace reduction, SOURCE and the capped exterior remain unchanged.

## 6. Verification and continuation

[Probe](../../tests/program-focus/d2_reduced_symbol_probe.py), [certificate](../../lab/process/d2-reduced-symbol-certificates.json) and [T2 review](../../lab/process/hostile-reviews/2026-12-16-d2-reduced-symbol-review.md): 30 exact grouped checks, native sparse witnesses for both normal signs and native mass/projector-dual controls, variable-coefficient differential reconstruction, inverse-derivative omission, determinant identity and normal/tangential controls. The full local equivalence is the operator proof in section2; finite controls do not replace it. No Lean or external certification is claimed.

Outcome ESTABLISHED; forecast Brier .105. Counter390->391, LB248->249. Active bets unchanged: Joint Witness5/24, Positive Merge4/24. LC391 is due next and selects the active bet with most remaining time box under the existing rule. For later ordinary B comparison, the next discriminating native object is the **full frozen reduced characteristic pencil**, keeping metric coupling and the induced tangential degree2 term, before any well-posedness claim. Its construction must respect the basic-metric/fibre-integrated row rather than assemble an unlicensed pointwise square matrix.

Plain English: solving the algebraic connection components adds real tangential second derivatives to the remaining equation. It does not change the first-order normal coefficient acting on the remaining connection amplitudes; higher normal derivatives of the metric remain. We now know the precise reduced equations to test; we have not shown that they define a physical, stable or positive evolution.
