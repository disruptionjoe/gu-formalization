---
title: Fixed vacuum spectral mass escapes in the unchanged full-cutoff model
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 4eedd15cf0b2037263e615cf00a47d9979167b68
program_target: BET-JOINT-WITNESS
tier: T1
classification: CONVENTIONAL_COMPARATOR
expected_delta: Decide tightness of actual vacuum spectral measures and same-space selfadjoint strong-resolvent realizability.
actual_delta: ESTABLISHED fixed positive spectral escape; RULED OUT unchanged same-Fock selfadjoint strong-resolvent subsequential limit.
class_covered: Unchanged supplied scalar strict-cone Wick quartic, normalized Haar T2, full occupation cutoff Hamiltonians without counterterms, fixed Fock identification and vacuum, cutoff tending to infinity.
premises:
- explorations/conditional-build/lc-full-cutoff-2026-12-19.md
- explorations/conditional-build/lc-response-floor-2026-12-20.md
- explorations/conditional-build/lc-cutoff-form-2026-12-21.md
source_bridge:
  status: conditional
  reason: Scalar Fock comparator with no same-action native K95 bridge.
kill_condition: Only subsequential strong-resolvent limits of unchanged H_M to densely defined selfadjoint operators on the fixed full Fock space; no original bet kill.
---

# A fixed part of the vacuum probability escapes every finite energy window

**ESTABLISHED:** at least delta=1/64834708 of the fixed vacuum's spectral probability lies at absolute energies at least M/(1000 sqrt2) for every cutoff M. Consequently **RULED OUT in this class:** any subsequence M_j tending to infinity for which the unchanged H_Mj converges in strong resolvent sense to a densely defined selfadjoint operator on the same full Fock space. No lower bound or vacuum-domain assumption on that hypothetical limit is required.

This does not exclude counterterms, changed representations or different admission constructions. It does not prove all spectral mass escapes, a zero vacuum resolvent, divergent excitation response, or absence of every strong operator limit of resolvents. The original bet and native K95 transfer remain **UNDETERMINED**.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `CONVENTIONAL_COMPARATOR`. SPECULATIVE lane C; K95 held, K77 unused control. No action variant, counterterm, physical state, norm, boundary law, SOURCE, grade, scientific matrix/ledger verdict, cap or priority change. No lane-B absorption.

```gu-typed-objects
result: fixed-vacuum spectral escape and same-Fock selfadjoint limit exclusion
carrier: supplied scalar bosonic Fock space, all occupation channels LAYER=toy CHIRALITY=N/A
pairing: inherited positive Fock Hilbert form ON=Fock-sector-sum
real_structure: active real Gaussian oscillator coordinates
grading: full particle-number grading, not truncated
action_owner: comparator -- unchanged strict-cone projected Wick quartic
target: spectral probability and strong-resolvent cutoff limit MAP-TYPE=projection
```

program_target: BET-JOINT-WITNESS; tier: T1; expected_delta: full-cutoff limit discriminator; actual_delta: ESTABLISHED spectral escape and scoped exclusion.

## 1. Selection and novelty

LC447 is due: Joint Witness13 runs remaining versus Positive Merge12. [LC439](lc-cutoff-form-2026-12-21.md) excluded only semibounded form extensions retaining D_alg and its stabilized elements; it explicitly left strong-resolvent limits open. This test uses an additional already-owned fourth-moment bound to decide that limit question without assuming D_alg is retained by the limit.

[Preregistration](../../lab/process/lc-spectral-escape-preregistration-2026-12-21.json) published at `38a274846` before controls: E/R/U=.92/.01/.07. Readiness-informed proof forecast after independent analytical review, not blind discovery odds. The preregistration enum spelling RULED_OUT is normalized to the registry spelling RULED OUT at closeout; its0.01 probability is unchanged. One attempt; zero new variants; cap40 grouped controls. Observer/readout premise: fixed unit vacuum and its spectral probability on the supplied full Fock space, no native physical observer or autonomous slice.

## 2. Actual domains and spectral moments

Reuse the full-cutoff owner unchanged: Lambda_M={(k,l):1<=|k|<=M, |l|<|k|}, omega_n=sqrt(k^2-l^2), K=dGamma(omega), V_M=(1/4)integral :q_M^4:, and H_M the selfadjoint closed-form realization of K+V_M with all occupation channels. For unit vacuum Omega, Q=I-|Omega><Omega|, g_M=H_M Omega, s_M=||g_M||^2, and actual selfadjoint excitation block A_M,

    H_M = [[0,g_M*],[g_M,A_M]].                              (1)

[Response-floor](lc-response-floor-2026-12-20.md), §§2–4, proves g_M in D(H_M), s_M>=M^2/10^6 and ||A_M g_M||<=C s_M, C=4026. Thus Omega is in D(H_M^2), and

    H_M^2 Omega = s_M Omega + A_M g_M.                       (2)

The summands are orthogonal. The spectral probability mu_M of H_M in Omega therefore satisfies

    integral lambda^2 dmu_M = s_M,
    integral lambda^4 dmu_M = ||H_M^2 Omega||^2
       =s_M^2+||A_M g_M||^2 <= D s_M^2,
    D=1+C^2=16208677.                                       (3)

Do not write an operator expression involving H_M^4 Omega: its domain is not used or established. D(H_M^2) suffices. These are moments of the full actual H_M, not a particle compression. The vacuum-return term s_M^2 is essential.

## 3. Positive probability outside a growing window

Let E_M={lambda:lambda^2>=s_M/2}. Splitting the second moment, then applying Cauchy–Schwarz and (3), gives

    s_M <= s_M/2 + integral_(E_M) lambda^2 dmu_M
        <= s_M/2 + sqrt(D s_M^2 mu_M(E_M)).

Since s_M>0,

    mu_M(E_M)>=1/(4D)=delta>0,
    sqrt(s_M/2)>=M/(1000 sqrt2).                            (4)

This is the elementary Paley–Zygmund argument for squared energy; no new probability theorem is claimed. For every finite R, all sufficiently large M have mu_M({|lambda|>R})>=delta. Every subsequence with M_j tending to infinity is therefore non-tight. The constant is unoptimized. It is a positive escaping fraction, not a claim about the remaining mass or the direction of escape.

## 4. No selfadjoint strong-resolvent limit on this fixed space

Suppose H_Mj converges in strong resolvent sense to a densely defined selfadjoint H on the same Fock space. Then f(H_Mj) converges strongly to f(H) for each continuous compactly supported f. This standard implication is Theorem6.31 of G. Teschl, [Mathematical Methods in Quantum Mechanics](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe.pdf), §6.6, typed LITERATURE.

The unit vector Omega has a spectral probability mu_H with total mass1 whether or not Omega lies in D(H). Choose continuous compactly supported 0<=f<=1 with integral f dmu_H>1-delta/2. Eventually (4) places mass at least delta outside its support, so integral f dmu_Mj<=1-delta. Functional-calculus convergence would make these integrals converge to integral f dmu_H: contradiction.

No such subsequential limit exists. This strengthens LC439 without a common lower bound, limiting core, or limiting vacuum-domain assumption. Changing only the domain assigned to a putative limit, while retaining this operator sequence and Hilbert identification, cannot evade it.

## 5. Defense and limits

**History audit:** searched canon, explorations, lab, tests and Lean for Paley–Zygmund, spectral mass/weight escape, non-tightness and fourth-moment/strong-resolvent combinations; directly read full-cutoff, response-floor and cutoff-form. The countable thermal-attainment test has a non-tight sequence in a different thermal construction; the detector primal/dual test uses a non-tight inequality bound. Neither clears this model. No same-construction clearance was found in that declared search; no exhaustive absence claim.

**Minimal assumptions:** fixed Hilbert identification/unit vector; selfadjoint H_M; vector in D(H_M^2); divergent second moments with uniformly bounded fourth/second-squared ratio; densely defined selfadjoint strong-resolvent target. Owned source and fourth-chaos estimates authenticate these. No positivity of A_M, lower energy bound, finite-channel closure or native gauge claim enters.

**Countercontrols.** The probabilities (1-1/n)delta_0+(delta_n+delta_-n)/(2n) converge tightly to delta_0 while their second moments equal n. Their fourth/second-squared ratio is n: divergence alone is insufficient. On l2, H_n=-4^n|e_n><e_n| converges in strong resolvent sense to0. For the fixed unit vector with weights |<e_n,Omega>|^2=3/4^n, the second moment is 3*4^n but the fourth/second-squared ratio is 4^n/3. Its resolvent-difference norm squared at i is at most3/4^n. The operator convergence follows first on finite-support vectors and then by density and the uniform resolvent bound. This refutes shortcuts from an escaping spectral bottom or a divergent second moment alone.

**Different constructions.** Counterterms or altered interactions change the moments; cutoff-dependent representations/identifications change the fixed-vector premise; projected or boundary-conditioned models change the operator/carrier. They require their own frozen specifications and tests. None is adopted, proved sufficient or exhausted here. Generalized limits losing part of the Hilbert space, or strong limits of resolvents that are not resolvents of a densely defined selfadjoint operator on the full space, remain unexcluded. Neither B_M tending to infinity nor a zero vacuum resolvent follows.

Layer0/L1–L7 signature: supplied scalar quantum comparator; full Fock substrate; fixed vacuum readout; positive Hilbert pairing; one-time cutoff dynamics; cutoff-removal operation; no new coordination/admission law; unchanged state-space metric. GU-native D2 has no typed bridge. Boundary-conditioned, modified-action and representation forks are separate. This is a class-relative no-go, not completion of the three-swing recovery-defense sequence or exhaustion of interacting models.

## 6. Verification and continuation

[Probe](../../tests/program-focus/lc_spectral_escape_probe.py) and [certificate](../../lab/process/lc-spectral-escape-certificates.json):30 exact controls, including the full block moment identity, omitted-return control, finite probability sums, rare tails and moving projection. [Lean](../../Lean/GUFormalization/LCSpectralEscape.lean) contains six arithmetic controls only. Domains, spectral measures and infinite-dimensional convergence remain reviewed analytic arguments. [Independent Tier1 review](../../lab/process/hostile-reviews/2026-12-21-lc-spectral-escape-review.md) accepts the stated scope. The exact probe replays30 controls and the repository Lean4.32.0-rc1 compiler passes all six arithmetic lemmas.

Do not repeat an unchanged-cutoff search that presumes a selfadjoint limit on this fixed full Fock space. The next Joint Witness step must name a changed moment/representation/admission premise and a bounded discriminator. The original bet remains active; no silent extension or retuning.

Ordinary B448 returns to U01 integrated quadratic metric compatibility, retaining B446's local-germ versus regulator-domain gap. Eight U01 obligations open; U03 deferred, E1 unspent. Postflight: forecast outcome ESTABLISHED, Brier .0114; counter447->448, Joint Witness11->12/24, Positive Merge12/24 and LB291 unchanged. No scientific matrix or ledger absorption.
