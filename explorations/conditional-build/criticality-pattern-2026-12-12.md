---
title: Held coupling is a chosen resonant shell, not an established critical phase
status: exploration
doc_type: structural-result
created: '2026-12-12'
program_target: LB-CLASS parameter-resonance classification
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Separate fixed forcing resonance from parameter transitions and identify what low-order agreements actually use.
actual_delta: ESTABLISHED fixed versus homothetically scaled resonance classification; no homogeneous mode merger at12 in the owned input class. Low-order agreements use distinct identities; a common protecting identity remains UNDETERMINED.
class_covered: Frozen homogeneous low-Phi printed K95 coefficient equation, positive kappa, fixed original p/m forcing versus joint mass-frequency-field scaling; formal epsilon4 hierarchy. W2 and boundary comparisons documentary only.
premises:
- lab/process/criticality-pattern-preregistration.json
- explorations/conditional-build/analytic-preparation-2026-12-10.md
- explorations/conditional-build/full-trace-secular-2026-12-11.md
- explorations/conditional-build/secular-modulation-2026-12-11.md
source_bridge:
  status: conditional
  reason: Frozen printed coefficients do not identify a D2/W2 coupled domain or physical critical point.
target_claim: NONE-NOT-A-KILL
kill_condition: An exact failure of the stated homogeneity or pole identities defeats this classification only; no new GU or physical-selection exclusion.
---

# Result

program_target: LB-CLASS parameter-resonance classification

tier: T2

expected_delta: Separate fixed versus scaled coupling resonance and low-order mechanisms.

actual_delta: ESTABLISHED exact parameter classification; physical criticality and common protection remain UNDETERMINED.

**ESTABLISHED:**12 is the mass used to construct the original resonant shell, not an isolated homogeneous mode-merger point in the declared input class. The **location** of the fixed-forcing pole follows that shell choice; its **nonzero residue** is a substantive owned interaction calculation. Jointly scaling the same printed equation transports self-resonance and the nonzero formal secular slope to every positive coupling. These statements coexist; “structural” and “by construction” are not mutually exclusive explanations.

**UNDETERMINED:** physical criticality, finite-amplitude nonlinear fate, and transfer to D2/W2. No grade, SOURCE, matrix-cell, bet, packet or physical-choice change.

**GU-COMPARATOR-ROUTING.** Classification: `INTERNAL_STRUCTURAL_ONLY`; [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md). F/M/J are coefficient task maps, not detectors; this calculation uses coefficient histories and no physical energy norm.

```gu-typed-objects
result: exact parameter scaling and resonance classification
carrier: frozen printed E229376, original signed p/m labels and full consistent tangent spaces LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: none required; coefficient boundedness only ON=fixed-frequency-histories
real_structure: conjugate opposite Fourier labels, real positive kappa
grading: epsilon expansion order, h inverse mass, and Fourier label distinct
action_owner: source-print -- homogeneous low-Phi coefficient equation, not W2 or D2 Euler equations
target: parameterized polynomial pencils and formal source jets MAP-TYPE=homomorphism
```

## Criteria, forecast and reuse

Basis93316df10c84; [preregistration](../../lab/process/criticality-pattern-preregistration.json) published at `3be9d6970` before calculation. Primary forecast E/R/U=.70/.10/.20 concerns the diagnostic classification, not a physical-transition hypothesis. Attempt1 for printed-parameter-criticality; older related owners are reused, not counted as fresh attempts or independent confirmation. The chat's four alternatives overlap, so they were not scored as one multinomial event. Stop after this one bounded test. Part B is documentary and Part C is an index, neither another scientific run.

The new [probe](../../tests/program-focus/criticality_pattern_probe.py) checks scalar polynomial, homogeneity and scaling identities against the existing full-symbol theorem and hashes the native residue/slope certificates. It does not densely recompute229376 coordinates or independently reproduce every old certificate.

## A1. Two masses must be distinguished

The frozen equation is

    E_kappa(u)=kappa u+P(partial)u+Q(u,u)=0,

with constant first-order P, the fixed bilinear printed Q and no added lower/background terms. The first/second-order profiles, amplitude point and source construction are those in the analytic-preparation/mean-residual owners. R3,k depends on these profiles, their quadratic interaction and slow-amplitude derivatives, the chosen seeds/polarizations and the four signed Fourier labels. It is not a freely chosen scalar forcing.

Originally p=(27/2,21/2,6), m=(-9,-3,-6), q(p)=q(m)=−36. They are built on the mass12 shell; B_k=P(ik) has eigenvalue−12 and the free inputs lie in its eigenspace. Its exact projector depends on B_k and the simple root−12 in m_k(x)=x² product_a(x²+4a q(k)); it does not depend on the forcing amplitude. Nonzero Pi_res R3,k is separately certified for all four signed labels by [analytic preparation §4](analytic-preparation-2026-12-10.md).

Keep the generating mass K separate from a probe mass mu=1/h. With K=12 and the forcing fixed, the resonant resolvent contribution is

    -h Pi_res R3,k/(1-12h).

The pole stays at h=1/12: moving the probe mass does not move a fixed matrix's eigenvalue. “It tracks the held coupling for every kappa” would be false for this fixed-forcing family. Its location is not a coincidence of independent scales. Its nonremovability is not tautological: a zero projected source would have removed this pole.

## A2. Joint scaling is a different, declared family

For c>0 let K=12c, k_c=c k and u_c(x)=c u_12(cx). Constant P and bilinear Q give

    E_(12c)(u_c)(x)=c² E_12(u_12)(cx).

This is an exact equation identity, and therefore transports any existing solution or any formal hierarchy to its scaled class. It does **not** assert existence of a nonlinear two-phase solution beyond the owned hierarchy. Scaling all coordinates and field amplitudes is essential; the reference, fibre metric and Q are unchanged. It is not a dilation symmetry at fixed kappa or a physical change of units claim.

B_(k_c)=c B_k; its resonant eigenvalue is−12c and Pi_res is unchanged. The normalized polynomial projector proves this without selecting a new eigenspace. Each formal coefficient u_j scales as c u_j(cx), so R3,c=c²R3(cx). For the fixed source generated at K, the probe-family pole is h*=1/K, with the same nonzero projector. If the source is instead rebuilt at K=mu for every probe value, one stays resonant everywhere: this is not a nonresonant analytic-germ continuation.

The mean free vector satisfies TE=−2E, hence its rate is kappa/2, positive for all kappa>0. At12 this is6. Other blocks have other rates; in particular the completed fermion rate near0.735 is not assigned this law.

The owned quartic mean-source slope s=1805120/403 scales as c³s; the response slope r=−451280/1209 scales as c²r, since source scales c²F(ct) while response scales c y(ct). Thus the nonzero preparation-independent formal slope persists in the scaled family, with conjugate reality and the whole consistent-trace family transported invertibly. No uniform-in-c or all-time nonlinear remainder is inferred. This remains a formal coefficient statement.

## A3. Three Jordan questions, not one

| Object | Behavior under changing kappa |
|---|---|
| Principal symbol and its generalized-zero blocks | P itself has no kappa. At nonzero covector scaling, multiplication by c preserves its Jordan sizes. These are not a mode merger at12. |
| Homogeneous finite temporal evolution at the original fixed spatial p/m | The full inverse's massive denominators are kappa²+4a(z²+r²), with a in {1,12,22,30,36,40,42,−1,…,−12}. Near12 all finite poles are simple and imaginary; the homogeneous consistent generator is semisimple. |
| Forced augmented system after demodulation | A nonzero resonant source coupled to a constant forcing coordinate creates a nilpotent chain and t exp(i omega t), even when the homogeneous generator is semisimple. This is the relevant forced resonance, not an exceptional point of the homogeneous generator. |

For fixed spatial data, temporal squares are r²+kappa²/(4a). The first zero-frequency threshold is kappa²=4r² from a=−1: **585** for p, **180** for m. Thus both inputs have simple imaginary finite poles throughout 0<kappa<sqrt180, an open interval containing12. Distinct a give distinct squared frequencies for kappa>0. The full resolvent/projector argument of [full-trace-secular §§2–3](full-trace-secular-2026-12-11.md), with12 replaced by kappa, licenses this inference; determinant multiplicities alone would not. At q=0 the determinant is a nonzero power of kappa for kappa>0, so the polynomial-projector expression's apparent q=0 singularities are removable; they create no additional finite poles.

Beyond each negative-a threshold kappa²=−4a r², that scalar pole pair becomes real rather than imaginary. These are possible zero-frequency transition locations for fixed spatial labels; this run does not certify the complete canonical Jordan structure exactly at the singular-A threshold. No threshold equals12. In the jointly scaled family r² also scales c², so the signs and simple-pole structure of the original inputs never change for c>0. The endpoint c=0 is outside the class.

With the original forcing frequency omega fixed, the a=1 denominator at z=i omega is kappa²−144. In a sufficiently small punctured neighborhood of12 the cubic forced response is nonresonant and has no resonant t factor. But keeping the old U,V while changing kappa makes them off-shell. It does not define a new nonlinear quartic preparation problem, so one cannot infer disappearance of the native quartic secular slope in that off-shell class. The legitimate jointly scaled on-shell hierarchy retains the slope by A2.

## A4. Which patterns really connect?

[Secular modulation §2](secular-modulation-2026-12-11.md) already proves that the cubic time-resolvent residue uses the same Pi_res R3 as analytic preparation: a_k=(3i/omega_k)Pi_res R3,k at12. The h-pole and the cubic t secular term are therefore two resolvent manifestations of the **same forced resonance** in the held printed class.

The quartic mean slope is not identical to that residue. The same owner decomposes it into a slow mean-corrector derivative plus a resonant amplitude contribution; the latter vanishes in a=−12 but is nonzero in a=−1. In particular, the named a=−12 slope cannot be attributed solely to the cubic residue. The principal nilpotent blocks are a third object. The three failed formal-inference examples establish limits of expansions, not a shared critical point.

## B. What protects the low orders? Documentary comparison

| Agreement | Owned reason | One order further would require |
|---|---|---|
| W2 and printed stationary field coefficients through h³ | [Mismatch assessment §2](../../lab/process/action-printed-mismatch-assessment-2026-12-11.md): equal recurrence coefficients in the held dictionary, with residual difference (P−K)T+Q_diff(T,T). Its first nonzero C3=(P−K)t3+2Q_diff(t1,t2) shifts the fourth field coefficient because kappa T=T/h. | C3=0 for equality of fourth coefficients. The held receiver183/8 already prevents that. No changed dictionary/action is selected. |
| Odd-plus-radical boundary branch through h² on trace-normal face | [Boundary admission §1](boundary-admission-wave-2026-12-04.md): opposite-parity pairing, odd T1 and the evaluated P_normal T2=0 on that face. Other nine tested faces fail. | The next even boundary component must lie in the same radical, with moving-form/corner corrections if geometry varies; all-order branch containment and preservation are separate. |
| Full-lower John graph through second order | [Full John preservation](full-john-preservation-2026-12-04.md): same paired connection correction, nonzero Sylvester resultants and **derived central G2 feedback**. It does not keep the uncorrected central evolution. | Next harmonic source solvability and feedback equations with the actual lower terms; not a Ward identity inferred from earlier orders. Later G2 and finite-strength owners already go beyond the original implicit expression. |

No common protecting Ward/Bianchi identity is supplied by these owners. **UNDETERMINED** whether a stronger common identity can be proved; the documentary finding is that the existing explanations are different and sufficient only at their scopes. Shared use of a Shiab/Phi notation is not an operator bridge. W2's Q_diff is the difference between quadratic variational maps on stationary invariant fields. R3 is an epsilon³ error source on a frozen printed two-phase hierarchy. They share a printed quadratic grammar only after specifying the respective reference and dictionary, and are not the same map or vector. The quartic slope already has its own residue/mean-corrector decomposition. No new anatomy calculation is warranted.

## C. Rule ledger and acceptance

The new [generated rule ledger](../../docs/selection-rule-ledger.md) is seeded from existing owners and is not an authority or a scientific ledger. JSON is editable; the generator validates pinned owner commits and produces the view. The hand-authored requirements synthesis remains the interpretation owner. PacketF, the empty-class tally and source-selection packet are linked, not copied as competing tables. Coverage and kind counts are in the view; unsupported guesses are omitted.

77 exact checks pass; generation and replay are separate executions. One internal specialist accepted the mathematics at scope; requested pinned certificate authentication and the explicit q=0 caveat were added before replay. See the [review](../../lab/process/hostile-reviews/criticality-pattern-2026-12-12.md). Primary outcome ESTABLISHED, first registered attempt, Brier0.14. No GU odds shift. One scientific counter increment344→345; documentary parts do not count. No matrix cell/intersection status change or shrinkage claim; next LC remains due at347.

Plain English:12 is a chosen resonant fixture, not evidence that GU sits at a physical phase transition. The forced cubic pole has a real nonlinear-coupling residue and scales with the constructed shell; homogeneous input modes do not merge at12. The low-order successes have different explanations. The ledger keeps the rule's simultaneous obligations and scoped exclusions in one place without turning partial pieces into a found rule. The most informative continuation is still a common action/domain/state realization or the existing ready discriminators, not another search for significance in the number12.
