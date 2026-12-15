---
title: The fixed quartic interaction does not act on the free Fock vacuum
status: exploration
doc_type: structural-result
created: '2026-12-15'
basis_revision: 2d69f6138aa5f2d8b795bdb0b3b1f1032094d9bd
program_target: LC-BETS
tier: T1
expected_delta: Decide whether the existing quartic interaction extends to the existing free vacuum as a Hilbert vector.
actual_delta: RULED OUT the fixed Wick cutoff vacuum-domain construction by an exact divergent four-particle projection.
class_covered: SPECULATIVE real scalar strict-cone quartic model on normalized Haar T2, unchanged free Fock representation, sharp Fourier cutoff.
premises:
- explorations/conditional-build/lc-field-witness-2026-12-14.md
- explorations/conditional-build/lc-interaction-domain-2026-12-14.md
source_bridge:
  status: conditional
  reason: No same-construction K95 canonical/domain/current/readout adapter.
kill_condition: A divergent orthogonal occupation projection excludes the stipulated vacuum-domain limit only.
missing_object: An interacting quantum realization with a justified domain and limit; the native K95 adapter is separate.
classification: CONVENTIONAL_COMPARATOR
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# A free witness does not automatically become an interacting witness

**RULED OUT in the declared class:** the fixed Wick-ordered quartic interaction has no Hilbert-vector cutoff limit on the existing free vacuum. Its four-particle norm diverges. Scalar or quadratic counterterms cannot cancel this projection.

**ESTABLISHED:** the exact lower bound below identifies an operator-domain cost that the positive classical projected Hamiltonian does not settle. **UNDETERMINED:** an interacting quantum construction on another domain, through form/resolvent limits, or in another representation. The result does not prove that no such construction exists.

**GU-COMPARATOR-ROUTING:** Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE scalar control only, not a K95 quantum state. K95 remains held; K77 is only an existing control with no use here. No SOURCE, grade, ledger verdict, matrix scientific-cell status, cap, priority or physical-choice change.

program_target: LC-BETS; tier: T1; expected_delta: interacting quantum domain test; actual_delta: RULED OUT fixed vacuum-domain construction; observer_readout_premise: not applicable.

## 1. Selection and fixed inputs

Counter379 was LC due. Joint Witness and Positive Merge were tied at21 remaining. Joint Witness was selected because its [free Fock construction](lc-field-witness-2026-12-14.md) and [quartic classical interaction](lc-interaction-domain-2026-12-14.md) already supply the inputs. Positive Merge still needs an admission/current adapter. This is not a new potential, guessed action variant or renormalization search.

[Preregistration](../../lab/process/lc-wick-domain-preregistration-2026-12-15.json) was committed and published at `59b07ed3a` before exact computation. E/R/U=.05/.85/.10 are verification confidence: preliminary analytic reasoning already suggested divergence. This is explicitly excluded from blind exploratory calibration. The operational outcome is R (Brier .035).

```gu-typed-objects
result: exact vacuum-domain obstruction for the fixed Wick quartic
carrier: bosonic Fock space over strict-cone scalar modes LAYER=toy CHIRALITY=N/A
pairing: supplied positive free Fock inner product ON=Fock-space
real_structure: real scalar field with independent complex momentum annihilators
grading: particle number; four-particle projection
action_owner: comparator, existing quartic scalar action restricted to strict cone
target: cutoff interaction on the existing free vacuum MAP-TYPE=not-a-map
```

On normalized Haar T2 let Lambda={(k,l):k^2>l^2}, omega_n=sqrt(k^2-l^2), and Lambda_N additionally require 1<=|k|<=N. The finite cutoff field and interaction are

    q_N(x)=sum_n (a_n exp(in.x)+a_n^dag exp(-in.x))/sqrt(2 omega_n),
    [a_n,a_m^dag]=delta_nm,   V_N=(1/4) integral :q_N^4:.

Normal ordering is relative to the existing free vacuum Omega. For each p with k>0, the normalized real cosine/sine oscillators give a_p=(b_c-i b_s)/sqrt2 and a_-p=(b_c+i b_s)/sqrt2. This is unitary: a_-p is an independent annihilator, not a_p^dag. No mode is counted twice. The free Hamiltonian K=dGamma(omega) has K Omega=0. Frequencies are bounded below by1, so this is not an infrared zero-frequency issue.

## 2. Exact orthogonal projection

Only the creation term survives on Omega:

    V_N Omega=(1/16) sum_(n1+...+n4=0)
        (omega_1 omega_2 omega_3 omega_4)^(-1/2)
        a_n1^dag a_n2^dag a_n3^dag a_n4^dag Omega.

The sum is ordered. Wick contractions give norm squared (3/32) times the ordered sum of 1/(omega_1 omega_2 omega_3 omega_4). Equivalently an occupation multiset with multiplicities m_n contributes 9/(4 product_n(m_n!) product_i omega_i).

Retain just orthogonal occupation sectors {p,-p,q,-q}, p,q in the positive-k half. For distinct p,q each unordered pair contributes9/(4 omega_p^2 omega_q^2); repeated p=q contributes9/(16 omega_p^4). Therefore, with

    S_N=sum_(k=1..N, |l|<k) 1/(k^2-l^2),
    T_N=sum_(k=1..N, |l|<k) 1/(k^2-l^2)^2,

    ||Pi_pair V_N Omega||^2=(9/8)S_N^2-(9/16)T_N.

This is a projection lower bound on the full norm, not a formula for all four-particle occupations.

## 3. Divergence proof, not extrapolation from cutoffs

Partial fractions give sum_(|l|<k)1/(k^2-l^2)=H_(2k-1)/k. Consequently

    S_N >= sum_(k=1..N) H_k/k
         = (H_N^2+H_N^(2))/2 >= H_N^2/2.

For each |l|<k, k^2-l^2 >= k(k-|l|). Pair l and -l, bounding the central term twice if needed. This gives

    T_N <= 2 sum_(k=1..N) k^-2 sum_(r=1..k) r^-2
        <= 2 (sum_(k=1..N) k^-2)^2 <= 8.

The last bound follows from 1/k^2<=1/[k(k-1)] for k>=2 and telescoping. Thus

    ||V_N Omega||^2 >= (9/32)H_N^4-9/2 -> infinity.

For an elementary divergent subsequence, H_(2^m)>=1+m/2 by grouping dyadic blocks. The lower bound is sufficient, not an exact growth asymptotic. Finite-cutoff existence cannot prove an infinite-cutoff operator limit.

The four-creation coefficients in every fixed occupation sector stabilize as the cutoff grows. Their squares are not summable. Hence no operator reproducing those formal vacuum matrix elements can have Omega in its domain. This excludes the finite-occupation core containing Omega for that formal operator.

## 4. What counterterms and alternative limits do not follow

For any C_N of total degree at most two in the same CCR creation/annihilation operators, defined on Omega, Pi_4 C_N Omega=0. Since K Omega=0, the same obstruction persists for (K+V_N+C_N)Omega. No counterterm is adopted here.

This argument does **not** exclude a quadratic-form or strong-resolvent construction, a dressed state, a different representation, or a differently specified interaction. Strong-resolvent convergence alone does not require H_N Omega to converge, even if the limiting operator domain contains Omega. Only an operator required to retain the stabilized formal vacuum matrix elements must omit Omega. Normal ordering removes lower contractions; it does not guarantee that the remaining creation kernel is square summable. The earlier classical local flow, conserved spatially integrated energy on the local existence interval and corrected endpoint potential remain valid in their stated classes.

## 5. Verification and consequences

The [exact probe](../../tests/program-focus/lc_wick_domain_probe.py) and [certificate](../../lab/process/lc-wick-domain-certificates.json) contain55 controls, including CCR normalization, occupation/convolution agreement, harmonic identities, projection inequalities and planted normalization errors. Full/paired norm squared at N=1 are9/16 and9/16; at N=2 they are921/256 and873/256. Infinite divergence is the proof above, not those samples. [Lean](../../Lean/GUFormalization/LCWickDomain.lean) checks only five denominator-cleared arithmetic statements, not the Fock or convergence theorem. [Independent reviews](../../lab/process/hostile-reviews/2026-12-15-lc-wick-domain-review.md) cover normalization, operator-domain scope and the bet disposition.

Joint Witness consumes one run (3->4 of24;20 remaining), zero new action variants (cumulative4). The tested quantum construction closes; the broader bet remains active because its interacting domain question is not exhausted by a failed free-vacuum core. No native blocked packet is revived. Lane-B transfer would still require the same-action constraint, derivative-direction, state/current, boundary and domain bridge.

Counter379->380; ordinary B resumes, LB count remains240. Positive Merge has21 remaining and leads the next LC slot at383 if eligibility is unchanged. Scientific matrix cells/intersections and shrinkage log are unchanged.

## Plain-English closeout

The existing free quantum witness cannot simply accept the existing quartic interaction on its vacuum: infinitely many orthogonal four-particle amplitudes accumulate without a finite norm. Positive classical energy did not supply the missing quantum domain. The most informative further test for this bet is whether the same fixed interaction admits a justified form or resolvent limit with a precisely stated domain; its inputs and authority must be checked before dispatch. No new potential variants are warranted by this result.
