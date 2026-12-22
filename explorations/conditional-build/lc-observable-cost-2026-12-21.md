---
title: Fixed-cost moving positivity is a static problem on the observable quotient
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 6de00c3f2b7be2be3a9d509cd3c5f53a8df88949
program_target: BET-POSITIVE-MERGE
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Classify moving positive transport with fixed original view costs without adding norms or views.
actual_delta: ESTABLISHED equivalence to static observable-quotient covariance feasibility; native amplitude cases uncomputed.
class_covered: SPECULATIVE finite constant complex linear flow, fixed surjective views and positive definite minimum-quotient costs.
premises:
- explorations/conditional-build/lc-moving-merge-2026-12-21.md
- explorations/conditional-build/lc-merge-family-2026-12-21.md
- explorations/conditional-build/lc-merge-view-descent-2026-12-21.md
source_bridge:
  status: conditional
  reason: Finite coefficient flow and supplied costs, not a native solution/domain/current adapter.
kill_condition: No original bet or native kill; fixed combined-generator observability is not common-pair observability.
---

# Fixed-cost moving positivity has a static observable representative

**ESTABLISHED:** for a finite constant generator and fixed view costs, existence of a moving strictly positive conserved form is equivalent to existence of a static positive conserved covariance on the observable quotient, with those same view costs. This supplies a finite exact feasibility test; it does not select a norm or solve the uncomputed amplitude cases of the owned pair.

GU-COMPARATOR-ROUTING: Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE lane C; K95 held and K77 control only. No native quantum state, SOURCE, grade, scientific matrix cell, ledger verdict, cap, priority or physical-choice change. No lane-B absorption.

```gu-typed-objects
result: fixed-view moving/static feasibility equivalence
carrier: finite complex coefficient states and their observable quotient LAYER=ambient CHIRALITY=N/A
pairing: auxiliary coordinate dagger and positive minimum-quotient costs ON=fixed-view-maps
real_structure: complex Hermitian covariance, real flow time
grading: observable versus permanently invisible states, not physical gauge
action_owner: repository-construction -- frozen coefficient comparator
target: positive transport and fixed readout covariance MAP-TYPE=quotient
```

program_target: BET-POSITIVE-MERGE; tier: T2; expected_delta: moving/static classification; actual_delta: ESTABLISHED finite equivalence.

## 1. Selection and reuse

LC487 selects Merge16/24 over Joint17/24 by remaining time box. [Preregistration](../../lab/process/lc-observable-cost-preregistration-2026-12-21.json) published at `423996a3f`: E/R/U=.80/.02/.18, readiness-informed, one attempt, maximum35 grouped controls, zero action variants.

LC471 proves visible growing clusters obstruct moving forms with fixed costs, but does not give a complete finite feasibility criterion. LC479 finishes the rank512 principal norm-family classification and forbids more variants of it. This run changes neither its norms nor its views: it characterizes the retained moving-form route for each fixed generator. Targeted searches of those owners and their merge lineage found no equivalent quotient theorem; no claim of novel mathematics or exhaustive corpus novelty.

## 2. Exact statement

Let E=C^d, L a constant matrix, U(t)=exp(tL), and q_i:E->V_i a finite collection of fixed surjective linear maps. Fix H_i>0, the required view covariances (the inverse matrices of the required minimum-extension norms). Stack the views as Q and put

    N=intersection[k=0,...,d-1] ker(Q L^k),
    pi:E->Ebar=E/N.

Cayley-Hamilton makes N L-invariant and shows it equals the states invisible to every q_i U(t) for every real t. Define the induced Lbar, Ubar and qbar_i. The quotient pair is observable. The stacked map need not be surjective; only individual views are assumed surjective.

The following are equivalent:

(A) On a nonempty open interval there is a C1 G(t)>0 with

    Gdot+L†G+GL=0,
    q_i G(t)^-1 q_i†=H_i for every i.

(B) There is a constant Sigmabar>0 on Ebar such that

    Lbar Sigmabar+Sigmabar Lbar†=0,
    qbar_i Sigmabar qbar_i†=H_i for every i.             (1)

No cross-covariances between different views are supplied or held fixed. Their positive completion is part of (1). The condition is not merely imaginary semisimple spectrum: the specified H_i must also be compatible.

## 3. Necessity: output boundedness controls the observable quotient

Translate an interior time to0. Conservation uniquely gives

    Sigma(t)=G(t)^-1=U(t) Sigma0 U(t)†, Sigma0>0.

Each cost identity is real analytic in t. Its validity on the interval therefore extends to every real t. Compress to the quotient: Sigmabar0=pi Sigma0 pi† is strictly positive and the same view identities hold under Ubar.

Let c be its smallest eigenvalue. Each identity bounds

    c qbar_i Ubar(t) Ubar(t)† qbar_i† <= H_i.

Hence the stacked Qbar Ubar(t) is uniformly bounded for all real t. This does not presume any cross-view covariance is fixed.

Observability implies there are finitely many real times s_1,...,s_m such that the stacked map O_s with rows Qbar Ubar(s_j) is injective: the intersection of all these kernels is zero, and finite-dimensionality supplies a finite subintersection. Choose a left inverse K_s. Then

    Ubar(t)=K_s [Qbar Ubar(t+s_1); ...; Qbar Ubar(t+s_m)].

Thus Ubar(t) is uniformly bounded on the whole real line. The same bound applies to its inverse Ubar(-t). Equivalently Lbar has only imaginary, semisimple eigenvalues, but no spectral computation is needed for the next step.

Set Sigmabar(t)=Ubar(t) Sigmabar0 Ubar(t)†. Uniform bounds on Ubar and its inverse give fixed constants 0<a<=b with

    a I <= Sigmabar(t) <= b I.

Average from0 toT. A subsequence of these averages converges in finite dimension to Sigmabar*>0. Every view compression remains exactly H_i. Moreover

    Lbar average_T+average_T Lbar†
        =(Sigmabar(T)-Sigmabar0)/T ->0.

The limit satisfies(1). Averaging is an existence proof, not a preferred state selector, and is performed only after quotienting permanently invisible states. Full-space covariance can grow without bound and cannot generally be averaged this way.

## 4. Sufficiency: extend the covariance, not a static full-space metric

Choose any linear right inverse j of pi and a strictly positive covariance on N, embedded as K_N. Then

    Sigma0=j Sigmabar j†+K_N

is strictly positive on E and pi Sigma0 pi†=Sigmabar. Positivity follows because the ranges of j and the inclusion of N span E; a vector annihilated by both adjoints must be zero. For N=0 use the first term alone.

Transport Sigma(t)=U(t)Sigma0U(t)†. Its inverse is a C1 positive conserved G(t). Since pi U=Ubar pi and (1) makes Sigmabar stationary,

    q_i Sigma(t)q_i†=qbar_i Sigmabar qbar_i†=H_i.

This proves(A) on all real t. Hidden unstable modes or hidden Jordan blocks are allowed; no static positive form on all of E follows. If N=0, the theorem does yield a static full-space covariance with the prescribed costs. That is the precise observable-class statement.

## 5. The finite procedure and the owned pair

For the unchanged six-S128 pair, use exactly L_lambda=-iN6-lambda C4(T45), the original q±=(f,a±b), and H±=I. For each fixed real lambda:

1. Form the finite observability matrix with rows Q L_lambda^k, k=0,...,767. Compute its kernel and the induced quotient; this is a guaranteed finite ceiling, not a recommended brute-force calculation.
2. On that quotient solve the linear Hermitian equations(1).
3. Intersect that affine solution space with the strictly positive cone. Equivalently maximize epsilon subject to Sigmabar>=epsilon I and the same linear equations; require a feasible epsilon>0. No compactness or attained optimum is assumed. Exact algebraic or certified bounds are required for any numerical decision.

This classifies feasibility without searching over arbitrary time-dependent forms. It does not compute the fixed-lambda quotient, spectrum or feasibility in this run. The previous joint N,C observability theorem concerns all words in two matrices, not powers of one fixed combination; those ranks cannot be substituted.

LC471's large-amplitude obstruction remains valid and is not re-proved or broadened. At zero connection amplitude the owned principal positive family supplies a surviving control on its predictive quotient; no conclusion about a different larger carrier is obtained solely by relabeling it. Small/intermediate amplitudes remain unclassified. No amplitude is selected after looking at the result.

The criterion also clarifies why the positive information-losing compression is insufficient: original q_i must factor through the same quotient. An arbitrary invariant quotient that discards visible values does not meet the test.

## 6. Controls and remaining work

Controls retain: observable oscillation with fixed costs; invisible growth with a moving full-space form but no static full-space positive form; incompatible costs despite bounded observable evolution; and the distinction between observability for a pair and for one fixed combination. Finite algebra validates the transport/quotient mechanism, while the averaging proof is the argument above.

The [probe](../../tests/program-focus/lc_observable_cost_probe.py) and [certificate](../../lab/process/lc-observable-cost-certificates.json) pass26 exact controls. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-lc-observable-cost-review.md) accepts the theorem. The original heading overstated that all extra moving freedom is hidden; it was corrected. Even with N=0, off-diagonal cross-view correlations may rotate while individual costs stay fixed, as the exact control demonstrates. The theorem guarantees a static representative, not equality of all moving forms. Outcome ESTABLISHED, Brier .0728. No native adapter is supplied. Eight full U01 obligations remain, U03 deferred and E1 unspent/not ready. Counter487->488, Merge16->17/24, Joint17/24 and LB321 unchanged. Ordinary B488 returns to the actual native inverse/convergence problem. Further finite work requires evaluation of this exact criterion on an owned unresolved fixed flow, not another supplied norm family.
