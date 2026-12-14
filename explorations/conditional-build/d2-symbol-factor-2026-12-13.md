---
title: Mixed-block symbol factorization links two formal D2 coefficients
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T2
expected_delta: Prove a dimension-independent mixed-block factorization and derive the native radial moment
actual_delta: ESTABLISHED bilinear factorization including null covectors and native radial moment; finite-coupling reduction UNDETERMINED
class_covered: Nondegenerate real horizontal and vertical block forms; native application to existing D2 epsilon1 zero-matter formal local coefficient, g0=eta
premises:
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-field-coordinate-2026-12-13.md
source_bridge:
  status: conditional
  reason: Existing D2 reconstruction only; no transfer to W2, printed system or SOURCE
kill_condition: A counterexample to the block identity in the declared class invalidates the proposed factorization; no physical-class kill
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# One mixed-block identity, two different fibre moments

program_target: LB-CLASS

tier: T2

expected_delta: replace repeated pointwise coefficient comparisons with a bilinear identity, including null covectors.

actual_delta: **ESTABLISHED** the mixed-block Einstein Gram factorization and its native formal D2 application. **UNDETERMINED** the actual regulated coefficient, finite-h inverse, domain and physical modes.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). The general block theorem is algebra, not a physical detector or a transfer between D2, W2 and the printed system.

Basis `d60a03882bfbcb2c5bf801a7c04c97d41fc7216f`; [preregistration](../../lab/process/d2-symbol-factor-preregistration-2026-12-13.json) published as `edc3f1a41` before computation. Ordinary B356/LB222, next LC359. Forecast E/R/U=.85/.05/.10; result ESTABLISHED, Brier .035. No new action, datum, regulator, density, norm or boundary realization. No cap reopened.

```gu-typed-objects
result: mixed-block Einstein Gram factorization and formal native D2 consequence
carrier: nondegenerate real horizontal H and vertical K, mixed metric variations; native base symmetric p(x) with ambient fibre y LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: tr(G^-1 E_p G^-1 E_r), native real trace/form mass ReTr/128 with common volume factored out; indefinite ON=local-symbol-amplitudes
real_structure: real symmetric H,K; native held K95, independent bars unchanged
grading: base derivative degree and formal h coefficient; no physical phase-space reduction
action_owner: repository-construction -- unchanged zero-matter epsilon1 D2 Sw+SF for native application
target: bilinear local principal coefficient MAP-TYPE=intertwiner
```

## Selection and reuse

The [preceding coefficient](d2-schur-leading-2026-12-13.md) established a nonzero formal order-h sixth-degree term, while [metric-fourth](d2-metric-fourth-2026-12-13.md) concerns fixed-T degree4. Its independent [coordinate reconstruction](../../lab/process/hostile-reviews/2026-12-13-d2-schur-leading-review.md) already identifies the native mass contraction with the linearized ambient Einstein Gram. This run extracts the general identity behind that reconstruction; it does not count the reconstruction or the formal effective functional as new.

Scoped search: the principal-order, metric-fourth, fibre-moment, field-coordinate and Schur-leading owners supply the operands, but do not state their dimension-independent factorization or the degree6 radial moment. This is not a claim of novelty throughout mathematics. The ordinary class-level hosting alternatives still need their declared adapters, as recorded in [drift follow-up](../../lab/process/drift-followup-2026-12-11.md). This test supplies a structural relation for the order/hosting comparison, not a cell decision. It replaces a further point census; it does not reopen the fixed-linear metric4 certificate route.

## 1. General block theorem

Let H and K be any invertible real symmetric forms, with no signature restriction. Let C and C' be vertical-valued horizontal one-forms, and xi a horizontal covector. Define

    G = diag(H,K),  u = H^-1 xi,  q = xi^T H^-1 xi,
    D_C = [[0,-C^T K],[-K C,0]],
    Omega_ij(C) = xi_i C_j - xi_j C_i,
    B(C,C') = (1/2) H^ik H^jl K(Omega_ij(C),Omega_kl(C'))
            = q tr(H^-1 C^T K C') - K(Cu,C'u).

Extend xi by zero on the vertical space, writing X=(xi,0), U=G^-1 X. The principal metric variation of Ricci is

    R_C = [X(D_C U)^T + (D_C U)X^T - q D_C
           - XX^T tr(G^-1 D_C)]/2.

Its scalar curvature variation vanishes: D_C is mixed, tr(G^-1 D_C)=0 and X^T G^-1 D_C G^-1 X=0. Hence the Einstein symbol E_C=R_C-G tr(G^-1R_C)/2 equals R_C. Its only entries are the mixed blocks

    (E_C)_(i,A) = (1/2) K_AB (q C_i^B - xi_i (Cu)^B).

Put V_C=qC-(Cu)xi^T. Direct block multiplication gives

    tr(G^-1 E_C G^-1 E_C')
       = (1/2) tr(H^-1 V_C^T K V_C')
       = (1/2)[q² tr(H^-1 C^T K C')
                  -2q K(Cu,C'u)+q K(Cu,C'u)]
       = (q/2) B(C,C').                                    (1)

This proves the bilinear identity in all finite dimensions. There is **no division by q**, so it includes q=0 and xi=0. Invertibility of H and K, horizontal X, and purely mixed D are essential hypotheses. A variation with diagonal blocks, vertical derivatives, lower-order terms or a different pairing is outside this theorem.

At q=0 the full Gram in (1) vanishes even when E_C is nonzero. This is indefinite isotropy, not a zero source or an admitted physical gauge sector.

## 2. Native D2 application and its ceiling

Use the [principal-order](d2-principal-order-2026-12-13.md) moving metric symbol at g0=eta, with H=y and

    K_y(v,w)=tr(y^-1 v y^-1 w)
                -(1/2)tr(y^-1 v)tr(y^-1 w),
    C_mu(p)=deltaGamma_mu[p]^T y + y deltaGamma_mu[p],
    deltaGamma_mu^a_b=(1/2)eta^ac
        (xi_mu p_cb + xi_b p_cmu - xi_c p_mub).

Thus D has exactly the mixed shape above and Omega is the owned curvature-induced vertical variation. The native mixed cubic source J3 is the Einstein endomorphism in the adapted frame (an overall source sign does not alter the Gram). The Clifford grade1 trace pairing contracts this endomorphism as tr(G^-1 E_p G^-1 E_r). This uses the native mixed variation and Clifford contraction, not a new field identification. The general bridge is the [all-Riemann Clifford identity, §5.1](shiab-bianchi-companion-class-2026-11-27.md): the wedge anticommutator gives twice the Einstein covector with its reference injection; the actual spin Levi-Civita half-injection gives one copy, with the normalization also recorded in [own-wedge dynamics §3](wedge-shiab-dynamics-2026-11-27.md). Variations of the Hodge/insertion coefficients multiply background curvature at lower base-jet order and do not enter this highest symbol. In the moving frame, the added xi Q connection term drops out under xi wedge, so its principal curvature is the coordinate metric curvature. The tensor identity holds in each coherently typed nondegenerate signature; it does not port a K77 adjoint to K95. The preceding source witness fixes the native mass normalization and sign, distinct from any overall rescaling of the effective functional. All nine complete matrices are replayed independently in coordinates by the new probe.

With the preceding real formal-derivative **weak** convention,

    S6_weak = - <J3[p],J3[r]>_mass = -(q/2) B_y,xi(p,r),
    Q4^(1) = coefficient of h in fixed-T Q4 = -(39/2) B_y,xi,
    S6_weak = (q/39) Q4^(1).                                (2)

The factor q adds two powers of xi. Equation (2) relates homogeneous pieces of different derivative degrees; it does **not** cancel them, identify their operators, or factor a completed physical evolution equation. Formal Euler degree6 has the opposite sign to this weak coefficient because the transpose of a third derivative has sign minus. No i-Fourier convention is silently substituted.

For q nonzero, the local coefficient matrices have identical kernels and rank, with inertia multiplied by the sign of q/39. For q=0 the degree6 Gram vanishes regardless of the degree4 matrix. This is a pointwise algebraic statement in the declared construction, not a characteristic or a count of dynamical modes. It says nothing about vertical frequencies, the full finite-h Schur operator, or the boundary-compatible inverse.

## 3. Exact controls, including the null clock

The [probe](../../tests/program-focus/d2_symbol_factor_probe.py) and [certificate](../../lab/process/d2-symbol-factor-certificates.json) verify the general symbolic two-horizontal/two-vertical bilinear case, and all entries of the nine preceding native matrices. Those nine controls are reused, not new sample selection.

The previously owned null-clock fibre is

    y=[[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]], xi=e0.

It is a nondegenerate Lorentz metric with q=0. Its B matrix has rank3 but the entire S6 matrix is zero. For p11, the coordinate Einstein tensor is nonzero: E_(0,4)=E_(4,0)=E_(0,8)=E_(8,0)=-1/2 in the declared (four horizontal, ten Sym4 vertical) basis. Its indefinite Gram vanishes exactly. Euclidean entry-square replacement does not.

On the already-owned tilted family y00=-2, y11=3, y01=y10=w, y22=5, y33=7, xi=e0, p11,

    q = -3/(6+w²),
    B = (1/2-2w²)/(6+w²)²,
    S6_weak = 3(1-4w²)/(4(6+w²)³).

The fixed w0 and w1 values are 1/288 and -9/1372. They demonstrate that the coefficient is not uniformly signed even while q stays negative. No new sign census, sign-class exclusion or regulator cancellation is claimed.

## 4. The native radial moment is different

Reuse the [native density proof](d2-fibre-moment-2026-12-13.md): in the once-counted Sym4 coordinates,

    volume(G_y)=8|det y|^-2,
    y=r s, r=|det y|^(1/4)>0, det s=-1,
    d10y=r^9 dr d_sigma(s), d_sigma=interior_E(d10y)|_(det s=-1).

With base amplitude p(x) fixed, C has ray degree1, K degree-2, B degree-2 and q degree-1. Thus S6 has degree-3. For any regulator V for which this coefficient integral exists, without selecting V,

    integrated S6^(1)_V(p,r')
      = -4 integral_Sigma m_V(s) q_s B_s(p,r') d_sigma(s),
    m_V(s)=integral_{r:rs in V} dr/r².                       (3)

Here r' denotes the second amplitude, not the radial coordinate. For a ray interval (a(s),b(s)), m_V=1/a-1/b. Under common radial dilation V -> cV, (3) scales as c^-1. By contrast the earlier degree4 coefficient uses log(b/a) and is invariant under common radial dilation. This comparison is only for the stated leading formal coefficients with native density. It is not homogeneity of the full finite-h action.

The integration weight q_s can change sign or vanish over shapes. Neither the earlier metric4 cone theorem nor its genericity argument is transferred here. The actual regulator and its integral remain **UNDETERMINED**; no choice has been made to arrange cancellation. If a ray reaches zero, the displayed radial moment may diverge; equation (3) is not a convergence theorem.

## 5. Acceptance, dependencies and next action

The exact probe reports533 assertions and four inference countercontrols. Required independent T2 review is recorded in the [review note](../../lab/process/hostile-reviews/2026-12-13-d2-symbol-factor-review.md); acceptance requires its completion and the native gates. General proof (1), not the finite controls, supports the class statement.

| Object | Status and next action |
|---|---|
| General mixed-block identity and native formal coefficient relation | **ESTABLISHED** in the stated algebraic/local class |
| Actual regulated degree6 coefficient | **UNDETERMINED**: required regulator/integration realization is not selected; use only the existing authorized choice route |
| Full connection inverse and compatible boundary domain | **UNDETERMINED**: construction obligation, not supplied by algebraic mass inversion |
| Finite-h effective operator, spectrum and physical modes | **UNDETERMINED**: needs that operator/domain and a remainder/resolvent bound |
| Class-C membership, physical state/current and SOURCE transfer | **UNDETERMINED**; this run supplies none of the missing physical identifications |

One ordinary B credit356->357, LB222->223; no matrix cell/intersection, ledger, grade, SOURCE, packet cap, bet, priority or physical-choice change. Requirements (i)-(iii) stay separate. Observer/readout premise: no physical retained view or positive physical pairing is assumed.

**Next action:** ordinary B357 remains eligible, LC359 stays on cadence. Compare ready class-level work using this structural relation rather than another pointwise Gram calculation. The important bridge is a same-domain finite-h operator or a justified regulated coefficient; neither can be replaced by formal symbol degree. Capped exterior work remains capped.

Plain English: the two local coefficients are tied by one exact identity. The sixth-degree term is the fourth-degree form multiplied by the fibre covector square, with the stated normalization. That explains both the previous rank agreement and why a nonzero source can disappear from its indefinite Gram at a null clock. Fibre integration uses a different radial moment, so the result does not settle cancellation, physical modes or stability. The next useful step must address the regulated or finite-coupling operator, rather than repeat local samples.
