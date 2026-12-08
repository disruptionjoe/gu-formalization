---
title: Invariant volume, stationary probability and a smaller frozen readout
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS
tier: T1
expected_delta: Distinguish classical statistical positivity from a stationary full-carrier state.
actual_delta: Exclusion of nondegenerate finite-covariance stationary laws; free F output Gaussian survives.
class_covered: Realification of frozen free K95 E1920 homogeneous L at c=-11/12 and O8 k=plus-or-minus1, zero insertion.
premises:
- lab/process/work-packets/lc-measure-wave-2026-12-08.md
source_bridge:
  status: conditional
  reason: Coefficient flow is not an owned section-space flow or a physical state/current representation.
kill_condition: A failed covariance obstruction binds only this declared finite frozen target.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Invariant measure diagnostic

program_target: LB-CLASS
tier: T1
expected_delta: Distinguish classical statistical positivity from a stationary full-carrier state.
actual_delta: Exclusion of nondegenerate finite-covariance stationary laws; free F output Gaussian survives.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY; [routing](../../lab/methods/source-native-comparator-routing.md). No physical-state, reality, boundary, norm or algebra adopted. This is an attached Packet E diagnostic, **not E2**: the common coupled action/domain/representation remains UNDETERMINED. `observer_readout_premise`: coefficient task maps; `property_layer`: frozen coefficient histories versus separate output distributions.

## Criteria and typed objects fixed before computation

[Preregistration](../../lab/process/work-packets/lc-measure-wave-2026-12-08.md), commit7140c45c2, fixes a Borel invariant probability with finite second moments and **positive-definite covariance on the entire stated real carrier**. Delta masses, singular stationary laws, nonstationary ensembles and nonlinear measures are distinct survivors. This is not a test of every classical-statistical theory.

```gu-typed-objects
result: stationary full-carrier covariance obstruction and free readout control
carrier: underlying real E1920 and O8 at k=plus-or-minus1 LAYER=ambient BRIDGE=conditional CHIRALITY=S-FULL-DIRAC
pairing: covariance on coefficients versus computational output Euclidean form ON=distinct_carriers
real_structure: realification of complex linear coefficient flow, not source physical reality
grading: homogeneous free L and zero-insertion Fourier record flow
action_owner: repository-construction -- completed frozen fermion operator, not coupled action
target: invariant probability and expectation transfer MAP-TYPE=not-a-map
```

Owners: [threshold-memory](dirac-threshold-memory-2026-11-29.md), [lower decomposition](fermion-lower-decomposition-2026-12-03.md), native fixture in [dressed-quotient probe](../../tests/program-focus/dirac_dressed_quotient_probe.py), and [Packet C contract](../../docs/packet-c-common-representation.md). Exact owner paths and hashes are in the certificate; the inherited half-plane spectrum is reused, not freshly recertified. No native interaction or section equation is substituted.

## 1. Volume does survive realification

For a complex linear A, the underlying real matrix is A_R=[[Re A,−Im A],[Im A,Re A]]. Thus tr A_R=2 Re tr A and tr(A_R²)=2 Re tr(A²). The probe sums scalar Clifford coefficients along the slot diagonal: the full complex128-spinor trace is128 times this sum, since all nonidentity blades are traceless. Exact sparse Clifford computation gives tr L=0, tr(L²)=160 and tr(L_R²)=320 on R3840. The free O8 generators M_k=L8−ikN1 also have zero trace. Consequently exp(t A_R) preserves real Lebesgue volume. This volume has infinite mass on the full space; it is not a normalized stationary ensemble.

This answers the narrow complex-versus-real concern: complex zero trace **does** imply zero divergence of the realified linear flow. It does not prove preservation of a source-selected real slice, nor define infinite-dimensional volume on sections.

## 2. Exact full-carrier probability obstruction

Let X have an invariant probability law under exp(tA), finite second moments, mean m, covariance Sigma>0. Linear pushforward gives m=exp(tA)m and Sigma=exp(tA)Sigma exp(tA^T). Differentiating finite matrices at zero yields

    A Sigma + Sigma A^T = 0.

Set C=Sigma^(-1/2) A Sigma^(1/2). Then C^T=−C. Similarity preserves the second trace, whereas

    tr(A²)=tr(C²)=−sum_ij C_ij² <=0.

The fresh exact native value320 contradicts this for L_R. Therefore the preregistered full E1920 invariant-probability target is **RULED OUT in this frozen class**. This is independent of eigenvalue sampling or an inferred lift from a record eigenvector.

For each realified O8 k=±1 generator, the inherited invariant-cluster certificate encloses eigenvalues in both half-planes, bounded away from zero by more than .734. Positive covariance would make A similar to a real skew matrix, with purely imaginary spectrum, a contradiction. This is a second, spectrum-based application of the same target obstruction. It does not extend the statement to the uncomputed simultaneously backreacted system.

## 3. Singular laws and stronger support diagnosis

The following general finite-linear-flow argument does not require second moments. Let P+ be its invariant spectral projection onto all eigenvalues with positive real part, A+ its restriction, and Y=P+X. For an invariant finite probability, Y has the same law as exp(−tA+)Y: invariance under the invertible forward map implies invariance under its inverse. For some C,gamma>0, ||exp(−tA+)||<=C exp(−gamma t), including Jordan blocks after reducing gamma. Hence for every eta>0,

    Pr(||Y||>eta)
      <=Pr(||Y||>eta exp(gamma t)/C) ->0.

Thus P+X=0 almost surely. The stable projection vanishes by the forward-time version. A stationary finite law cannot give positive probability to the certified expanding coordinates. The point mass at zero remains invariant; center-supported laws may survive, and center/Jordan support is not classified here. No derived rule selects one. In particular, no absolutely continuous stationary probability on the entire carrier can retain these unstable coordinates. This is a standard recurrence/tightness consequence, not a new GU theorem or a chosen stable subspace.

## 4. A smaller output really can be stationary

Exact native identities give O M_full=M_k O, F M_k=D_k F and F L8=0, with D_k=−ik gamma0 gamma1. In the computational Clifford matrix realization, D_k†=−D_k and D_k²=−I for k=±1. F is surjective through its −5I slot. The realified D_k is skew, so its isotropic Gaussian is invariant. A stationary computational **F-output distribution is ESTABLISHED** at zero insertion. There is no assertion of a stationary full-state lift, physical detector, or preservation under the actual nonzero John insertions. The existing defect owners already prevent silently extending free readout closure under all interactions.

An initial full Gaussian also stays a normalized positive probability under any finite-time invertible linear flow, but it need not be stationary. For the control A=diag(1,−1), det exp(tA)=1 while covariance diag(exp(2t),exp(−2t)) grows. Its mean stays zero, so a mean-only readout hides the variance. Expanding/contracting linear flow is not, by itself, bounded chaotic motion with a stationary probability.

## 5. What this does and does not supply

| Object | Three-state result | Exact limit |
|---|---|---|
| Real coefficient volume | ESTABLISHED | Infinite-mass Lebesgue volume, finite-dimensional free flow |
| Stationary full-carrier law with positive-definite finite covariance | RULED OUT | Frozen L_R and O8 k=±1 only |
| Singular / time-dependent positive probabilities | ESTABLISHED examples | No native selection or physical current follows |
| Free F-output stationary Gaussian | ESTABLISHED | Computational pairing, zero insertion, no stationary lift supplied |
| Measure on native physical sections | UNDETERMINED | Section history/flow and representation map not supplied by these operators |
| Expectation equal to physical current/readout | UNDETERMINED | Common action, physical adjoint/star, domain and boundary descent still required |
| Requirement(i) solved by a probability measure | UNDETERMINED physically; not established here | Statistical positivity is not coercive local energy or well-posedness |

[Koopman1931](https://doi.org/10.1073/pnas.17.5.315) constructs unitary evolution on **functions** using an invariant measure; that Hilbert space is not the coefficient carrier. Even invariant infinite Lebesgue measure gives such an L² space, but linear coordinate observables are not square-integrable over its whole unbounded domain. [Wetterich2009](https://arxiv.org/abs/0906.4919) uses additional subsystem/observable structure; arbitrary positive classical probabilities do not supply that representation. These are LITERATURE comparators, not identifications.

Pointwise function algebras with conjugation admit positive evaluation states already; they select nothing. They cannot retain a unital star-preserving image of the owned connection-sharp relation b#b=−1: positivity would require0<=omega(b#b)=−1. Changing the algebra/star therefore still needs Packet E's action-derived map. Neither volume nor Gaussian positivity cancels the native Green defect or supplies boundary isotropy.

## Verification, robustness, forecasts and consequence

[Exact probe](../../tests/program-focus/invariant_measure_probe.py), [certificate](../../lab/process/invariant-measure-certificates.json), [Lean finite lemmas](../../Lean/GUFormalization/InvariantMeasure.lean), [review](../../lab/process/hostile-reviews/lc-measure-wave-2026-12-08.md). Fifty-two exact/Lean audit checks, native provenance hashes and inherited spectral certificate. An initial probe assertion compared QQ(i) zero with Python integer zero and failed; the corrected check compares domain elements. No mathematical target or coefficient changed. Controls include an orthogonal rotation with a stationary Gaussian and a nonnormal saddle with a nonstationary positive covariance.

Lean checks skew second-trace nonpositivity, its positive-trace contradiction, the native scalar320 positivity, growth/variance algebra and the normalized negative-star-square contradiction. **Probability invariance, covariance whitening, the native Clifford computations and the support-tail proof are written/exact checks, not claimed Lean-formalized.** The prerequisite trace/spectrum result is K95-specific; the obstruction lemmas are not. The mean/covariance and support arguments have power to exclude the declared laws; this frozen test has no power to decide nonlinear confinement, backreaction, physical real sections or an alternative derived observable algebra.

Forecast E/R/U .05/.85/.10; outcome R in the declared target, Brier .035. Attempt1 for this precise stationary-coefficient-probability question; related historical attempts are not reconstructed. No GU posterior shift assigned. Intended accounting304→305, LB-CLASS183→184; D1/3,E1/2,C1/3 unchanged. No SOURCE verdict, ledger grade, choice-budget or priority change.

**Plain English:** the proposed statistical route is worth distinguishing, but invariant volume is too weak. A normalized stationary law covering the full frozen system is excluded; the free output alone can have one. The missing ingredient is still a derived state/observable representation, or a simultaneously coupled flow that changes the expanding support. The most informative next test remains the common-model/derived-algebra bridge in D/E; this result does not authorize another frozen covariance search or adoption of an arbitrary singular ensemble.
