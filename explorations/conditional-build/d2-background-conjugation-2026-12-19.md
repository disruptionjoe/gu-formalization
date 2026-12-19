---
title: The actual leading D2 background preserves the Clifford-conjugation envelope
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: c667c636a013e98f1a332d93204263da89c52023
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide negative-conjugation envelope preservation by actual V1.
actual_delta: ESTABLISHED cV1=V1c and hence Pi_plus V1 Pi_minus=0; full covariant closure UNDETERMINED.
class_covered: Same D2 connection coefficient carrier and leading T1 multiplier; native diagonal point and two normal-frame controls. General algebra identity conditional on stated conjugation parities.
premises:
- explorations/conditional-build/d2-source-leakage-2026-12-17.md
- explorations/conditional-build/d2-symbol-closure-2026-12-19.md
source_bridge:
  status: conditional
  reason: Local action-owned coefficient, not a completed coupled solution/domain or SOURCE identification.
kill_condition: Exact negative-to-positive witness would reject envelope preservation only; no physical kill.
---

# The surviving algebraic envelope survives one actual lower term

**ESTABLISHED:** the actual leading D2 background multiplier V1 commutes with **linear Clifford conjugation** c. In particular `Pi_plus V1 Pi_minus=0`. The negative sector containing the generated symbol hull remains invariant under this added coefficient. **UNDETERMINED:** complete minimal hull, higher background terms, covariant transport, coupled metric equations, current and boundary domain. No positivity, physical parity or reduced degree count follows.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `INTERNAL_STRUCTURAL_ONLY`; [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 unused control. No new action, star, state, norm, boundary or datum. No matrix cell/intersection, SOURCE, grade, verdict, cap or priority change.

program_target: LB-CLASS; tier: T2; expected_delta: registered exact coefficient/control test; actual_delta: ESTABLISHED in the declared class.

```gu-typed-objects
result: actual leading background preservation of a coefficient envelope
carrier: real connection one-form coefficients in faithful Clifford complexification LAYER=ambient CHIRALITY=N/A
pairing: native indefinite Hodge and scalar Clifford trace ON=connection-coefficients
real_structure: primary-minus real coefficients; c is linear Clifford conjugation, not antilinear complex conjugation
grading: Clifford grade parity under conjugation, not physical chirality
action_owner: repository-construction -- same D2 own-wedge zero-matter germ
target: V1 coefficient intertwiner MAP-TYPE=intertwiner
```

## Selection, reuse and criterion

Joe's Go selects the finite test from [the no-go audit](../../lab/process/class-no-go-defense-assessment-2026-12-19.md), after due LC411. B412/LB-CLASS, T2. [Preregistration](../../lab/process/d2-background-conjugation-preregistration-2026-12-19.json) published before execution, metadata completed at98fa18a7f: E/R/U=.80/.10/.10, informed by formula inspection. Outcome E, Brier .06. No physical odds shift. This is a first attempt at this multiplier/envelope predicate, not a rerun of the12D span test or an extension of its orbit cap.

[Symbol closure](d2-symbol-closure-2026-12-19.md) proves c commutes with the105 principal/leading Schur generators and seeds have c=-1. [Source leakage](d2-source-leakage-2026-12-17.md) supplies the actual V1, but tested the much smaller source span. Reuse lookup found no indexed match; targeted search of those owner/probe chains found no background-conjugation proof. Their original outputs are preserved as exact controls.

The criterion is **one-sided** envelope preservation. Full commutation is stronger: a map can send positive inputs to negative outputs without letting negative inputs escape. The probe includes this countercontrol. Here the stronger identity happens to hold. Observer/readout premise: not applicable to a coefficient-envelope calculation; no state or observer is selected.

## Graded algebra proof, with the sign retained

Let c be grade involution followed by reversion on Clifford coefficients. For a grade-k blade,

    c(v_k)=(-1)^[k(k+1)/2] v_k.

It acts coefficientwise on exterior forms. If alpha and beta have homogeneous exterior degrees p and q, the correct ordered-product law is

    c(alpha beta)=(-1)^(pq) c(beta)c(alpha).

This exterior sign is essential. Theta has exterior degree11 and Clifford grade3, so `c(Theta)=Theta`. The owned leading background is the degree-one form

    T1=sum_a t_a e^a gamma_a,
    t_a=21/4 on base and trace, 15/4 on traceless fibre,

hence `c(T1)=-T1`. For an arbitrary degree-one connection perturbation v define

    B_T(v)=Theta T v+Theta v T+T v Theta+v T Theta
             -v Theta T-T Theta v.

All three factors in each word have odd exterior degree. Reversing them supplies `(-1)^3=-1`; the sign from c(T)=-T cancels it. The six ordered words therefore rearrange exactly into

    c(B_T(v))=B_T(c(v))  when c(T)=-T.

The scalar factor -2/3 and the native inverse Hodge W^-1 act on real coefficients/exterior indices and commute with c. Consequently

    V1=-(2/3) W^-1 B_T1,
    c V1=V1 c,
    Pi_plus V1 Pi_minus=0,  Pi_plus/minus=(1+/-c)/2.

This proves the identity on the entire coefficient carrier, not just the sampled source columns. It is also a conditional identity for any degree-one T with c(T)=-T. It does not assert that the full background, its metric-dependent transport or all higher coefficients have that property. A background component of the opposite conjugation parity changes the reversal identity; the test explicitly detects that altered premise.

The negative Clifford grades remain `1,2,5,6,9,10,13,14`, with formal coefficient dimension8128 and loose one-form envelope bound113792 before other restrictions. These are algebraic dimensions, not physical state counts. V1 may send the symbol-image sector into the normal kernel, so the Q-image restriction cannot silently be retained after adding V1.

## Native controls and what they establish

The probe reuses the full ordered cubic derivative and Hodge implementation from source leakage at base eta, fibre `diag(-2,3,5,7)`, separately normals dx0 and dx1. It checks120 unit inputs spanning representative grades0..14 and four one-form slots in each chart, plus all20 inherited source/response columns per chart. Every prior V1 source output is reproduced unchanged, including the nonzero kernel leakage. That leakage remains conjugation-negative: **leaving the12D span does not mean leaving this envelope**.

Independent controls check the graded anti-involution against256 small exact Clifford/exterior products, the six free ordered words, omission of the exterior sign, an opposite-parity background, and the distinction between one-sided preservation and full commutation. Representative unit probes are not an exhaustive matrix proof; the graded-word identity is the universal proof. No new native spectrum, hull enumeration or numerical tolerance is used.

[Probe](../../tests/program-focus/d2_background_conjugation_probe.py), [certificate](../../lab/process/d2-background-conjugation-certificates.json), [T2 review](../../lab/process/hostile-reviews/2026-12-19-d2-background-conjugation-review.md). The known460 lower bound remains valid, not exact. The envelope still contains both signs of the physical forms; c is neither the physical adjoint nor an observer's fundamental symmetry J.

## Continuation and limits

The next untested compatibility is the **actual covariant transport of this coefficient envelope**, including the dependence of c and the frame on the metric and the selected connection. First authenticate whether the relevant derivative obeys `nabla(c v)=c(nabla v)` on the declared carrier. Do not infer it from pointwise commutation or substitute the full background connection for the reference derivative without checking the operator's definition. Higher background terms must likewise be authenticated before using the conditional algebra identity above. This continuation needs no new action to formulate; no full physical domain is constructed here.

Accounting after acceptance: counter412->413, LB264->265; no cell/intersection or shrinkage change. LC result is not absorbed as native evidence. No standing cap reset or priority change. ROR-42/U01 receives this owned coefficient bridge; the current same-action/domain obligation persists.

Plain English: the larger sector survived this test. The background still sends the small source sector into extra components, but those components remain inside the same algebraically protected envelope. We can now stop treating this leading multiplier as an unknown threat to that envelope. Transport, higher terms and the actual solution domain remain the next obligations; positivity has not been established.
