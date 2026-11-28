---
title: Localized conserved pulses obstruct causal bounded response throughout the fixed-ratio quadratic gravity class
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: LB-CLASS
tier: T1
expected_delta: Replace homogeneous modes with compact conserved forcing and close the earlier critical scalar residue exception using full metric equations
actual_delta: Every nonzero fixed-ratio de Sitter coefficient choice admits a compact conserved pulse with growing gauge-invariant curvature; full retarded metric solutions and curvature uniqueness are established within the declared linear class
class_covered: Linearized constant real four-dimensional quadratic metric Euler equations with alpha nonzero, beta=5alpha/2, expanding flat de Sitter background, ordinary smooth real responses and independently admitted compact conserved diagnostic stresses
premises:
- Lorentz minus-plus-plus-plus, Lambda=3H²>0 and A Lambda+c/2=0
- Full fourth-order linearized metric equations, not order-reduced EFT or a physical state quotient
- Admission of all compact conserved stresses; the proof needs only the displayed metric-seed and TT pulse families
- Causality means equal past full rho and S for equal past sources; boundedness means future uniform bounds on rho and orthonormal S
source_bridge:
  status: conditional
  reason: Source GU does not select this repaired reduced equation, physical source preparation, physical quotient or the ordinary full fourth-order response domain
kill_condition: A full-row compact conserved pulse with unavoidable causal curvature growth excludes the joint causal and bounded response specification; a failed conservation, full-row, support or amplitude check defeats only this discriminator
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Scoped class exclusion evidence and versionless delta only; no source or physics-ledger verdict change
---

# Localized sources close the remaining coefficient exception

program_target: LB-CLASS
tier: T1
expected_delta: Test compact conserved source responses in all nonzero fixed-ratio coefficients.
actual_delta: No coefficient exception remains under the stated smooth full-equation/source premises; physical transfer remains conditional.

**ESTABLISHED:** For every member of the class below, a smooth compact conserved tensor source has a full retarded metric response with exponentially growing scalar curvature or orthonormal linearized cosmological Einstein curvature. These are spatially localized states at every finite time, not homogeneous plane waves. The formerly exceptional scalar coefficient has an explicit compact source too.

**RULED OUT:** A response assignment on all those sources which both agrees on past curvature when sources agree in the past and keeps the specified future curvature uniformly bounded. Linearity of the assignment is unnecessary; the field equations themselves are linear.

**NOT MODELED / UNDETERMINED:** Physical matter realizability or energy conditions of the diagnostic sources; source GU's selected physical domain; quantum ghosts, nonlinear fate, full14D/higher-order corrections, measured lifetime, or an empirical exclusion. The result excludes a joint specification in a repaired coefficient class, not GU or every GU* repair. No new physical choice is adopted. All mission pillars remain INCOMPLETE.

```gu-typed-objects
result: localized full-metric causal response discriminator
carrier: real metric perturbations and compact conserved symmetric tensors on expanding de Sitter X4 LAYER=observed CHIRALITY=N/A
pairing: Lorentz contraction; coordinate spatial L2 and orthonormal component supremum ON=bosonic_metric
real_structure: real Lorentz minus-plus-plus-plus; native K95 reduction conditional, K77 and changed PT domains not transferred
grading: differential order only; no fermionic or physical quotient grading
action_owner: repository-construction -- declared leading four-dimensional repaired quadratic metric action
target: full metric Euler rows and curvature pair rho,S MAP-TYPE=intertwiner
```

## 1. Reuse and source custody

Basis `58b1c4a77ccb31e1f99b33ef1c6cac7a6686fc72`. The [earlier scalar source result](wedge-causal-source-response-2026-11-28.md) already proved a compact improvement-source obstruction except at zero curvature residue. The [LC tensor result](bet-cosmology-tensor-stability-2026-11-28.md) tested homogeneous full-row tensor modes, explicitly not R3-L2 states. This B-lane proof rederives the operator and mass identity and adds localized tensor forcing, an all-row retarded construction and a new critical scalar source. It does not automatically promote LC evidence.

The [wedge reduction](wedge-shiab-einstein-reduction-2026-11-27.md) supplies a conditional repaired origin for the fixed ratio. SC-ACT-01 (draft p43 eq9.1, p44 eq9.4), SC-ACT-02 (p45 eq9.7–9.10) and SC-META-52 supply grammar/multi-time debt, not this four-dimensional stress response or a physical quotient. Read the [source register](../../lab/sources/source-claim-register.yaml). GEOMETER-VS-PHYSICS T02/T09/T11/T12/T15 distinctions remain: K95/K77, printed/repaired equations, ambient/observed/physical carriers and curvature/energy are separate. Mathematical breadth is not source necessity or all-C representativeness.

Predeclared outcomes: valid full-row compact forcing closes the localized-response loophole; failed critical recovery leaves that locus open; absent physical-source admission limits source reach either way. Selection: ordinary B at counter137 after the bounded2+1 current/data task; current map selected this class rederivation. The source-native current/quotient adapter remains the strongest input-qualified alternative. This is not a further W2 continuation or an added construction choice.

## 2. Class, curvature and full equation

On `g=-dt²+a² dx²`, `a=exp(Ht)`, all real t and R3, take

    A R + alpha Ric² + beta R² + c,
    alpha !=0, beta=5alpha/2, Lambda=3H²>0, A Lambda+c/2=0.

Let `K=H²`, `b=beta+alpha/3=17alpha/6`,
`B=A+2Lambda(alpha+4beta)`, and

    rho=delta R[h],  S=delta(G+Lambda g)[h],
    D=g box-Hess+Lambda g.

S is **linearized cosmological Einstein curvature**, not the applied stress tau or a physical energy. Both rho and S are invariant under infinitesimal diffeomorphisms because the background scalar curvature is constant and `G+Lambda g=0`.

The full metric equation is

    [B+alpha(box-2K)]S +(alpha+2beta)D rho-2alpha K g rho=tau.   (1)

Here box is the rough covariant wave operator on the displayed bundle. This is the constant-curvature identity in [Lü–Pope, eq6](https://arxiv.org/html/1101.1971v3), restoring Einstein coefficient A, **before** their later scalar-eliminating/AdS specialization. Only the differential identity transfers; no AdS stability or boundary prescription does. Direct checks below reproduce the owned conformal and TT rows.

The two masses are

    m_s²=A/(6b)=A/(17alpha),  M_T²=-B/alpha,
    M_T²+17m_s²+22Lambda=0.                                  (2)

Thus at least one mass squared is strictly negative for every coefficient choice in this nonzero class. Formula(2) alone does not prove admissible localized growth; the rest supplies it.

## 3. Full retarded metric recovery and propagated constraints

First solve, with zero past data before a compact conserved tau,

    (6b box-A)rho=tr tau,
    [alpha(box-2K)+B]S=tau-(alpha+2beta)D rho+2alpha K g rho.  (3)

Both are normally hyperbolic after nonzero constant normalization. For any symmetric covariant tensor X on this background,

    div(box X)=(box+5K)div X-2K d(tr X),  div(Du)=0.          (4)

This commutator follows by commuting the two derivatives with constant-curvature Riemann tensor; it is independently checked in coordinates. Tracing(3) gives
`[alpha(box-2K)+B](tr S+rho)=0`, hence `tr S=-rho` by zero-past uniqueness. Taking divergence using(4) then gives
`[alpha(box+3K)+B]div S=0`, so `div S=0`.

Finally solve the trace-reversed metric equation

    (box-2K)bar h+2K g tr(bar h)=-2S,
    h=bar h-(1/2)g tr(bar h).                               (5)

Its divergence obeys `(box+3K)div(bar h)=0`, giving de Donder gauge. In that gauge `G_L[h]` is minus half the left side of(5); thus it equals S and `delta R[h]=-tr S=rho`. All rows of(1), including constraints, hold. No division by a critical residue or tensor mass occurs.

Smooth retarded existence, uniqueness and finite propagation use the normally hyperbolic Cauchy theorem on this globally hyperbolic patch ([Bär–Ginoux–Pfäffle, Thm3.2.11 and Cor3.4.3](https://arxiv.org/html/0806.1036v1)). Subsequent forcing is smooth and past compact; on each finite time slab one can cut it off after the slab, solve the compact-source problem and glue by uniqueness. All three supports stay in `J+(supp tau)`; causal futures compose. If the source starts at t0 in a radius R ball, every future support is contained in the fixed comoving ball

    R_* = R+exp(-H t0)/H.                                   (6)

This also proves uniqueness of the complete curvature pair (rho,S) for identical forcing and identical past curvature data, whether or not the metric was constructed in de Donder gauge. A single component or just a scalar trace is not enough past data for that assertion.

## 4. Scalar pulse, including the old critical exception

Suppose `m_s²=-mu²<0`. Choose nonzero nonnegative smooth compact functions f(t),chi(x). Set `k00=f chi`, all other components zero, and **define the source** `tau=G_L[k]`. The compact seed k is not the response h. Locality and linearized Bianchi imply compactness and conservation of tau. Direct scalar variation gives

    rho_k=3H(f'+4Hf)chi+a^(-2)f Delta chi,  tr tau=-rho_k.    (7)

Put `Q=integral rho dx`, `Cchi=integral chi dx>0`. Equations(3),(6),(7) imply exactly

    Q''+3HQ'-mu² Q = (3H/(6b))(f'+4Hf)Cchi.                 (8)

Let `r>0`, `s=-3H-r<0`, `r(r+3H)=mu²`. After the pulse,

    Q=a_+ exp(rt)+a_- exp(st),
    a_+=3H(r+4H)Cchi/[6b(r-s)] * integral exp(-ru)f(u)du !=0. (9)

Integration by parts uses compact temporal support. This works for every negative scalar mass, including

    F0=A+8bLambda=0,  m_s²=-4H²,  r=H, s=-4H,
    a_+=H Cchi/(2b) * integral exp(-Hu)f(u)du !=0.

At that point `a_-=0` exactly. The full reconstruction(3)–(5) remains regular. The old compact family `tau=D zeta` **still has zero critical tail** (`rho=zeta/(2b)`); it was not wrong. The larger compact Einstein-seed family excites a mode that this family cancels. No positive energy or matter realization of tau is claimed.

Fixed support converts (9) into `||rho||sup>=|Q|/V` and `||rho||L2(dx)>=|Q|/sqrt(V)`, with V the coordinate volume of the support ball. These grow exponentially for late t.

## 5. Tensor pulse: a fourth moment replaces the vanishing average

Suppose `M_T²=-mu²<0`. On spatial R3 define the local differential operator

    P_ij=delta_ij Delta-partial_i partial_j,
    Pi_ij,kl=(P_ik P_jl+P_il P_jk)/2-P_ij P_kl/2.

Pi maps compact symmetric tensors to compact transverse-traceless tensors and `Pi²=Delta² Pi`. It is not a nonlocal order-zero orthogonal projector. For `e=diag(1,-1,0)`, set `F=Pi(e chi)`. All moments of degree<4 vanish, but

    J=integral z^4 F_11 dx=24 integral chi dx>0.              (10)

This is important: compact divergence-free tensors have zero unweighted average. The scalar averaging proof cannot simply be copied.

Take `tau_ij=a² f F_ij`, `tau_0mu=0`; it is conserved and compact. For `h_ij=a² gamma_ij` spatial TT, set

    L=partial_t²+3H partial_t-a^(-2)Delta,
    S_ij=(a²/2)L gamma_ij,
    delta E_ij=-(alpha a²/2)L(L+M_T²)gamma_ij.               (11)

All other rows vanish by trace/divergence. This follows directly from(1); the a² covariant tensor factor is essential. Solve retarded
`(L-mu²)X=-2fF/alpha`, `L gamma=X`. They preserve TT and the support bound(6).

Moments of X and gamma below degree4 vanish by triangular induction (Laplacian lowers degree2). Thus, with `q=integral z^4 X_11 dx`,

    q''+3Hq'-mu²q=-2J f/alpha,
    q_+=-2J/[alpha(r-s)] * integral exp(-ru)f(u)du !=0.      (12)

The orthonormal curvature component is `S_hat11=a^(-2)S_11=X_11/2`. Its fourth moment grows. On the fixed support ball, Holder and Cauchy–Schwarz yield exponential lower bounds on its supremum and coordinate L2 norm, using the finite L1/L2 norm of z^4 as denominator. These are gauge-invariant curvature sizes, not energy or Hilbert norms. The full-response uniqueness in§3 prevents a different tensor/scalar addition with the same past (rho,S) from cancelling it.

## 6. The class result and its precise ceiling

By(2), either§4 or§5 applies. Therefore every allowed coefficient choice has at least one compact conserved diagnostic source with unavoidable causal growth in the specified curvature pair. If a response assignment gave bounded future rho and S for both this source and zero source, and gave equal past curvature for equal past sources, their difference would equal the growing retarded curvature. The difference of two bounded responses cannot grow unboundedly: contradiction.

This is a simultaneous-requirements theorem. It is **not** that every source grows, every fixed observer sees growth, or every mathematically admitted source is physically preparable. At late times linear perturbation theory itself fails; no nonlinear singularity, runaway energy exchange, measured disruption time or source-GU falsification follows.

Controls and retained routes:

- Pure Einstein `alpha=beta=0` lies outside this class; for `tau=G_L[k]` it has the compact response `h=k/A` (A nonzero). Do not divide by alpha in that control.
- Healthy scalar/tensor second-order equations have no positive characteristic root; an arbitrary negative-energy label is not used as a growth criterion.
- Choose any compact metric h and `tau=E_L[h]`: its retarded response is compact. Thus the claim is existence of a bad pulse among all admitted sources, not universal source instability.
- The earlier critical improvement cancellation is retained. Its use alone is now insufficient to establish boundedness for the full source class.
- Restricted/correlated sources, future-dependent state choices, alpha0, changed ratio, order-reduced EFT, nonlocal or changed physical domains and higher-order/full14D equations are not excluded here. Their physical viability is not established.

The weakest unproved bridge to GU remains source-selected physical response and admissible matter forcing. A sign change of nonzero coefficients alone cannot solve this full-source problem at the fixed ratio. A proposed state/reference repair must now specify which source or causality premise it changes and earn a falsifiable consequence. No extra family is adopted merely to evade the theorem; historical10/4/net6/0 remains a grouping, not an all-GU parameter count.

## 7. Verification and follow-through

Exact probes check coefficient/constraint identities, coordinate curvature controls, compact TT differential identities, moment and critical-tail algebra, and positive/cancellation comparators. Finite Lean cores certify the displayed polynomial/sign steps only; the geometric identities and PDE proof are written and independently reviewed. Review status, exact counts and artifact hashes live in [the evidence record](../../lab/process/localized-gravity-response.json) and [internal review](../../lab/process/hostile-reviews/2026-11-28-localized-gravity-review.md). No novelty-to-world claim is made.

This removes repeated homogeneous/localization and critical-coefficient scans from the default queue under identical premises. The next physical task is an actual admissible source/current/quotient discriminator, not another sign scan. Joe28f's source2+1 normal-component and current questions are ranked separately from this repaired-gravity class theorem; a one-form index is not by itself spatial localization or a measured family coupling. Progress map and pending evidence delta carry these boundaries. Source/canon/ledger verdicts and program policy are unchanged.
