---
title: Integrated canonical reduction of the retained wedge — six regular acceleration rows and a four-row remainder
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Retain lower terms and the integrated metric momentum in the native constraint calculation, without replacing them by the mass-only control.
actual_delta: Exact bulk canonical shift and kernel elimination retain the lower operators. The six spatial highest-jet rows form a regular second-class block at large coupling on a stated compact reference class; lapse/tilt chain and physical transfer remain unfinished.
class_covered: Linearized own-wedge K95 action on the native stationary large-absolute-kappa branch; compact nonnull fibre patch, fixed native volume on a compact product regulator, base temporal jet analysis with bounded base-spatial frequencies; formal bulk canonical reduction with boundary transport obligations stated.
premises:
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/wedge-retained-symbol-2026-11-28.md
- explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md
- explorations/conditional-build/physical-state-constraints-2026-12-03.md
source_bridge:
  status: conditional
  reason: The own-wedge action, finite reference and bulk canonical domain do not select the printed endpoint, the completed fermion system or physical observables.
kill_condition: Failure of the temporal normal form, canonical shift, kernel inverse or integrated secondary estimate stops that reduction; remaining boundary or four-row constraints cannot be guessed.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: No scientific cell, source, ledger, pillar or physical-choice verdict change.
---

# Result and limits

program_target: LB-CLASS
tier: T1
expected_delta: Execute the next canonical reduction including full lower operators and fibre integration.
actual_delta: Six spatial acceleration variables can be eliminated by a regular bulk secondary block; the four lapse/tilt rows and boundary completion still determine whether a physical gauge quotient exists.

**ESTABLISHED conditionally:** an exact bulk canonical reduction, with the full lower operators left in their actual places, replaces the previous one-channel mass truncation. For native volume restricted to any positive-volume compact product patch in a sufficiently small nonnull neighborhood of the owned off-conformal witness, the six spatial acceleration rows have an invertible secondary bracket for sufficiently large absolute kappa. This is a second-class **subblock**, not a count of physical degrees of freedom.

**UNDETERMINED:** the full remaining Dirac chain, physical tilt/trace classification, regulator-boundary compatibility, transfer to the held printed/fermion operator and positive physical state space. A four-by-four acceleration Schur block is identified below; its preservation can generate further constraints involving the six spatial variables. We do not declare those variables six physical modes.

**RULED OUT, reused:** primary nullity as a sufficient gauge test and the unrestricted pointwise positive local energy. No new physical route is killed by this report.

```gu-typed-objects
result: integrated bulk canonical reduction and residual constraint block
carrier: primitive metric perturbation p on X4 plus full u(H) displacement on Y14, own-wedge native stationary K95 branch LAYER=ambient BRIDGE=own-wedge-canonical-variation CHIRALITY=N/A
pairing: original real trace/form pairing integrated over a fixed finite fibre reference, not positive physical energy ON=bosonic_canonical_fields
real_structure: native primary-minus real carrier; spatial Fourier controls complexified only for algebra
grading: metric temporal jets and connection time-symbol kernel/range, not physical modes
action_owner: repository-construction -- existing own-wedge first action, not printed endpoint
target: bulk canonical transformation and constraint elimination MAP-TYPE=intertwiner
```

**GU-COMPARATOR-ROUTING — scope before inference.** `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). ADM, Dirac and BRST are comparators. No metric tangent is identified with a gauge generator by its signature.

## 1. Frozen preflight and the exact unresolved question

Basis `de793f7d4848021f395194d7b115ac163f373c30`, counter220, ordinary LB-CLASS. This is wave2 of the existing three-wave physical-state packet, not a new investigation. Reuse [wave1](physical-state-constraints-2026-12-03.md), especially its action-custody distinction and exact source block. The delta is **integration and the full lower-block formula**, not another observability census or the same mass-only determinant.

The action remains the [own-wedge parent](wedge-shiab-dynamics-2026-11-27.md), with epsilon identity retained, constant downstairs background and native stationary displacement T_w=O(kappa^-1). Its original primitives have g on X and displacement on Y. No background or regulator is adjusted to produce positivity. We use the original native volume on compact product-regulator patches where dt stays uniformly nonnull, optionally multiplied by one positive constant. No nonconstant fibre weight is introduced. The small witness neighborhood below is a sufficient class for a secondary-rank theorem, not a selected physical reference.

`observer_readout_premise`: no global positive observer or autonomous view. F/M/J belong to another completed operator; no current or observable is transported by declaring a canonical map here. `property_layer`: bulk bosonic canonical fields and constraints. Positivity on a physical quotient remains gated.

## 2. Temporal normal form with every lower block retained

Set p=delta g, Q0=p, Q1=partial_t p, Q2=partial_t²p. Let v=delta T. At fixed base-spatial Fourier frequency, or equivalently as transverse differential operators, compact-base integration by parts puts the quadratic bulk density in the form

    L2 = (1/2)<v,P partial_t v> + <v,M partial_t Q2>
       + (1/2)<v,C v> + <v,B2 Q2+B1 Q1+B0 Q0>
       + (1/2) sum_(r,s=0..2) <Qr,A_rs Qs>
       + p0·(partial_t Q0-Q1)+p1·(partial_t Q1-Q2).       (1)

Here <.,.> includes the **fibre integral** for ambient fields; the Q/p pairings are downstairs. P=P_dt is skew for the original trace/form pairing. C is the complete time-free, formally self-adjoint connection operator, including spatial/normal derivatives, background displacement, frame and density terms. B2,B1,B0 and A_rs are the corresponding complete mixed and direct metric coefficients from the second variation of this same action; A_rs†=A_sr. They are not set to zero or replaced by fitted matrices.

Why (1) covers the temporal derivatives: the connection row is first order in v. Its metric forcing has highest temporal derivative M partial_t³p, with M the owned BH3 map; the remaining terms have at most two time derivatives of p. The direct metric Hessian has order at most four, so it can be written with at most two temporal derivatives on each factor. Terms such as Q1 partial_t v can be integrated onto Q1 and included in B2, with their boundary contribution retained. Background coefficients are time independent. The native metric variation of P acting on T_w contributes at most order two, hence does not change M. This uses the owned derivative-order proof, not a truncation in kappa or frequency.

The precise canonical scope is the **bulk variational jet system**. Normal-boundary Green terms are retained as a boundary obligation in §7; neither a global self-adjoint domain nor a boundary gauge law is inferred from a formal adjoint. Normal IBP is interpreted with its boundary term, not silently dropped. This distinction prevents (1) from asserting a completed Hamiltonian boundary-value problem.

In particular the highest metric momentum in this temporal normal-form representative is

    pi2(x) = integral_V M(y)† v(x,y) dnu(y).              (2)

It is one ten-component momentum per base point, not an independent momentum at each fibre point. The finite reference is fixed for variation; metric-dependent Hodge, volume and insertion variations remain in B and A.

## 3. An exact canonical shift, before secondary preservation

Use the owned constant-rank splitting K=ker P and R=im P. Let Pi project onto K. On R define

    Rm=P_R^-1 M,     M† Rm=0.                           (3)

The second identity is the full bilinear source isotropy, not a vanishing self-pairing alone. M maps into R; it has zero lapse/tilt columns and rank six on spatial symmetric components at the witness. Rm maps downstairs Q2 into ambient fields.

Write v_R=w-Rm Q2 and v_K=n. On the stationary background, P, M and Rm have no time dependence. Direct expansion gives

    (1/2)<v_R,P partial_t v_R>+<v_R,M partial_t Q2>
      = (1/2)<w,P partial_t w>
        + partial_t[(1/2)<w,M Q2>].                    (4)

Thus the mixed derivative is removed by an invertible change of variables and a displayed time boundary term. It is not mode deletion, a gauge choice or a physical norm. The lower potential changes accordingly. All fibre integrals in (4) are retained. The one-channel check reproduces the prior mass-block secondary bracket after the corresponding canonical-coordinate change.

The K equation contains no derivative of n for closed dt. The [closed-time result](wedge-kernel-constraint-2026-11-28.md) gives

    C_KK=kappa I_K+O(kappa^-1),                         (5)

and a uniform inverse on the stated compact patch for sufficiently large |kappa|. A nonconstant scalar weight would change the first-order Euler equation by a term proportional to P(d log weight) T_w. Its K-K compression vanishes, but this does not preserve stationarity of the full native background. Such weighted actions are outside this result until their stationary background and lower terms are rederived. We do not extend the bound through a fibre null cone.

Define D_r=Pi B_r for r=0,1 and

    D2=Pi B2-C_KR Rm.

Then the exact bulk reconstruction is

    n=-C_KK^-1[C_KR w+D2 Q2+D1 Q1+D0 Q0].               (6)

Substitution produces the complete reduced quadratic potential Veff(w,Q0,Q1,Q2); the subtraction term is

    -(1/2)<d,C_KK^-1 d>,
    d=C_KR w+D2 Q2+D1 Q1+D0 Q0.                         (7)

No C, B or A lower term has been omitted. Formulae (6)–(7) are local bulk identities; preservation of their boundary traces is a separate test.

## 4. The full integrated secondary matrix

After (4), the Q2 primary momenta vanish. The canonical Hamiltonian is

    H=p0·Q1+p1·Q2-Veff.

Their preservation gives

    psi=p1-partial_(Q2) Veff=0.                         (8)

The bracket of the primary Q2 momentum with psi is the integrated symmetric matrix

    D = A22 + Rm† C_RR Rm - Rm† B2_R - B2_R† Rm
               - D2† C_KK^-1 D2.                      (9)

All daggers in (9) include the actual fibre integral and formal transverse adjoint. In particular A22 is already a downstairs integrated coefficient. Equation (9) is a completed **formula** for the secondary matrix, not a claim that every native entry has been evaluated.

The native branch bounds and Clifford grades sharpen its leading term:

    D = kappa W + O(kappa^-1),
    W=integral_V Rm(y)† Rm(y) dnu(y).                   (10)

Reason: A22=O(kappa^-1); the leading B2 has Clifford grade1, while Rm has grade2, so their order-one cross pairing vanishes. The compatible connection preserves grade; P applied to a grade2 field has odd grade, so the full spatial/normal first-order term has zero grade2–grade2 bilinear compression, including derivatives of Rm and density. Background N_Tw is O(kappa^-1). Finally D2 is bounded on the compact patch and C_KK^-1=O(kappa^-1). This is uniform for bounded base-spatial frequencies and the fixed native smooth density, not all normal Fourier frequencies or an unbounded operator-norm estimate on arbitrary connection states. It evaluates D's action on the finite-dimensional metric-jet image only.

These lower terms remain in (9), even when their sizes suffice to settle an invertibility question. In particular their O(kappa^-1) part is decisive in the four-dimensional kernel of W and cannot be discarded there.

## 5. Native integrated rank: toy, then full K95

Use the already-owned zero-shift fibre family y=diag(-b,c1,c2,c3), b,ci>0, downstairs g0=diag(-1,1,1,1), clock dt. For spatial symmetric H and q=-1/b, the exact BH3 source has

    (D_a)_(0j)=(b-cj) H_aj/(2b),
    <M H,M H>=sum_(a,j=1..3) (b-cj)^2 H_aj²/(4 b³ ca cj).

Since P² M=4q M and P is skew,

    <Rm H,Rm H>=-<M H,M H>/(4q)
       =sum_(a,j=1..3) (b-cj)^2 H_aj²/(16 b² ca cj).     (11)

At b=2, ci=1 this is ||H||_F²/64. In coordinates
(H11,H12,H13,H22,H23,H33), W_point has diagonal

    (1,2,2,1,2,1)/64.                                 (12)

The spatial trace H=I has value3/64. The adapted 3D-base/9D geometry gives the same formula with a,j=1,2, rank3 and trace value2/64. The full K95 result is verified directly, not inferred from the toy. Lapse and all three tilt columns vanish in M; the four-dimensional conformal amplitude contains H=I and is therefore not in this highest-jet kernel.

Continuity gives a sufficiently small compact neighborhood V of the witness, still uniformly nonnull, with the spatial coefficient W_point>=c I for some c>0. Native volume on every positive-volume compact product patch contained there satisfies W_ss>=c nu(V) I. Consequently D_ss/kappa converges to this positive-definite W_ss, so D_ss is invertible for all sufficiently large |kappa|. No nonconstant weight is selected and no physical energy sign follows.

The six pairs (pi2_s,psi_s) have bracket matrix

    [[0,D_ss],[-D_ss,E_ss]],                            (13)

where E_ss contains the w/other canonical brackets. It is invertible regardless of E_ss when D_ss is invertible. They form a regular formal second-class subblock of the **bulk jet system**, so Q2_s and its primary momenta can be eliminated in that formal interior system. A compatible phase-space realization must still account for normal-boundary contributions to the integrated metric variation. The value of E_ss need not be guessed or zero. This extends the previous scalar mass-only calculation to a native integrated six-row bulk result retaining the native lower terms.

This is not a physical mode count. Remaining first-class or secondary constraints may still involve Q0_s,Q1_s,p0_s,p1_s,w. In particular a nonzero trace component in this regular acceleration block neither proves nor disproves a physical scalar after the entire constraint chain.

## 6. Exact four-row successor, rather than another principal test

Split Q2=(Q2_s,Q2_theta), with theta=(00,01,02,03). Write

    partial_(Q2) Veff = D Q2 + ell(w,Q0,Q1).

Solve the six equations:

    Q2_s=D_ss^-1[p1_s-ell_s-D_s,theta Q2_theta].         (14)

The remaining four equations are

    p1_theta-ell_theta-D_theta,s D_ss^-1(p1_s-ell_s)
       - Xi Q2_theta=0,
    Xi=D_theta,theta-D_theta,s D_ss^-1 D_s,theta.         (15)

W has zero theta rows/columns, so Xi=O(kappa^-1). Its first nonzero coefficient and the preservation brackets, with the exact bulk boundary/domain obligations, are the **next computation**. If Xi is invertible, the four remaining acceleration rows are second-class at this stage; if it is singular, preserve its null constraints and classify the resulting chain. Xi=0 alone would not prove gauge. No eigenvalue sign or characteristic speed substitutes for this calculation.

The ordinary metric/energy question is still open: the canonical potential here is action-derived, but no calculation identifies the trace equation with a Hamiltonian constraint sourced by a physical matter stress. The current-to-stress and action-to-held-operator maps remain unbuilt.

## 7. Boundary and physical-transfer obligations are explicit

A fixed product regulator is not automatically diffeomorphism invariant. The change v_R=w-Rm Q2 transports a homogeneous boundary condition on v_R to a Q2-dependent condition on w. For example v_R|boundary=0 becomes w|boundary=Rm Q2. Keeping homogeneous w boundary conditions instead would change the admissible system and could erase a metric equation by hand. Likewise (6) must satisfy whatever original trace/flux condition is chosen for n. The local bulk rank theorem does not verify either condition.

No compactly supported connection variation is identified with an arbitrary global shift Rm Q2. Equations (4) and (9) are identities of the variational density plus transported boundary terms; any completed phase-space realization must carry those terms and traces. A reference spanning null clocks, a signed cancellation, a singular weight, a noncompact whole-fibre domain or an incompatible boundary condition is outside the invertibility conclusion and must be checked separately.

The full own-wedge Euler equation also remains distinct from the printed endpoint and the completed fermion dynamics. There is no licensed map taking this subblock to a quotient of their negative-square principal directions. Neither F/M/J readout descent nor a positive conserved physical current has been established.

## 8. Verification, linkage and continuation

The exact probe passes 21 checks, including actual conformal-support rank loss, omitted-lower-term controls and boundary transport. Six finite Lean lemmas accompany it. Two internal specialists and one hostile reviewer accepted the corrected formal-bulk scope; they are not external certification. The finite checks certify the canonical shift, all-lower Schur formula, native Gram and integration controls, residual Schur equations and second-class block lemma. They do not mechanically formalize the full action, functional domains or asymptotic neighborhood proof.

`linkage`: the same native BH3 source, retained displacement, stationary branch, original pairing and fixed reference now determine the integrated momentum, canonical shift and six-row secondary block. **ESTABLISHED** at bulk scope; physical positivity, metric/fermion transfer and commit rules remain **UNDETERMINED**. No rule or choice adopted. `close_match`: presymplectic reduction with algebraic secondary constraints; not the ADM shift verdict or a BRST quotient.

Actual versus expected: the full lower operators have been retained and their contribution isolated in a concrete four-row remainder. This does not complete the entire physical-state directive. One of the two remaining waves is used; one shared wave remains. Continue with (15), its preservation and the original boundary traces. Do not repeat the six-row or mass-only test, and do not promote the trace to physical before the residual chain is settled. No priority, source, scientific-cell, ledger, pillar or choice-budget change.
