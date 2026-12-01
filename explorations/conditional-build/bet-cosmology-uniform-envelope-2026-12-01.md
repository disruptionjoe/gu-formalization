---
title: Uniform finite-interval tensor envelopes retain two independent data
status: exploration
doc_type: structural-result
created: '2026-12-01'
program_target: BET-COSMOLOGY
tier: T2
expected_delta: Replace the formal high-frequency envelope comparison by a controlled finite-interval estimate on a rolling background.
actual_delta: A scaled first-order system gives an explicit O(1/k) error bound against the repeated-wave control for fixed rolling Q and fixed conformal interval; two envelope data survive.
class_covered: Owned leading K95 wedge reduced TT equation on an on-shell flat FLRW background with zero tensor anisotropic stress and nonzero constant alpha; real Q in W1,1 on a fixed compact conformal-time interval and positive k tending to infinity. No physical short-distance applicability asserted.
premises:
- explorations/conditional-build/bet-cosmology-tensor-envelope-2026-11-29.md
- explorations/conditional-build/bet-cosmology-canonical-rule-2026-11-28.md
source_bridge:
  status: conditional
  reason: Source does not select this reduction, physical tensor state, reference, detector or shortwave validity. K95 remains GUstar; no K77 transfer.
kill_condition: Failure of the exact scaled equations or uniform evolution bound retracts this estimate; no physical or source-class kill is claimed.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
matrix_or_ledger_effect: Nonabsorbed LC evidence only; no source, cell, ledger or pillar verdict change.
---

program_target: BET-COSMOLOGY
tier: T2
expected_delta: Replace the formal high-frequency envelope comparison by a controlled finite-interval estimate on a rolling background.
actual_delta: A scaled first-order system gives an explicit O(1/k) error bound against the repeated-wave control for fixed rolling Q and fixed conformal interval; two envelope data survive.

# A formal two-data envelope has a controlled realization

**ESTABLISHED, conditional GU\*:** the full owned tensor equation has solutions uniformly approximated, on every fixed regular conformal interval, by `exp(ik t)(A+B t)` with independent A and B. The error is bounded explicitly by O(1/k). **RULED OUT:** no new physical class. **NOT MODELED / UNDETERMINED:** selected states, physical tensor norm/readout, long-time uniformity and validity of the metric reduction at these wavelengths.

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification: `INTERNAL_STRUCTURAL_ONLY`. INTERNAL_STRUCTURAL_ONLY. The `lab/methods/source-native-comparator-routing.md` method applies. Auxiliary energy estimates do not define a physical positive norm or a standard-siren prediction.

```gu-typed-objects
result: uniform tensor envelope estimate
carrier: leading K95 reduced metric TT Fourier mode LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: Euclidean norm on scaled four Cauchy coordinates for estimates only ON=TT-coefficient-state
real_structure: real metric by conjugate Fourier partners; complex mode notation
grading: spatial TT only
action_owner: repository-construction -- existing leading wedge metric action
target: actual solution estimate MAP-TYPE=intertwiner
```

## 1. Preflight and reuse

Counter195 mandates LC, COSMOLOGY has13 remaining versus12 each alternative. Reuse the exact full TT row and formal envelope result, not a pure-f(R) or frozen replacement. New delta is a uniform solution error estimate. The cubic curved theta decoder is the strongest eligible alternative; that remains an eligible alternative, but its full curved coefficient/normal-derivative custody is more demanding than this fully specified propagation question. No new action/reference, stationary seed or fit is introduced. T2; one independent specialist reviews the estimate.

Observer premise: unchanged TT metric readout, no all-mode positive physical observer assumed. Property layer: reduced metric propagation, distinct from physical probability/current. The strongest next structural task remains actual-interaction admission preservation after this LC slot. Predeclared return: certified finite-interval estimate or exact failed assumption; no source exclusion from either. Reference values and physical units remain the owned reduction's conditional normalization.

## 2. Exact first-order form and bound

Write t for conformal time translated to start at0; it is not cosmic time. The owned row is

    L_Q h=h''''+(2k²−Q)h''−Q'h'+(k⁴−Qk²)h=0.

Let `w=h''+k²h`, `z=(h,h'/k,w/k,w'/k²)`. Then

    h''+k²h=w,       w''+(k²−Q)w=Q'h',
    z'=(k S+N+E_Q)z,                                  (1)

where S=diag(J,J), J=[[0,1],[-1,0]], the only nonzero entry of N is N_(2,3)=1, and E_(4,2)=Q'/k, E_(4,3)=Q/k (one-based indices). S is skew-Hermitian, ||N||₂=1 and

    ||E_Q||₂=sqrt(Q²+Q'²)/k <= (|Q|+|Q'|)/k.

For Q real W1,1 on[0,T], all coefficients are integrable. The finite-dimensional evolution is absolutely continuous; the fourth-order equation is understood almost everywhere. The norm derivative inequality gives

    ||U_Q(t,s)||₂ <= exp(t−s + (1/k)int_s^t(|Q|+|Q'|)),  (2)
    0<=s<=t<=T.

This is an auxiliary bound, not a canonical-energy statement. Coefficients are in the held conformal normalization; restoring units also restores the units in the coordinate weights and exponent.

Let z_Q and z_0 start at the SAME four scaled Cauchy coordinates, with z_0 evolving at Q=0. Variation of constants gives

    z_Q(t)−z_0(t)=int_0^t U_Q(t,s) E_Q(s) z_0(s) ds.

Since ||z_0(s)||<=exp(s)||z_initial||, if q_T=int_0^T(|Q|+|Q'|),

    sup_[0,T] ||z_Q−z_0||₂
       <= exp(T+q_T/k) (q_T/k) ||z_initial||₂.           (3)

No diagonalization, normality of the full generator, adiabatic gap, or slow-roll assumption is used. Uniformity is for fixed T and q_T independent of k. It is not uniform on intervals growing with k, near a conformal singularity, or for backgrounds whose q_T grows with k.

## 3. Two-data family and limits

For arbitrary fixed complex A,B, the repeated-wave control

    h_0(t)=exp(ik t)(A+B t)

has initial z=(A,iA+B/k,2iB,−2B). This family is uniformly bounded in the scaled initial norm for k>=1, so (3) implies

    h_Q(t)=exp(ik t)(A+B t)+O(1/k), uniformly on[0,T].   (4)

Real fields follow by adding the conjugate spatial mode. This is uniform amplitude convergence, not convergence of the derivative of the demodulated envelope. Both A and B survive in actual solutions; this is not an assertion that every arbitrary fourth-order initial-data family has this asymptotic form. Higher derivative initial data scale with k as displayed. A source-selected state/energy condition could restrict these data; none is supplied by the equation alone.

The ordinary second-order GR/pure-f(R) comparator has leading `2a'+p a=0`; its amplitude law requires a relation between value and derivative. Equation(4) therefore makes the older formal distinction concrete. It supplies no observation-level exclusion, no positive norm, and no GR recovery. A separately selected branch can constrain B. Bounded finite-interval comparison says nothing about late-time tensor growth, which remains owned separately.

Controls: Q=0 gives zero error; constantQ reproduces the owned factorization; a rolling Q needs the Q'h' term; Q proportional to k² violates the fixed-q_T premise; k=0 is outside these scaled coordinates. Exact symbolic checks verify (1), the norms' algebra, (4)'s initial data and a planted missing-term failure. The energy/Duhamel argument is reviewed mathematics, not Lean/PDE machine certification.

## 4. Linkage and continuation

Same action, Q, reference and unchanged TT readout connect formal transport to actual finite-interval solutions (ESTABLISHED). Physical state, detector, Einstein scale, fermion current and causal records remain NOT MODELED / UNDETERMINED. No new physical choices or source-selected predictions. LC stays nonabsorbed. Counter196 returns to native graph preservation under actual John interactions, then current/compatible positivity and combined compatibility; no new stationary seed.
