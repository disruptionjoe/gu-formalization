---
title: The metric vertex modulo on-shell reidentification terms
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: LB-CLASS
tier: T2
expected_delta: Differentiate the supplied fermion grammar and separate intrinsic
  metric coupling from frame/density reidentification before attempting physical backreaction.
actual_delta: 'ESTABLISHED at formal algebra scope: exact source-block first variation
  and Green-controlled removal of left/right equation-factor terms from bulk on-shell
  metric insertions. The common intrinsic metric vertex for the held completion remains
  UNDETERMINED; boundary terms are retained.'
class_covered: Source eq9.16 displayed branch as operator grammar; smooth fixed-signature
  Hodge variation; conditional first-order density-dual operator on a common Green
  domain. Finite Lorentz3/4 and four-dimensional algebra controls, not native physical
  stress.
premises:
- lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md
- docs/gu-action-reconstruction-2026-12-03.md
- explorations/conditional-build/metric-response-bilinear-2026-12-04.md
- explorations/conditional-build/native-ambient-green-2026-12-03.md
source_bridge:
  status: conditional
  reason: The source specifies candidate signed blocks, not their unique density-dual
    metric family or transfer to the held E1920 completion.
kill_condition: Failure of the exact differentiated grammar or Green factor identity
  stops only that construction. Missing native metric jets or boundary realization
  are UNDETERMINED, not a source exclusion.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: One scientific LB count and evidence only; no scientific
  matrix cell, SOURCE, pillar, physical choice or priority change.
---

# The metric vertex modulo on-shell reidentification terms

program_target: LB-CLASS
tier: T2
expected_delta: Isolate the intrinsic common-action metric vertex rather than substituting coefficient growth for stress.
actual_delta: Formal source derivative and on-shell factor equivalence established; native metric response remains UNDETERMINED.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). Finite controls are diagnostics; no native stress tensor, action completion, quotient or physical detector is chosen.

```gu-typed-objects
result: source grammar metric derivative and on-shell factor equivalence
carrier: source four-field operator E to density-dual E! with separate completed E1920 application LAYER=ambient BRIDGE=common-metric-family-unestablished CHIRALITY=S-FULL-DIRAC
pairing: independent density-dual contraction, not a positive physical inner product ON=declared_sections_and_duals
real_structure: source barred fields independent; K95 held completion distinct from source K77
grading: form degree and metric perturbation order, not particle sectors
action_owner: source-print -- candidate9.16 grammar; common completed variational functional not selected
target: first variation and on-shell bilinear functional MAP-TYPE=homomorphism
```

Basis `1f8baffbe7612f84bdd2af63e23bd8d4a9ea9e44`; preregistration `bbdd8eab9` before computation. [Fixed criteria](../../lab/process/work-packets/metric-vertex-2026-12-04.md), [evidence](../../lab/process/metric-vertex.json), [exact probe](../../tests/program-focus/metric_vertex_probe.py), [certificate](../../lab/process/metric-vertex-certificates.json), [review](../../lab/process/hostile-reviews/metric-vertex-2026-12-04.md).

## 1. Decision-relevant result

**ESTABLISHED, at the declared scope:** the derivative of the source's displayed block grammar can be written without guessing a stress tensor. Not every term in that derivative represents a different bulk coupling. Changes of field identification and density can contribute terms of the form R K+K S. These vanish between solutions of K and its independent dual **after integration, modulo the Green boundary term**. A nonzero boundary contribution is not discarded.

**UNDETERMINED:** the remaining intrinsic metric vertex for the held completed K95 operator. It requires a metric-dependent common action/operator family, not merely the values of A^a and C at the reference section. The result makes the requirement more precise: supply the metric derivative modulo equation-factor terms, together with the retained boundary response. It does not require a unique choice of spinor frame, nor prove uniqueness after that freedom is removed.

The preceding [bilinear-response test](metric-response-bilinear-2026-12-04.md) already located the **first possible** induced metric source at quadratic fermion order. Its coefficient may vanish. This test is the next derivative-level discriminator, not a third coefficient-visibility census. Counter273 has no due LC slot. Exhausted OA2/blind-spot packets remain closed. Observer premise: F/M/J remain coefficient task maps. Property layer: on-shell classical bilinear source, conditional on a common domain; no physical positivity assumption.

## 2. Differentiate what the source actually supplies

Use the exact signed row/column order in the [rendered extraction](../../lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md), official draft p46, eq9.16. In this subsection only, write

    S = star odot, d=d0,
    a=varpi++, b=varpi+−, c=varpi−+, e=varpi−−,
    ba=bar(varpi++)*, bb=bar(varpi+−)*,
    bc=bar(varpi−+)*, be=bar(varpi−−)*, ds=d0*.

The ba/bb/bc/be symbols denote the source's starred connection blocks; they are not an identification of a barred fermion with its physical adjoint. These operators have their original typed source/target slots; notation suppresses those bundles, not their distinctions.

    K = [ S a       S(d+b)    a     d+b ]
        [ S(d+c)    S e       d+c   e   ]
        [ −ba       −ds−bb    0     0   ]
        [ −ds−bc    −be       0     0   ].

For a metric variation h, dot means the derivative along the **same** chosen primitive family, with fields identified for differentiation. The exact noncommuting product rule gives

    dotK = [ dotS a+S dota     dotS(d+b)+S(dotd+dotb)  dota       dotd+dotb ]
           [ dotS(d+c)+S(dotd+dotc)  dotS e+S dote      dotd+dotc dote      ]
           [ −dotba           −dotds−dotbb             0          0       ]
           [ −dotds−dotbc      −dotbe                   0          0       ].       (1)

This is a formal differentiation of supplied grammar, not a numerical metric vertex. In particular dotS=(dot star)odot+star(dot odot). A fixed primitive connection does not license setting all its frame/split components' derivatives to zero. Which components are fixed must be declared in the action's primitive variables. The epsilon factors in the source bilinear must also be differentiated if the chosen primitive variation changes them; they cannot silently be set constant and later counted as a general result.

The southeast zero stays zero for the **displayed source branch**. The source also admits an unspecified nonzero southeast rival. The held completed arrow operator is a separate repository completion; its family/derivative transfer must be supplied before (1) is used to compute its metric response. The source explicitly presents operators of this form as candidates, not a uniquely selected full action. No reconstructed equation here changes that custody.

## 3. Known geometric derivatives and their limit

For a smooth fixed-signature metric G and covariant k-form, hold the coordinate form fixed and put H=G^−1 h. Define H^[k] by applying H to each covector slot. The standard directly differentiated Hodge formula is

    delta_h star_k = star_k X_k,
    X_k = (1/2 tr H)I − H^[k].                         (2)

It follows by differentiating the volume factor (delta vol=(tr H)/2 vol) and each inverse metric in the induced form pairing. Signature is fixed locally, so the absolute determinant is smooth. For h=2G (derivative of G_eta=e^(2eta)G), X_k=(n−2k)I. The probe independently differentiates the determinant/minor definition of star in Lorentzian dimensions3 and4, all degrees, using off-diagonal variations that do not commute with G. These are sign/degree controls, not a GU metric-family selection.

For a fixed map d:E0->E1 with nondegenerate Gram/density forms B0,B1, d*=B0^−1 d^T B1 and Xi=Bi^−1 dotBi give

    delta d* = d* X1−X0 d*.                           (3)

For a differential operator, d^T denotes the formal transpose after integration by parts, and products mean composition: d*X1 differentiates X1. If d varies, add the formal adjoint of dotd with the fixed reference pairing. For spinor-valued forms the Gram derivative includes the spinor identification/pairing data; (2) alone is insufficient. A physical positive adjoint is nowhere assumed.

The source's stars and odot act upstairs. A base conformal variation h=2g does **not** authorize substituting n=14 and a uniform ambient conformal scaling in (2). Its induced ambient h, spin connection and completion must follow the owned lift. The known same-metric bending and a pointwise C matrix do not provide the entire differentiated density-dual operator.

## 4. What cancels on shell, and what survives at the boundary

Let K:E->E! be a first-order density-dual operator on a declared domain, and let bar psi be an independent dual field. Its formal dual K^vee and Green concomitant beta satisfy

    <bar psi,K chi>−<K^vee bar psi,chi> = d beta(bar psi,chi).  (4)

No Hermitian adjoint identification is used. Suppose two candidate derivatives differ by

    deltaK_2−deltaK_1 = R_h K+K S_h,                    (5)

where R_h,S_h are smooth order-zero typed multipliers. On common solutions K psi=0 and K^vee bar psi=0, their integrated metric insertions differ only by

    integral_boundary beta(bar psi,S_h psi).           (6)

Proof: the first term in (5) annihilates psi pointwise; apply (4) to the second with chi=S_h psi. Derivatives of h in S_h are included by composition. If h and hence S_h are compactly supported away from the boundary, (6) vanishes. With free boundary traces it generally does not. These are on-shell equivalent **bulk functionals**, not identical off-shell operators or boundary charges.

A varying invertible density/left pairing, with operator fixed, is a left-multiplier contribution R_h K and therefore has no on-shell bulk source by itself. Hodge factors **inside** the different blocks of K need not be such a common left multiplier. A varying spinor frame contributes left/right factors of type(5); that is not permission to erase all metric dependence, or to impose a quotient of physical histories.

### Finite diagnostic: frozen values do not determine an intrinsic derivative

For K0=diag(0,0,1,2), the map (R,S)->R K0+K0 S has rank12 in the16-dimensional matrix space. Its image is exactly the matrices whose upper-left2x2 block vanishes. The remaining4 entries are detected between left and right kernel vectors. V=diag(1,0,0,0) is not in that image and gives a nonzero on-shell insertion. Thus agreeing on a frozen operator need not determine its intrinsic first derivative even after equation-factor freedom is removed.

This is a finite linear-algebra control, not a GU action candidate or a claim of4 remaining native parameters. It does not prove the existence of two covariant GU completions with arbitrary V. Infinite-dimensional domains, constraints, locality and boundary conditions can change the derivative equivalence problem; their native intersection remains UNDETERMINED. No novelty claim is made for this tangent-space algebra.

### Time-dependent frame diagnostic: the endpoint term is real work

For D=partial_t−L, a field reidentification psi=F v gives

    L_new=F^−1 L F−F^−1 F',
    F=I+eta X(t),  deltaD=X'+X L−L X.

With U'=LU,

    U^−1 deltaD U = (U^−1 X U)'.                      (7)

This uses the same inverse-dual transport as the prior result. Its CTP plus-branch derivative inserts delta L=−delta D, the negative of (7). Both are exact derivatives, not identically zero. The exact control L=diag(1/2,−1/2), X=[[t,t],[1,−t]] has a (1,1) endpoint difference b on [0,b] for delta D, and −b for the CTP delta L insertion. Therefore a field-frame change can leave the bulk on-shell insertion unchanged yet alter the displayed endpoint expression unless boundary data are co-transformed. This is not a dilation gauge verdict or an adopted boundary rule.

## 5. Native input inventory after the computation

| Ingredient | Status at needed scope | What the calculation supplies / still needs |
|---|---|---|
| Source block signs/order and candidate SE=0 | ESTABLISHED transcription | Full formal derivative(1), including all signed lower rows |
| Hodge and formal-adjoint differentiation once metric/pairing family is fixed | ESTABLISHED conditional identities | (2)–(3); not the missing native spinor/pairing family |
| Source odot/Shiab and connection-block metric derivatives in the selected fermion family | UNDETERMINED for the needed common completion | Need the same primitive family, not coefficients varied independently |
| Transfer of that density-dual family to held E1920 A^a nabla_a+C | UNDETERMINED | Pointwise completed coefficients and shape do not determine the intrinsic derivative |
| Intrinsic bulk metric vertex modulo(5) | UNDETERMINED natively | Supply dotK modulo equation factors; frame choice alone cannot settle it |
| Boundary response and dual solution/initial-state prescription | UNDETERMINED physically | Retain(6), and do not identify U^−1 with a physical adjoint |
| Coupled bosonic response plus proper-time probe | UNDETERMINED for D1 | Still requires prior result's same-system Hessian/domain composition |

For K=A^a nabla_a+C, the unevaluated vertex contains (delta A^a)nabla_a+A^a delta(nabla_a)+delta C, with derivative changes of the frame and density accounted for exactly once. Known C at the section is not delta C. A formal local bilinear bar psi K psi can always be written after choosing types, but that alone is not the source/common physical functional required here.

## 6. Acceptance, power and stop

46 exact controls:18 Hodge/scale identities, one formal-adjoint variation,16 source-block product-rule cells, four finite factor-image tests, five time-frame/endpoint checks and two on-shell insertion controls. Source extraction and producer hashes are recorded. A mathematical-physics specialist reviews the written Green argument and native applicability; no Lean, PDE or physical-stress certification is claimed. The standard variation identities are proved explicitly above; no literature novelty is asserted.

Robustness: generic variation/factor identities do not depend on K95, large |kappa|, the stationary branch or a regulator. Applying them to the owned completed operator is K95-conditional and depends on a common metric family and Green domain. The source K77 choice is not silently transferred. The finite controls can detect missing adjoint terms, sign/order errors and discarded endpoints. They cannot determine an unspecified native jet or physical response.

Forecast for a supplied intrinsic native metric vertex: UNDETERMINED, E/R/U=.15/.05/.80, Brier .065. Scoped attempt3 for physical-observable-detection, correlated with attempts1–2, not independent evidence against GU. No likelihood model or GU posterior update. Counter273→274, LB160→161; bets, SOURCE, scientific ledger, pillar, choice budget and priorities unchanged.

`linkage`: the source matrix supplies a differentiated template, while the initial-dual current makes its boundary ambiguity explicit. No positivity, current-selection or boundary requirement is removed. `close_match`: first variation modulo equation factors and the Green boundary identity; no physical equivalence beyond the declared domain.

**Stop this derivative audit.** The remaining input is a common density-dual metric-dependent fermion family (or its intrinsic first derivative plus boundary term) tied to the held completion, and its physical dual preparation/domain. Another frozen-matrix or arbitrary-insertion calculation cannot supply it. This does not close other regular research or reset a packet; resume eligible work under the existing cadence, with this exact input as the revival condition.
