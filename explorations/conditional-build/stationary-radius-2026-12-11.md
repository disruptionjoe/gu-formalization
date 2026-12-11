---
title: Stationary-branch radius — exact lower bound and an uncertified complex-scale scout
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS
tier: T2
expected_delta: Instantiate the owned majorant and test whether exact Taylor data supply a singularity certificate in one bounded diagnostic wave
actual_delta: Explicit native sup-norm convergence bound and exact Taylor coefficients through order32; upper singularity, actual radius and placement of1/12 or1 remain UNDETERMINED
class_covered: Existing W2 K95 homogeneous stationary germ in the complete symmetry-fixed59-coordinate family, complexified for Taylor convergence; native unweighted coordinate sup norm, no new action or physical preparation
premises:
- explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md
- explorations/conditional-build/source-action-dynamics-and-continuation-2026-11-25.md
- lab/process/source-action-deep-coefficients.json
source_bridge:
  status: conditional
  reason: Existing reconstructed W2 action and product variation class; held printed-endpoint transfer already fails, no source-selected physical state or action identified
kill_condition: A certified singularity binds only this analytic germ; finite series or a majorant discriminant cannot exclude continuation or the theory
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# A cheap lower bound is not a cheap determination of the radius

program_target: LB-CLASS
tier: T2
expected_delta: Quantitative native majorant and bounded Taylor scout.
actual_delta: Explicit lower radius bound; actual radius and upper singularity remain UNDETERMINED.

**ADAPT Option A:** one bounded quantitative diagnostic on the existing polynomial, without constructing another action or changing the queue. **DECLINE Option B's reorder:** this run does not establish the proposed impact/difficulty ranking. Frozen basis `85cde4df3ae62f6f1613e5c0a59ee34c8fcf735a`; criteria and forecasts published at `dcf52d35a` before computation. Counter328 was not an LC slot; no unfinished Tier1 item was identified in the current completion trail. No consumed packet is reset.

## Outcome

**ESTABLISHED — lower bound only.** The Taylor germ at h=0 has radius

    R >= R_majorant = 1 / (1061/3 + 2 sqrt((21/4)*873435976024)).

An exact rational enclosure of R_majorant is

    1500000000000 / 6424691913533598319
      <= R_majorant <=
    375000000000 / 1606172978383399579.

The lower endpoint is approximately **2.3347423038920413e-7**. The decimal is display only; rational inequalities and the exact expression are the certificate. This is conservative in the fixed rational coordinate basis, not evidence that the actual branch becomes singular at that tiny scale.

**UNDETERMINED:** actual R, nearest singularity, whether either h=1/12 or h=1 lies inside the Taylor disk, and real-axis continuation to h=1. The missing upper-bound object is a singularity certificate on this particular germ, with certified connection to h=0. The earlier two κ=1 root certificates do not supply that connection.

**Scout only:** exact coefficients through order32 give same-parity norm-ratio scales near0.0144. They do not certify finite R, a singularity, its location or its type. They differ from the older real-axis numerical turn near0.1317056. A complex singularity could limit a Taylor disk while the real branch remains continuable: a finite Taylor radius is not, by itself, the boundary of real branch existence.

```gu-typed-objects
result: instantiated analytic-majorant bound and exact stationary Taylor data
carrier: existing real59 symmetry-fixed subspace of the real216 invariant W2 displacement space; complexification for Taylor disk LAYER=ambient CHIRALITY=N/A
pairing: unweighted coordinate sup norm is auxiliary; original W2 Krein/form pairing unchanged ON=invariant_displacement_coefficients
real_structure: existing real/reflection-fixed family; complex h used only for analytic convergence
grading: Taylor order and owned Clifford grades, not physical particle multiplicities
action_owner: repository-construction -- unchanged W2 K95 fullU candidate and declared product variations
target: stationary polynomial germ MAP-TYPE=not-a-map
```

## 1. Fixed object and reuse

The [analytic-vacuum owner](source-action-homogeneous-analytic-vacuum-2026-11-25.md) proves local existence for

    F(h,t) = t + h S + h Kt + h N(t,t) = 0,  t(0)=0.

The [continuation owner](source-action-dynamics-and-continuation-2026-11-25.md) supplies the exact59 basis and polynomial, closed by symmetry inside the full216 invariant space. Uniqueness forces this germ into that family; it is not a newly selected ansatz. Finite-dimensional basis changes do not change the actual vector-valued Taylor radius, but bounds obtained from coordinate norms can be very different. No basis weights were optimized here.

The [cubic endpoint test](source-action-endpoint-cubic-2026-11-27.md) already gives the printed receiver 183h³/8+O(h⁴) on this W2 branch. Neither the present lower bound nor an eventual continuation repairs that mismatch. This is not a SOURCE-wide exclusion or a new matrix-cell verdict.

The [forced John preparation](analytic-preparation-2026-12-10.md) instead inverts a fixed-frequency forced printed operator. Its h=1/12 pole is not a singularity certificate for F. No equality of those operators or solution germs is assumed.

## 2. Exact lower-bound computation

In the exported bank, K is stored by input column and N by unordered input pair:

    (Kt)_i = sum_j K_ij t_j,
    N(t,t)_i = sum_j N_i,jj t_j² + 2 sum_(j<k) N_i,jk t_j t_k.

For the fixed sup norm on C^59, the exact absolute row sums give valid bounds

    s = ||S||_infinity = 21/4,
    k = max_i sum_j |K_ij| = 1061/3,
    n = max_i [sum_j |N_i,jj| + 2 sum_(j<k)|N_i,jk|]
      = 873435976024.

The value n is a safe bilinear operator bound, not a claim that simultaneous signs attain it. Its large size reflects the unchanged coordinate tensor. The existing scalar majorant

    m(q) = q [s + k m(q) + n m(q)²]

has first positive discriminant zero at 1/(k+2sqrt(ns)); coefficientwise domination proves the displayed lower bound for the native germ. The scalar majorant's singularity does **not** supply a native upper bound.

A separate exact contraction check uses rho=1/8388608 and M=2rho*s. The probe checks

    rho(s+kM+nM²) <= M,
    rho(k+2nM) < 1.

This certifies a uniform holomorphic fixed-point construction on that smaller disk and checks the bound's direction independently of interpreting the discriminant. It is auxiliary mathematical control, not an admitted physical domain.

## 3. Exact series and the bounded upper-bound attempt

With t(h)=sum_(r>=1) t_r h^r,

    t_1 = -S,
    t_r = -K t_(r-1) - sum_(a+b=r-1, a,b>=1) N(t_a,t_b).

All59 coordinates were computed through order32 with exact rational arithmetic. Independent polynomial convolution verifies every coefficient of every residual row through that order, rather than trusting the recurrence alone. The previously owned t1 and t2=3e4/8 are reproduced. The certificate includes all coefficients and a hash of the frozen input bank.

For q_r=||t_r||_infinity the last scouts sqrt(q_(r-2)/q_r) are:

| r | Ratio scale (not a bound) |
|---|---:|
| 27 | 0.014474394 |
| 28 | 0.014541093 |
| 29 | 0.014416798 |
| 30 | 0.014473869 |
| 31 | 0.014366964 |
| 32 | 0.014416352 |

No limit or Domb–Sykes extrapolation is certified. Finite coefficients alone do not establish a radius; all59 coordinates occur by this order, so simply dropping unused coordinate directions supplies no closed scalar subsystem for this germ.

**Bounded sign-certificate attempt.** On h=iz, align each coordinate's phase with its first nonzero exact Taylor coefficient. This rule is determined by the frozen series, with no fitted magnitudes or coefficients. The transformed source has three positive entries, but the transformed recurrence map has **87 negative K entries and4,875 negative N entries**. For example K from input1 to output3 has native coefficient1/8 and transformed phase exponent2, giving -1/8. Thus this particular coordinatewise nonnegative-map comparison cannot certify a native singularity. It does not rule out other invariant cones, inequalities or elimination arguments. No replacement cone was searched.

The exact scalar control x+h+h x²=0 checks recurrence and convolution against its Catalan coefficients. Replacing its valid n=1 bound by the looser n=4 yields majorant radius1/4 although its actual radius is1/2. This explicitly guards against treating the native majorant boundary as a singularity. A wrong-sign leading-coefficient mutation is also detected.

## 4. Point placement and continuation

| Question | Result |
|---|---|
| Is h=1/12 within the certified sufficient disk? | No; exact comparison with its upper endpoint places1/12 outside this sufficient disk. |
| Is h=1/12 inside or outside the actual Taylor radius? | **UNDETERMINED.** The bound is insufficient; the separate John pole gives no answer. |
| Is h=1 inside or outside the actual Taylor radius? | **UNDETERMINED.** Two exact roots there are not a connection to this germ. |
| Does a native singularity lie inside modulus(h)<1? | **UNDETERMINED.** The finite-series scout is not the required certificate. |
| Is real-axis analytic continuation to1 ruled out? | **UNDETERMINED.** Neither a Taylor-disk limitation nor the observed numerical turn alone proves this. |
| Is continuation through a constraint transition excluded? | No such new exclusion. The earlier [constraint owner](source-action-kappa1-constraints-2026-11-25.md) excludes only an everywhere-regular constraint path to root2. |

No new Padé or other-branch census was run. The older pseudo-arclength path remains a scout. Stop: the quantitative lower bound is certified; the named upper-bound certificate is not supplied in this wave.

## 5. Correcting impact versus difficulty

| Candidate | Assessment and disposition |
|---|---|
| Radius / continuation | **ADAPT:** one wave suffices for an explicit conservative bound and series scouts. Difficulty of the nearest-singularity certificate remains UNDETERMINED; existing majorant and symmetry do not make it low-cost. Impact is high for this conditional branch's analytic geography, limited for the source-action mismatch or physical-state gate. No validated “best ratio” conclusion follows. |
| Nonlinear fate of mean drift | **KEEP GATED:** needs the coupled reduced evolution and controlled remainder. Bounded/unbounded reduced dynamics can distinguish a formal secular artifact from actual growth in that model; it does not alone establish that growth is physical. |
| Conditional datum realization | **KEEP UNDER EXISTING AUTHORITY:** potentially central to a complete tuple, but “the only route” is unproved. The existing one-candidate D/E exception already provides scoped conditional-construction authority; missing compatible objects and exhausted/gated stages must not be mistaken for a blanket lack of permission. No second candidate or cap reset is authorized here. |
| Suggested 1→2→3 priority order | **DEFER:** ordinal panel estimates do not establish comparative cost or a priority change. Existing queue, LC cadence and Tier1 completion remain in force. |

The most informative next branch-specific test would be a validated complex-germ singularity/continuation certificate, starting from these coefficients and the existing polynomial. A real-axis first-event certificate is a different useful question. Neither is started automatically; no fresh packet is created.

## Plain-English closeout

The branch certainly has a convergent Taylor expansion on an explicitly certified small disk. The straightforward bound certifies only a very small disk, while32 exact coefficients suggest a much larger but still small scale that might be controlled by a complex singularity. We did not certify that singularity, and cannot honestly locate1/12 or1 relative to the actual radius. This corrects the proposed “low difficulty” rating: evaluating a lower bound is cheap; determining the true analytic boundary is not yet demonstrated to be cheap. The result changes our quantitative knowledge of this reconstructed branch, not its source mismatch or physical viability.

## Acceptance and accounting

[Probe](../../tests/program-focus/stationary_radius_probe.py), [certificate](../../lab/process/stationary-radius-certificates.json), [preregistration](../../lab/process/stationary-radius-preregistration.json), [internal T2 review](../../lab/process/hostile-reviews/stationary-radius-2026-12-11.md). 15 exact assertions pass on generation and replay. Exact scalar controls, sign mutation, all59 polynomial residual rows and independent Fraction bound/phase recomputation check the numerical specialization of the existing analytic theorem. No new obstruction theorem, Lean certificate or physical exclusion is claimed.

Operational four-way forecast .40/.40/.08/.12, realized lower_bound_only, multiclass Brier .5408. Aggregated E/R/U .88/0/.12, actual ESTABLISHED lower bound, Brier .0288. These score certificate delivery, not the true location of a singularity or probability of GU. First quantitative-radius attempt; earlier existence and continuation owners remain prior attempts in their own scopes. Regular328->329; LB201->202; LC next331; all bets and packet caps unchanged. No SOURCE, ledger, action-class, grade, priority or physical-choice change. Requirements(i)-(iii) remain unclosed. The printed-endpoint mismatch is unchanged.
