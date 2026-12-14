---
status: exploration
doc_type: structural-result
created: 2026-12-14
program_target: LB-CLASS
tier: T1
expected_delta: Decide the existing coefficient switch's native solution symmetry and source-free transmission compatibility.
actual_delta: RULED OUT universal native solution symmetry and arbitrary source-free switched transmission for the held J-lift; ESTABLISHED its transparent trace intersection.
class_covered: Held boundary-steelmen J-lift on full complex E1920, action-owned D2 fixed analytic background matter equations, same operator across a noncharacteristic face.
premises:
  - "[Boundary steelmen](boundary-steelmen-2026-12-14.md) fixes O, J and S; no alternative lift selected."
  - "[D2 matter trace image](native-boundary-extension-2026-12-14.md) supplies arbitrary analytic initial jets and native time invertibility."
  - "[D2 functional](d2-common-functional-2026-12-08.md) supplies the completed symbol and independent density-dual equations."
source_bridge:
  status: conditional
  reason: Same GU* completed matter symbol in its declared analytic chart; no SOURCE or full coupled D2 identification.
kill_condition: Nonzero native principal commutator or distributional jump defeats universal same-system sign-switch transmission in this specified class.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# A coefficient sign-switch is not source-free native transmission

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md).

## Result first

**RULED OUT**, for the existing J-lift S and the same action-owned matter operator: S is not a universal local solution symmetry, and arbitrary switched boundary traces do not glue to a source-free solution. **ESTABLISHED:** their transparent intersection consists precisely of unchanged column/dual traces, with pointwise complex dimensions1792+1792. The previously exposed rank128 block is not exposed on this intersection.

A sharp distinction: S commutes with all three base-space normalized principal coefficients, but not with any of the ten fibre coefficients. A calculation suppressing every fibre derivative would miss the obstruction. Even there, lower-order compatibility would still need a separate test. This is not a claim about coupled backreaction or all possible operations on the observer.

Basis `e7ae084ec29c5da7ed8b35f226487e96e4437c95`; [preregistration](../../lab/process/native-switch-transmission-preregistration-2026-12-14.json) published at `9cd0b5b32` before calculation. [Probe](../../tests/program-focus/native_switch_transmission_probe.py), [certificate](../../lab/process/native-switch-transmission-certificates.json), [limited Lean](../../Lean/GUFormalization/NativeSwitchTransmission.lean), [review](../../lab/process/hostile-reviews/2026-12-14-native-switch-transmission-review.md).

program_target: LB-CLASS

tier: T1

expected_delta: Turn the owned coefficient switch into a native action-derived solution/trace test.

actual_delta: RULED OUT the held switch as universal same-system solution symmetry; ESTABLISHED source-free trace intersection. No scientific cell, ledger, SOURCE, grade, cap, bet, priority or physical-choice movement. B365->366/LB229->230.

```gu-typed-objects
result: exact switch principal defect and source-free transmission intersection
carrier: complex E1920 columns plus independent dual rows on K95 Y14 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: independent bilinear p u face flux; auxiliary O-adjoint-O is a distinct form ON=analytic-matter-traces
real_structure: analytic real bosonic coefficients with independent complex matter and dual; no Hermitian bar graph
grading: oneform/scalar slots and Clifford blades, not particle/chirality counts
action_owner: repository-construction -- fixed-background D2 matter subsystem, no new interface action
target: principal solution symmetry and actual trace compatibility MAP-TYPE=intertwiner
```

## 1. Existing candidate, same action, no new realization

[Boundary steelmen §C](boundary-steelmen-2026-12-14.md) fixes onto O=(F,A,B):E→S128³, OJ=I, and

    J_B = J restricted to the third output block,
    P = J_B B,   P²=P,   S=I-2P,   S²=I.

Thus B J_B=I128; P has complex rank128. The lift depends on that declared J. It swaps q+=(F,A+B) and q-=(F,A-B), preserves the auxiliary form O†O, and can reveal rank128 on ker q+. Those are unchanged algebraic facts, not a physical implementation.

Use the same D2 fixed-background analytic matter subsystem and native density as [the trace-image result](native-boundary-extension-2026-12-14.md):

    u_t + sum_(j=1)^13 N_j partial_j u + V u = 0,
    p_t + sum_j partial_j(p N_j) - p V = 0,
    N_j=(A0)^(-1)Aj,  V=(A0)^(-1)C,  p=w barChi A0.

All tangential derivatives are retained. D2-to-completed-symbol authentication is inherited from the prior result and [E2](e2-action-adjoint-2026-12-08.md); frame/connection/density derivatives enter lower-order V and the dual, not a changed principal symbol. At the test point require the held native principal coefficients in the declared orthogonal adapted frame; all analytic lower terms remain arbitrary. This is the explicit native input, not a claim about every untyped reconstruction. Use that frame at the point; j1..3 are the base spatial directions, j4..13 the fibre directions. A0 is invertible on the full1920 carrier, checked in both orders. This is not a W2 stationary Jacobian or the printed nonlinear equation.

We test this fixed S as an operation in one trivialization, not a new physical boundary law. A pointwise analytic extension of S can be considered, but its derivatives cannot remove the principal obstruction below. No second transmission realization, new action, norm or datum is adopted.

## 2. Exact native principal defect

The probe computes [N_j,S]=N_jS-SN_j as sparse Clifford-valued15×15 blocks, acting faithfully on15 copies of the complex128-dimensional Dirac spinor. No modal truncation or floating point is used.

| Directions | [N_j,S] |
|---|---|
| Base j=1,2,3 | Zero |
| Fibre j=4,5,6,7,8,9,10,11,12,13 | Nonzero in each direction |

The first lexicographic witness is

    [N_4,S]_(row5,col0) = -(1/2) gamma_4 gamma_5.        (1)

Here both gamma4²=gamma5²=2 in the owned normalization and the generators anticommute, so the displayed block squares to -I. It is invertible on S128. A direct check independent of the sparse output: N4 maps a column in slot0 to minus that column in slot4, B vanishes on input slot0, B_(slot4)=(3/4)gamma0 gamma4 gamma5, and (J_B)_(slot5)=-gamma0/3. Thus the (5,0) block of 2 J_B B N4 is exactly (1), using gamma0²=-1. The certificate records every direction's nonzero block count, first exact witness and full sparse-operator hash; (1) is sufficient for the conclusion.

**Why this acts on actual solutions.** For T=partial_t+N_j partial_j+V and an analytic zero-order S(t,x),

    T(Su) = S(Tu) + sum_j [N_j,S] partial_j u
                  + (partial_t S + sum_j N_j partial_j S + [V,S])u.    (2)

The analytic Cauchy theorem permits u(point)=0, an arbitrary tangential derivative in direction4, and all other first tangential derivatives zero. Choose that derivative supported in input slot0 with any nonzero spinor v. At the point, every lower-order term in (2) vanishes, while output slot5 is exactly the invertible block (1) applied to v. Hence Su fails the equation. Take p=0 if a full independent-dual solution pair is desired.

This proves the scoped failure on actual local solution germs, not just a matrix mismatch. Derivatives of a moving extension S and arbitrary analytic lower terms do not repair a failure tested with u=0. It does not exclude a derivative/nonlocal transformation, a restricted domain that forbids these jets, another J-lift, or an operator transformed together with the frame. None of those alternatives is tested or adopted.

## 3. Which switched boundary traces nevertheless extend?

Take the same analytic coefficients and the same field trivialization on both sides of H={t=0}. Each side has an analytic solution up to the face. The source-free distributional column equation has singular term

    delta_H A0 (u_+ - u_-).

The independent-dual equation has singular term `-delta_H(p_+-p_-)`. Since A0 is invertible, source-free gluing is equivalent to

    u_+=u_-,  p_+=p_-.                                  (3)

Regular bulk terms cannot cancel these delta terms. Conversely matching full analytic traces identifies the local germs by the prior uniqueness result. This is local; no remote exterior existence or global flux bound follows.

Now assess proposed switched data `u_+=Su_-`, `p_+=p_-S^-1=p_-S`. Substitution into (3) gives the complete transparent intersection:

    B u_-=0,   p_- J_B=0.                               (4)

For columns: `(S-I)u=-2J_B Bu`; B J_B=I makes this vanish iff Bu=0. For rows: `p(S-I)=-2p J_B B`; multiplying on the right by J_B proves equivalence to p J_B=0. The complex pointwise dimensions are

| Trace coordinates | Dimension |
|---|---:|
| Original column | 1920 |
| Transparent column ker B | 1792 |
| Original independent row | 1920 |
| Transparent dual annihilator of im J_B | 1792 |
| Transparent pair | 3584 complex =7168 real |
| Codimension in full independent pair | 256 complex =512 real |

These are coefficient dimensions per point, not a finite count of functional boundary choices or a physical phase-space reduction. Analytic data satisfying (4) have local solutions on each side that agree by uniqueness. Condition (4) is a boundary trace condition only; its preservation at other times is not asserted.

**Explicit rejected data:** u_-=J_B v with v≠0 and p_-=0. Then u_+=-J_B v and the column jump is -2J_B v. Applying A0 gives a nonzero delta source. Both sides separately have analytic extensions, but they do not form one source-free solution of the original system. Nonzero p may additionally be used; cancellation of the bilinear normal current does not cancel the linear delta sources.

Indeed the cotangent switch preserves face flux algebraically:

    p_+ u_+ = (p_- S)(S u_-) = p_- u_-.

So even this native signed face-flux matching is insufficient for same-operator source-free gluing. An interface interaction or a change of bundle identification/operator could make a different problem; no such object is supplied here.

## 4. What happens to the hidden block?

On the transparent intersection Bu=0, so q+u=q-u=(Fu,Au) and Su=u. The new visibility rank is **zero** there. The earlier rank128 visibility remains correct on unrestricted coefficient data, but those data cannot implement a nontrivial source-free jump across this same-system noncharacteristic interface.

This is not information destruction, a positive-state theorem, or a minimum energetic cost. A passive frame change transforms the operator and readouts together; unchanged physical outputs then are a different question. No free-will, observer persistence or spin-structure claim follows. The fixed sign-switch's failure does not close the general gluing hypothesis: it identifies precisely which extra structure that proposed active operation would need.

## 5. Outcomes and next condition

| Item | Outcome and scope |
|---|---|
| Universal solution symmetry of the held S | RULED OUT, native D2 matter analytic jets; principal witness (1) |
| Arbitrary switched source-free transmission | RULED OUT, same coefficients/trivialization, noncharacteristic face |
| Transparent switched trace intersection | ESTABLISHED, exactly (4); ordinary identity matching on that intersection |
| Algebraic flux and auxiliary form preservation | ESTABLISHED, reused/checked, insufficient for source-free extension |
| Other lifts, interface interactions, physical implementation and full coupled domain | UNDETERMINED; not supplied by this test |

Forecast E/R/U .10/.85/.05 resolves RULED OUT, Brier .035 (verification forecast, not GU odds). Thirty exact checks plus fresh replay; limited Lean checks seven scalar/injective-symbol consequences, not the1920-dimensional operator, CK or distributional PDE proof. Two specialists and one hostile reviewer check the native bridge, proof and claim ceiling. Two specialists and the hostile reviewer accepted at the stated scope; one operator reviewer independently derived witness(1) by hand. Affected frontmatter, routing, focus, kill-target, hygiene, conditional-evidence, links, currency and forecast gates pass; the new typed block has zero defects. Protected semantic diff and whitespace pass. The prior full typed-audit28 unrelated defects remain; no repository-wide repair is claimed. No change to old results or scientific ledger statuses.

**Next condition:** do not try more sign conventions on this fixed interface. A meaningful continuation needs an already-owned candidate interface interaction, authenticated transformed operator, or a declared trace restriction with independent physical motivation. Without one, return to the eligible class-level queue. The complete coupled D2 solution/domain obligation remains separate, and the capped exterior remains closed.

**Plain English:** the switch can reveal a coefficient block, but it is not a symmetry of the action-derived matter equation: the fibre derivatives detect it. Both sides of a switched boundary can separately have solutions and matching signed flux while still requiring a delta-function interface source. Without that source, only unchanged traces survive, and the apparent visibility gain disappears. This supplies a native test of the gluing proposal without adopting a boundary interaction or changing the research priorities.
