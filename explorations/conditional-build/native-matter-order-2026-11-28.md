---
title: "Completed square versus kinetic stress: a bilinear-order test"
status: exploration
doc_type: conditional_response_result
created: "2026-11-28"
program_target: LB-CLASS
tier: T1
expected_delta: Resolve a necessary differential-order condition for native matter to supply the Einstein dressing without selecting a coupling
actual_delta: A complete forcing of bilinear weight at most two cannot universally dress a nonzero first-order conserved stress at admitted nonnull transfer; native membership remains conditional and off-conformal geometry supplies a real order-three escape
class_covered: Existing leading K95 wedge with nonzero quadratic coefficient; complete local bilinear matter forcing of total derivative weight at most two; conserved symmetric first-order stress with a realizable on-shell polarized symbol at nonnull transfer
premises:
- explorations/conditional-build/wedge-native-contact-2026-11-28.md -- full tensor operator and reciprocal exchange
- explorations/conditional-build/native-onshell-current-2026-11-28.md -- square and local solution scope
- explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md -- moving conformal support and mixed base-order-three curvature
- explorations/conditional-build/source-prescription-current-2026-11-13.md -- primitive algebraic current, not physical stress
- lab/sources/source-claim-register.yaml -- source custody and open physical completion
source_bridge:
  status: conditional
  reason: The source authenticates primitive connection arrows but does not identify the same-wedge physical stress, complete metric row, reference variations, physical state graph or detector needed to place native matter in this class
kill_condition: Nonzero admitted cubic stress symbol excludes universal exact Einstein-metric matching by the complete weight-at-most-two source class only; it does not exclude another readout, the retained parent or source GU
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: "INTERNAL_TARGET: universal completed-square Einstein-metric matching in the declared low-jet matter class"
canon_verdict_change: none
matrix_or_ledger_effect: Conditional class evidence and pending versionless delta; scientific verdicts unchanged
---

# The square needs the right kind of current

program_target: LB-CLASS
tier: T1
expected_delta: Resolve the bilinear-order condition for native Einstein source matching.
actual_delta: Conditional low-order mismatch with explicit native mixed-curvature escape.

**ESTABLISHED:** completing the displacement square is not sufficient to complete a square around physical kinetic stress. In the declared class there is a precise derivative-weight obstruction. The required tensor dressing is injective at nonnull momentum transfer, so a nonzero first-derivative stress needs a third-derivative forcing term. A complete forcing of weight at most two cannot supply it universally.

**RULED OUT:** that universal *exact Einstein-metric* identity for the stated low-jet class when its on-shell stress witness is admitted. This is not a source-GU exclusion or an exclusion of approximate correspondence.

**NOT MODELED / UNDETERMINED:** whether native physical matter has the required stress and state map in this same wedge. There is an explicit geometric escape outside the reduced class: mixed ambient curvature has third **base** derivatives away from the moving conformal support. No receiver, normalization, state rule or new action is adopted. Gravity and overall GU remain INCOMPLETE.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

```gu-typed-objects
result: bilinear derivative-weight criterion for Einstein source matching
carrier: conserved symmetric four-tensors and polarized matter solution jets LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A; separate ordinary Dirac calibration, not native 2+1
pairing: complete variational density pairing and explicitly paired row/column fields ON=declared_metric_and_matter_carriers
real_structure: Lorentz minus-plus-plus-plus; native K95 geometry kept distinct from K77 and the ordinary Dirac comparator
grading: total bilinear derivative weight, not physical chirality or a family index
action_owner: repository-construction -- existing wedge and quantified local matter class; no new selected completion
target: complete source-to-stress identity MAP-TYPE=intertwiner
```

## 1. Reuse, source custody and what changes

Basis `1784967a45502187c6f26286ebffeae786a0ba26`; counter152, ordinary B, LB-CLASS/T1. [Native contact](wedge-native-contact-2026-11-28.md) owns the full tensor dressing, geometric trace ratio and conditional paired exchange. [Native on-shell current](native-onshell-current-2026-11-28.md) owns the Schur square, local current freedom and retained connection control. Neither already tests the derivative weight of a **physical stress** inserted into that square. This is the new discriminator, not a repeated square completion.

SC-ACT-05 and SC-OP-04/05 (draft p46, eq9.16–20) supply first-order arrows, independent fields and the algebraic primitive NE variation. SC-ACT-02 (p45, eq9.7–10) supplies the independent translation variation. SC-GEO-07 (p21 eq3.17, p22) supplies observation geometry. They do not select the physical stress map or the finite reference for this K95 wedge. Source displacement is not ordinary torsion; observation is contraction, not KK projection; the full-U parent is not silently restricted to Sp. Geometer T02/T03/T04/T08/T09/T10/T11/T12/T15/T16 apply.

The reconstructed observed Hilbert stress already exists in its own owner; [observable bridge §1](wedge-observable-bridge-2026-11-28.md) leaves its binding to this K95 wedge open. We do not replace it with the Dirac control below. Source-shaped first order in fermions also does **not** automatically imply first order in base-metric jets.

## 2. The required tensor symbol is injective

Reuse `E=L S`, where `S=delta(G+Lambda g)` and

    L=B I-2 alpha S R_(5/2),   R_(5/2)T=T+(5/2)g tr(T).

If the specified observed metric is to obey `S h_E=lambda T`, then necessarily

    j_eff=E h_E=lambda L T.                              (1)

This identity concerns the actual metric, independently of the detector. At a point freeze its principal coefficients, use `partial_mu -> i q_mu`, and write `Q=q²`. On a conserved symmetric tensor `q_mu t^(mu nu)=0`,

    L2(q)t=-alpha Q t+6 alpha (Q g-q q)tr(t),
    tr[L2(q)t]=17 alpha Q tr(t).                         (2)

Thus for `alpha Q !=0`, zero output first forces `tr(t)=0`, then `t=0`. On the conserved scalar subspace the eigenvalue is `17 alpha Q`; on its traceless complement it is `-alpha Q`. Lorentz covariance makes this independent of the nonnull covector's direction and causal type. The finite timelike conserved six-dimensional matrix has determinant `-17` at alpha=1,Q=-1; that check is a control, not the proof for every q.

The curvature and B terms have lower differential order and cannot change (2). This is the owned beta/alpha=5/2 class. Other quadratic ratios can have a scalar kernel and need their own analysis. No transverse-traceless shortcut is used to prove the full statement.

## 3. Count derivatives across both matter factors

For a local bilinear expression, weight is the sum of derivatives on its two matter factors. For example `(partial barpsi)(partial² psi)` has weight3 even though neither factor has three derivatives. Coefficients and their background derivatives have weight0. All statements are at leading bilinear matter amplitude around a zero-fermion background, with the same held physical definitions.

**Conditional theorem.** Suppose:

1. The complete reduced source `j_eff` has total matter weight at most2, including the direct metric row, frame/section/reference variation and the retained leading elimination term.
2. A specified conserved symmetric physical stress has first-order bilinear principal symbol `t1(k,l)`.
3. The admitted local matter solutions realize its principal polarized jets at a pair with transfer q nonnull and `t1(k,l)!=0`. Equivalently in the constant-coefficient test, there are actual solution pairs with scaled frequencies `z k,z l` for an open range of z. For variable coefficients this is an explicit solution-jet realizability premise; a formal characteristic vector alone is insufficient.
4. `lambda alpha !=0`, coefficients and maps do not depend on the test frequency, and (1) is required universally at the retained order.

Then (1) is impossible. Its left side has weight<=2. Its right side has cubic principal coefficient `lambda L2(q)t1`, nonzero by (2). Lower-weight terms and on-shell identities cannot cancel a coefficient that is nonzero in the stipulated on-shell jet quotient. In the constant-coefficient control this is simply a polynomial identity: a quadratic cannot equal a nonzero cubic on an open interval. Four finite-difference samples already detect the difference.

This is not an appeal to arbitrarily high *physical* momentum. It is a necessary differential-identity test. It does not supply a numerical lower bound on experimental deviations, prove the truncated reduction valid at high momentum, or exclude an approximate low-energy correspondence. Higher orders in inverse kappa may have higher derivatives; no uniform parent limit is claimed. If the highest stress weight is m>=1 instead, the same argument requires weight m+2, provided that highest conserved on-shell symbol has the same nonzero nonnull-transfer witness.

### When the left-hand bound is justified

The existing leading chain rule gives

    j_red=j_g-h(D_g J_g)^dagger j_T+O(h²).               (3)

An algebraic `j_T` and a genuinely second-order **reduced base-metric** derivative `D_gJ_g` give weight<=2 in that channel. A sufficient recipe for the complete direct row is

    L_F=Re barpsi [A^I(j^1 g) partial_I+B(j^2 g)]psi,    (4)

with all density, moving-frame, section and reference effects included in this local jet bound. Metric variation followed by integration by parts gives at most `1+1=2` from A and `2+0=2` from B. If those effects are not represented by (4), membership is unproved. A curvature-dependent principal coefficient `A(j²g)` can instead give weight3; merely saying “first-order fermion operator” misses this.

The Schur self-contact quadratic in the bilinear `j_T` is quartic in matter amplitude. Around zero fermions it cannot supply the missing **bilinear** cubic symbol. Nonzero fermion backgrounds, nonlocal inverse blocks, derivative currents and derivative-dependent field redefinitions need separate tests. An improvement of stress is likewise a different specified map whose on-shell symbol must be recomputed.

## 4. An exact on-shell control, with a physical adjoint

Use ordinary massless Dirac theory only as a calibrated comparator. Its symmetric on-shell stress is the first-order vierbein/Hilbert stress; the Dirac/vierbein framework is standard, e.g. [Armendariz-Picon and Penco, Phys.Rev.D85,044052, §IV.B eq99](https://link.aps.org/accepted/10.1103/PhysRevD.85.044052). No novelty or native GU identification is attributed to this formula.

In signature -+++ let gamma=i times the usual +--- Dirac matrices, with `bar v=v^dagger gamma_std^0`. Take

    p=(1,0,0,1), k=(1,1,0,0), q=p-k, Q=2,
    u=(1,0,1,0), v=(0,1,1,0),
    slash(p)u=0, bar(v)slash(k)=0.

With `j^mu=bar(v)gamma_std^mu u`, the polarized stress is

    t^(mu nu)=[j^mu(p+k)^nu+j^nu(p+k)^mu]/4
      = [[1,3/4,i/2,3/4],
         [3/4,1/2,i/4,1/2],
         [i/2,i/4,0,i/4],
         [3/4,1/2,i/4,1/2]].                            (5)

It is nonzero, symmetric, conserved and traceless, so `L2(q)t=-2t` at alpha=1. Scaling both momenta gives the cubic coefficient. Polarizing the real stress of the superposed physical solution supplies this cross term and its conjugate; it is not an artifact of independent nonphysical adjoints. In contrast, collinear `k=2p` gives a nonzero stress with null transfer and `L2t=0`. A single-wave check would miss the obstruction.

This proves the test is non-vacuous in a familiar matter class. It does not prove that the source's full15S or observed6S physical states contain this Dirac channel with this stress map. The native 2+1 and imposter objects remain distinct.

## 5. The native geometry prevents an overbroad no-go

The owned [wedge reduction §1](wedge-shiab-einstein-reduction-2026-11-27.md) uses

    G_g=y(dx,dx)+K_y(theta_g,theta_g),
    theta_g=dy-C(Gamma_g)y dx,
    Omega_y=R_g^T y+y R_g,
    Ric_G(H_X,U)=(1/2)K_y(sum y^ij(nabla_i Omega_y)(e_j,X),U).

Because `G_g` already depends on first base derivatives of g, the mixed Ricci block has **third base derivatives**. Its metric adjoint can therefore produce weight3 contacts from algebraic native matter currents. It is outside the bound in §3. This does not prove it has the right tensor, sign, physical admission or universal normalization; it identifies a genuine structural avenue rather than inventing a coupling.

On the **moving conformal support** `y=a g`, metric compatibility and g-skewness of covariant curvature derivatives make Omega and this mixed block vanish identically for every g. Consequently the derivative of the composite `g -> J_mixed(g,ag)` vanishes as well. The restricted Einstein response retains base order2. Varying at fixed y and then substituting `y=ag` is not the same operation. A fixed support or a state-dependent/high-jet reference must be varied in full and is not included automatically.

The full-native third-order channel also changes the gravitational operator away from the declared reduction. Its cubic capacity cannot be combined with the old L as though the rest of the reduction stayed unchanged. The next test must derive source, gravity and detector from one owner.

## 6. What reciprocity, light and a future rule can do

Paired source/detector dressing gives Einstein exchange plus contact **if** the required L maps and compatible inverse already exist. It does not alter (1) for the same specified Einstein metric. A different measured metric, a nonlocal detector and the retained Schur contact can still yield an Einstein-equivalent observable; those are outside this forcing claim. No equivalence-principle or light-bending verdict is obtained from the comparator.

The sign-changing trace fingerprint of compact matter and universality remain the prior necessary tests once an actual matching map exists. They are not automatically inherited from completing a square. A future condition could restrict the admitted pairs in premise3, but must do so on the actual matter/gravity system. The prior future-convergence condition alone did not select the exact Einstein branch. No CW-to-wedge intertwiner is supplied here.

| Shared object | Items it bears on | State after this test |
|---|---|---|
| Wedge curvature response and same reference | Gravity matching; gauge/DE composition | ESTABLISHED required order criterion; common physical reduction UNDETERMINED |
| Primitive displacement current | Fermion-to-gravity source; 2+1 current | Algebraic source vertex ESTABLISHED; physical stress/2+1 correspondence UNDETERMINED |
| Complete metric variation | Conservation; universal stress; contact sign | Low-jet universal match RULED OUT only with the stated witness; native membership UNDETERMINED |
| Paired detector and physical quotient | Newton/light response; positive states | UNDETERMINED; source/detector reciprocity cannot replace the forcing identity |
| Future/arrow domain | Mode selection; history completion | UNDETERMINED whether it removes the obstructing admitted pairs |
| Off-conformal mixed curvature | Possible higher-order native source and gravity response | Order-three capacity ESTABLISHED; matching and stability UNDETERMINED |

No new choice family or source-selected prediction. Historical10/4/net6/0 is unchanged and is not a count of parameter dimensions. Zero-quadratic reference/gauge conflicts remain recorded, not repaired here.

## 7. Exact missing input and continuation

The next native discriminator is finite and explicit: the complete same-wedge physical stress symbol and source symbol in the same observed variables, together with the admitted polarized solution-jet graph and reference/support variation. Test their highest weights before any large inverse. If those are not available, this theorem is a necessary specification, not native falsification. Do not run another invented receiver coefficient scan.

Retain the full-parent/mixed-curvature route with its changed gravity operator, derivative-valued source currents, curvature-dependent kinetic coefficients, restricted physical states, different observables, and approximate correspondence. None is credited as a rescue. The present class result does not change source, canon, physics-ledger or pillar verdicts. Class-C representativeness remains conditional; its width witnesses are not repaired by this calculation.

## 8. Verification

The exact probe checks47 finite identities and controls, including Clifford relations, physical-adjoint Dirac cross stress, conserved-symbol rank, cubic scaling, polynomial mismatch and null/changed-order escapes; identical replay is required. Lean checks12 finite algebra/weight lemmas without sorry. The full differential theorem, metric-jet accounting, solution-jet admission and native transfer limits are reviewed prose, not fully formalized PDE results. Two independent noncontributing specialists and one hostile reviewer are required for internal T1 acceptance. No publication or world-novelty claim.
