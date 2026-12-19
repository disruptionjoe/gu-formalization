---
title: D2 reference transport preserves the Clifford-conjugation envelope
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: 0a15e3f8b80e46ac4e27db92117b16c5451c0cd1
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide actual reference covariant transport of the conjugation-negative
  envelope.
actual_delta: ESTABLISHED reference compatibility including moving frames and projectors;
  full coupled-domain closure UNDETERMINED.
class_covered: Local D2 zero-matter connection row on smooth metric background with
  a smooth nonnull normal; actual ambient Levi-Civita spin reference and induced one-form
  connection. Leading background multiplier only at its owned order.
premises:
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/d2-background-conjugation-2026-12-19.md
source_bridge:
  status: conditional
  reason: Action-owned local coefficient identity; no SOURCE identification or completed
    physical solution domain.
kill_condition: An exact reference-transport defect would reject only this envelope
  compatibility; no physical kill.
---

# The geometric reference transport preserves the surviving sector

**ESTABLISHED:** for the actual D2 reference derivative on connection coefficients,

    nabla(c v)=c(nabla v).

This remains true with metric/frame dependence and moving normal projectors retained. Together with the owned principal and leading-background identities, the local connection row through its leading background term preserves the conjugation-negative coefficient envelope. **UNDETERMINED:** full background parity, the coupled metric row, matter, conserved physical current and boundary/solution-domain closure. No positive form, physical constraint or physical mode count follows.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.


Held K95; K77 control only. Classification: `INTERNAL_STRUCTURAL_ONLY`. No new action, state, star, norm, boundary realization or datum. No matrix-cell/intersection, SOURCE, grade, verdict, cap or priority change.

program_target: LB-CLASS; tier: T2; expected_delta: exact reference transport compatibility; actual_delta: ESTABLISHED in the stated local coefficient class.

```gu-typed-objects
result: reference covariant preservation of a linear coefficient involution
carrier: primary-minus real connection one-forms in faithful Clifford complexification LAYER=ambient CHIRALITY=N/A
pairing: native indefinite trace/Hodge pairing ON=connection-coefficients
real_structure: primary-minus sharp; c is complex-linear Clifford conjugation, not sharp or antilinear charge conjugation
grading: c-negative Clifford grades, not spinor chirality
action_owner: repository-construction -- same D2 own-wedge zero-matter connection equation
target: reference covariant transport of c MAP-TYPE=intertwiner
```

## Selection and owned inputs

B413/LB-CLASS follows Joe's Go on the exact continuation of [background conjugation](d2-background-conjugation-2026-12-19.md), accepted at `0a15e3f8b`. LC is not due; no unfinished Tier1 identified. This is a first transport test, not another invariant-hull enumeration. Existing general Clifford-connection naturality is reused, not advertised as a new general theorem. Targeted owner/index searches found no extraction of its consequence for the D2 moving-normal projector term. Observer/readout premise: not applicable to coefficient transport, no state or observer chosen.

[Preregistration](../../lab/process/d2-conjugation-transport-preregistration-2026-12-19.json), published `a496c75d2` before execution, E/R/U=.93/.02/.05, explicitly verification-informed from formula inspection. Outcome E, Brier .0078; odds multipliers1. The bounded test cap1380 native inputs is below1600. No broad physical inference is registered.

The action and derivative must be authenticated on the same construction:

- [Primitive blocks §§2b–2c](d2-primitive-blocks-2026-12-12.md), basis `0a15e3f8b`, supply the actual coframe `e=e0 Q`, `E=e^-1`, ambient Levi-Civita connection Lambda, and `omega=e Lambda E+e dE`, with all first/mixed metric responses. `B=spin(omega)=omega_ab gamma^a gamma^b/4`. This includes fibre derivatives of e0. The split spin connection used in the matter operator is a different expression.
- [Kernel lower §3](d2-kernel-lower-2026-12-16.md), same basis, identifies the connection-row derivative as the induced compatible derivative from **B=A0[g]**, including the Levi-Civita one-form index. Its torsion-free exterior derivative is Alt(nabla). The row is `L_T v=sum_i P^i nabla_i v+kappa v+V_T(v)`.
- [Homogeneous analytic vacuum §A2](source-action-homogeneous-analytic-vacuum-2026-11-25.md) explicitly warns that B is Clifford-compatible while B+T generally is not. We do not replace the actual reference derivative by B+T.

## Intrinsic proof including frame and metric dependence

On the Clifford algebra define the **complex-linear** anti-involution c by `c(w)=-w` on generating tangent vectors, reversing coefficient product order. On grade k it has sign `(-1)^[k(k+1)/2]`. It acts trivially on the exterior/form index. In a local orthonormal Clifford frame, c is constant and B is a bivector, hence `c(B_i)=-B_i`. Therefore, for every coefficient v,

    c([B_i,v])=c(v)c(B_i)-c(B_i)c(v)=[B_i,c(v)].

Ordinary coefficient differentiation commutes with the constant c in this frame. The real Levi-Civita terms acting on the one-form index also commute with it. Thus the full induced nabla obeys `nabla c=0`; alternation gives the same property for D_B.

This is intrinsic, not an argument holding the frame fixed while varying geometry. A metric-compatible connection preserves Clifford multiplication and the vector embedding. Applying the Leibniz rule to `c(w1...wk)=(-1)^k wk...w1` proves the result independently of frame. The actual moving-frame correction `e dE` makes omega Lorentz-skew; dropping it can destroy that property. For a varying metric, the owned local orthonormal-frame identification keeps the Clifford generators and c fixed, while B and its variations remain bivectors. No identification of arbitrary metric fibres without a frame/Clifford map is assumed.

In another smooth module trivialization U, the same statement is `c_U=U c U^-1` and `partial c_U+[Gamma_U,c_U]=0`. The derivative of c_U cannot be omitted. This transformation equation describes the endomorphism acting on coefficient coordinates; U here need not be a newly admitted physical frame. It is a check on change-of-trivialization bookkeeping.

## Moving normals and the actual local connection row

[Symbol closure §3](d2-symbol-closure-2026-12-19.md) proves `[P^i,c]=0`: P^i uses anticommutators with conjugation-even Clifford triples and real exterior/Hodge operations. At any smooth nonnull normal n, the owned direct-sum projection Pi onto ker P_n along im P_n therefore commutes with c. With Q=1-Pi,

    [Pi,c]=[Q,c]=0,
    [nabla_i Pi,c]=0,
    [G_n,c]=0,
    G_n=Pi sum_i P^i(nabla_i Pi)|ker P_n.

The second line follows by differentiating the first with the proved `nabla c=0`; **it does not set nabla Pi to zero**. Thus a changing normal and the kernel-transport term do not drive coefficients across the two c sectors. These statements hold wherever the nonnull direct-sum/projector construction is smooth, not at a null-normal degeneration.

The scalar kappa term commutes with c. The preceding background result proves `[V_T1,c]=0` for the actual T1; consequently the connection-row expression `sum P^i nabla_i+kappa I+h V_T1` commutes with c in its declared leading-background truncation. More generally the same claim is conditional on `c(Tstar)=-Tstar`; no such full-background premise is certified here. In the corresponding smooth small-h kernel block `C_h=kappa I+G_n+Pi V Pi`, every retained term commutes with c, and an inverse, **where supplied by the owned local invertibility result**, does too. This neither constructs a global resolvent nor proves the complete coupled D2 system preserves a physical solution domain.

The prior460 lower bound remains a lower bound; no smaller closed sector is asserted. The loose8128 Clifford-coefficient envelope /113792 one-form bound is inherited. These grades are algebraic labels; they are not the four negative differentiation directions of the frozen matter form and not a positive state space.

## What a displacement would have to satisfy

There is an exact, weaker test than full Clifford compatibility. In a Clifford-adapted frame, for an arbitrary matrix connection A on the faithful full coefficient algebra,

    [nabla_A,c](v)=[A+c(A),c(v)].

Thus it commutes with c for **all coefficients** exactly when `A+c(A)` is central (pointwise, for each one-form component). In particular `c(A)=-A` suffices; central c-even components are also allowed. A proof on the complexification implies the real primary-minus restriction when preserved; the central criterion is stated for the full coefficient algebra, not an arbitrary smaller subspace.

For A=B+T the test reduces to centrality of `T+c(T)`. The leading T1 is c-odd, so its coefficient commutator also preserves the envelope, even though a grade-one T1 is not a spin connection. This is a conditional diagnostic for displaced transport, **not a substitution into the reference-derivative equation**.

Primary-minus adjoint compatibility alone is insufficient: with distinct indices,

    A=i gamma_0 gamma_1 gamma_2, v=gamma_3,
    A^sharp=-A, v^sharp=-v,
    c(A)=A, c(v)=-v,
    [A,v]=2 i gamma_0 gamma_1 gamma_2 gamma_3,
    c([A,v])=[A,v] != -[A,v].

This explicitly crosses c sectors inside the complex Clifford realization of the real u(H) carrier. Conversely `A=iI` is c-even but central and has zero coefficient commutator. Neither control is a new D2 background candidate. Clifford conjugation is an anti-involution on coefficient endomorphisms; it has not been lifted here to a physical spinor-state parity.

## Exact checks, implications and continuation

[Probe](../../tests/program-focus/d2_conjugation_transport_probe.py), [certificate](../../lab/process/d2-conjugation-transport-certificates.json), [T2 review](../../lab/process/hostile-reviews/2026-12-19-d2-conjugation-transport-review.md).

2854 exact assertions include all91 native bivector generators against one representative of each of15 Clifford grades, their induced form-index action, the general defect identity, the sharp-compatible counterexample and the central exception. A varying two-dimensional Lorentz metric controls the actual Levi-Civita/moving-frame formula; separate small matrices exercise moving projectors and changing c trivializations. These are proof controls, not a numerical sampling proof on curved14D solutions. The intrinsic argument is the all-coefficient proof. An initial probe implementation used SymPy booleans in Python sums and a floating zero in a helper; both were corrected before any certificate was generated, with no criterion or forecast change.

This removes one genuine uncertainty: **reference transport does not destroy the algebraic escape found by the no-go audit**. It does not evade the positive-form exclusions, change the native growth findings, or establish a full admissible domain. ROR-42/U01 gains an actual transport compatibility lemma. All other constructions retain their existing atlas boundaries; no conflict or SOURCE claim.

**Single next test:** on the same owned zero-matter germ, determine whether the exact stationary recursion preserves `c(Tstar)=-Tstar` at all orders, or exhibit the first coefficient that fails. The graded multiplier identity and this transport lemma can then be combined at finite coupling only within the owned convergence/regularity class. Metric forcing, matter, current and boundary compatibility remain distinct even if that test passes. No new action or boundary choice is needed to pose the recursion test; no new cap is opened here.

Accounting after acceptance: counter413->414, LB265->266, bets unchanged. Scientific matrix cells/intersections and shrinkage unchanged. No physical adoption, cap or priority change.

Plain English: the geometry carries this larger algebraic sector consistently even when the frame and normal move. That is useful progress toward a coherent restricted system, but it is not yet positivity or a physical constraint. The next question is whether the full stationary background stays in the same sector, beyond the leading coefficient already checked.
