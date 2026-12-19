---
title: Complete leading tangential Schur polynomial on the native D2 source sector
status: exploration
doc_type: structural-result
created: '2026-12-18'
basis_revision: d7bf377e3eb13445fed8ad5e4e62080adb6a8c39
program_target: LB-CLASS
tier: T2
expected_delta: Assemble all tangent quadratic coefficients and decide fixed source-sector preservation.
actual_delta: RULED OUT preservation for arbitrary tangents; complete91-coefficient polynomial,63 nonpreserving coefficients and a seven-direction preserving control.
class_covered: D2 zero-matter germ at constant base eta, fibre diag(-2,3,5,7), normal dx0; coefficient of h in degree-two image-connection Schur symbol restricted to V.
premises:
- explorations/conditional-build/d2-reduced-symbol-2026-12-16.md
- explorations/conditional-build/d2-kernel-feedback-2026-12-18.md
source_bridge:
  status: conditional
  reason: Native local coefficient result, not full coupled equations, admitted domain or SOURCE identification.
kill_condition: An exact tangential quadratic coefficient outside V rejects preservation of this fixed sector only.
missing_object: Closed covariant reduced metric/connection system on an admitted domain, including finite-h kernel inverse and transport.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Kernel elimination adds a genuine tangential operator

**RULED OUT in this coefficient class:** preservation of the inherited12-dimensional source sector V by the leading tangential quadratic Schur symbol for all tangential covectors. The complete polynomial contains91 coefficients,63 of which map some input outside V. At one fixed all-direction covector, dim(V+S V)=22.

**ESTABLISHED:** the polynomial preserves V when its covector is confined to the seven frame directions4,5,6,7,11,12,13. This is a coefficient control, not an adopted domain or a classification of every preserving covector. **UNDETERMINED:** full finite-h reduced operator, coupled solutions, stability and positive physical pairing.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `INTERNAL_STRUCTURAL_ONLY`. K95 held; K77 unused control. No new action, state, norm, boundary, datum, priority, cap, grade, ledger verdict or SOURCE status. No scientific matrix cell/intersection movement.

program_target: LB-CLASS; tier: T2; expected_delta: complete leading tangential polynomial; actual_delta: RULED OUT fixed-sector preservation. observer_readout_premise: not applicable to this coefficient calculation.

```gu-typed-objects
result: leading quadratic tangential connection Schur polynomial
carrier: real connection one-form coefficients and basic metric amplitudes LAYER=ambient CHIRALITY=N/A
pairing: native indefinite Hodge and scalar Clifford trace ON=local-connection-coefficients
real_structure: primary-minus real connection, sparse Clifford complexification only
grading: Clifford even/odd, not physical chirality
action_owner: repository-construction -- same D2 own-wedge zero-matter germ
target: fixed source-sector preservation MAP-TYPE=intertwiner
```

## 1. Selection and the precise meaning of complete

Ordinary B409 follows [kernel feedback](d2-kernel-feedback-2026-12-18.md); Tier1 completion and LC precedence unchanged. [Preregistration](../../lab/process/d2-tangent-schur-preregistration-2026-12-18.json)baac63d41 preceded computation. E/R/U=.20/.70/.10 closes R, Brier .14. Verification-informed odds concern this coefficient question only.

The exact [reduced differential row](d2-reduced-symbol-2026-12-16.md) is already owned. For the connection-to-connection block it is E-B C_h^-1 D, with C_h=kappa I+G_n+Pi V_Tstar Pi. Its entire degree-two tangential symbol is

    S2(h,eta)=-Q P_eta i0 C_h^-1 Pi P_eta i1.

The inclusions i0 and i1 identify the normal kernel and image. Suppressing them only as notation, C_h^-1=h I+O(h²) gives

    S2(h,eta)=h S(eta)+O(h²),
    S(eta)=-Q P_eta Pi P_eta restricted to V.

**Complete here means all91 coefficients of S on V**, not the full finite-h inverse C_h^-1, all lower orders, the full image carrier, or the metric Euler row. Those are not supplied by this calculation. Geometry and h are varied independently as in the existing local germ. Derivatives of projectors/inverse and frame transport contribute to lower connection order and remain in the differential operator; they are not deleted. Mixed metric couplings and native fibre integration still require their own treatment.

## 2. Exact polynomial and reconstruction

Use the predecessor's native diagonal fibre point and normal dx0. In its rational adapted frame, P^j is the coefficient for frame covector e^j; it is not an unconverted coordinate coefficient. V=span{b(p),P_n b(p)} for all ten basic metric amplitudes p has rank12. The probe selects12 independent columns and verifies membership of all20 original columns.

For j,k=1,...,13,

    A_jj=-Q P^j Pi P^j restricted to V,
    A_jk=-Q(P^j Pi P^k+P^k Pi P^j) restricted to V  (j<k),
    S(eta)=sum_j eta_j² A_jj + sum_(j<k) eta_j eta_k A_jk.

Both orders are required for mixed coefficients. The normal and mixed-normal corrections vanish because Pi P_n=0 and P_n Pi=0. All coefficient columns lie in the normal image. The probe independently matches the inherited normal symbol and checks the polynomial against direct composition at eta_j=(-1)^j j for every basis column. The nonzero mixed contribution catches omission of cross terms.

| Frame directions | rank A_jj | dim(V+A_jj V) | Preservation |
|---|---:|---:|---|
|1,2,3,8,9,10|9|18|RULED OUT|
|4,5,6,7,11,12,13|6|12|ESTABLISHED for these diagonal coefficients|

All28 coefficients supported within the latter seven directions preserve V;21 are zero. All63 remaining coefficients fail preservation. This yields the stated seven-direction polynomial control. It does not show that no other covector combinations cancel leakage. Directions1–3 are base tangent,4–6 diagonal traceless fibre,7 trace,8–10 time-space off-diagonal fibre,11–13 spatial off-diagonal fibre. These are observer-relative adapted-frame labels, not gauge/physical classifications.

At the fixed all-direction eta above, rank S(eta)|V=11 and dim(V+S(eta)V)=22. This is one certified evaluation, not a generic-rank theorem. Neither18 nor22 is asserted invariant under further action or covariant differentiation.

## 3. A short exact witness

Take p11=1, other basic metric components0, and input b with

    b_1=-(1/16) gamma0 gamma8,
    b_8=(1/36) gamma0 gamma1.

For eta=e1 the complete leading quadratic output is

    S(e1)b=-(1/27) e8 gamma0 gamma1.

The functional

    ell(v)=(4/9)[v_1]_(gamma0 gamma8)+[v_8]_(gamma0 gamma1)

annihilates every vector in V but has value -1/27 on this output. This authenticates nonclosure without interpreting a rank as a physical mode count. The computed sign uses formal derivative covectors, with no Fourier i; translating to Fourier symbols changes the degree-two sign accordingly.

The primitive projected tangent coefficient from the predecessor is order one. It cannot cancel this degree-two coefficient for arbitrary V-valued jets. Conversely, constraint relations between jets or a derivative-dependent sector can alter the problem: none is excluded here. The elimination is algebraically equivalent to the kernel row where C_h is invertible; its higher tangential order is not an additional independent physical degree of freedom.

## 4. Verification, ceiling and continuation

[Probe](../../tests/program-focus/d2_tangent_schur_probe.py), [certificate](../../lab/process/d2-tangent-schur-certificates.json), [T2 review](../../lab/process/hostile-reviews/2026-12-18-d2-tangent-schur-review.md).1128 exact checks include all1092 coefficient-column image checks, dual witnesses, direct mixed reconstruction, normal cancellation, Schur sign countercontrol and thirteen native variational-dual symmetry checks. These symmetry checks concern the indefinite action pairing and do not imply positive energy. The certificate stores coefficient summaries and hashes plus explicit witnesses; the deterministic probe reconstructs the full polynomial. It does not pretend to store all columns as printed matrices.

The result supplies a necessary ingredient for the actual reduced operator and confirms that projecting to the old small source sector is not justified. The next informative test is whether the smallest symbol-generated closure of this sector is a manageable invariant block for the projected first-order coefficients and the quadratic Schur coefficients together. Freeze that algebraic question before computation; include lower multiplication/transport only when typed, and do not label an algebraic block a physical domain. If closure becomes unmanageably large, use the already-owned full image formulation rather than fitting a smaller model. Finite coupling, metric feedback, boundary and current remain separate obligations.

Counter409->410, LB262->263. Joint Witness7/24 and Positive Merge7/24 unchanged; LC411 remains due after the next ordinary B slot. No matrix/ledger absorption. Internal review is not external-expert or proof-assistant certification.

Plain English: eliminating the kernel does more than adjust a mass term—it generates a second-order tangential operator. Its full leading polynomial escapes the12-dimensional response model, and one mixed-direction test already requires22 dimensions. We have the polynomial now; we still need a closed coupled system before extracting stability or positivity.
