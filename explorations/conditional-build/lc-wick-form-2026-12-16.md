---
title: The fixed Wick quartic is not continuous on the free-energy form domain
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: c4bd6b76218a36f2b57202d7580de0f79ed0375c
program_target: BET-JOINT-WITNESS
tier: T1
expected_delta: Test the same interaction as a form on the free-energy domain.
actual_delta: RULED OUT continuous extension retaining the formal matrix elements on the free-energy form domain.
class_covered: SPECULATIVE fixed strict-cone scalar Wick quartic and unchanged free Fock representation on normalized Haar T2.
premises:
- explorations/conditional-build/lc-wick-domain-2026-12-15.md
- explorations/conditional-build/lc-field-witness-2026-12-14.md
source_bridge:
  status: conditional
  reason: No same-construction K95 action, admitted domain, current or readout map.
kill_condition: A divergent energy-dual vacuum column excludes only a continuous form on the stipulated free-energy domain retaining the formal matrix elements.
missing_object: A justified interacting limit with its actual domain and renormalization prescription; native transfer is separate.
classification: CONVENTIONAL_COMPARATOR
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Weakening operator action to an energy form does not suffice

**RULED OUT in the declared class:** a continuous sesquilinear form for the existing fixed Wick quartic on the full free-energy form domain, retaining its finite-occupation matrix elements. The vacuum functional is unbounded even in the dual of that domain.

**ESTABLISHED:** an explicit interior-cone momentum box gives an ultraviolet lower bound after inverse-energy weighting. **UNDETERMINED:** a different closed-form domain, a renormalized or strong-resolvent construction, a dressed state or different representation. This is not a nonexistence theorem for an interacting quantum theory.

**GU-COMPARATOR-ROUTING:** Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE scalar comparator only. K95 remains held, K77 control only and unused here. No SOURCE, grade, ledger verdict, scientific matrix cell, cap, priority or physical-choice change. No potential, counterterm, norm or domain is adopted for GU.

program_target: BET-JOINT-WITNESS; tier: T1; expected_delta: free-energy form-domain test; actual_delta: scoped form-continuity exclusion.

## 1. Selection and normalization

LC387 was due; Joint Witness and Positive Merge were tied at20 remaining. The [previous Wick test](lc-wick-domain-2026-12-15.md) left form/resolvent constructions explicitly open. A specific form domain is already supplied by the [free witness](lc-field-witness-2026-12-14.md): K=dGamma(omega), omega_(k,l)=sqrt(k²-l²), k²>l². This test addresses that domain only. Positive Merge still needs a same-action amplitude/current adapter; no new one arrived. No further potential variants or momentum-support variants are selected.

The [preregistration](../../lab/process/lc-wick-form-preregistration-2026-12-16.json) and completed forecast registration were published at ba7b992ba before computation. E/R/U=.05/.85/.10 are verification-informed: preliminary interior-box power counting suggested failure, so this is excluded from blind discovery calibration. Operational outcome R has Brier .035. No GU hypothesis odds change.

```gu-typed-objects
result: no continuous free-energy form extension of the fixed Wick quartic
carrier: bosonic Fock space over strict-cone scalar modes on T2 LAYER=toy CHIRALITY=N/A
pairing: supplied free positive Fock inner product ON=Fock-space
real_structure: real scalar field; independent complex momentum annihilators
grading: particle number; four-particle vacuum functional
action_owner: comparator -- existing projected scalar quartic action
target: continuity in the supplied free-energy form norm MAP-TYPE=not-a-map
```

Use exactly the previous normalizations: normalized Haar measure, cutoff Lambda_M={1<=|k|<=M, |l|<|k|}, q_M=sum(a_n exp(in.x)+a_n^dag exp(-in.x))/sqrt(2 omega_n), and V_M=integral :q_M^4:/4. The vacuum Omega has K Omega=0. Define Q=D((1+K)^(1/2)), with norm ||psi||_Q=||(1+K)^(1/2)psi||. This is the existing free-energy topology, not a newly selected physical norm.

A Q-continuous sesquilinear form v obeys |v(psi,phi)|<=C||psi||_Q||phi||_Q. In particular its vacuum column must be a continuous functional on Q. A K-relative-form-bounded perturbation satisfies this condition by polarization. We test only this necessary condition; passing it would not suffice for form closure.

## 2. Exact weighted vacuum formula

The previous ordered four-creation formula gives

    B_M = ||(1+K)^(-1/2) V_M Omega||²
        = (3/32) sum_(n1+...+n4=0, ni in Lambda_M)
          1/[omega1 omega2 omega3 omega4 (1+omega1+omega2+omega3+omega4)].

All terms are positive. The factor3/32 includes ordered multiplicity and bosonic contractions, including repeated modes. For an occupation multiset with multiplicities m_n its contribution is

    9/[4 product_n(m_n!) product_i omega_i (1+sum_i omega_i)].

These equivalent formulas are checked independently at small cutoffs. No eigenvalue approximation enters the argument.

## 3. Interior box lower bound

For an integer N>=1 choose n1,n2,n3 independently in

    A_N={(k,l): 2N<=k<=3N-1, 0<=l<=N-1},

and set n4=-(n1+n2+n3). There are exactly N^6 ordered triples. All four momenta lie in Lambda_(9N): each of the first three has k>|l|, and the fourth satisfies |k4|-|l4|>=3N+3. Their frequencies obey

    omega_i <= 3N (i=1,2,3),   omega4 <= 9N,
    product_i omega_i <= 243 N^4,   sum_i omega_i <= 18N.

Consequently

    B_(9N) >= (3/32) N^6/[243 N^4(1+18N)]
            = N²/[2592(1+18N)] >= N/49248 -> infinity.

This counts a subset of the ordered sum, not distinct occupation vectors; repeated permutations are already accounted for by the ordered formula. There is no disjoint-box assumption. A diverging lower bound along these cutoffs suffices. Every chosen momentum satisfies |l|/|k|<1/2, including the fourth. Thus this obstruction occurs strictly inside the cone; it does not rely on modes approaching its null boundary.

## 4. Why this excludes the stated form, not all forms

Let C be the finite linear span of occupation basis vectors. It is dense in Q. For every fixed basis vector e_alpha, the formal coefficient c_alpha=<e_alpha,V_M Omega> stabilizes once the cutoff includes its labels; K e_alpha=E_alpha e_alpha. Continuity of the vacuum functional in Q is equivalent to

    sum_alpha |c_alpha|²/(1+E_alpha) < infinity.

Indeed weighted Riesz representation, or Cauchy-Schwarz and its finite-support equality case, gives this condition. The four-particle sum diverges by section3. Explicit normalized test vectors are finite sums proportional to c_alpha/(1+E_alpha), with the complex-conjugation convention matched to the Fock inner product; their Q norm is1 and the magnitude of the vacuum functional tends to infinity. Thus the stabilized matrix elements cannot define a continuous form on all of Q.

The same argument excludes a perturbation relatively form-bounded with respect to K, including the usual small-relative-bound construction on this unchanged free-energy domain. Any scalar/quadratic counterterm on the finite core has zero four-particle vacuum column, so it cannot repair this necessary condition while retaining the quartic column. No counterterm is selected.

The previous Hilbert-vector divergence alone did **not** imply this conclusion: dividing by1+E can change summability. For a positive control, on l2 with E_j=j² and formal source c_j=1, the Hilbert norm diverges but sum_j 1/(1+j²) converges. The new weighted bound is essential.

Nothing here excludes a closed form with a different, stronger or renormalized domain, a limit that does not retain these formal vacuum matrix elements, or a strong-resolvent limit. Strong-resolvent convergence need not give convergence on the free vacuum or retain its matrix elements. No sign of a physical quantum norm, K95 domain or source claim follows. The existing classical interacting witness remains unchanged.

## 5. Acceptance and continuation

The [probe](../../tests/program-focus/lc_wick_form_probe.py), [certificate](../../lab/process/lc-wick-form-certificates.json), [limited Lean arithmetic](../../Lean/GUFormalization/LCWickForm.lean), and [reviews](../../lab/process/hostile-reviews/2026-12-16-lc-wick-form-review.md) contain28 exact controls and5 limited arithmetic lemmas covering normalization, the box bounds, the domain implication and overclaim controls. Lean does not formalize Fock space, the infinite sum or the functional-analysis theorem.

Joint Witness4->5/24,19 remaining; Positive Merge stays4/24,20 remaining and leads the next LC slot if unchanged. No new action variant; cumulative guessed variants remains4. Counter387->388; LB remains246. The bet remains active: the fixed free-energy-form route closes, not every interacting quantum realization. No native packet revives and no LC result is absorbed into the scientific matrix or ledger.

Next ordinary B388 returns to the actual lower-order D2 connection-row projection after the normal-kernel theorem. A further Joint Witness quantum test needs a specified alternative domain/renormalization or resolvent prescription and estimates; repeating free-vacuum norm tests or changing potentials is not a useful continuation.

Plain English: the same interaction is too singular even when tested against states with finite free energy. Merely weakening “the interaction acts on the vacuum” to “the interaction is a continuous energy form” does not finish the quantum witness. The missing ingredient is a genuinely justified interacting domain or limiting prescription, not another free-model variant.
