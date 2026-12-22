---
title: Moving positive forms cannot keep the original view costs fixed at large frozen connection amplitude
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 789a21bf02c5d903de51b7ae1dab6440eb191c45
program_target: BET-POSITIVE-MERGE
tier: T1
classification: CONVENTIONAL_COMPARATOR
expected_delta: Test the open time-dependent-form route with unchanged original view costs.
actual_delta: ESTABLISHED fixed-generator large-amplitude obstruction; RULED OUT moving positive conserved forms with fixed original view costs in this full-state frozen regime.
class_covered: SPECULATIVE six-S128 frozen L_lambda=-iN-lambda C at each sufficiently large absolute real lambda; C1 strictly positive Hermitian form on any nonempty open time interval; unchanged qpm and unit minimum-quotient costs.
premises:
- explorations/conditional-build/lc-connection-merge-2026-12-17.md
- explorations/conditional-build/lc-merge-positive-2026-12-19.md
- explorations/conditional-build/lc-merge-visibility-2026-12-20.md
source_bridge:
  status: conditional
  reason: Frozen coefficient flow and supplied minimum-quotient costs, not a native solution/domain/current or physical star.
kill_condition: No original instantaneous merge/composition bet kill, no claim for every nonzero lambda, no physical or SOURCE exclusion.
---

# Moving the form does not keep a visible growing output's cost fixed

**ESTABLISHED:** there is a finite qualitative threshold Lambda such that, for each fixed real |lambda|>Lambda, the unchanged frozen generator L_lambda admits no C1 strictly positive conserved form G(t) inducing both original unit minimum-quotient view norms on any nonempty open time interval. In fact, the fixed unit cost of their common F output already obstructs it.

This allows G(0) to depend on lambda and allows G(t) to move. It is not the older requirement of one static form for all lambda. **RULED OUT** is only this full-state moving-form/fixed-view-cost route in the stated large-amplitude regime. No numerical Lambda, result for all nonzero lambda, original bet kill or native physical conclusion follows.

**Surviving control:** every finite constant generator admits transported positive forms if the view costs may change. Transporting the view maps too can keep the costs fixed, but changes the original observer maps. Neither option is adopted here.

GU-COMPARATOR-ROUTING: Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE lane C, K95 held, K77 unused control. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, priority or physical-choice change. No lane-B absorption.

```gu-typed-objects
result: moving-form and fixed-view-cost incompatibility for a frozen large-amplitude family
carrier: full six complex S128 predictive coordinates LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: positive-coordinate dagger and hypothetical C1 positive metric ON=frozen-coefficient-flow
real_structure: complex states, real lambda, existing rational Clifford matrices
grading: spectral clusters and view outputs, not physical particles or gauge
action_owner: repository-construction -- fixed N6 and C4(T45) comparator
target: moving conserved metric with unchanged minimum-quotient readouts MAP-TYPE=intertwiner
```

program_target: BET-POSITIVE-MERGE; tier: T1; expected_delta: moving metric feasibility; actual_delta: ESTABLISHED scoped large-amplitude obstruction.

## 1. Selection and changed premise

LC471 is due: Merge14/24 has10 remaining versus Joint15/24 with9. The [view-descent owner](lc-merge-view-descent-2026-12-21.md) explicitly leaves a fixed generator and time-dependent forms open. Those are the changed premises here; this is not a repeat of its common-static subquotient test. The original views and their costs remain fixed.

[Preregistration](../../lab/process/lc-moving-merge-preregistration-2026-12-21.json) published at `81d8ec7c9` precedes exact controls. E/R/U=.80/.01/.19 is readiness-informed. One attempt, cap50 controls, zero new guessed action variants. The asymptotic parameter lambda is the existing frozen connection amplitude, **not** native h, kappa or an adopted physical value. No parameter scan selects a favorable example.

The targeted lineage includes the static full-form, visible-projector, restriction and subquotient owners. None classifies this fixed-generator moving-cost condition. No exhaustive corpus novelty claim or exhaustion of a recovery construction is made.

## 2. Positive conservation determines the moving form

Let L be any fixed finite complex matrix, U(t)=exp(tL), and use t=0 for any interior point of the proposed interval. Conservation for every solution of zdot=Lz is equivalent to

    Gdot+L†G+GL=0.

Its unique C1 solution is

    G(t)=U(t)^(-†) G0 U(t)^(-1),
    Sigma(t)=G(t)^(-1)=U(t) Sigma0 U(t)†, Sigma0=G0^-1>0. (1)

All these forms are positive for every finite real t; mere positive transport imposes no spectral stability condition. The question is the additional fixed readout costs. For the existing surjective q±=(f,a±b), the minimum-extension norm has matrix (q± Sigma q±†)^-1. Requiring the previous unit norms means

    q± Sigma(t) q±†=I256.

Both maps contain Fz=f. Therefore the upper-left block forces

    F U(t) Sigma0 U(t)† F†=I128.                       (2)

This uses minimum-quotient costs, not a restriction to an arbitrary embedding.

Let c>0 be the smallest eigenvalue of Sigma0. Equation(2) gives

    c F U(t) U(t)† F† <= I128,
    ||F U(t)|| <= c^-1/2.                              (3)

Although G was only requested on an open interval, (1) identifies it there with an everywhere-defined matrix exponential. Every entry of the left side of(2) is real analytic in real t. Constancy on that interval implies constancy on the whole real line. Thus(3) holds for every real t. No prior uniform bound on G(t), no common G0 across amplitudes, and no assumption of analytic G are required.

## 3. Bounded output forbids a visible off-axis cluster

Suppose P_* is a spectral projection commuting with L, whose cluster lies entirely in Re z>0 and for which F P_* !=0. The inverse evolution on its range decays:

    ||U(-t) P_*|| ->0 as t->+infinity.

This follows from finite-dimensional Jordan form; polynomial Jordan factors do not defeat strict exponential decay. Since P_*²=P_* and U commutes with P_*,

    F P_* = [F U(t) P_*] [U(-t) P_*].                 (4)

The first factor is bounded by(3) times ||P_*||; the second tends to zero. Equation(4) would give F P_*=0, a contradiction. A cluster in Re z<0 uses t->-infinity instead. Thus any **visible** off-axis spectral cluster rules out(2). Invisible growth need not do so, and is an explicit control below.

This argument does not demand diagonalizability of L or observability of every state. One visible cluster suffices. It does not infer growth of each combined generator from growth of C alone; that transfer is the next step.

## 4. A visible cluster survives for each sufficiently large |lambda|

The unchanged native quotient pair satisfies N²=I/2. Reuse the exact real-spectrum projector of C,

    P=(2/23)(8C²+I)(576C⁴-98C²+9I),
    P²=P, CP=PC, C²P=P/8,
    F P j_a=(gamma0 gamma4)/2=:V,  V²=I/2.            (5)

Thus FP is nonzero. Let a=1/sqrt8. The two real-cluster projectors are

    P_+=(P+CP/a)/2,   P_-=(P-CP/a)/2.

They are disjoint, sum to P, and project onto C eigenvalues +a and -a. At least one has F P_sigma !=0; no uncomputed claim that both are visible is needed. The owned minimal polynomial

    (x²-1/8)(x²+1/8)(x⁴-49x²/288+1/64)

has these isolated roots. The other factor evaluated modulo x²-1/8 is23/9216, nonzero.

Consider the finite matrix analytic family

    A(mu)=C+i mu N,    mu=1/lambda,
    L_lambda=-lambda A(1/lambda).                      (6)

Choose a small circle around sigma a excluding every other C eigenvalue and wholly inside its corresponding open half-plane. On the circle, the resolvent of C is bounded. For sufficiently small |mu| the Neumann series for (z-A(mu))^-1 converges uniformly there. Its contour integral gives a continuous, indeed analytic, spectral projection P_sigma(mu), with P_sigma(0)=P_sigma. Rank is unchanged and all enclosed eigenvalues remain in that same half-plane. Continuity and F P_sigma !=0 give F P_sigma(mu) !=0 after shrinking the mu-neighborhood once more.

For every real lambda with sufficiently large absolute value, this is a visible spectral cluster of L_lambda strictly away from the imaginary axis. Multiplication by the real nonzero -lambda may reverse the half-plane but does not put it on the axis. Apply section3. A finite threshold Lambda therefore exists for **both signs** of lambda. No explicit threshold or assertion about the intermediate/small-lambda region is certified.

This is fixed-generator perturbation, not averaging over amplitudes or requiring a single form for all amplitudes. An arbitrarily ill-conditioned but strictly positive Sigma0 still has c>0; the contradiction is unchanged.

## 5. Controls and surviving interpretations

Initial compatibility itself is not the obstruction: Sigma0=diag(I,I/2,I/2,I,I,I) is strictly positive on the six coordinates and gives both original unit view costs. The failure is to retain those costs during the declared flow.

For L=diag(1,-1), take U=diag(exp(t),exp(-t)), G=diag(exp(-2t),exp(2t)). Then conservation and positivity hold, but the fixed output q=(1,0) has covariance exp(2t), so its cost changes. This catches confusing positive transport with fixed observations.

If the view instead moves as q(t)=q0 U(t)^-1, then q(t) Sigma(t) q(t)†=q0 Sigma0 q0† is constant. This preserves cost by changing the map, outside this test. It is an exact comparator control, not a proposed physical observer law.

For invisible growth L=diag(0,1), q=(1,0), G=diag(1,exp(-2t)), the fixed q cost stays one. Thus a growth eigenvalue alone is insufficient; the owned visibility certificate is load-bearing. An oscillatory skew generator with G=I also passes the fixed-cost condition.

Unexcluded alternatives: sufficiently small/intermediate fixed lambda; restricted admitted states; changed or transported view maps; costs allowed to vary; nonlinear/on-shell systems; an action-owned current/domain. This run supplies or selects none of them. It does not reopen the old common-static classes or change the original instantaneous merge/composition kill criterion.

## 6. Verification and continuation

[Exact probe](../../tests/program-focus/lc_moving_merge_probe.py), [certificate](../../lab/process/lc-moving-merge-certificates.json):25 new grouped controls, replaying17 inherited visibility controls, authenticate the unchanged pair/projector and view, isolated roots, positive transport signs, fixed and moving view costs, invisible-growth and compact controls. The large-lambda and analytic-continuation arguments are written finite-dimensional proofs, not finite spectral sampling.

[Limited Lean](../../Lean/GUFormalization/LCMovingMerge.lean) checks the elementary vanishing estimate used in(4), not spectral perturbation, covariance positivity or native Clifford arithmetic. [T1 review](../../lab/process/hostile-reviews/2026-12-21-lc-moving-merge-review.md) records two specialists and hostile review. Internal acceptance is not external certification.

Outcome ESTABLISHED at the decision scope; Brier .0762. Counter471->472; Merge14->15/24, Joint15/24 unchanged, LB309 unchanged. Eight U01 obligations remain; E1 unspent/not ready, U03 deferred. B472 returns to actual all-ten-row coupled realization or an owned invariant-domain preservation theorem. No scientific matrix or ledger movement.
