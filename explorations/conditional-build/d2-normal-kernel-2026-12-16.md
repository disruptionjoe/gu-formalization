---
title: Nonnull D2 normal kernel is semisimple and misses the leading metric source
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: 79925dfe1117a3837abc7423acbf8e71c7b875fd
program_target: LB-CLASS
tier: T2
expected_delta: Classify zero Jordan chains and leading metric-source compatibility for the owned normal connection operator.
actual_delta: ESTABLISHED zero semisimplicity of the native Hodge-raised nonnull normal operator and vanishing kernel projection of the degree3 metric source.
class_covered: Fixed smooth D2 geometry, full real u(H) connection carrier, nonnull real normal covector, faithful complex Clifford decomposition; native Hodge identification retained.
premises:
- explorations/conditional-build/boundary-admission-wave-2026-12-04.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
source_bridge:
  status: conditional
  reason: Reconstructed D2 local normal-principal classification, not a completed constraint reduction or SOURCE identification.
kill_condition: A nontrivial zero Jordan chain or failed native source factorization refutes the declared structural target.
missing_object: Actual projected lower-order coupled constraint rows and their preservation on an admitted tangent domain.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The principal kernel does not hide a longer zero-mode chain

**ESTABLISHED:** for the native **Hodge-raised** nonnull normal connection operator P, ker(P²)=ker(P). Thus zero is semisimple and the finite coefficient carrier splits as ker(P) direct-sum im(P). The leading mixed metric source, after the same Hodge identification, lies in im(P); its projection onto ker(P) is zero.

**UNDETERMINED:** actual projected lower-order coupled constraint rows and preservation on an admitted tangent domain. This result does not classify first-/second-class constraints, remove physical modes, complete a boundary realization or supply a positive state. Null normals are outside the theorem.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 only an existing control. No SOURCE, grade, ledger verdict, scientific matrix-cell status, cap, bet, priority or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: normal-principal Jordan and source-range bridge; actual_delta: ESTABLISHED zero semisimplicity and source compatibility; observer_readout_premise: not applicable.

## 1. What is reused and why this is next

Basis79925dfe1, ordinary B386/LB245; prior T1 accepted, LC387 next. [First-order partners](d2-connection-kinetic-2026-12-16.md) shows that the six recently selected connection directions are not in the local current radical. It does not classify the rest of the normal operator. [Boundary admission §1](boundary-admission-wave-2026-12-04.md) already gives its invariant26-dimensional blocks, rank and radical; those counts and that decomposition are **reused without new credit**. Rank alone does not establish absence of zero Jordan chains.

The full coupled domain still does not exist as an owned completed object. The next ready prerequisite is an algebraic classification on the full owned normal-principal carrier, followed by the already-owned mixed-symbol factorization. This avoids a new component census or an unsupported canonical count. Broad class hosting still lacks the maps in [readiness §4a](../../lab/process/drift-followup-2026-12-11.md). No cap or physical realization is reopened.

[Preregistration](../../lab/process/d2-normal-kernel-preregistration-2026-12-16.json) f1ccd9cc3 preceded computation. Forecast E/R/U=.75/.10/.15, outcome E, Brier .095. The symmetric graph decomposition suggested the result; this verification-informed forecast is excluded from blind discovery calibration. No cell status changes: a normal-principal splitting supplies no P1/P2/P3 hosting bridge.

```gu-typed-objects
result: zero semisimplicity and compatible leading source of native normal connection operator
carrier: real u(H)-valued connection one-forms, complexified to full Clifford matrix algebra LAYER=ambient CHIRALITY=N/A
pairing: actual native Hodge mass identification and trace/top-form dual ON=local-connection-coefficients
real_structure: primary-minus real u(H), faithful complexification
grading: auxiliary invariant subset blocks, not physical chirality or generations
action_owner: repository-construction -- unchanged D2 bosonic block at zero matter
target: normal-principal endomorphism and kernel projection MAP-TYPE=intertwiner
```

## 2. Fix the identification before speaking about Jordan structure

The [primitive block](d2-primitive-blocks-2026-12-12.md) has normal derivative coefficient

    K_xi(t) = -{Theta,xi wedge t}.

K_xi maps one-forms to variational covectors. Let W=*_G be the **native** algebraic mass identification on connection one-forms and define P_xi=W^-1 K_xi, with the inherited trace/volume normalization. It is this endomorphism, not an alternating form with an arbitrary chosen identification, whose zero Jordan structure is classified. Left multiplication by a different nonsingular matrix need not preserve Jordan structure. No positive inner product is selected.

The boundary owner's independent Hodge/star-inverse controls authenticate the following formula in a unit orthogonal normal frame with normal index tau and eta_tau=+1 or -1:

    (P_tau t)_a = -sum_(b!=a,tau) eta_tau eta_b
                       {gamma_a gamma_tau gamma_b,t_b},
    (P_tau t)_tau = 0.

A nonzero normal rescaling and a frame change preserve the zero-chain result. Hence any nonnull real normal is included. Normal one-form inputs map to zero and no output normal component occurs. That slot is an additional zero direct summand, not a nilpotent chain.

## 3. Exact graph similarity, not a rank inference

Set n=14, m=n-1=13. For each subset S of transverse indices, p=|S|, use the product basis

    t_b = gamma_b Gamma_S gamma_tau^epsilon,
    b!=tau, epsilon in {0,1}.

This is an invertible signed/scaled change from the owned blade basis. Direct Clifford anticommutation gives the off-diagonal coefficient

    -eta_tau^(epsilon+1)
       [(-1)^p + (-1)^(1_(a in S)+1_(b in S))],    a!=b,

and zero diagonal. Define the real symmetric13-by13 matrix A by the bracket with an overall minus sign. In the epsilon0/epsilon1 ordering,

    P ~ F = [[0,A],[eta_tau A,0]],
    F² = diag(eta_tau A², eta_tau A²).

For even p, A is -2 times the adjacency matrix of two disjoint cliques (sizes p and13-p). For odd p, it is+2 times the complete bipartite adjacency matrix between those parts. This graph description is already owned; the new consequence uses its real symmetry:

    ker A² = ker A  =>  ker F² = ker F.

For example v^T A²v=||Av||² proves the first identity over the real coefficients; the algebraic equality complexifies. This auxiliary coordinate Euclidean calculation is a proof tool, not a physical norm. The result descends to the native real carrier because its real operator has this faithful complexification. Summing invariant blocks and adding the zero normal slot proves ker P²=ker P. Equivalently im P intersects ker P only at zero, and rank-nullity supplies the direct sum.

The proof is for every subset S by the displayed algebraic formula, not a numerical extrapolation from representative blocks. The exact probe verifies the inherited Clifford producer against the product-basis formula for all subset sizes and both K95 normal signs. A nilpotent2-by2 block with rank1 and rank of its square0 is retained as a countercontrol to the false implication from rank alone.

Reused counts on the full n14 carrier:

| Carrier | Dimension | rank P | dim ker P |
|---|---:|---:|---:|
|Tangential connection one-forms|212992|122850|90142|
|Including normal one-form slot|229376|122850|106526|

These are coefficient dimensions, not canonical or physical degrees of freedom. No new global boundary polarization or domain is supplied by the direct sum.

## 4. Where the leading metric source lands

The [sharp primitive-order owner](d2-principal-order-2026-12-13.md) gives the second-base-jet reference-connection response b2(p,xi), including the moving adapted-frame term. It is an allowed real grade2 connection amplitude. Its connection-metric degree3 Euler coefficient is

    C3(p,xi) = -{Theta,xi wedge b2(p,xi)} = K_xi b2(p,xi).

This factorization is an owned formula, not a new computed vertex. Using the same W as in §2,

    W^-1 C3 = P_xi b2.

Let Pi0 be the algebraic projection onto ker P along im P, supplied by §3. Then **Pi0 W^-1 C3=0**. This is the new projected-source consequence. Pi0 is not an orthogonal projection in a physical pairing and not an adopted admission law. Basic metric variations stay functions on X; no arbitrary fibre-dependent metric variation is introduced.

The source can be nonzero and have rank6, as already owned, while its Pi0 projection vanishes. The statement is pointwise about the highest normal/base derivative symbol. It does not annihilate lower metric terms, fermion sources, coefficient derivatives, tangential derivatives or interaction terms.

## 5. What the projected constraint question now is

For the finite constant-coefficient **diagnostic**

    P d_n t + kappa t + P b2 d_n^3 p = f,   kappa!=0,

the kernel projection is algebraic:

    kappa Pi0 t = Pi0 f.

On im P the restricted P is invertible, so this diagnostic has a first-order normal equation. This is a consequence of the principal-plus-mass expression, **not a truncation adopted as D2's complete equation**. The code's3-dimensional control checks this distinction and shows that an arbitrary source need not be range-compatible.

In the actual D2 equation, W^-1 times the remaining connection block contains the compatible reference derivative, the mass, background-dependent algebraic terms and tangential derivatives. The projected equation is therefore the actual Pi0 lower/coupled row, not automatically kappa Pi0t=0. Its rank, constraint chains and preservation remain to be established. With variable geometry, differentiating a decomposition introduces derivatives of Pi0; the fixed-coefficient direct sum is not a transported solution splitting.

The prior kinetic rank and this semisimplicity result do not complete Dirac-Bergmann analysis. Null-normal cases, mixed higher-derivative metric variables, actual admitted traces, charges and a physical conserved pairing remain separate. No principal Jordan result implies nonlinear stability or positive energy.

## 6. Acceptance and continuation

[Probe](../../tests/program-focus/d2_normal_kernel_probe.py) and [certificate](../../lab/process/d2-normal-kernel-certificates.json):150 exact controls, including actual Clifford-to-graph similarity, squared graph identity, kernel/image independence, both normal signs, reused counts, nilpotent and source-projection countercontrols. The general proof is §3; native source factorization is cited in §4. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-16-d2-normal-kernel-review.md) checks the identification, algebra and scope. No Lean or full canonical verification is claimed for this T2 result.

B386->387, LB245->246; both active bets remain4/24. LC387 is due next. No scientific matrix-cell/intersection/shrinkage, ledger, SOURCE, grade, cap, priority or physical-choice movement. Requirements(i)-(iii) and LT-SM8 retain their existing statuses.

For later ordinary B selection, the next discriminating native object is the **actual lower-order connection equation projected by Pi0, including its metric/tangential dependence**, before any claim that these algebraic coefficient directions are first- or second-class constraints. It is not another boundary-rank census or a choice of inverse on the radical.

Plain English: the principal zero modes do not conceal longer zero-mode chains, and the highest metric forcing does not drive them. Any genuine constraint imposed there must come from the remaining terms. That gives the next calculation a precise target without pretending the physical constraint problem is finished.
