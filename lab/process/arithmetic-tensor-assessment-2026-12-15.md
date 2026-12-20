---
title: Arithmetic tensor geometry does not yet supply a native readout bridge
status: process
doc_type: comparator-assessment
created: '2026-12-15'
program_target: LB-CLASS
tier: T3
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
---

# Result: retain a comparator, keep the native priority

**ESTABLISHED documentary distinction:** rank retention and dynamical readout closure are different questions. **UNDETERMINED native application:** the missing object is a same-construction arithmetic tensor encoding of the admitted readout problem, including its allowed operations and error model. The inspected theorem does not by itself supply that encoding. This is not a claim that an encoding is impossible or that the external theorem is false.

**Disposition: adapt and park.** Keep one precise applicability record, linked from the construction atlas. Do not allocate a scientific slot to a numerical substitution that would only repackage an already exact rank. Revive when a concrete compression or distributed reconstruction question has the required model and its answer would change a native next action. Pending T1 acceptance, ordinary scientific selection and LC precedence remain unchanged.

Basis: GU `6092e22d2ea358cffd4c6ef3b18f9cd6740cd4a3`, freshly fetched main. All local owner pointers below were inspected at that revision. External source pin: `openai/math@d8a83e95f2784780115951f4e26343f0de305676`, fetched 2026-12-15. Assessment coverage is the stated rank theorem, the planar-cost framing, the December14 matrix introduction and the release's formalization scope; not the whole repository or all claimed proofs.

> **GU-COMPARATOR-ROUTING.** Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`. See [lab/methods/source-native-comparator-routing.md](../methods/source-native-comparator-routing.md). External mathematics is LITERATURE. No physical norm, state, lattice, action, domain or readout is adopted. Held K95; K77 remains an existing control. SOURCE, NGUYEN-FOREST, grades, ledger verdicts and budgets are unchanged.

## 1. The exact theorem selected

Primary source: [Arithmetic tensor geometry, theorem `thm:robust-cut-rank`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L424-L440). The directory names the December11 edition; the TeX title dates the manuscript December9.

For a product Y of shared-index tensors, let

    Y = Z + G + E,
    Z entrywise in 2^(-b) Z,   G entrywise in 2^q Z,
    ||E||_F <= epsilon ||Y||_F,
    b >= 0, q >= 1 integers, 0 <= epsilon < 1.

For a fixed cut, write r=rank(flatten(Y)), R=rank(flatten(Z)). The stated bound is

    R >= (1-epsilon^2) r
         [q-log2(1+epsilon/sqrt(1-epsilon^2))]/(q+b).

The planar theorem additionally concerns shared indices placed at Euclidean terminals, local maps and wire cost under tensor powers. These are specified representation resources, not physical spacetime, energy or operator eigenvalues. The rank theorem is the smaller first comparison; no planar embedding is needed for it.

This assessment uses the statement conditionally. It does not certify the manuscript proof. The [family385 Lean guide](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md) says its Beal proof differs from the manuscript and does not cover the other three main results, including simultaneous adelic comparison. No Lean build or axiom audit was performed here; formalization of one result is not verification of every result in the release.

## 2. Match against one actual owned readout

[Joint-view-cover](../../explorations/conditional-build/joint-view-cover-2026-11-29.md), sections3-4, gives O=(F,A,B): E1920 -> V384, an explicit right inverse, rank384 and kernel1536. The two views (F,A+B) and (F,A-B) each have rank256 and share a rank128 rowspace. These are coefficient maps, not independently supplied local tensor factors. The full normal-view family has rank1408 and kernel512; it reconstructs the hidden normal gamma kernel of dimension1152, not the entire carrier.

| Required identification | What is owned | Applicability decision |
|---|---|---|
| Target Y and its cut | Linear O and its right inverse; exact ranks and overlap. | O is not presented as a product of shared-index tensors. A matrix can be regarded as a two-factor tensor, but that alone does not identify it with this Y. |
| Arithmetic coordinates | Exact Clifford/readout formulas in a fixed computational convention. | A denominator convention for matrix entries does not establish the theorem's decomposition and congruence error. Any arithmetic lattice must be stated and justified for the intended question. |
| Z, G, E and their bounds | Existing certificates compute O exactly. | No approximation task of this type is declared in these owners. Do not invent error tolerances merely to apply the theorem. |
| Local operations and terminal geometry for the stronger result | Common F-output and linear compatibility are owned. | No native wire-cost/local-operation problem is specified. Arbitrary terminal placement would introduce a comparator model. |
| Useful conclusion | Information discarded by O is already counted exactly. | A lower rank bound would not establish preservation of ker O, a compatible star or a conserved current. |

```gu-typed-objects
result: documentary applicability assessment; no new native theorem
carrier: native E1920 and V384 coefficient spaces; external shared-index tensors separately
pairing: external Frobenius error norm is computational, not native physical pairing
real_structure: native independent-bar convention unchanged; external dyadic coordinates separate
action_owner: native readout owner and its declared frozen construction; no external action
operator_domain: not supplied by a rank theorem; coupled D2 realization remains separate
target: whether arithmetic approximation bounds resolve native readout/current closure
```

## 3. Why exact rank cannot close this gap

The existing [unitarity/readout assessment](unitarity-readout-assessment-2026-12-14.md), sections2-4, already supplies the decisive countercontrol. With O=[1,0], J=(1,0)^T and Q=I-JO, the two generators

    L0 = 0,       L1 = [[0,1],[-1,0]]

have the same readout rank, arithmetic coefficients and right inverse. Yet OL0Q=0 and OL1Q=[0,1]. Thus readout rank alone cannot decide autonomous evolution, even with a positive unitary full flow. This is an exact replay of an existing reference example, not a new native exclusion.

Similarly, writing OJ=I384 turns the retained coefficient reconstruction into an identity matrix, a possible shared-index reference target. Applying a rank lower bound to that identity says nothing about the discarded1536 dimensions or their later influence. The native view-jet owner already computes that influence through ON_j Q. A new rank certificate does not replace it.

The [native view-jet result](../../explorations/conditional-build/lc-view-jets-2026-12-14.md) has zero principal descent defects in directions1-5 and nonzero defects in6-13, with a rank128 hidden response. These facts remain scoped to that operator. Neither this assessment nor the external theorem transfers them to the full coupled D2 system.

## 4. Secondary arithmetic check: a lattice is part of the problem

The introduction of [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex) formulates a bound using the nonzero Smith factors of an integer matrix and its Frobenius norm. This supplies a precise arithmetic comparison, not an invariant of an unspecified rational presentation.

For example I2 and 2I2 have the same kernel and rank over Q, but their Smith factors are (1,1) and (2,2); their ranks modulo2 are2 and0. Multiplying readout coordinates by2 does not change the native kernel criterion. It changes this arithmetic data. This standard exact control shows why a chosen lattice/normalization must have a declared role before arithmetic size is treated as native information. It does not refute an arithmetic theorem formulated with that role fixed.

## 5. What would earn a follow-up

First name a native task where preserving shared readout data approximately has an explicit cost: target encoding, allowed factorwise operations, arithmetic coordinates, error tolerances and the native conclusion required. For the planar/asymptotic theorem also supply terminal geometry and the tensor-power family. Then check whether the new bound is stronger than existing exact rank and kernel certificates. This is a trigger, not a request to construct those objects now.

The existing [atlas](../../docs/construction-atlas.md) U01/U05 and [selection-rule ledger](selection-rule-ledger.json) retain the action-compatible evolution, admitted domain, physical algebra/star and current obligations. No edge is promoted or ruled absent. External “spectral” and “geometric” terminology supplies none of those identifications.

Postflight: theorem and hypotheses identified, native map matched, exact rank-versus-closure and lattice countercontrols replayed, disposition recorded. **ESTABLISHED** bounded typing assessment; **UNDETERMINED** native bridge. No new scientific forecast trial, counter increment, bet or priority. Keep the current native continuation; reconsider arithmetic tensor methods only at the stated trigger.


## 6. Arithmetic toolkit extraction — 2026-12-15 follow-up

**ESTABLISHED (documentary):** the constructions below are located in primary manuscripts, with their hypotheses and native applicability separated. **UNDETERMINED:** a GU implementation of them. This extends the existing record instead of opening a second hypothesis, bet or atlas node.

Joe supplied a summary attributed to an @App0zai thread; the thread and images were not inspected. Primary TeX was read at the same external revision `d8a83e95f2784780115951f4e26343f0de305676`, freshly verified on 2026-12-15. GU basis is `5a67bde2b9e9a6ae88b611189e698ce6f31b12f9`. This is statement custody and hypothesis matching, not a proof audit of the release. No external code or Lean library was run. T3 / LB-CLASS documentary scaffolding receives no scientific trial or counter credit; LC383 remains due.

### 6.1 Source map and corrected mathematical statements

The linked line ranges refer to pinned TeX, so later agents can recover the definitions without the social thread. The manuscript labels are also supplied because rendered theorem numbers may change.

**A. Spectral cost and flats — adapt as literature.** [Arithmetic tensor geometry, introduction](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L78-L193), `modular:thm:flat`, `modular:cor:hilbert` and the controller's self-application [construction](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1274-L1325): planar shared-label cost is half-perimeter times log2 alphabet size; the higher-dimensional quantity is normalized mean width. H is a logarithmic restriction monotone, not an operator spectrum. The manuscript asserts modular spectral flats in every finite dimension and compatible functionals on finite configurations in real Hilbert space. Its dimension-induction contradiction uses computational self-application. This is not a selection of dimension14 or an emergent physical manifold.

**B. Logarithmic folding — retain with hypotheses.** [Simultaneous adelic comparison, section I](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L7160-L7184), `thm:I2` and `thm:Ifold`: for q a prime power, dilation by q becomes period log(q) in log-radius. A full band [L,qL) reads a residue label in the prescribed rescaled limit system. Lift, floor and excess-energy conditions matter; x^q=x alone does not establish the window-capacity theorem. Frequency and temperature here label arithmetic probes.

**C. Bose and Fermi kernels — retain separately from particle statistics.** [Simultaneous comparison, section F.6, `thm:F6`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5767-L5815) gives the Bose projection tail 1/(exp(z)-1), z>0, from damped powers. This measure has infinite mass near zero; it is not a normalized probability law. [Arithmetic tensor geometry, appendix B, `thm:scored-exterior`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7397-L7477) instead gives a logistic probability projection with tail 1/(1+exp(z)) for scored determinant sectors. Its characteristic function is pi*u/sinh(pi*u). The shared formulas do not derive spin-statistics or a GU thermal state.

**D. The arithmetic “derivative” — correct the typing.** The explicit two-lift construction is in [Beal's conjecture and primes of order three, Local lifts and pivots](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1418-L1571), `lem:Fcoefficient`. In A_inf[1/p]/(xi^2), with xi=p-<p>, an algebraic lift and a multiplicative bracket differ by xi*partial(t). Brackets depend on compatible root choices and need not preserve addition. The product rule holds for compatible brackets; polynomial relations give the stated integrality congruence, not unrestricted differentiation. With <p^m>=<p>^m, partial(p^m)=m*p^(m-1). For m>=1 its valuation is m-1+v_p(m), not always m-1. The simple-prime coefficient is1, not zero; its positive valuation contribution disappears. The square-root example assumes odd p and compatible brackets: 2*sqrt(p)*partial(sqrt(p))=1 gives valuation -1/2. None of this is a spacetime or fibre covariant derivative.

**E. Tensor jets — retain the actual filtration.** [Simultaneous comparison, section N, `thm:N1`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10596-L10684) constructs Witt jet probes. In its small-slab regime, a full q-period order-j reading identifies the residue modulo p^j; multiplication obeys its share/height inequalities. The displayed expansion `(z1+xi*y1)(z2+xi*y2)` is ordinary multiplication. Modulo xi^2 it retains value and cross term only. That algebra alone does not prove two arbitrary input windows provide an output jet: use the theorem's admissible intervals, floor, supplied inputs and gate bounds. The finite Witt construction in section N uses X=p-P and a truncated ghost map; do not silently identify it with an unspecified smooth jet bundle.

**F. Code entropy — retain a restricted exact comparator.** [Arithmetic tensor geometry, appendix A, `thm:code-cut`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7050) and its [entropy paragraph](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7386-L7395) concern uniform finite abelian subgroup-code tensors. Cut rank is |projection_S C|*|projection_Sc C|/|C|. Over C, normalization and equal nonzero Schmidt coefficients give entropy log(cut rank). This is not an entropy formula for arbitrary tensors or indefinite native pairings.

**G. Adelic/Hodge comparison — retain with its input category.** [Adelic comparison for tensors and Hodge filtrations, `thm:Aprices`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L387-L445) bounds the weighted expected local comparison gaps by lambda times tensor height over a number field. The scalar specialization recovers the product formula. The [Hodge application](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L122-L141) uses polarized integral variations of weight zero, admissible tests and height bounds. A Lorentzian Hodge star is a different object from this filtration.

### 6.2 The inexpensive typing correction

The first-order lift discrepancy cannot be an ordinary additive derivation on a characteristic-zero field: additivity and partial(1)=0 would give partial(p)=p*partial(1)=0, whereas the chosen lifts give1. This is consistent with the source's explicit warning that brackets do not preserve addition; it is not a contradiction in the construction. It prevents substituting this arithmetic operation for a D2 Frechet, connection or jet derivative merely because the power rule looks familiar.

The multiplication expansion is likewise a compatibility statement about an already supplied extension. It does not manufacture the derivative input from the scalar value. The potentially useful lesson is to keep **value data, extension data and the compatibility law** separate.

### 6.3 Native connections and dispatch conditions

All native applications below remain **UNDETERMINED**. The shared missing bridge is an encoding from a named native object into the stated arithmetic category that preserves the operation and conclusion being tested. No such encoding is adopted here.

| Proposed connection | Existing owner and what the comparison adds | Disposition and first useful step |
|---|---|---|
| Value plus derivative readout | [Native view jets](../../explorations/conditional-build/lc-view-jets-2026-12-14.md) already distinguishes retained values from hidden derivative response. [Action-owned boundary extension](../../explorations/conditional-build/native-boundary-extension-2026-12-14.md) supplies normal-jet recursion from actual D2 equations. | **Attach as a comparator.** Any arithmetic encoding must preserve those recursions or the evolution-kernel criterion. More recorded layers alone do not prove closure. Existing native equations are the cheaper first method. |
| Capacity and shared information | Sections1-4 above already compare the tensor rank theorem with O=(F,A,B). | **Already assessed; no duplicate test.** Revive only for a declared approximate/distributed readout task with allowed local operations, lattice, error and terminal geometry. |
| Bose/Fermi functions and matter | The [rule ledger](selection-rule-ledger.json), REQ-I/II and OPEN-COMMON, still requires a positive state, compatible current and common realization. | **Park.** First specify a native algebra/state and mode or determinant counting problem. A familiar kernel cannot supply these objects. |
| Abelian code entropy and positive merging | [Joint-view-cover](../../explorations/conditional-build/joint-view-cover-2026-11-29.md) owns exact maps and overlap ranks, not a uniform abelian-code state. | **Park behind an explicit encoding.** If a fixed finite positive-merge control is a subgroup-code tensor, compare its joint/overlap cut ranks and normalized entropy. Do not assign a code or positive norm to K95 to obtain the formula. |
| Self-reference and dimension | [Construction atlas](../../docs/construction-atlas.md) keeps Y=Met(X), W2, D2 and frozen operators distinct. | **Retain as external existence mechanism only.** It would need a specified native tensor category and a dimension obstruction; no dimension-selection test is ready from this theorem. |
| Adelic periods and anomalies/Clifford data | T02/T06/T10 in [object routing](../../GEOMETER-VS-PHYSICS-OBJECTS.md) require the carrier, real structure, pairing and operator to match. | **Defer.** Supply an integral/number-field model, relevant filtration or period object and a native invariant before comparing places. Rational certificate entries alone are insufficient. |

The nearest useful connection is the first: layered data can expose information invisible at value level, but a dynamics-compatible extension law remains the decisive object. That principle already informs the native jet work; the arithmetic machinery becomes worth a run only if a concrete encoding yields a bound or distinction unavailable there. No low-cost, high-information native computation with all inputs owned was identified in this extraction. This is a scoped readiness assessment, not a claim that arithmetic approaches can never apply.

### 6.4 Coverage and continuation

Reviewed the cited definitions, statements and local explanations; did not audit all proofs, downstream number-theory claims, Lean formalizations or the social thread. Appendices A/B are ordinary spectral statements; the modular-flat theorem and the later valued/Witt constructions have different hypotheses. These are not one automatically interchangeable theorem package. The preprint filenames and internal title dates differ as recorded in section1; all links pin the same repository revision.

Completeness check: all requested constructions located; derivative additivity, valuation and odd-prime qualifiers corrected; physical versus arithmetic meanings separated; existing native owners and one reuse condition per route recorded; atlas nodes/edges, scientific counters, forecasts and selection unchanged. **Result:** preserve a precise toolkit, with no priority promotion and no SOURCE inference. Continue the scheduled native work, including the due LC slot.

## 7. Conditional tool capture — tensor-power rank-gap amplification (December20)

Authority: Joe's direct request to save the supplied screenshot's tool if not already covered, then resume native L1/L2. Sections1–4 and6.3 already cover the broader tensor/rank comparison. This paragraph attaches the specific amplification mechanism; it creates no separate hypothesis, test slot or priority. Source: user-supplied excerpt headed “Step3. The tensor power trick,” with the modulo-five figure. The excerpt alone does not establish its paper identity or the surrounding communication theorem; neither is newly certified here.

For square matrices of size N, define rho(T)=rank(T)/N. Exact tensor products multiply normalized ranks. If every factor at the correct label has rho>=1-epsilon while every factor at an incorrect label has rho<=1-delta, then r factors give correct fraction >=(1-epsilon)^r>=1-r epsilon and incorrect total <=(m-1)(1-delta)^r. This is algebraic multiplicativity, not a probability claim; no stochastic independence is needed for the identity, but an actual factorwise tensor construction is required. The excerpt's asymptotic choice needs r epsilon->0 and log(m)=o(r) with fixed delta>0. For example epsilon=t^-10, r of order t² and m at most ell^t with fixed ell satisfy those conditions. The pictured four incorrect fractions sum to4(1/2)^5=1/8.

**Disposition: conditional mathematical tool; native applicability UNDETERMINED.** Trigger: an owned native tensor-product family, declared admissible factorwise maps and a uniform correct/incorrect normalized-rank gap, plus a typed reason rank controls the intended readout task. Then compare with the existing exact rank/kernel certificates before dispatch. Do not use this as a selector for a missing admission rule. Rank fraction is not a probability, positive energy, operator norm or stability estimate: a matrix of arbitrarily small normalized rank may retain an arbitrarily large eigenvalue. No tensor family or gap is adopted, and nothing here outranks native L1/L2 or changes SOURCE, matrix, ledger, cap, bet or physical choices.
