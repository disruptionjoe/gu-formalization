---
title: Broadband second-order tensor admission with a mass term
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: BET-COSMOLOGY
tier: T1
expected_delta: Test a local altered-mass sector beyond the already-owned friction-only
  criterion.
actual_delta: Exact necessary and sufficient broadband coefficient conditions admit
  a nonconstant-Q massive control; unmodified GR friction still requires constant
  cosmic H. No physical branch selected.
class_covered: Smooth real p,r,Q on a regular conformal interval, k in an open positive
  band with common mode-independent coefficients; owned leading K95 wedge tensor row,
  unchanged waveform h.
premises:
- explorations/conditional-build/bet-cosmology-canonical-rule-2026-11-28.md
- explorations/conditional-build/bet-cosmology-uniform-envelope-2026-12-01.md
source_bridge:
  status: conditional
  reason: K95 repository reconstruction and conditional reductions are not source-selected
    physical dynamics. Source K77 remains separate.
kill_condition: Failed coefficient identities or missing domain/observable maps stop
  the stated transfer; no source-wide kill.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
matrix_or_ledger_effect: No source, cell, ledger or pillar verdict change.
---

program_target: BET-COSMOLOGY
tier: T1
expected_delta: Test a local altered-mass sector beyond the already-owned friction-only criterion.
actual_delta: Exact necessary and sufficient broadband coefficient conditions admit a nonconstant-Q massive control; unmodified GR friction still requires constant cosmic H. No physical branch selected.

# Same waveform, a different second-order sector

**SURVIVES, conditionally:** the altered-mass local sector exists precisely under the equations below. **FALSIFIED within the stated class:** a broadband candidate violating these equations is not an exact solution subspace. **INCOMPLETE:** source selection, an on-shell cosmological realization of the new control, physical norm, detector, scale and nonlinear stability.

> GU-COMPARATOR-ROUTING: `INTERNAL_STRUCTURAL_ONLY`. The [routing method](../../lab/methods/source-native-comparator-routing.md) applies. No observed GR or source-GU exclusion follows.

```gu-typed-objects
result: broadband massive tensor admission
carrier: reduced K95 TT Fourier coefficient LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: no physical pairing selected ON=TT-coefficient-state
real_structure: real p,Q,r; conjugate Fourier partners for real h
grading: spatial TT polarization
action_owner: repository-construction -- existing leading wedge metric action
target: exact second-order solution inclusion MAP-TYPE=intertwiner
```

## Preflight and reuse correction

Counter207 requires LC. COSMOLOGY and MASS-GAP each have12 remaining; choose COSMOLOGY for observable-preserving admission with supplied equations. The initial friction-only test was caught by independent review as already owned in canonical-rule §2. It earns **no new credit**. The genuinely new target is the explicitly untested altered-mass escape, with mode-independent coefficients across a band. No new action or background is adopted. T1 for the exact class criterion; two specialists, hostile review and finite Lean algebra. One LC increment for the new result only.

Observer premise: preserve the complete metric waveform h, not a full-carrier positive observer or identical graph coordinates. Property layer: reduced metric solution space, not physical probability. This is stronger than equality of a limited detector's outputs. No stationary seed or arbitrary pairing is introduced.

## Exact classification

Use the owned row, D=d/deta:

    L_Q = D^4+(2k²−Q)D²−Q'D+k^4−Qk².
    B_k = D²+pD+k²+r.

Require every B_k solution to solve L_Q for all k in an open positive band, with the SAME smooth p,r,Q. Let

    E=2p'−p², s=−Q−E−r,
    T=p''+2r'−pp'−pr+sp+Q',
    V=r''−pr'+sr.

Exact right division gives

    L_Q=(D²−pD+k²+s) B_k +(E k²−V)−T D.       (1)

Arbitrary h,h' data for the regular second-order ODE force both remainder coefficients to vanish at every time. Two distinct k² values already force E=0, then V=0; differentiating E=0 reduces T. Thus the necessary and sufficient criterion is

    2p'=p²,
    2(r'−pr)=pQ−Q',
    r''−pr'−(Q+r)r=0.                         (2)

Conversely (2) makes (1) an exact factorization. This is a coefficient classification, not a count of native physical choices. At one fixed k, E k²=V need not force E=0; k-dependent p or r are outside this broadband theorem.

Set Z=2r+Q. Then Z'=pZ and the last nonlinear equation remains. For fixed Q this constrains candidate p,r; it does not guarantee a solution for an arbitrary rolling background.

### Controls and what changed

- r=0 recovers the November28 criterion exactly: reuse only.
- p=0 gives r=c−Q/2 and Q''=Q²/2−2c², with constant c.
- On any interval avoiding eta0, p=0, Q=12/(eta−eta0)² and r=−6/(eta−eta0)² satisfy (2). Here L_Q=(D²+k²−6/(eta−eta0)²)². Nonconstant Q can therefore have an exact altered-mass sector even when the old massless sector fails. This is a **formal coefficient control**, not an asserted on-shell GU cosmology or healthy mass.
- Ordinary GR friction p=2a'/a still requires (a'/a)'=(a'/a)², equivalently constant cosmic H for positive regular a. A mass term alone does not repair ordinary GR friction on a rolling-H background in this exact broadband class.
- The massive sector has a changed dispersion/potential. Nothing here establishes positive energy, stable low-k evolution, standard siren transport or validity of the reduction at observed wavelengths.

The argument is signature-independent after L_Q is supplied; its GU application remains K95 leading-wedge only. Different readouts, nonlocal admission, k-dependent factors, approximate correspondence and isolated waveforms remain outside the class.

## Verification and postflight

The exact probe contains18 checks: prior friction theorem as regression, full massive division, graph tangency control, Z transport, explicit new survivor, and deliberate omitted-Q' detection. Lean checks only finite coefficient implications, not smooth-ODE existence or the GU reduction. The analytic kernel implication and novelty boundary receive specialist/hostile review.

Actual delta: the local massive escape has an exact admission criterion and a nonconstant-Q control; its source/on-shell realization is INCOMPLETE. Counter207->208, COSMOLOGY12->13, no action variant or adopted physical choice. No matrix cell, source claim, ledger or pillar moves.

Linkage: the same owned Q and metric h test physical-equivalence discipline and exact propagation. They do not supply the fermion quotient, family grading, current, Einstein scale or records. Close match: factorization/intertwining of ordinary differential operators; mathematical comparison only. The useful next question is the source-relevant current/domain equivalence gate in the companion priority packet, not another friction-factor replay.
