---
title: Common-domain cutoff comparison and the semibounded-extension obstruction
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: aa13978ef7d1b5c0a47fe029fc262e22a3a8a167
program_target: BET-JOINT-WITNESS
tier: T1
classification: CONVENTIONAL_COMPARATOR
expected_delta: Decide semibounded extension retaining stabilized full-cutoff form elements on D_alg.
actual_delta: ESTABLISHED stabilized matrix elements; RULED OUT lower-semibounded extensions retaining D_alg; interacting limit UNDETERMINED.
class_covered: Unchanged supplied scalar strict-cone Wick quartic, full Fock occupation space, unshifted cutoff Hamiltonians and common dense algebraic occupation domain.
premises:
- explorations/conditional-build/lc-full-cutoff-2026-12-19.md
- explorations/conditional-build/lc-response-floor-2026-12-20.md
source_bridge:
  status: conditional
  reason: Supplied scalar comparator; no same-action native K95 bridge.
kill_condition: Only semibounded extensions retaining D_alg and stabilized elements; original bet unchanged.
---

# A common dense domain does not supply a lower-bounded limit form

**ESTABLISHED:** the full-cutoff Hamiltonian forms have eventually constant matrix elements on one common dense algebraic domain. The resulting form has arbitrarily negative normalized values. Here semibounded means bounded below. Therefore **no semibounded form extension containing that domain can retain those matrix elements**. This does not decide strong-resolvent convergence, the original joint-witness question or native K95.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `CONVENTIONAL_COMPARATOR`. SPECULATIVE lane C. K95 held; K77 unused control. No new Hamiltonian, counterterm, physical state, norm, boundary rule, cap or priority. Classical lower energy and positive Hilbert norm are different conditions.

program_target: BET-JOINT-WITNESS; tier: T1; expected_delta: common-domain extension test; actual_delta: ESTABLISHED scoped comparison and obstruction.

```gu-typed-objects
result: eventual cutoff matrix-element stabilization and scoped lower-bound obstruction
carrier: supplied scalar bosonic Fock space with all occupation channels LAYER=toy CHIRALITY=N/A
pairing: inherited positive Fock inner product ON=Fock-sector-sum
real_structure: real active Gaussian oscillator coordinates
grading: full particle-number grading, not truncated
action_owner: comparator -- unchanged strict-cone projected Wick quartic
target: common dense-domain sesquilinear form MAP-TYPE=restriction
```

## 1. Selection, reuse and forecast

LC439 is due. Joint Witness has14 runs remaining versus Positive Merge13. No unfinished Tier1 was identified on the inspected chains. This run takes the queued alternative of an actual cutoff comparison on a declared dense domain. It does not claim an excitation-resolvent upper bound.

The [full-cutoff owner](lc-full-cutoff-2026-12-19.md) constructs H_M on the entire occupation space at each finite momentum cutoff. Its explicit lower certificate deteriorates, but it leaves the true spectral bottom open. [Response-floor](lc-response-floor-2026-12-20.md) supplies the actual source-domain and uniform source estimates used below. [Wick-domain](lc-wick-domain-2026-12-15.md) already has stabilized vacuum coefficients and excludes their operator realization with vacuum in its domain. [Wick-form](lc-wick-form-2026-12-16.md) excludes continuity on the free-energy form domain. The new result is stronger in a different direction: **any** semibounded form retaining the full algebraic test domain is excluded, regardless of its form topology. Generalizing vacuum-column stabilization is elementary reuse; it is not the principal novelty.

[Preregistration](../../lab/process/lc-cutoff-form-preregistration-2026-12-21.json) published at c884803cd before execution; E/R/U=.90/.02/.08. Verification-informed forecast: preliminary domain and trial arguments were reviewed before registration. One test, zero new action variants; cap40 grouped controls. This is not a forecast of absence of an interacting limit.

## 2. One common dense test domain

Use unchanged normalized Haar T2, Lambda_M={(k,l):1<=|k|<=M, |l|<|k|}, omega_n=sqrt(k²-l²), K=dGamma(omega), V_M=(1/4)integral :q_M^4:, and H_M the associated closed semibounded form realization of K+V_M. All occupation channels are present. Let D_alg be the finite linear span of occupation basis vectors with finite momentum support.

D_alg is dense in full Fock Hilbert space. It lies in D(H_M) for each finite M: its active factors are polynomial times the Gaussian, its inactive factors have finite occupation and energy; K psi and V_M psi are square-integrable. These vectors belong to the form domain, and polarization against every form-domain test gives the Hilbert pairing with K psi+V_M psi. The associated-form domain criterion supplies operator-domain membership. This uses the full-cutoff domain construction, not an unproved core claim.

Given psi,phi in D_alg, choose N containing their combined momentum supports. Expand each term of V_M in normal order. Any annihilator with label outside Lambda_N annihilates the ket. If an external label occurs only in creators, the result is orthogonal to the bra. No external label can contribute. Terms entirely inside Lambda_N are unchanged. Thus, for every M>=N,

    h_M(psi,phi) = <psi,H_M phi> = <psi,H_N phi> = h_N(psi,phi).  (1)

K is fixed, so contributes no cutoff difference. Define h_infinity by this eventually constant value. It is a well-defined Hermitian sesquilinear form on D_alg. Equation(1) asserts stabilization of scalar matrix elements, **not** convergence of H_M phi in Hilbert norm, closed-form convergence, or resolvent convergence. Normal ordering is essential: external vacuum contractions would survive in an unordered quartic.

## 3. Normalized trials for the actual full Hamiltonians

Write Omega for the vacuum, Q=1-|Omega><Omega|, g_M=H_M Omega=V_M Omega, A_M for the actual selfadjoint excitation block, and s_M=||g_M||². Response-floor owns

    g_M in D(H_M),  g_M orthogonal to Omega,
    s_M >= max(9/16, M²/10^6),   ||A_M g_M|| <= C s_M, C=4026. (2)

At finite M, g_M is a finite sum of four-particle occupation vectors, hence belongs to D_alg. Put e_M=g_M/sqrt(s_M), a_M=<e_M,H_M e_M>=<g_M,A_M g_M>/s_M. It is real and satisfies a_M<=C sqrt(s_M) by Cauchy-Schwarz. Also <Omega,H_M e_M>=sqrt(s_M), while <Omega,H_M Omega>=0.

The actual domain vector psi_M=Omega-e_M/C has squared norm1+1/C². Consequently

    h_M(psi_M,psi_M)/||psi_M||²
      = (-2sqrt(s_M)/C + a_M/C²)/(1+1/C²)
      <= -C sqrt(s_M)/(C²+1)
      <= -sqrt(s_M)/(C+1)
      <= -M/4027000.                                      (3)

The middle inequality follows from C>=1. This is the variational principle applied to a vector of the **full** H_M domain. No truncated Hamiltonian replaces H_M, no omitted channel is discarded, and the trial span is not claimed evolution-invariant. In particular inf spectrum H_M<=-M/4027000. Each fixed M remains semibounded; there is no common lower bound as M grows.

## 4. Exact obstruction on the stabilized domain

For each M the trial psi_M has support inside Lambda_M, so (1) gives h_infinity(psi_M,psi_M)=h_M(psi_M,psi_M). Its normalized values therefore tend to minus infinity along this sequence. If a semibounded sesquilinear form h on any domain D containing D_alg agreed with h_infinity there, some finite b would satisfy h[psi]>=b||psi||² for every psi in D_alg, contradicting(3). Closedness is not needed for the contradiction.

**Scoped conclusion:** no semibounded form, closed or otherwise, can simultaneously contain D_alg and preserve all stabilized matrix elements of the unchanged unshifted quartic. Enlarging the form domain or giving it a stronger topology cannot fix that same-domain lower-bound obstruction.

## 5. Defense, escapes and limits

The minimal load-bearing assumptions are the unchanged normal-ordered coefficients, the positive Fock norm, retention of D_alg, and semiboundedness. History search of the six current LC owners (wick-domain, wick-form, full-cutoff, response-floor, channel-return, four-particle) found the related weaker exclusions above, not a same-class clearance. Older spectral-collapse constructions concern different Hamiltonians. This is a bounded history audit, not an exhaustive repository claim.

- A domain omitting some D_alg vectors does not satisfy the theorem's premise. Its existence and density need their own construction.
- A cutoff-dependent energy subtraction or altered interaction changes the retained matrix elements. None is adopted or tested here; no such repair is inferred sufficient.
- A different representation changes the carrier/pairing realization; no native transfer follows.
- A non-semibounded selfadjoint operator is not excluded by a lower-bound argument.
- Strong-resolvent convergence alone does not preserve these unbounded matrix elements or a common lower bound. For a control on l2, A_n=-n|e_n><e_n| has inf spectrum -n but converges in strong resolvent sense to0: the resolvent difference is one bounded coefficient times <e_n,v>e_n, which tends to0 for each v. Thus spectral-bottom divergence alone cannot kill a resolvent limit.

This is a scoped extension obstruction, not exhaustion of the full construction space or completion of the recovery-defense program. No new escape construction is dispatched. Layer0/L1-L7 scope is fixed supplied scalar Fock comparator, vacuum test readout, positive Hilbert pairing, strict-cone one-time dynamics at each cutoff, formal matrix-element limiting operation, no new coordination rule, and requested semibounded form on D_alg. Native D2 and boundary-conditioned alternatives lack the same-action bridge and are not tested.

## 6. Acceptance and continuation

[Exact probe](../../tests/program-focus/lc_cutoff_form_probe.py) and [certificate](../../lab/process/lc-cutoff-form-certificates.json) pass30 grouped controls. [Tier1 review](../../lab/process/hostile-reviews/2026-12-21-lc-cutoff-form-review.md) records two specialist and one hostile analytical reviews, plus independent probe replay. [Lean](../../Lean/GUFormalization/LCCutoffForm.lean) passes six exact arithmetic lemmas. The Lean component checks rational/integer arithmetic only; the infinite-dimensional domain and stabilization proof remains an analytic argument reviewed internally.

The next actual Joint Witness obligation is full resolvent control on a stated domain or a justified domain change; no uniform semibounded-form extension retaining D_alg may be assumed. Original bet criteria remain unchanged. No quantum-state or native physical exclusion follows. U01 resumes at B440 with quantitative common-regulator/temporal-input control; eight full obligations remain, E1 unspent, U03 deferred under the one-run readiness rule.

Postflight: forecast ESTABLISHED, Brier .0168, one attempt. Counter439→440; Joint Witness10→11/24, Positive Merge11/24 unchanged, LB285 unchanged. Zero new action variants. No scientific matrix cell/intersection, ledger, SOURCE, grade, cap, physical choice or priority change.
