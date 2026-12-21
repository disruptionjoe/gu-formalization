---
title: Curvature-bearing coupled clock tangents on small regulated domains
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 0df00f41f6bb2cacfd4e419f8b7748661629ee92
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Transfer a native rank-six mixed pairing to actual nonzero-metric coupled tangent existence.
actual_delta: ESTABLISHED regulated coupled tangents with nonzero linearized base curvature; full L1/L2 UNDETERMINED.
class_covered: D2 real zero-matter small-h branch; finite tensor-labelled clock responses; generic fixed nonzero real time exponent; sufficiently small fixed local fibre balls with radius allowed to depend on h.
premises:
- explorations/conditional-build/d2-clock-source-2026-12-21.md
- explorations/conditional-build/d2-clock-compatibility-2026-12-21.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
source_bridge:
  status: conditional
  reason: Native regulated linearized D2 construction; no nonlinear, physical-domain or SOURCE identification.
kill_condition: Failure of rank-six pairing or full weak lower-term transfer defeats this construction only.
---

# Real feedback can accommodate curved basic-metric tangents locally

**ESTABLISHED:** there exist nonzero real time exponents such that, for every sufficiently small positive h, the full native D2 tangent equations on sufficiently small fixed local product regulators admit a space of compatible basic metric amplitudes of dimension at least6. At least2 independent directions in that space have nonzero linearized base curvature. The connection responses are actual local analytic fields, retaining all native lower terms.

The order of quantifiers matters: choose a nonexceptional exponent first; then small h; then a sufficiently small regulator radius, potentially depending on h. There is no single fixed-regulator theorem uniform as h tends to zero, no numerical threshold at h=1/12, and no nonlinear solution theorem. Full L1/L2, physical boundary/state admission, U03 and E1 remain UNDETERMINED. K95 held; K77 unused control.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. Same D2 action, primitive fields and real variational pairing throughout. No W2 or conventional-gravity dynamics is imported.

```gu-typed-objects
result: local regulated curvature-bearing coupled tangent existence
carrier: basic metric amplitudes on X4 and real primary-minus connection fields on Y14 LAYER=ambient CHIRALITY=N/A
pairing: original D2 weak Hessian, real trace and fibre integration ON=basic-metric-and-connection-tests
real_structure: real Clifford coefficients, native primary-minus class
grading: normal kernel/image and tensor labels; no physical gauge quotient
action_owner: repository-construction -- unchanged D2 zero-matter branch
target: actual local coupled tangent solutions MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: nonzero-curvature coupled tangents; actual_delta: ESTABLISHED local curvature-bearing coupled tangents.

## 1. Why this test, and its frozen scope

B438 follows [B437](d2-clock-compatibility-2026-12-21.md). Its33 independent real image directions guaranteed a p=0 coupled kernel but gave no rank of the integrated metric map. Large homogeneous kernels do not establish compatibility of metric forcing. The new test evaluates a native mixed pairing on an actual realizable six-label family and then transfers its rank to the full weak metric row. No repeat of B437's volume-blade census or B434's source rank alone would do that.

[Preregistration](../../lab/process/d2-clock-feedback-preregistration-2026-12-21.json), published at `a1e40515a`, fixed the point, six seeds and sources before evaluation. Forecast E/R/U=.55/.05/.40; verification-informed by the primitive Hessian and an independent readiness review, not blind. Six seeds, no adaptive point search. Targeted reuse inspection covered the clock-source, clock-compatibility, primitive and field-coordinate owners; no earlier rank transfer was supplied there. The previous reuse-reader kind mismatch remains unchanged; this is not a corpus-wide novelty claim.

Keep the real D2 homogeneous background Tstar(h)=h t1+O(h²), basic eta=diag(-1,1,1,1), zero matter and independent bars. Use rho=-y^-1(dt,dt)>0 and the same local G0 clock geometry. All connection tests are interior; basic metric tests are compact in x but reach fibre faces. The original weak Hessian, not a formal fibre adjoint with its boundary terms dropped, defines every metric row.

## 2. Six tensor-labelled homogeneous initial data

Let Z=Sym²(ker dt)*. The B block of G0 acts on ker dt, hence its dual symmetric square gives a genuine finite representation of G0. At the stabilizer H=SO(3), Z is the scalar plus spin2 module. The unforced version of [B436 §§3–4](d2-clock-source-2026-12-21.md) therefore applies to Hom_H(Z,E_real). This is a new homogeneous response family, not assumed to lie in B437's33-dimensional selected subspace.

At rho=1 choose an orthonormal spatial triad, the correspondingly identified timelike tilt triad, and the positive unit normal n_unit. For symmetric adapted label A, the map

    S(A)=sum_ij A_ij ehat_spatial_i c(n_unit) gammahat_tilt_j

is an H-intertwiner: all three-index transformations are contracted with the two tensor-label indices. Transport the whole labelled family, not each fixed label as an invariant field. Specify initial image values r(A)=P(d rho)S(A); then evolve the full real finite tensor-equivariant image bundle, with all lower terms. The particular seed span need not be dynamically closed.

For an exact rational certificate take

    ydagger=diag(-1,4,9,16),  rho=1,  dt=(1,0,0,0).

Use the primitive source owner's rational orthogonal frame. Its scalar-shape metric entries in slots4..7 are (2,6,12,-4), and d rho has covector components (-1,-1,-1,-1) there. Its square is1/2. Base spatial metric entries d_i are4,9,16, and tilt slots7+i have metric -2/d_i. Thus

    ehat_i=sqrt(d_i) theta^i,
    c(n_unit)=-sqrt(2) sum_(a=4..7) gamma_a/metric_a,
    gammahat_tilt_j=sqrt(d_j/2) gamma_(7+j).

The seed coefficients are exactly -sqrt(d_i d_j) A_ij/metric_a on (form i, Clifford a wedge(7+j)). Square roots here are integers. A denotes adapted orthonormal label components. Transport to fixed coordinate Z labels is an invertible change of six input coordinates, not an assumption that those components remain fixed under G0.

All seed Clifford grades are2, in the native real primary-minus sector. Apply the actual normal symbol in form notation:

    P(n)S = *^-1[-{Theta,n wedge S}].                     (1)

The common frame volume factor in Theta cancels in this inverse Hodge step. The six resulting image fields remain real and are independent.

## 3. Exact native cubic pairing

Let J3(p) be the owned top temporal metric-to-connection source M3(y,dt)p from [B434 §2](d2-clock-metric-2026-12-20.md), with the same native Euler anticommutator and moving-frame convention. Pair the six r(A) with the six spatial symmetric metric amplitudes, both ordered11,12,13,22,23,33. Offdiagonal amplitudes have both symmetric entries1.

The normalized native real trace/wedge pairing is

    P = diag(3/8, 11/12, 9/8, 4/9, 23/24, 15/32),
    det P = 1265/16384 != 0.                             (2)

Only the common nonzero frame volume is suppressed. This is not a positive energy matrix: its role is rank of a mixed variational map. [Probe](../../tests/program-focus/d2_clock_feedback_probe.py) and [certificate](../../lab/process/d2-clock-feedback-certificates.json) retain every seed, image, frame metric and matrix entry. Nonsingularity certifies actual image independence and the coupling simultaneously; source rank6 alone would not suffice.

## 4. Full lower terms do not erase the small-h cubic coefficient

For each fixed lambda, prescribe the six image values at the initial rho1 face. In analytic kernel/image frames the complete unforced real family obeys

    q=-C_h^-1 D_lambda r,
    r'=-A_rho^-1(E_lambda-B_lambda C_h^-1 D_lambda)r,
    C_h=h^-1 I+O(1),  E_lambda=h^-1 I+O_lambda(1).       (3)

A_rho is the actual P(d rho) on the image, with its normal normalization. B and D are bounded for fixed lambda. Frame and orbit derivatives are retained. At the initial face,

    v_h -> r,
    h partial_rho v_h -> -A_rho^-1 r.                   (4)

Here r and the inverse are understood as native image vectors, after reconstructing frames. Kernel reconstruction is O(h); its derivative is bounded because differentiating C_h^-1 D_lambda r introduces h r'=O(1). Tangential orbit derivatives remain bounded for fixed lambda. These are statements at the initial face, not uniform estimates over a fixed-width collar as h tends to zero.

For completeness inspect the original mixed Hessian (primitive blocks equations9–11) with one connection variation v and one basic metric test a:

- Theta_a R_v has terms with F_B v, v F_B and background multiplication. Its only differentiated-v terms are Theta_a[(D_B v)Tstar+Tstar(D_B v)]/2.
- Theta R_va contains F_a v+v F_a and b_a multiplied by v and Tstar. No derivative of v is hidden in these b_a terms.
- The mass mixed term is kappa(v S_a Tstar+Tstar S_a v)/2.
- Geometry's mixed second variations vanish in this mixed block because geometry does not depend on the independent connection variation. They remain required in H_gg and are not discarded from R below.

Theta_a and S_a contain at most the first base derivative of a. The connection variation b_a has order at most2, and F_a at most3. At the initial face, the only potentially singular normal derivative in(4) is multiplied by Tstar=O(h). Its surviving h→0 contribution has lambda degree at most1 after base integration by parts. The mass term also has a finite degree-at-most1 limit. Terms b_a Tstar v vanish in this limit. The F_a v term supplies a polynomial of degree at most3.

Consequently the **full original weak metric residual density** on the six reconstructed homogeneous solutions has a finite pointwise h→0 limit B0(lambda). Restrict its ten metric rows to the six spatial rows. Its cubic coefficient is precisely -P (times the same nonzero native density factor): the minus sign is the odd temporal transpose, (-lambda)^3. All other surviving contributions have lower degree. Thus

    det B0_spatial(lambda)
       has degree18 and nonzero leading coefficient det P
       (with the nonzero density normalization).         (5)

This explicitly includes lower terms; it is not the claim that a principal source alone proves full metric rank. Choose any nonzero real lambda outside the finite root set of(5), then keep that lambda fixed. For all sufficiently small positive h, the actual pointwise spatial moment matrix at ydagger remains nonsingular by(4) and continuity. No root location or numerical h threshold is asserted.

## 5. From density to an actual fixed-regulator moment map

For each such fixed h the six homogeneous fields are analytic on a common neighbourhood of ydagger. B436's ten metric-forced particular responses also exist on a common smaller neighbourhood. Choose ordinary coordinate balls V_epsilon centred at ydagger, contained in that neighbourhood and away from fibre degeneracy. Include the original native density in the integrand. The ball remains fixed during every variation; no moving-regulator term is introduced.

Let Q_h,lambda,V be the ten-by-six integrated metric moment map on these homogeneous responses. Continuity gives

    Q_spatial / coordinate-volume(V_epsilon)
          -> B_h,spatial(lambda,ydagger) as epsilon->0.  (6)

The right side is nonsingular. Therefore, for each fixed permitted h, every sufficiently small epsilon gives rank Q=6. This uses no fitted shape, signed weight, or cancellation. It does not prove a fixed epsilon works for every small h: rapid normal variation can defeat such a uniform conclusion.

The background's permitted metric stationarity on these fixed product regulators is already proved in wedge-shiab-dynamics §2. Connection solutions satisfy their interior equation pointwise, and the integrated metric row is defined by base IBP only. All fibre-face content remains in the original weak integrand. This is the owned regulated interior test class, not stationarity under arbitrary connection-face variations.

## 6. Nonzero metric and nonzero curvature follow

For each metric amplitude p0 in Sym²(R4)*, B436 gives a particular real connection response v_p[p0] to p=exp(lambda t)p0. Adding the six homogeneous solutions gives the exact compatibility condition

    R p0 + Q a = 0,                                    (7)

where R includes H_gg, including its second-chain terms, and the metric-forced response. R is not evaluated or assumed invertible. Since rank Q=6, the quotient target R10/im Q has dimension4. Hence

    dim ker(p0 -> [R p0] in R10/im Q) >= 6.             (8)

For every amplitude in this compatible subspace there is a homogeneous coefficient a that makes the full integrated metric row vanish. The resulting fields solve the actual coupled linearized rows on the declared domain. Zero matter solves the matter rows, and the epsilon row remains the owned dependent identity. This is a statement of existence and dimension, not an explicit computed basis of compatible metric amplitudes.

Only four basic amplitudes have spatial block p_ij=0. For a nonzero time exponent, linearized base curvature at eta has components

    delta R_0i0j = -(lambda²/2) exp(lambda t) p_ij        (9)

in the standard lower-index curvature convention (an overall curvature sign does not change its kernel). The spatial projection of the compatible space therefore has dimension at least2. These are genuine nonzero linearized base-curvature directions; no physical graviton count, admitted gauge quotient or nonlinear integrability is inferred.

## 7. Verification, limits and next discriminator

The probe passes36 grouped exact controls, including explicit rank6, normal/Hodge normalization, label transport, full-descriptor small-h controls and the six base-curvature components. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-clock-feedback-review.md) accepts the scoped theorem and independently reproduces all36 controls. A SymPy Boolean-sum bug and a JSON tuple/list comparison mismatch were corrected before certification; neither changed the pairing. Internal review is not external or Lean certification. The native coefficient calculation supports(2); the original mixed weak terms, actual ODE and shrinking-ball argument supply(3)–(8). No exact values of lambda, h, radius, Q or R are claimed. The result is existential but uses actual solutions, rather than formal normal jets or a frozen response matrix.

The remaining L1/L2 question is a quantitatively controlled common domain and its allowable temporal metric inputs. One regulator uniform over a parameter interval, general frequency synthesis and full constraint preservation remain open. This result does not make E1 attemptable, close any of the eight full U01 obligations, consume E1 authority, or supply U03. LC439 is next under existing precedence. No physical choice, cap, priority, SOURCE, grade, matrix-cell/intersection, ledger verdict or bet change.

Forecast ESTABLISHED, Brier .365, one attempt. Counter438→439, LB284→285, bets unchanged. Observer/readout: auxiliary clock and local regulator only; no physical state or norm. Requirements(i)–(iii) and the full U01/U03 goal remain open.
