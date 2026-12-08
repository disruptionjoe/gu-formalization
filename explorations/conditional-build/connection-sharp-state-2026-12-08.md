---
title: Connection sharp cannot serve as the positive observable star on the full Clifford algebra
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS
tier: T1
expected_delta: Test the literal connection-sharp observable-star candidate before boundary descent.
actual_delta: Normalized positive state excluded on the declared full and full even K95 coefficient algebras; physical observable algebra and boundary realization remain UNDETERMINED.
class_covered: Unital complex K95 Clifford coefficient algebra with primary-minus sharp, and its full even subalgebra.
premises:
- lab/process/work-packets/connection-sharp-state-2026-12-08.md
- explorations/conditional-build/native-john-real-form-2026-12-03.md
source_bridge:
  status: conditional
  reason: Connection sharp is owned; identifying it with the physical observable star is the candidate being tested, not a SOURCE assertion.
kill_condition: A negative nonzero scalar star-square excludes a normalized positive state only for an algebra containing that witness.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# A definite failure of the literal adjoint transfer

program_target: LB-CLASS
tier: T1
expected_delta: Test literal connection-sharp observable-star transfer.
actual_delta: Normalized positive state excluded for the declared full/even coefficient algebras; common physical realization remains UNDETERMINED.

**RULED OUT in the declared candidate class:** no normalized positive state exists on the full held K95 Clifford coefficient algebra, or its full even subalgebra, when the primary-minus connection sharp is used as the observable star. **UNDETERMINED:** the physical observable algebra, physical adjoint and common history/boundary realization. No SOURCE verdict or connection-reality result changes.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). An algebra of connection coefficients is not automatically an algebra of physical observables. This test explicitly tries that transfer and limits its conclusion accordingly.

## Preregistration and typed scope

Basis `88bc5465535ef71e2b0458e5e9e9e9c8585b5004`; [criteria and candidate](../../lab/process/work-packets/connection-sharp-state-2026-12-08.md) committed `8319ae8db` before computation. C spends one candidate wave of its three-wave cap. The prior dispatch outcome and forecast remain historical UNDETERMINED; this is a new, explicitly declared candidate attempt, not a rescoring of the missing common representation. No physical rule is adopted.

```gu-typed-objects
result: normalized positive-state obstruction for literal connection-sharp transfer
carrier: unital complex Clifford coefficient algebra Cl_C(9,5), separately its full even algebra LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: candidate positive functional omega with omega(1)=1 and omega(a sharp a)>=0 ON=declared_coefficient_algebra
real_structure: primary-minus anti-linear anti-involution gamma_a sharp=-gamma_a
grading: Clifford parity, not physical particle or BRST grading
action_owner: repository-construction -- owned connection coefficient reality, not a physical observable action or selected state
target: literal connection sharp to observable star transfer MAP-TYPE=not-a-map
```

`observer_readout_premise`: no F/M/J task map is promoted to a physical detector. `property_layer`: candidate observable algebra, not unrestricted local-energy density. `source_relevance`: a failed reconstruction shortcut, not a SOURCE claim. `reuse`: native [John real form](native-john-real-form-2026-12-03.md) §§1–2 and its normalized Clifford engine; [interface specification](../../docs/packet-c-common-representation.md). `strongest alternative`: build a derived observable subalgebra or physical adjoint; absent the actual map, an arbitrary matrix trace would answer another question. The sign test is cheaper and more decisive than a numerical cone search.

## 1. Exact witnesses

The normalized frame has

    gamma_a gamma_b + gamma_b gamma_a = 2 D_a delta_ab,
    D=(-1,1,1,1,1,1,1,1,1,1,-1,-1,-1,-1).

For a blade of degree r, the owned primary-minus convention is

    (c gamma_I)^sharp = conjugate(c) (-1)^[r(r+1)/2] gamma_I.

Take a=gamma4. Then a²=1 and a^sharp=−a, so

    a^sharp a = -1.                                      (1)

A normalized complex-linear positive functional would satisfy

    0 <= omega(a^sharp a) = omega(-1) = -1,

a contradiction. No spectral, measure or limiting argument is required.

Even parity alone does not remove the obstruction. Take b=gamma4 gamma10. Anticommutation and D4=+1,D10=−1 give b²=−D4 D10=+1; degree two is sharp-skew. Hence

    b^sharp b = -1.                                      (2)

Thus the *full even algebra*, or any unital sharp-closed subalgebra actually containing b, also has no normalized positive state. This does not identify b as a gauge-invariant or physical observable.

Positive rescaling of this same orthogonal frame changes only the scalar magnitude. In the raw-weight control s4=2,s10=−2, the two star-squares are −2 and −4. They cannot become non-negative by normalization alone.

## 2. What a quotient can and cannot change

In any nonzero unital star-homomorphic quotient or representation retaining (1) or (2), the image x still obeys x^star x=−1. A normalized positive state on that image gives the same contradiction. Setting the witness to zero would force1=0. Therefore a unital star-preserving quotient of this algebra is not a repair.

A physical state-space quotient is **not automatically** this kind of algebra quotient. A derived observable subalgebra that omits the witnesses, compression that changes multiplication, a different physical adjoint, or an independent-bar realization remains outside the exclusion. Even the scalar subalgebra has a positive state. Nothing here selects among these alternatives or proves a minimal extra datum.

H6 regularity cannot change this algebra identity in a representation that retains it. Constant coefficient operators should not be confused with constant, nonintegrable preparation fields: no claim that a nonzero constant field lies in global H6 is used. No H6 evolution or common boundary map is established.

## 3. Exact controls and dependence on star

[Probe](../../tests/program-focus/connection_sharp_state_probe.py), [certificate](../../lab/process/connection-sharp-state-certificates.json): 13 checks, including native Engine multiplication versus independent ordered-word reduction for all16384 blade squares, the two witnesses, all196 generator-pair sharp identities, and scaled-frame controls.

For the scalar-coefficient functional tau, unequal blade masks have zero cross term because their product has nonzero XOR mask. Its sharp Gram matrix is diagonal:8192 positive and8192 negative entries on the full algebra;4096 of each on the even algebra. The diagonal census corroborates the two witnesses but is unnecessary for the no-state proof, which excludes **every** normalized positive functional, not merely tau.

Positive control: retain the exact same Clifford product but use the computational dagger gamma_a^dagger=D_a gamma_a in the normalized frame. Each blade then has dagger-square1; unequal masks have zero scalar cross term. Therefore, for a=sum c_I gamma_I,

    tau(a^dagger a)=sum |c_I|²,  tau(1)=1.

This is a positive algebraic control. It is not a physical-star selection and proves neither the Green identity nor native interaction invariance, current descent or boundary compatibility. The two stars differ on positive-square generators. The obstruction is not caused by Clifford multiplication alone.

**Different from the principal-energy obstruction:** gamma4 here has positive Clifford square. Earlier negative normalized principal squares concern evolution matrices N_a and local conserved energy. These are distinct questions. This result is not another assertion that all positivity defects are confined to tilt/trace directions.

## 4. Lean and independent verification

[Lean module](../../Lean/GUFormalization/ConnectionSharpState.lean) proves a generic conditional result: a normalized real-linear functional nonnegative on all star-squares is incompatible with x^star x=−c1, c>0. It also proves the skew-plus-positive-square implication and its unit specialization. A normalized complex-positive functional supplies the real-linear one by taking real parts.

The module compiles with `lake env lean -j1 Lean/GUFormalization/ConnectionSharpState.lean`. Printed axioms are only propext, Classical.choice and Quot.sound; there is no sorry. Lean does **not** construct the GU Clifford algebra or verify the native star owner. Those inputs are covered by the exact probe, cited owners and independent reviews. No fully formalized GU physical-state theorem is claimed.

Two read-only specialists and a hostile reviewer accepted the conditional algebra and scope. One independently reproduced both witnesses in a2×2 indefinite-adjoint model. Review emphasized explicit off-diagonal trace orthogonality, operator-versus-field distinction and separation from the earlier principal-energy result. [Review record](../../lab/process/hostile-reviews/connection-sharp-state-2026-12-08.md).

## 5. Packet C disposition

| Test | Result |
|---|---|
| Normalized positive state on full Clifford algebra with connection sharp | RULED OUT in this candidate |
| Remove odd Clifford elements only | RULED OUT for the full even algebra; witness (2) remains |
| Unital star-preserving quotient retaining relations | RULED OUT as repair of this candidate |
| Same product with computational dagger | ESTABLISHED positive algebraic control; not adopted |
| Physical observable subalgebra and adjoint | UNDETERMINED |
| State-to-history and same-action boundary trace | UNDETERMINED; candidate stops before those tests |
| Physical current, branch containment and interaction-stable positive space | UNDETERMINED; not inferred from control |

Forecast for the new candidate E.01/R.94/U.05 resolves R, Brier .0062. This was an anticipated algebraic sign test, not evidence that forecasting is calibrated or that GU's probability changed. One named candidate attempt; historical total of related positivity attempts is unknown. Original C dispatch score remains unchanged. Scientific302→303, LB182→183; next regular slot LC, bet counts unchanged. C has used one of3 waves; the failed candidate stops, and no replacement algebra/star is adopted or silently queued. B stays closed3/3. SOURCE verdicts, ledger/pillar grades, action class and choice budget unchanged.

## Plain-English closeout

The native connection reality rule cannot be copied unchanged into a positive observable algebra containing all Clifford coefficients. A single exact identity already contradicts a normalized positive state, and keeping only even coefficients does not fix it. That closes a concrete shortcut rather than repeating that C lacks a map. It does not say GU has no physical state space: gamma matrices and connection coefficients need not themselves be physical observables. The next informative question is which smaller algebra the actual physical readouts and interactions preserve, with a derived adjoint; its membership must be established before another state-existence search. Boundary compatibility remains a separate obligation once such a candidate exists.

Validation closeout: exact probe and Lean pass; program-focus, conditional-evidence, frontmatter and changed-public-path checks pass. Global typed audit retains four inherited defects and routing five inherited unclassified entries, with no new scoped defect. Forecast validation encounters the same six pre-existing unregistered requirements; all other records including this candidate validate and score correctly. The inherited generated forecast view remains stale; it is not regenerated through invalid historical entries in this scientific run. No repository-wide green claim.
