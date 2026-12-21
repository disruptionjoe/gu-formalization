---
title: A tensor-equivariant real response to native basic-metric forcing
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 31515e84701b8fd223045724073794cd74bbd6f5
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Construct a real source-compatible enlargement and actual local forced connection response.
actual_delta: ESTABLISHED local tensor-equivariant real forced response and Gaussian synthesis; full coupled metric preservation UNDETERMINED.
class_covered: D2 real homogeneous zero-matter small-h branch, basic metric time profiles, tensor-equivariant connection response on a local timelike-clock fibre collar.
premises:
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-clock-mode-2026-12-20.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/d2-clock-metric-2026-12-20.md
source_bridge:
  status: conditional
  reason: Local forced connection response of the existing D2 reconstruction; not a solution of the fibre-integrated metric row or SOURCE.
kill_condition: A failure of full source factorization, affine equivariance or real kernel inversion invalidates this response construction only.
---

# Let the source transform: invariant families, not invariant individual fields

**ESTABLISHED:** real basic-metric forcing admits an actual local real connection response after replacing the invariant-only clock ansatz by a finite tensor-equivariant family. The source does not become invariant. Its tensor label transforms with it, exactly accommodating the obstruction in B434.

**UNDETERMINED:** the fibre-integrated metric equation, full L2 constraint preservation, unrestricted L1, global boundary admission and E1. An imposed basic metric profile is a forcing input here, not a solution of the coupled system. K95 held; K77 unused control. No physical choice, SOURCE, grade, matrix-cell/intersection, ledger verdict, cap, bet or priority change.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. The source, operator and response are D2; no W2 or external positivity theorem is transferred.

```gu-typed-objects
result: tensor-equivariant local forced connection realization
carrier: real primary-minus connection one-forms with auxiliary torsion-free base-connection tensor labels LAYER=ambient CHIRALITY=N/A
pairing: native Hodge mass identification and real trace variational dual ON=connection-fields
real_structure: real Clifford-coefficient part of the native primary-minus carrier; complexification only for Fourier synthesis
grading: normal kernel/image and auxiliary tensor labels, not physical particles or gauge quotient
action_owner: repository-construction -- unchanged D2 own-wedge zero-matter small-h branch
target: actual local metric-to-connection response MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: actual real forced response; actual_delta: ESTABLISHED locally, full L2 UNDETERMINED.

## 1. Selection and preregistration

B436/LB283 follows B434's actual source obstruction and due LC435. B433's ordinary-analytic estimate concerns an imaginary invariant sector; it cannot simply be reused for this real source. The alternative is general tangential L1, whose additional symbol directions remain uncontrolled. The new discriminator is whether a source-compatible finite family supplies an actual response before that broader PDE problem.

[Preregistration](../../lab/process/d2-clock-source-preregistration-2026-12-21.json), published at `8cec8bcf0`: E/R/U=.65/.10/.25, verification-informed by the primitive recipes and invariant ODE, not a blind discovery forecast. One40-dimensional tensor-label family, at most60 grouped controls. No additional action or boundary realization. Existing owner search covered the primitive, normal-kernel, kernel-lower, clock and B434 continuation notes; finite tensor-equivariant source realization was not supplied there. No exhaustive absence claim.

## 2. Full source factorization, including lower terms

At zero matter, the own-wedge action depends on the primitive basic metric g only through its Levi-Civita connection Gamma[g]. This is a statement about this bosonic action: the fermion density rho0 depends explicitly on g, but its bosonic first and mixed variations vanish at zero matter. Reuse [primitive blocks §§2–3](d2-primitive-blocks-2026-12-12.md):

    C_mu=Gamma_mu^T y+y Gamma_mu,
    Q=[[I,0],[-C,I]],  G=Q^T M(y) Q,  e=e0(y)Q.

Hodge, Clifford insertion and the reference spin connection B are obtained from G and e. There is no other basic-g argument in S_w. At constant g0=eta, Gamma=0; G, B and the native homogeneous Tstar(h) are independent of the value of constant g0. This is precisely the larger affine symmetry used by the clock owner.

Use V=R4 and the real tensor space

    W=V tensor Sym²(V*),  dim W=40.

A variation of a torsion-free base connection at Gamma=0 is a W-valued field a(x). For this proof only, evaluate the same geometric recipes with Gamma=s a, differentiate at s=0, and set s=0. This is an auxiliary way to factor a derivative, not a new primitive field or action candidate. The native metric variation remains

    delta Gamma^a_bc = (1/2) eta^ad
      (partial_b p_dc+partial_c p_db-partial_d p_bc).       (1)

Let L be the full native real connection linearization and J the derivative of its connection Euler row with respect to a. Then the exact tangent connection equation is

    L t = -J(delta Gamma[p]).                             (2)

This includes all lower terms: varying G, e, Hodge, insertion, B, curvature, background terms and the moving-frame identification. The connection residual is first order in T and at most second order in Gamma: B contains at most first derivatives of Gamma, F_B at most second. Hence J is a linear differential operator of base order at most2 on a. Its y derivatives act on the native coefficient recipes, not on an independently y-dependent a. No large-frequency or leading-h truncation is made.

For ell=dt and p(t)=exp(lambda t)p0,

    delta Gamma[p]=exp(lambda t) S,
    S^a_bc=(lambda/2) eta^ad
       (ell_b p0_dc+ell_c p0_db-ell_d p0_bc).              (3)

Zero lambda gives zero source. It is not asserted that every W label is a metric variation; W is a finite linear envelope containing the actual inputs (3).

Under a clock-preserving linear map A, W transforms by

    (A.S)^a_bc=A^a_d S^d_ef (A^-1)^e_b (A^-1)^f_c.       (4)

Translations act trivially on W. The complete recipes are affine-natural even for the auxiliary Gamma: a connection transforms tensorially under constant-Jacobian changes, Q gives the transported horizontal distribution, and the spin/Hodge operations intertwine. In the block-adapted spin trivialization the frame transition for such an A depends on y but not Gamma, so differentiation at fixed moving T coefficients respects this covariance. The actual background is invariant. Consequently the map

    S -> J(exp(lambda t)S)

is an equivariant family under G0. An individual source at a fixed S need not be invariant. At the stabilizer SO(3), the maps from W into a native dual fibre must intertwine its actions.

This repairs no B434 coefficient: its fixed source still has zero/nonzero values on one orbit. Equation(4) changes the tensor label as well, which was expressly excluded in that invariant-only test.

## 3. Finite real receiver and actual kernel equation

On the clock owner's timelike locus rho=-y^-1(ell,ell)>0 use the same representatives (t, diag(-1/rho,1,1,1)), stabilizer H=SO(3), and nonnull normal d rho with square rho²/2. Define the finite bundle

    E_W(rho)=Hom_H(W,E_real(rho)),                         (5)

where E_real is the full real-Clifford-coefficient part of the primary-minus connection fibre, not the earlier imaginary sector. A value in (5) extends uniquely along each local orbit as an equivariant W-linear family. Redundant labels are permitted; no minimal dimension is claimed. The H-module type is constant along a small rho collar.

Equivalently these are invariant sections of E_real tensor W*, with the diagonal G0 action. L acts on the first factor; derivatives of orbit transport include the W* representation. All such terms are retained. The coefficient-conjugation symmetry at the real stationary background preserves the real sector. Hodge identifies the source dual with the connection fibre as in the normal-kernel owner.

The normal symbol, projectors and all-covector zero compression act as the native operators tensor identity_W*. Thus zero is semisimple, kernel/image ranks are constant, and Pi P_xi Pi=0 on this family. Choose analytic kernel/image frames and write the response family as Kq+Rr. After substituting exp(lambda t), its full forced equations have the form

    C q + D_lambda r = s0,
    A r' + B_lambda q + E_lambda r = s1.                 (6)

The s_j are the projections of minus the Hodge-raised J source. A is invertible on the normal image. All matrices and sources are analytic in rho. D,B,E are affine in lambda, and s0,s1 are polynomial of degree at most2 in lambda for a fixed W label. Tensor orbit derivatives add finite algebraic terms, not new derivatives of q or r in orbit coordinates.

C=h^-1 I+G_W+V_W(h), with G_W bounded on a compact collar and V_W(h)=O(h). The new G_W includes the tensor-representation derivatives; it is not asserted equal to the imaginary-sector kernel matrix. For sufficiently small nonzero h, hC tends uniformly to I and has an analytic inverse. This is a new application of the full-real kernel-lower theorem, not an assumption that the old reduced inverse transfers. No explicit bound at h=1/12 is supplied.

## 4. Actual response and compatible traces

Equations(6) are exactly equivalent to

    q=C^-1(s0-D_lambda r),
    r'=F_lambda r+g_lambda,
    F_lambda=-A^-1(E_lambda-B_lambda C^-1 D_lambda),
    g_lambda=A^-1(s1-B_lambda C^-1 s0).                  (7)

For fixed h,lambda, any initial image family r(rho0) gives a unique local analytic solution of this finite inhomogeneous ODE. Variation of constants, or the uniformly convergent Picard series on a sufficiently small complex rho disk, proves existence and uniqueness. Reconstruct q and extend the family by orbit covariance. The residual of the family is equivariant and zero at every representative, hence zero throughout the local Y neighbourhood. Evaluating at the actual label (3) solves (2). With real lambda and p0 all fields stay real. Uniqueness is within this declared family and its chosen initial image data, not among all connection fields.

The value traces of a forced solution are affine:

    q0=C(rho0)^-1(s0(rho0)-D_lambda(rho0)r0).             (8)

The source term in (8) cannot be dropped. Reconstruction differentiated in rho includes derivatives of s0, C^-1 and D; an unforced trace law or a frozen inverse gives the wrong reconstructed jets. The original rows do not differentiate kernel amplitudes in the normal direction; this is the reason (7) is equivalent, not a formal disregard of those derivatives.

There is also a sufficient infinite-dimensional input class. On a common compact collar and for lambda=i omega, fixed real h in the permitted small-h range,

    ||F_iomega|| <= C(1+omega²),
    ||g_iomega[S]|| <= C(1+|omega|)^3 ||S||.                (9)

Taking zero initial image family gives a linear particular response. The metric embedding (3) adds at most one frequency power. Variation of constants bounds it by a polynomial in |omega| times exp(C |rho-rho0|(1+omega²)). Specifically, require integral exp(a omega²)||p_hat(omega)|| d omega < infinity for some a>0, and choose collar width delta with C delta<a. Then these metric profiles admit actual locally synthesized responses on that common collar. Polynomial factors and any fixed number of reconstruction derivatives are absorbed by a strictly smaller Gaussian margin. Conjugate symmetry at opposite frequencies gives real fields. No sharp Fourier exponent, arbitrary analytic-data theorem or transfer of B433's exponent1 estimate is claimed for this larger real family.

## 5. What this does and does not advance

B434 requires a source-compatible enlargement before real feedback can be solved. Equations(1)–(7) provide such an enlargement and an actual local connection response, with full native coefficients retained symbolically. This is more than a principal-symbol rank or formal-jet extension. It does not tabulate the potentially large receiver matrices or give a numerical h radius.

**The integrated metric row remains unsolved.** For a response t[p], it asks for

    H_gg p + H_gT t[p] = 0

as a base covector, after the existing fibre integration and boundary bookkeeping. A particular solution with r0=0 is an analytical choice, not a source-selected boundary condition, inverse or physical state. It need not extend over the fixed regulator or make the integral vanish. Homogeneous real connection responses can change that row. Zero matter makes the linear matter rows zero, but does not remove the metric row. Epsilon's dependent Noether row cannot replace an independent metric equation.

The eight U01 obligations therefore remain open at their declared full scope. This supplies a local real-response foothold beneath L2, not closure of L2 or E1. U03's common residual frame is still uncomputed and its one-run readiness unproved; it stays deferred before the checkpoint. The next decisive object is the integrated metric residual on a same-domain response, or a local compatibility condition that decides its admissible basic inputs; another fixed-G0 source census is unnecessary.

## 6. Verification boundary

[Exact probe](../../tests/program-focus/d2_clock_source_probe.py) and [certificate](../../lab/process/d2-clock-source-certificates.json):27 grouped exact controls and four planted errors. Controls cover affine tensor covariance, the rank10 metric-to-connection embedding (not the rank6 curvature source), native triangular ambient variation, SO(3) tensor content, temporal jets and forced variable-coefficient reconstruction. A first probe run caught a Python nested-index error; it was corrected before certification. [Independent T2 specialist review](../../lab/process/hostile-reviews/2026-12-21-d2-clock-source-review.md) accepts the scoped proof with explicit Gaussian weight and source-family norm qualifications. The proof uses the complete primitive dependency chain and equivariant finite-family reduction; finite controls alone cannot certify a full coupled PDE theorem. No physical matrix or ledger movement is proposed.

Observer/readout premise: auxiliary clock and tensor-family bookkeeping only; no positive state or physical readout. Linkage: U01 gains a real local response prerequisite; requirements(i)–(iii), exterior, full L1/L2 and SOURCE remain UNDETERMINED. Forecast E, Brier .195; one attempt. Counter436→437, LB282→283, bets unchanged. No cells or intersections moved. The active U01/U03 objective remains incomplete.
