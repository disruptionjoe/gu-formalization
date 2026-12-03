---
title: John reality survives but direct form-bar transfer fails the completed base Green test
status: exploration
doc_type: structural-result
created: '2026-12-03'
basis_revision: d25422fb28e9aadeabe75f9827991f05de868c49
program_target: LB-CLASS
tier: T1
expected_delta: Audit John real-form fidelity, then test whether direct spinor/form bar transfer makes the existing completed base operator formally real for any scalar density.
actual_delta: Primary-minus John reality survives. For the fixed completed base operator, principal formal reality forces relative scalar weight -1; a lower Green defect -gamma_(2,4,11)/4 cannot be canceled by any positive scalar base density. Direct diagonal bar transfer fails in class; other bars and full ambient adjoints remain open.
class_covered: Held K95 primary-minus John connection through same-mode quadratic order; completed constant-coefficient base operator on full E1920 compactly supported fields, direct diagonal spinor/form pairing with any constant nonzero real relative scalar weight and any positive C1 base scalar density. No full ambient or restricted-domain adjoint claim.
premises:
- explorations/conditional-build/source-action-dynamics-and-continuation-2026-11-25.md
- explorations/conditional-build/riemann-realform-transfer-2026-11-27.md
- explorations/conditional-build/printed-nonlinear-transfer-2026-11-27.md
- explorations/conditional-build/native-john-preparation-kernel-2026-12-02.md
- explorations/conditional-build/compact-invariant-state-2026-11-29.md
source_bridge:
  status: conditional
  reason: The source full-unitary carrier motivates connection skew reality, but K95 and primary-minus are the held reconstruction. This connection pairing is not a selected physical barred-fermion law or quantum preparation inner product.
kill_condition: A lower formal-adjoint defect outside the span of all base principal coefficients excludes direct diagonal bar transfer for every scalar density in the declared class; no physical bar is thereby selected or excluded universally.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Conditional-build evidence and one scientific counter increment204 to205; no SOURCE, cell, ledger, pillar, priority or choice-budget change.
---

program_target: LB-CLASS
tier: T1
expected_delta: Audit John real-form fidelity, then test whether direct spinor/form bar transfer makes the existing completed base operator formally real for any scalar density.
actual_delta: Primary-minus John reality survives. For the fixed completed base operator, principal formal reality forces relative scalar weight -1; a lower Green defect -gamma_(2,4,11)/4 cannot be canceled by any positive scalar base density. Direct diagonal bar transfer fails in class; other bars and full ambient adjoints remain open.

# Check the connection real form before choosing a physical bar

**SURVIVES at the owned scope:** the actual John histories used in the
[preparation-kernel test](native-john-preparation-kernel-2026-12-02.md) are
skew connections for their declared **primary-minus** K95 pairing, including
the checked same-mode quadratic correction. **INCOMPLETE:** the physical
matter bar, positive preparation inner product and full coupled admitted
domain. **FALSIFIED in the declared direct-transfer class:** formal selfadjointness of the completed base operator using the induced diagonal spinor/form pairing and any scalar density. This is not a source-GU or full ambient action verdict.

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Equal ambient signatures do not identify pairings. A connection Lie-algebra adjoint, a differential formal adjoint and a physical quantum adjoint are different objects.

```gu-typed-objects
result: John real-form fidelity and convention audit
carrier: connection End_C(S128) LAYER=ambient BRIDGE=held-K95-printed-operator CHIRALITY=S-FULL-DIRAC; completed E1920 LAYER=observed BRIDGE=declared-completed-base-equation CHIRALITY=S-FULL-DIRAC
pairing: primary-minus spinor form and declared diagonal form/scalar lift ON=distinct-connection-and-completed-carriers
real_structure: anti-linear coefficient sharp with gamma_a sharp=-gamma_a
grading: Clifford degree, not particle generation or physical chirality
action_owner: repository-construction -- no new action or physical barred-field condition
target: coefficient reality and completed base formal-adjoint identity MAP-TYPE=not-a-map
```

## 1. Selection, reuse and convention custody

Target LB-CLASS, T1. The connection fidelity pass reuses owned results and earns no separate credit. It unlocks the direct-bar Green test below: principal compatibility, lower compatibility, then comparison with the full ambient problem. One scientific increment204 to205, no LC credit. Three reviewers caught a premature pairing transfer before acceptance; the resulting native real-form survivor is preserved.

`observer_readout_premise`: no changed seed, state, readout, norm or individual
view-autonomy assumption. `property_layer`: connection coefficients and the completed-base Green pairing, both distinct
from shared preparation overlaps. `close_match`: real forms of a complex
Clifford representation; a compatible gauge connection is not automatically
a unitary physical evolution on a reduced state space.

The tempting first route was to import gamma^sharp=+gamma from the earlier
[source-reality-mixing class](source-reality-mixing-class-2026-11-24.md).
That would make the real grade-one cosine part selfadjoint and the grade-two
sine part skew. The following already-owned sources explicitly prohibit that
transfer:

- [Source-action dynamics §2](source-action-dynamics-and-continuation-2026-11-25.md)
  distinguishes the earlier plus pairing from the current primary-minus form.
- [Real-form transfer §4](riemann-realform-transfer-2026-11-27.md) constructs
  the form from the five negative gamma matrices; it has gamma^sharp=-gamma.
- [Printed nonlinear transfer §§1–2](printed-nonlinear-transfer-2026-11-27.md)
  carries that pairing into the printed modes and already checks real grade1/2
  fields. This is prior ownership, not a new reality theorem.
- [Engine](../../tests/program-focus/source_action_deep_algebra.py)
  `real_skew` selects real grades1,2 modulo4.

Source page46 eq9.16–20, as preserved in the
[identity-grade extraction](../../lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md),
keeps four independent barred/unbarred fields and supplies no global physical
adjoint, density/domain or boundary law. Passing the connection test does not
fill those gaps. K77 is not rerun or identified with this K95 construction.

## 2. Exact real-form check

For the held primary-minus convention, with r=|I|,

    (c gamma_I)^sharp = conjugate(c) (-1)^[r(r+1)/2] gamma_I.

Thus both real grades1 and2 are skew. For the existing mode

    T_f=R+i I,  T_-f=conjugate_coeff(T_f),
    A1(x)=R cos(theta)-I sin(theta), theta=t+x1+6y4,

R is nonzero grade1 and I is nonzero grade2. Consequently

    R^sharp=-R, I^sharp=-I,
    T_-f=-T_f^sharp, A1(x)^sharp=-A1(x).

An individual complex Fourier coefficient need not be skew; sharp also
conjugates the Fourier exponential. Imposing T_f^sharp=-T_f would be the
wrong Fourier test. The normal phase is evaluated at the held section for
the base-space calculation, as in the preceding result.

The real Hodge operations commute with coefficient sharp. In the engine's
Phi, commutation with skew Phi1 preserves sharp parity. Each of its two
nested anticommutations with skew Phi2 and Phi1 flips it, so their composition
preserves it. The retained two i factors are already included in the engine.
Hence Phi commutes with primary-minus sharp. In Fourier notation,

    (P_f X)^sharp = P_-f(X^sharp).

This is an algebraic insertion identity, not integration by parts and not a
claim about the differential operator's formal Hilbert-space adjoint.

The exact probe reconstructs all three existing same-mode quadratic
corrections, at 2f,0,-2f. Their residuals vanish, term counts are59,0,59, and

    C_-2f=-C_2f^sharp, C_0^sharp=-C_0.

No all-order nonlinear, coupled-background or physical domain claim follows.

## 3. What the countercontrol teaches

Using the earlier plus pairing changes the blade sign to
(-1)^[r(r-1)/2]. In that different model R is selfadjoint and I skew, so the
same history fails skew reality. The finite probe checks that difference.
It also samples Phi on one two-form input for each Clifford grade; these
controls supplement the insertion argument, not an exhaustive matrix census.

The provisional inference that the *native* connection witness failed was
therefore wrong. It was corrected before acceptance, and is retained in the
[review history](../../lab/process/hostile-reviews/2026-12-03-native-john-real-form-review.md).
No competing sharp convention is newly adopted; no additional physical
choice or parameter has been added.

## 4. Consequences for the physical-bar question

| Object | Finding | Remaining burden |
|---|---|---|
| Existing John connection real form | **SURVIVES** through checked order | Actual coupled physical domain still needed |
| Unchanged inverse kernel with a fixed positive constant local pairing | Prior **FALSIFIED in class** result unchanged | It quantified over positive shared forms, not the indefinite connection form |
| Independent-bar coefficient variation | Prior conditional **SURVIVES** unchanged | A bar tied to physical preparations is not selected |
| Source-selected real/positive physical current | **INCOMPLETE** | Density, matter duality, current and common admitted domain |

For a fixed spinor Krein form K and a skew connection coefficient a,
i K a is Hermitian. That elementary real-bilinear fact does not make it
positive and does not identify it with the completed shared insertion
M C J. A two-dimensional indefinite control verifies this distinction. The
source kinetic symbol, form slots, density and barred-field law cannot be
omitted when proposing the actual matter adjoint.

## 5. Direct spinor/form bar transfer: a full Green test

Use the *existing* raw completed base operator from
[compact invariant state](compact-invariant-state-2026-11-29.md), with the
same frozen lower geometry and density jet, not a new action:

    D = sum_(mu=0..3) A^mu partial_mu + C,
    A^mu=qraw(mu), C=-A^0 L.

The scalar slot is14; one-form slots are0..13. Let s_a be the owned raw
Clifford metric weights. Test the entire direct tensor-pairing family

    B_lambda = diag(H/s_0,...,H/s_13,lambda H),
    lambda in R\{0}, H the primary-minus spinor Krein form,
    <u,v> = integral rho(t,x) u^dagger B_lambda v d^4x,
    rho>0, rho C1.

This is a **candidate direct bar-transfer class**, not a source-required bar.
No member is adopted. The test demands D be formally selfadjoint on all
smooth compactly supported E1920 base fields. That is a precise real-bilinear
condition; it is neither positive probability nor the most general possible
antilinear solution-graph law. All fields are retained for this test; no
claim is made for a smaller transported/shared physical domain.

Write sharp_lambda=B_lambda^-1 (coefficient dagger) B_lambda. Integration by
parts, with constant A^mu and B_lambda, gives

    D^formal = -sum A^(mu sharp_lambda) partial_mu
               + C^sharp_lambda
               - sum (partial_mu log rho) A^(mu sharp_lambda).       (1)

The off-diagonal principal block(j,14) gives
(A^j)^sharp_lambda_(j,14)=lambda Id whereas A^j_(j,14)=Id.
Thus principal equality **forces lambda=-1**. At that value the exact probe
checks all blocks of all four principal identities:

    (A^mu)^sharp_-1 = -A^mu.                                        (2)

That principal survivor does not settle the full operator. Its remaining
necessary and sufficient local coefficient condition is

    C^sharp_-1-C = -sum (partial_mu log rho) A^mu.                    (3)

In block(4,0), the coefficient of blade2068=gamma_2 gamma_4 gamma_11 is

    [C^sharp_-1-C]_(4,0;2068) = -1/4,
    [A^mu]_(4,0;2068) = 0 for every base mu=0,1,2,3.                 (4)

Therefore no scalar density in the declared class satisfies(3), even
locally. This is exact rational Clifford arithmetic, not a numerical
near-zero or an assumption about density invariance.

A hand check supplements the certificate. C has only horizontal input
columns0..3, so C_(0,4)=0 and C^sharp_(4,0)=0. The normal index11 (the h02
mixing) has s_11=-2; the corresponding qA_(7,0)=gamma_2/2 contributes
qG_0=gamma_2 gamma_11/4. Hence C_(4,0)=qA_(0,0)-gamma_4 qG_0 has the
+gamma_2 gamma_4 gamma_11/4 coefficient. The principal block can contain
only gamma_4 gamma_mu gamma_0 and lower grades, so cannot supply that blade.
The probe also checks a compatible lower-term control and a nonconstant
scalar-density control, fixing the integration-by-parts sign.

**What failed:** copying the native spinor/form pairing to the entire
completed base field, with only relative scalar normalization and scalar
integration density available, does not provide formal reality of its raw
operator. This is a new full lower-term test; the John connection real form
itself remains admissible.

**What remains:** taking an ambient formal adjoint and then restricting to a
section is not the same as taking the formal adjoint of this base operator.
Missing normal derivative, divergence and flux terms can change the result.
Changing the ambient density and then rederiving C is outside the fixed-C
test. Matrix-valued/cross-slot or moving pairings, a smaller physical domain,
a different dual multiplier or action-derived current correction also remain
open. An equation-level relation D^formal R=Q D can preserve solution sets
without the direct equality tested here.

There is an owned counterweight: [compact invariant state §§Q10–Q12](compact-invariant-state-2026-11-29.md)
constructs a degenerate quotient bar ell=psi^dagger G A_time^-1 with changed
readout on its compact class. It is outside the nondegenerate diagonal class
above; its native normal-vertex obstruction retains its original scope.
No claim that all bars fail is justified.

**Next discriminating input:** compare the ambient Green boundary flux and
normal-jet completion with the specific coefficient(4), on one common
variational/admitted domain. Does the same action supply the missing term
when the section is restricted? This directly distinguishes a reduction
artifact from a genuine incompatibility of the intended matter bar. An
arbitrary norm or endpoint adjustment does not answer it.

## 6. Verification and linkage

[Probe](../../tests/program-focus/native_john_real_form_probe.py):66 exact
checks, including the real-frequency pair, quadratic residual/reality and
wrong-convention controls, all four principal adjoints and the lower density-span witness. [Certificate](../../lab/process/native-john-real-form-certificates.json)
and [evidence](../../lab/process/native-john-real-form.json).

Linkage: the same primary-minus pairing and John history connect printed
connection admission to the current/kernel tests. The reality bridge
**SURVIVES** at its declared scope; K4 physical positivity and action-owned
readout remain **INCOMPLETE**. No K1 record, K3 scale, SOURCE, ledger or pillar
promotion. The connection audit earns no separate credit; the new full lower-term exclusion earns one scientific run. Five Lean lemmas in `Lean/GUFormalization/NativeJohnRealForm.lean` check only the scalar weight/sign contradiction and grade arithmetic; native matrix assembly and the formal-adjoint proof are exact CAS/reviewed mathematics, not Lean-certified.

## Ambient continuation (2026-12-03)

The [ambient Green test](native-ambient-green-2026-12-03.md) restores all14 derivatives before dualization at the owned split reference. The weighted normal divergence cancels, but the same -1/4 torsion witness remains. Thus normal restoration alone does not repair this direct bar. General ambient bars, multiplier equivalence and restricted physical domains remain INCOMPLETE; the original base result is unchanged.
