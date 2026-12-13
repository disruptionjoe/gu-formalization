---
title: D2 differential field coordinates and the coupled Hessian
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T2
expected_delta: Supply the same-action fixed-T to fixed-A weak Hessian bridge and its precise order/domain ceiling
actual_delta: ESTABLISHED local coordinate bridge and conditional Schur invariance; native reduced order and domain equivalence UNDETERMINED
class_covered: Existing D2 epsilon1 chart, base metric and affine ambient connection, independent matter and bars, fixed product regulator and transported test variations
premises:
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Same existing D2 reconstruction in K95; no identification with SOURCE or printed equations
kill_condition: An inconsistency in the local coordinate map or chain identity invalidates this bridge, not a physical class
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# High component order is not a coordinate-invariant mode count

program_target: LB-CLASS

tier: T2

expected_delta: compare formulations without changing the action or silently identifying domains.

actual_delta: **ESTABLISHED** local weak coordinate bridge, including the off-shell correction. **UNDETERMINED** native reduced metric order, connection inverse and global transported domain.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). The exact differential toy below is a control of the chain rule, not D2 physics, a conventional replacement, or SOURCE evidence.

Basis `be61260db29433d72ff58fb411de7b2fe133379e`. [Criteria and forecast](../../lab/process/d2-field-coordinate-preregistration-2026-12-13.json) published at `321e1a52e` before computation. Ordinary B353, LB220; next LC355. No Tier1 acceptance pending. No D/E or exterior wave reopened.

```gu-typed-objects
result: local differential field-coordinate bridge for the same D2 weak functional
carrier: base metric p(x), ambient connection t(x,y), independent spinors and bars; epsilon1 chart LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: native variational covector/test-vector duality, including fibre integration ON=transported-local-test-variations
real_structure: held K95 and the existing moving spin trivialization; affine connection real class transported rather than replaced
grading: primitive jets and coupled blocks; not particle grading
action_owner: repository-construction -- unchanged D2 Sw+SF
target: fixed-T versus fixed-A variational comparison MAP-TYPE=intertwiner
```

## 1. Selection and what changed

The previous comparison selected a full-matrix linear sign certificate. [That route is closed in its full-fibre class](d2-matrix-cone-2026-12-13.md); the scalar sign change and generic integrated noncancellation remain as stated in [the fibre-moment owner](d2-fibre-moment-2026-12-13.md). No more fixed contractions or fitted regulators are tested here.

The [order dispatch](../../lab/process/d2-order-dispatch-2026-12-12.md) names a different unresolved comparison: independent primitives and differential changes of variables. The [primitive blocks](d2-primitive-blocks-2026-12-12.md) supply B[g], its two variations and all weak blocks, but do not make this full comparison. Targeted search of those owners, D2 result notes and own-wedge dynamics found the dictionary, not the identity below with its transported-domain qualification. This is a scoped reuse check, not a corpus-wide novelty claim.

The broader three class-level coverage candidates still lack the particular hosting/category/domain objects recorded in [drift follow-up §4a](../../lab/process/drift-followup-2026-12-11.md). This ready LB-CLASS prerequisite supplies a comparison tool, **not a matrix-cell change**. It addresses the order/hosting leg of the empty-class program without resolving it. The order convention remains undecided. No new action or physical choice is made.

## 2. The local coordinate map, including the base/fibre distinction

Retain the existing epsilon=1 adapted moving frame and all geometric dependencies. Write the old coordinates z=(g,T,Chi,barChi), and new coordinates x=(g,A,Chi,barChi), with

    F(x)=(g,A-B[g],Chi,barChi),  A=B[g]+T.
    beta[p]=D_g B[p],  beta2[p,r]=D_g^2 B[p,r].

B is the same A0[g] as in the D2 dictionary; **it is not the fermion split spin connection**. B and the matter connection are not silently identified. A is an affine connection in the same trivialization; its allowed tangent class is the image of the old class. Setting an independent new reality or primary constraint on A would be a different problem. The matter variables are unchanged coordinates, so their mixed blocks follow the same chain law.

On smooth local fields the map has an exact differential inverse. Its bosonic tangent maps are

    J(p,a)=(p,a-beta[p]),       J^-1(p,t)=(p,t+beta[p]).       (1)

No differential inverse or integration constant is needed for (1). This does not imply bounded equivalence on identical Sobolev spaces: beta contains up to two base derivatives of p. It is an identification of jets/smooth fields with **transported** regularity and traces.

Crucially p is a field on X4, while t and a are fields on Y14. beta is a map between those spaces, not a pointwise square matrix on independent ambient metric amplitudes. Its transpose beta* below includes the fibre pairing/integration and base integration by parts. In a fixed product regulator, beta[p] generally reaches the fibre face even if p has compact base support. Thus t=0 at a face becomes a=beta[p] there; it does **not** become a=0. This run does not discard the owned boundary term C13, change the regulator, or supply the moving exterior domain.

## 3. Exact first and second weak variations

Let S(x)=I(F(x)) for the unchanged D2 action. Let E_g,E_T denote the original bulk Euler covectors; DI denotes the full first variation, including the boundary functional. Before integration by parts the first variation is simply

    DS[p,a] = DI[p,a-beta[p]].                             (2)

Using full variational covectors mathcalE (bulk plus boundary-supported functionals), the exact dual pullback is

    mathcalE'_g=mathcalE_g-beta* mathcalE_T,  mathcalE'_A=mathcalE_T.                   (3)

Here beta* is the full transpose on the test spaces. Its fibre-boundary contribution can contribute to the base covector because p=p(x). The analogous formula for bulk Euler expressions alone is only a formal interior identity. The prime denotes coordinates, not a new equation. For every pair u=(p,a), v=(r,b), the full Hessian is

    D^2 S[u,v] = D^2 I[Ju,Jv] - DI[(0,beta2[p,r])].         (4)

Equation (4) follows by differentiating (2); the second derivative of F has only connection component -beta2. The last term includes both the bulk pairing <E_T,beta2> and the connection boundary variational current evaluated on beta2. It remains valid as a weak functional identity without pretending that the original metric covector was pointwise in y. The density, frame and Hodge dependencies are already in I and B. Independent matter and dual Euler rows are not omitted; the map acts identically on their coordinates.

Only if the **full acceleration pairing** DI[(0,beta2[p,r])] vanishes does (4) reduce to congruence. Bulk E_T=0 on the owned zero-matter germ alone is insufficient: beta2[p,r] can reach the fibre face, so compact support of p and r on the base does not dispose of the boundary current. An interior formal operator identity may set the bulk correction to zero, but its full-regulator realization still needs that boundary obligation. The [own-wedge variation](wedge-shiab-action-recheck-2026-11-27.md) §2 gives, in its displayed trace normalization, the connection boundary term

    (1/2) integral_boundary tr[beta2 (Theta T-T Theta)].

The same overall real trace normalization as the action must be applied. The independent-bar fermion term contains T algebraically and adds no derivative-on-deltaT boundary term. This expression names the remaining obligation; it has not been evaluated or set to zero here.

Alternatively a genuinely stationary functional on a specified transported variation domain supplies the needed vanishing. Neither alternative supplies a new D2 boundary law here. Straight paths in (g,A) need not map into the old linear trace domain; if the transported domain is curved, its admissible curves and their accelerations must be used.

Under that full vanishing assumption (or explicitly as a formal interior identity), Write its bosonic Hessian as

    H = [[M,N],[L,K]].

Then, with * denoting the variational formal transpose, not a physical adjoint,

    H' = J* H J,
    M'=M-N beta-beta* L+beta* K beta,
    N'=N-beta* K,    L'=L-K beta,    K'=K.                       (5)

Here L=N* only on compatible paired spaces with the boundary contributions handled; Schur algebra itself does not require that identification. Under the stated assumption this is an identity of the full differential blocks with coefficient derivatives and their boundary pairings. It is not a congruence between selected highest-degree entries. Otherwise there is additionally the full metric bilinear correction in (4). Even bulk E_T=0 alone does not remove its boundary part.

## 4. Conditional effective block and the exact remaining obligation

Assuming the congruence conditions of §3, if K has a specified two-sided inverse on the connection variation/source spaces compatible with the same transported domain, algebra gives

    M'-N' K^-1 L' = M-N K^-1 L.                        (6)

Expand the left side using (5): both cross terms and beta* K beta cancel. This cancellation uses K K^-1=K^-1 K=Id on the stated spaces. Without full acceleration-pairing vanishing the beta2 functional remains, including any boundary part, so (6) as written is not an unconditional germ or off-shell theorem. At zero matter the metric/connection comparison uses the bosonic block; any later nonzero-matter effective elimination must also handle the remaining matter couplings.

**ESTABLISHED:** under those hypotheses, a mere triangular change from T to A cannot change an already defined same-domain effective metric Hessian. **UNDETERMINED:** such a D2 connection inverse/resolvent on a declared admissible domain, and the resulting reduced metric operator. A pointwise mass coefficient or formal inverse-h series is not that inverse. We have not shown cancellation or survival of D2's integrated fourth-order effective coefficient.

For a genuinely constant-coefficient finite square system, evaluated as a full polynomial matrix in derivative variables, J is unimodular and H'=J(-d)^T H(d)J(d) has the same determinant, since det J=1. A native D2 metric row integrated over fibres is not such a finite square system merely by freezing y. Nor may one freeze variable coefficients after composition and drop their derivatives. No native characteristic determinant, physical mode number or index is inferred.

## 5. Exact controls and what they distinguish

```gu-typed-objects
result: exact finite-jet and scalar differential controls of the coordinate bridge
carrier: real two-variable toy and scalar functions of one coordinate LAYER=toy CHIRALITY=N/A
pairing: ordinary variational duality with formal D*=minus D ON=compact-tests-or-explicit-boundary-flux
real_structure: real polynomial coefficients
grading: derivative order, no particle interpretation
action_owner: comparator -- fixed control functionals only
target: chain-rule and coupled-determinant countercontrols MAP-TYPE=intertwiner
```

1. **Nonlinear finite jet.** I=(g²+T²)/2, B=g², T=A-g². At g=1,A=3, the actual transformed Hessian differs from J^T J by diag(-4,0). The correction is exactly -2T in the metric slot and vanishes on T=0. An off-shell congruence without it fails.
2. **Variable coefficient.** beta=x D² has beta*=D² x, not x D². For the fixed polynomials u=x⁴+2x and f=x³-x+1,

       f beta[u] - beta*[f] u = D[x f u'-(x f)'u].

   The endpoint flux on [0,1] is -3. A supplementary boundary-only functional integral D(T²/2) has identically zero bulk Euler row but nonzero full correction: T=-x² and beta2[x,x]=2x² give the endpoint pairing -2. This tests both coefficient derivatives and the danger of silently discarding boundary terms; no D2 boundary law is selected.
3. **Coupled differential toy.** Start with S(g,A)=integral[(g')²+A²]/2, and set A=T+g''. With formal derivative variable d,

       H_(g,T)=[[d⁴-d²,d²],[d²,1]],
       H_(g,A)=diag(-d²,1),      det H=-d².

   The metric entry alone vanishes at d=1, while the coupled determinant is -1 there. Eliminating the algebraic A or T equation gives the same effective block -d². The apparently fourth-order metric entry adds no independent root in this toy. This does **not** establish that D2 has the same cancellation.
4. A fixed noncommuting 2-by-2 block example verifies all mixed terms and the Schur equality without relying on scalar commutation.

[Probe](../../tests/program-focus/d2_field_coordinate_probe.py), [certificate](../../lab/process/d2-field-coordinate-certificates.json): 18 grouped exact checks and five false-premise countercontrols; these are mathematical controls, not a software mutation campaign. The analytic proof is (2)–(6); finite controls check its implementation and failure boundaries, not its universal quantifier by sampling. The independent reviewer caught an initial incorrect shortcut from bulk E_T=0 to full Hessian congruence. The final version retains the boundary acceleration pairing and makes its vanishing an explicit hypothesis. This is a limitation on the native application, not a failed chain rule. T2 specialist acceptance is recorded in the [review](../../lab/process/hostile-reviews/2026-12-13-d2-field-coordinate-review.md).

## 6. Closeout and continuation

| Question | Outcome in the declared scope |
|---|---|
| Same-action local fixed-T/fixed-A weak bridge | ESTABLISHED, with the off-shell second-chain term |
| Conditional effective metric Hessian invariance | ESTABLISHED when the full acceleration pairing vanishes and the same connection inverse and transported domain exist |
| Same boundary or Sobolev domain without transport | UNDETERMINED; the derivative-dependent trace map must be supplied |
| Native D2 reduced order or physical extra mode count | UNDETERMINED; coupled inverse/domain and resulting effective block uncomputed |
| Class-C membership, positive state/current, SOURCE | UNDETERMINED here; no status change |

Forecast E/R/U=.80/.05/.15; ESTABLISHED for the local bridge, Brier .065. One ordinary B scientific run353->354 and LB220->221. Scientific matrix cells, intersections, ledger, SOURCE, action class, priorities, caps, bets and choices unchanged. This is not a derived selection rule. The local geometry and operator-order leg can be reused; requirements (i)–(iii) remain separate. Observer/readout premise: not applicable to this coordinate identity; no retained physical view or autonomous dynamics is asserted.

**Next condition:** compare the full native coupled effective block, not an isolated component order, once a same-domain connection elimination is specified. The cheapest local precursor is the formal leading-h Schur coefficient from the existing D2 blocks with all geometric second-chain terms; label it formal and do not infer finite-coupling control. Reselect against ready class-level alternatives at ordinary B354; LC355 remains due. Do not reopen the closed fixed-linear separator search.

Plain English: changing which connection variable is held fixed can move high derivatives between equations. We now have the exact translation, including the terms and boundary data that must travel with it. A small exact control shows why a fourth-order entry alone cannot count extra modes. Whether D2's boundary-compatible coupled reduction actually cancels that order remains UNDETERMINED; the next useful calculation is its effective coupled block with the inverse and domain stated.
