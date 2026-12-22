---
title: Six spatial metric tangent equations do not propagate the other four on the common-harmonic domain
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 1be74650ba06392fdb40cf0ae9fe6c5042a09c3d
program_target: LB-CLASS
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide the unqualified partial-row propagation implication on the owned actual linearized domain.
actual_delta: ESTABLISHED actual linear partial-row witnesses; RULED OUT finite-initial-jet propagation from connection plus six spatial metric rows in this declared class.
class_covered: B456 common-harmonic small-h constant-eta zero-matter D2 system with its off-section-centered ordinary fibre regulator and unrestricted finite harmonic connection tangents.
premises:
- explorations/conditional-build/d2-common-harmonics-2026-12-21.md
- explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md
- explorations/conditional-build/d2-metric-initial-jets-2026-12-21.md
source_bridge:
  status: conditional
  reason: Actual native linearized partial-equation solutions; no nonlinear partial-equation family or physical admitted domain.
kill_condition: Only the unqualified linear propagation implication in this regulator/domain class is excluded; no full coupled existence or SOURCE kill.
---

# Six equations are not enough without an additional restriction

**ESTABLISHED:** on one fixed owned common-harmonic domain, for every finite m, there are arbitrarily small actual analytic linearized connection fields with metric perturbation p=0 such that:

- the linearized connection equations hold everywhere;
- all six spatial components of the original integrated metric equation vanish throughout the common local time interval;
- the other four metric components and their first m time derivatives vanish at the initial time;
- their next derivative is nonzero.

Thus **RULED OUT**, in this declared linearized class, is the inference that connection evolution plus those six metric equations propagates finite initial matching of the other four. This is not a canonical lapse/shift classification. Full nonlinear L1/L2, an additional preserved restriction, and physical boundary admission remain **UNDETERMINED**.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: failure of an unqualified partial-row linear propagation implication
carrier: full native real primary-minus connection tangents, zero matter and p=0 LAYER=ambient CHIRALITY=N/A
pairing: original raw integrated metric covector ON=basic-metric-tests
real_structure: real conjugate completion of actual complex harmonic solutions
grading: coordinate metric rows and temporal jets, not physical constraints
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: partial equations versus remaining metric residual MAP-TYPE=kernel
```

program_target: LB-CLASS; tier: T1; expected_delta: partial-row preservation test; actual_delta: ESTABLISHED witnesses, scoped propagation inference RULED OUT.

## 1. What is new, and which domain is meant

[B462](d2-metric-initial-jets-2026-12-21.md) gives actual nonlinear connection fields with finite initial matching of all ten metric rows, but does not keep the six spatial rows zero at later times. This result does keep those six zero identically, at the cost of claiming only the **linearized** equations. These are different statements; neither strengthens the other in every respect.

[B469](d2-integrated-normal-2026-12-21.md) gives a six-spatial-block formal coefficient on small coordinate balls centered at y=eta. The present response bank is [B456](d2-common-harmonics-2026-12-21.md), centered at y0=diag(-1,4,9,16). **These are not the same regulator.** No direct counterexample on B469's eta-centered ball follows. B470 instead tests whether six-to-four propagation is automatic on the already-owned native regulated class. The answer is no on this one owned realization. Any positive theorem must specify its domain and show why the witnesses are excluded, or prove the corresponding identity on its different domain.

[Preregistration](../../lab/process/d2-partial-propagation-preregistration-2026-12-21.json), published at `c5456b15c` before computation, fixes the row split and transient polynomial. E/R/U=.85/.01/.14 is readiness-informed. One attempt, at most60 grouped controls. No new native matrix search or capped Ward/Legendre work.

## 2. The actual finite-harmonic response map

Fix one B456/B457 good triple (h,omega,R) once, before m. Keep its original density, ordinary regulator V and common analytic neighborhood. The construction is existential at sufficiently small positive h; it does not exhibit a numeric triple or cover h=1/12.

The [B454 response owner](d2-temporal-response-2026-12-21.md) stores rows in order (11,12,13,22,23,33,00,01,02,03), spatial first. Fix the permutation P with row indices (6,7,8,9,0,1,2,3,4,5). In this note K=P K_owned and Q_j=P Q_j_owned, so the declared order is (C,S). Equivalently, the native lift uses Q_j_owned^-1 P^-1 f. This is a fixed change of row coordinates, not a new operator or a changed metric test. Omitting P would target the wrong rows.

Let L be the original linearized connection equation and K the permuted raw original integrated metric response at constant eta. The actual homogeneous columns H_j satisfy

    L H_j=0,
    K[H_j a]=exp(i j omega t) v_R Q_j a,
    v_R=Vol_coord(V),       det Q_j !=0, j!=0.          (1)

For a finite zero-mean Fourier sum f(t)=sum_j exp(i j omega t) f_j, define

    Rf=sum_j H_j [v_R Q_j]^-1 f_j.                      (2)

Then L Rf=0 and K Rf=f exactly. All terms are actual analytic fields on one neighborhood, not formal Taylor coefficients. Real f uses conjugate coefficients; taking real parts commutes with the real native equations. The h factor is already in H_j=h M_h a_j. If written as auxiliary boundary data, (2) therefore has the extra h in front, exactly as B457/B462 require.

Only finitely many harmonics are used for each m. No infinite-frequency inverse bound, completion or nonlinear convergence is needed. Norms and admissible small amplitudes may depend on m.

Split the ten coordinate rows as

    C=(00,01,02,03),   S=(11,12,13,22,23,33).

This labels rows, not first-class constraints. From (2), every finite zero-mean four-vector c(t) is the C response of an actual connection tangent with S response identically zero: take f=(c,0). Thus the remaining-row outputs on the partial-equation solution space contain the whole finite zero-mean Fourier space, not merely one exceptional mode.

## 3. Arbitrarily high initial vanishing while the six equations hold

For any m>=0 set n=m+1 and fix any nonzero real c in R4. Define

    f_n(t)=Re[i^-n exp(i omega t)(exp(i omega t)-1)^n],
    v_n=R(f_n(t)(c,0)).                                 (3)

The only frequencies are +/-1,...,+/-(n+1); there is no zero frequency. Near t=0,

    f_n(t)=omega^n t^n+O(t^(n+1)),
    f_n^(ell)(0)=0 for ell<n,
    f_n^(n)(0)=n! omega^n !=0.                           (4)

Consequently, with p=0,

    L v_n=0,  S K v_n=0 for all t,
    partial_t^ell C K v_n|0=0, ell=0,...,m,
    partial_t^(m+1) C K v_n|0=(m+1)! omega^(m+1)c !=0.   (5)

Multiplying v_n by any nonzero real epsilon makes it arbitrarily small without changing the assertions. The field is nonzero because its K response is nonzero. Analyticity makes the remaining metric residual nonzero at arbitrarily close nonzero times. All connection kernel constraints are respected, since L v_n=0 is the original full equation. Matter tangents are zero. The test is of the connection and metric rows, not a replacement specification of all physical requirements.

The general all-m proof is the finite-binomial identity in (3)-(4) and the owned exact right inverse. The finite probe is a reproducibility control, not evidence extrapolated from finitely many m. There is no one analytic field with every initial derivative zero and later residual nonzero: the witness changes with m.

## 4. Consequences and surviving routes

A homogeneous deterministic propagation law for these four residuals, with uniqueness from a fixed finite number of their initial time jets, cannot hold for every solution of L v=0 and S K v=0 in this class. Choose m at least that finite order and apply (5). Additional spatial derivatives of the residual vanish as well in this spatially homogeneous class; additional fibre/trace restrictions on the fields are a different premise and are not tested here.

No **nonlinear** six-row solution family is asserted. In particular, B462's finite-dimensional nonlinear correction need not preserve the six rows for all time, so it cannot be used to promote (5). A differentiable nonlinear residual-propagation theorem with a regular homogeneous linearization on this unrestricted tangent class would have to pass this linear test. A singular reduction or a smaller admitted tangent domain is not excluded.

This does not prove a failure of native diffeomorphism covariance, identify the source of any boundary defect, or classify the four components as gauge constraints. The finite regulator, field domain and original weak terms are retained. It shows why a local gauge-symbol kernel or the invertible six-block alone cannot supply the omitted propagation theorem.

The same-action continuation must either solve all ten metric rows together, or exhibit an actual invariant domain/boundary restriction and prove propagation there. Merely adding more initial time derivatives in this class will not repair it. For the B469 evolving-metric route specifically, the eta-centered response/preservation bridge is still uncomputed; this run does not close that separate question.

History and defense scope: the targeted D2 owners B438, B454, B456, B461, B462 and B469 distinguish coupled tangents, full response, connection-only preservation and formal metric coefficients. None supplies the disputed six-row propagation implication on this domain. This is not an exhaustive repository-history clearance claim or a declaration that a recovery construction is exhausted. The surviving forks are all-ten-row coupled evolution, a smaller action-owned admitted domain, and a different regulator with its own proved propagation identity. They change load-bearing premises and require separate tests; this run does not count prose as a defense swing.

Eight full U01 obligations remain, zero additions or closures. E1 unspent/not ready; U03 follow-ups deferred. LC471 is next under existing precedence.

## 5. Verification

[Exact probe](../../tests/program-focus/d2_partial_propagation_probe.py) and [certificate](../../lab/process/d2-partial-propagation-certificates.json) check transient jets, real completion, authenticated native row permutation, coordinate projections, normalization and countercontrols. All three reviewers independently identified the missing explicit permutation; it was added before acceptance, without changing the preregistered physical row split. [Limited Lean lemma](../../Lean/GUFormalization/D2PartialPropagation.lean) formalizes the right-inverse-to-partial-row extraction and its logical propagation obstruction, not the native PDE or analytic existence theorem. [T1 review](../../lab/process/hostile-reviews/2026-12-21-d2-partial-propagation-review.md) supplies two specialist checks and a hostile review.

Forecast outcome ESTABLISHED at the registered witness scope, Brier .0422. Counter470->471, LB308->309, bets15/14 unchanged. No scientific matrix or ledger movement.
