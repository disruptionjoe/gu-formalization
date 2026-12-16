---
title: Momentum support alone does not close the merged frozen readout
status: exploration
doc_type: structural-result
created: '2026-12-15'
basis_revision: f2b12982ad7f35ada384325c2d40ac87d4dffc39
program_target: BET-POSITIVE-MERGE
tier: T1
expected_delta: Classify all real momentum cancellations and support-only quotient admission.
actual_delta: ESTABLISHED exact five-plane principal descent locus and affine constant-lower classification; RULED OUT nonzero Lebesgue-L2 support-only autonomous quotient with arbitrary amplitudes in the declared frozen class.
class_covered: Frozen reference D2 matter matrices, fixed O on E1920, arbitrary complex amplitudes at every admitted momentum; constant lower coefficient only.
premises:
- explorations/conditional-build/lc-view-jets-2026-12-14.md
- lab/process/admission-readout-assessment-2026-12-14.md
source_bridge:
  status: conditional
  reason: SPECULATIVE autonomy demand; source does not require autonomous observers and no full variable-background bridge is supplied.
kill_condition: The tested momentum-only autonomous-quotient route fails if its descent locus is Lebesgue-null; this does not kill positive views or the bet as a whole.
missing_object: Same-action admitted amplitude or dynamic-readout/current bridge.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# A support cut cannot replace the missing amplitude condition

**ESTABLISHED:** the full real principal defect pencil of the owned joint readout vanishes exactly when xi6=...=xi13=0. It is a five-plane in R13, not a union of unnoticed mixed-momentum cancellations. Any fixed constant lower coefficient leaves an empty or translated five-plane as the full descent locus.

**RULED OUT in class:** a nonzero ordinary Lebesgue-L2 momentum-support-only space, retaining arbitrary E1920 amplitudes at each allowed momentum, on which this frozen joint readout is autonomous. This is a quotient-closure result, not a positivity, ghost, instability or physical-observer no-go.

**UNDETERMINED:** physical merge/current, constrained amplitude domains and transfer to the variable-background or full coupled D2 system. Nonautonomous views remain allowed.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). **SPECULATIVE LC autonomous-merge interpretation** on held K95 reference matrices; K77 control only. No state, norm, domain, boundary realization, datum, SOURCE claim, grade, ledger verdict, scientific matrix status, cap or priority adopted or changed.

program_target: BET-POSITIVE-MERGE; tier: T1; expected_delta: full momentum-pencil and support criterion; actual_delta: ESTABLISHED classification and scoped support-only exclusion.

## 1. Selection, criteria and reuse

LC383 selects BET-POSITIVE-MERGE:21 runs remaining versus Joint Witness20. Prior T1 work is accepted. [View jets](lc-view-jets-2026-12-14.md) already computed zero coordinate defects1-5 and nonzero6-13. That did not prove their linear independence: nonzero coordinate defects could cancel at other momenta. [Admission assessment](../../lab/process/admission-readout-assessment-2026-12-14.md), section6, named precisely the domain-dependent kernel question and declined a scalar frequency explanation of the5/8 pattern.

The new test classifies the entire existing momentum pencil, then arbitrary support-only admission in that frozen class. It neither varies the positive quotient family nor performs a readout-hull census. [Preregistration](../../lab/process/lc-support-descent-preregistration-2026-12-15.json) was published at e03656d51 before computation: E/R/U=.85/.05/.10. ESTABLISHED means the exact classification succeeds; the class exclusion is its consequence. Standard linear algebra and the inherited explicit witness informed the forecast, excluded from blind discovery calibration. Operational Brier=.035. No physical GU odds change.

```gu-typed-objects
result: frozen momentum-pencil kernel and support-only autonomous quotient criterion
carrier: E1920 complex full-Dirac primitive matter amplitudes; output S128 cubed LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: no physical pairing used; Lebesgue-L2 is a test function-space class ON=coefficient_Fourier_amplitudes
real_structure: real momentum and real fixed bosonic coefficients; independent complex matter/bar fields
grading: thirteen tangential momentum variables, no particle grading
action_owner: repository-construction -- frozen reference principal coefficients inherited from D2 SF; no full coupled evolution or globally constant D2 solution asserted
target: linear readout quotient descent MAP-TYPE=intertwiner
```

## 2. Complete exact pencil

Use the unchanged O=(F,FN4,FN5), right inverse J, Q=I-JO, and normalized principal N_j from the view-jet owner. OJ=I, im Q=ker O. Put

    D(xi)=O N(xi) Q=sum_(j=1..13) xi_j D_j,
    N(xi)=sum xi_j N_j,   D_j=O N_j Q.

The existing fixed hidden family is Wv=Q e4 v. Its only nonzero components are zeta4=v/2 and zeta5=-gamma4 gamma5 v/4. OW=0. The first S128 output block of D_j W, j=6,...,13, is

    c_j gamma0 gamma4 gamma_j,
    (c6,...,c13)=(3/4,3/4,1/4,1/8,-3/4,-3/4,-3/4,-3/8).

These are eight distinct Clifford basis blades. The full complex Dirac representation of Cl14 is faithful (no Weyl or physical quotient restriction is made), so their independence as Clifford elements is independence as128x128 maps. Extracting their coefficients gives an8x8 diagonal minor with determinant729/262144. The [exact probe](../../tests/program-focus/lc_support_descent_probe.py) reconstructs every D_j from the same raw native coefficient and inverse; it does not assume the coefficients from prose.

If D(xi)=0, then its product with W has zero first block, forcing all xi6,...,xi13 to vanish. Conversely D1=...=D5=0 as complete maps, verified again, so those five coordinates are free. Thus

    ker(xi -> D(xi)) = K = span(e1,...,e5).

This is an exact coefficient argument for arbitrary momenta, not extrapolation from sampled directions. It proves rank8 of the momentum-to-defect map. **It does not assert rank8 of D(xi) as a spinor operator**, nor that any chosen nonzero spinor v detects every nonzero xi.

## 3. Support-only admission, with the function space stated

First take the principal-only constant-coefficient control partial_t u+sum N_j partial_j u=0, Fourier multiplier -iN(xi). Here xi ranges over R13. O is a pointwise coefficient readout retaining all13 tangent coordinates, not evaluation or integration onto a four-dimensional section. Fix a measurable support S and retain every complex1920-component amplitude at each xi in S. On each bounded momentum truncation the multiplier and O,J,Q are bounded on L2(S intersect B_R,d13xi;C1920). Exponentials and the kernel-preservation criterion are therefore well defined there, without an unrestricted high-frequency semigroup claim.

The kernel of the pointwise readout is invariant iff its generator kills it after applying O, equivalently D(xi)=0 almost everywhere on the retained support. Necessity follows by choosing arbitrary L2 amplitudes in im Q on any bounded positive-measure region where a defect entry is nonzero; sufficiency is the intertwining O N=Nbar O with Nbar=O N J. This is the previous kernel criterion applied to multiplication operators, not a new well-posedness assumption.

Consequently support-only descent holds iff S is essentially contained in K. K has Lebesgue measure zero in R13. An ordinary L2 function supported there is zero. Hence no nonzero ordinary Lebesgue-L2 support-only admitted space with unrestricted amplitudes yields this autonomous readout. Every positive-measure support meets the obstruction, including open support cuts; no particular CW domain or physical positivity cone is identified by this statement.

The ambient Lebesgue measure here defines the frozen Fourier test class; it is not the native fibre measure or a selected physical state norm. This result does not license replacing the native measure or solving variable-coefficient equations by Fourier multiplication.

### Constant lower coefficients

For any fixed complex matrix V, the frozen multiplier is -(iN(xi)+V). Its descent locus is

    Z_V={xi in R13 : i D(xi)+O V Q=0}.

If no solution exists, Z_V is empty. If xi0 is one solution, subtracting its equation shows Z_V=xi0+K. Thus a constant lower term can translate or destroy the locus, but cannot give it positive13-dimensional measure. We do not calculate V for a full native background here. The principal result is already sufficient for the frozen support-only conclusion; this affine observation bounds what constant lower terms can change.

## 4. Surviving alternatives and limits

A field independent of directions6-13 is a nontrivial analytic or generalized principal-only control and descends through O. It is not a nonzero L2(R13) field: its transverse Fourier support is a delta-supported five-plane. A torus or a prescribed lower-dimensional spectral measure can also support thin sectors, but supplies a different domain. None is adopted.

An amplitude restriction A(xi) can retain positive-measure momentum support while shrinking the relevant hidden kernel. Its test is O(iN(xi)+V) on ker O intersect A(xi), together with invariance of A(xi). The present exclusion does not cover such polarization constraints, gauge reductions, preparation correlations, enlarged or history-dependent readouts, or continuously updated nonautonomous views.

The earlier local analytic witness transferred one hidden jet to an actual fixed-boson D2 germ. The present complete Fourier-support theorem is only for frozen constant coefficients. It is not a classification of globally admitted D2 solutions, transported observers, interaction-preserved domains or canonical constraints. A positive auxiliary G(K) neither changes the readout kernel nor establishes its conservation, but physical positivity need not require this readout to be autonomous.

This narrows the follow-up: another momentum-only inequality with arbitrary amplitudes cannot solve the declared frozen quotient problem. The next discriminating object is a same-action amplitude restriction with preservation/current, or an explicitly enlarged dynamic readout. No claim is made that the action supplies either. No original instantaneous positive-merge criterion is changed, and the bet remains active.

## 5. Acceptance and continuation

[Certificate](../../lab/process/lc-support-descent-certificates.json):35 exact checks and deterministic replay. The diagonal minor authenticates the universal linear-pencil argument; a mixed-momentum planted cancellation and zero-momentum control test obvious false interpretations. [Lean](../../Lean/GUFormalization/LCSupportDescent.lean) checks only the arithmetic minor and dimension counts. [Reviews](../../lab/process/hostile-reviews/2026-12-15-lc-support-descent-review.md) separately assess the native Clifford extraction and the Fourier/domain claim; no external certification is claimed.

Counter383->384; Positive Merge3->4/24, Joint Witness stays4/24. Both have20 remaining; ordinary B resumes next. No LC result is absorbed into the scientific matrix or ledger. The lane-B route still needs the same-construction physical readout, admission/current and hosting bridge, then independent re-derivation.

Plain English: in this frozen model, keeping fewer momenta while keeping every field amplitude cannot make the merged view predict itself. The only momentum-only exceptions are thin sectors requiring a different function space. A useful continuation must constrain amplitudes or change what is read, rather than choose another positive coefficient norm or broad support cone.
