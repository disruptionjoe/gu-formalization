---
title: Kernel-checked fixed-linear Shiab coefficient classification
status: exploration
doc_type: structural-result
created: '2026-11-29'
program_target: LB-CLASS
tier: T1
expected_delta: Replace the premise-only universal algebraic steps of the owned Shiab exclusion with actual matrix proofs.
actual_delta: Lean proves the fixed-linear coefficient class is exactly zero from cubic Hessian symmetry, the principal quadratic identity and chirality parity, constructing all adjoints and matrix-algebra steps. No classification oracle remains; smooth action, real-form and Spin bridges stay separately stated.
class_covered: Finite nonempty full matrix algebras over characteristic-zero fields, including real and complex matrices; fixed linear exterior-skew coefficient families with cubic Hessian symmetry, principal quadratic Helmholtz identity and odd diagonal-involution parity. Application to full-u(H) dimension14 uses separate written bridges.
premises:
- explorations/conditional-build/full-shiab-variational-consistency-2026-11-27.md
- explorations/conditional-build/riemann-realform-transfer-2026-11-27.md
- lab/sources/source-claim-register.yaml#SC-ACT-01
- lab/sources/source-claim-register.yaml#SC-ACT-02
source_bridge:
  status: conditional
  reason: The theorem compiles actual matrix algebra and finite Hessian extraction. Source-to-smooth-action, full primitive variation, real-u(H) complexification and Spin-to-parity identification remain written bridges, not Lean-certified facts or an exhaustive source realization.
kill_condition: Nonzero coefficients satisfying all declared matrix identities contradict the Lean theorem; a failed geometric bridge limits its application rather than falsifying all GU.
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Proof hardening of the owned fixed-linear exclusion only; no source, scientific matrix-cell, ledger or pillar verdict change.
---

# The declared coefficient class contains exactly the zero operator

**Internally reviewed T1; kernel-checked coefficient theorem.** This completes the universal
matrix part of the November27 [written exclusion](full-shiab-variational-consistency-2026-11-27.md).
It does not classify every natural operator called Shiab, prove anomaly safety,
or turn the scoped exclusion into source-wide falsification.

| State | Exact finding |
|---|---|
| ESTABLISHED | Under the three coefficient identities below, all K vanish; conversely the zero family satisfies them. Cubic compatibility is also derived from an explicit finite Hessian. |
| RULED OUT | A nonzero fixed-linear coefficient family satisfying all three identities, on the full matrix carrier. |
| NOT MODELED / UNDETERMINED | Exhaustive source realization; field-dependent operators; restricted translation spaces; changed endpoints; reduced gauge groups; anomalies; physical quotient, spectrum or 4D recovery. |

```gu-typed-objects
result: fixed-linear Shiab coefficient classification with explicit variational and parity premises
carrier: full finite matrix algebra over characteristic-zero field; Fin128 complex application after written u(H) transfer LAYER=ambient BRIDGE=written-realform-and-Spin-transfer CHIRALITY=N/A
pairing: nondegenerate bilinear matrix trace, not Hermitian positivity ON=full-matrix-carrier
real_structure: real and complex theorem instances are separate; native u(H) complexifies to Mat128(C), not identified with Mat128(R)
grading: exterior coefficient labels and chirality conjugation parity; no physical grading
action_owner: repository-construction -- source-shaped fixed-linear first-action architecture, with separately matched endpoints and written smooth bridge
target: pointwise coefficient family MAP-TYPE=intertwiner
```

## Preflight, reuse and outcomes

`program_target: LB-CLASS`; `tier: T1`; `expected_delta:` replace assumed
classification steps with actual algebra; `actual_delta:` the universal matrix
proof and finite Hessian extraction, with unchanged source scope.
Source custody: SC-ACT-01, draft2021 p44 eq(9.4), and SC-ACT-02,
p45 eq(9.8), with normalization/transfer audited in the November27 report.
Basis b9bdf8152eef00bd07bb995a1cbd22a112149009. Joe directed this bounded
formalization at research counter178. No source or scientific verdict is reopened.
The old `FullShiabConsistency.lean` remains a valid conditional certificate;
its supplied classification premises are now discharged in the new concrete
matrix theorem, not silently deleted from the old file.

OWNED: November27 coefficient conventions, full-u(H) adapter and variational
exclusion. ESTABLISHED HERE: kernel-checked matrix argument and finite Hessian
extraction. LITERATURE/DEPENDENCY: mathlib trace nondegeneracy, matrix center and
finite bilinear adjoints. SPECULATION: applying this to every possible GU family
member. No novelty or publication claim is made.

Observer readout premise: not applicable; this is ambient off-shell algebra,
with no observer autonomy, positive norm or literal readout assumed.
Predetermined outcomes: a nonzero matrix counterexample would invalidate the
proposed theorem; a successful coefficient proof hardens only that class;
a missing smooth/Spin bridge remains explicit. The strongest alternative was
formalizing the general sl(N) quasicentroid classification; parity supplies a
shorter direct route. Twenty quick internal mathematical lenses included
category theory (which equivariance arrow is actually supplied) and number
theory (characteristic0 and nonzero matrix size). These are heuristics, not votes.

## 1. Precise theorem

Let k be a characteristic-zero field, M=Mat_N(k), N finite and nonzero.
Let P=diag(p_a), with p_a²=1. Let K_i^{jk}:M→M be k-linear.
The external labels may be Fin14; N may be128. Write [X,Y]=XY−YX.
The hypotheses of `variational_classification` are:

    C: tr(X K_i^{jk}([Y,Z])) = tr(Y K_j^{ki}([Z,X])),
    Q: tr(X K_i^{jk}(Y))     = −tr(Y K_k^{ji}(X)),
    P: P K_i^{jk}(X) P       = −K_i^{jk}(PXP).

They hold for every external triple and every full matrix input. Then K=0.
`admissible_iff_zero` proves the converse too: the solution class is {0},
and the nonzero solution class is empty. No scalar-classification assertion
or vanishing conclusion is supplied as a hypothesis.

For external skew K_i^{kj}=−K_i^{jk}, define the finite response derivative
pairing (twice the usual half-sum normalization):

    H(T,b,c)=Σ_i,j,k tr(c_i K_i^{jk}([b_j,T_k]+[T_j,b_k])).

`cubic_of_hessian` proves H(T,b,c)=H(T,c,b) implies C, by inserting
T=δ_k Z, b=δ_j Y, c=δ_i X. The common factor2 cancels. This includes repeated
labels: independent arguments can share a support index. The top theorem
`hessian_variational_classification` therefore takes actual finite Hessian
symmetry, Q and parity, not C as an unexplained oracle. It does not claim to
formalize functional differentiation or integration over a smooth manifold.

## 2. Why the proof is shorter

For any function D:M→M, assume [D(X),Y]=[X,D(Y)], odd P-conjugation and
tr(D(X))=0. No linearity of D is needed.

1. The self-bracket identity at P makes D(P) commute with P. Odd parity
   then forces D(P)=0.
2. Bracket compatibility with P makes every D(X) parity-even. Consequently
   D kills parity-even inputs, including every diagonal matrix unit E_aa.
3. Compatibility with E_aa makes D(X) diagonal. Compatibility with E_ab
   makes all its diagonal entries equal. Thus D(X) is scalar.
4. Its zero trace and N≠0 give D(X)=0.

For K, Lean constructs its adjoint for tr(XY), then removes that adjoint's
trace. C converts three cyclic centered adjoints into the bracket-compatible
D above. This kills K on traceless inputs. Q then makes every remaining
output central; linearity and odd parity eliminate that last central-input
remainder. The center is handled explicitly, rather than being discarded
by starting with traceless variations only.

## 3. Independent hypothesis controls

Take external labels0,1,2, ε the alternating3-tensor, M=Mat2(Q),
P=diag(1,−1), A=E12, and K_i^{jk}=ε_ijk L. These are countercontrols,
not alternate GU constructions or added physical choices.

| Removed condition | L(X) | Conditions retained |
|---|---|---|
| P | X | C and Q |
| Q | tr(X) A | C and P |
| C | AX+XA | Q and P |

All three are nonzero and externally skew. Exact symbolic arithmetic with
arbitrary2×2 matrices verifies the retained identities and rejects the omitted
one. In the last case X=I,Y=E11,Z=E21 gives the cubic sides −2 and0.
The complete reproducible SymPy control source is embedded in
`lab/process/shiab-classification-formalization.json`, key
`reproduction.python_control_source`. These are symbolic controls, not Lean
proofs of their universal lifting; the main theorem is kernel checked.

## 4. What still connects the theorem to geometry

The November27 report owns the following written bridges; none is newly
promoted to Lean or source-selected truth by this run:

- Pairing-normalized coefficients of S:Λ²⊗u(H)→Λ¹³⊗u(H), with all
  primitive translations and separately matched cubic and quadratic endpoints.
- The smooth first variation gives the finite Hessian symmetry. Formal
  integration by parts gives Q as a necessary principal identity; coefficient,
  connection and density derivatives only change lower-order terms.
- Full real u(H) complexifies to Mat128(C), with bilinear trace after
  polarization. The real theorem instance Mat128(R) is a different carrier.
- Fixed full Spin equivariance extends to connected complex Spin. A lift
  of −Id acts by chirality on the full Dirac module; normalizing its scalar
  gives P. Exterior degree2 is even and degree13 odd, yielding condition P.
  P need not be a native real translation or a real Spin element.

K77 and K95 remain distinct. A varying Shiab with extra tensors transformed
alongside it is not the fixed equivariant map assumed here. Restricted
variations, a different group, altered coefficients/endpoints and on-shell
matching require their own tests. The result does not address anomalies:
those require chiral representations, spacetime structure and a quantum measure.

The user's 2→12 alternative is particularly different: ordinary real Hodge
star already supplies nonzero14D Yang–Mills action ∫tr(F∧*F); its Euler
expression d_A*F has degree13. This theorem does not exclude that construction.
Thus neither “all real variational Shiabs vanish” nor “bosons require physical
fermions to have14D dynamics” follows.

## 5. Linkage, budget and continuation

Shared objects: the held Shiab, full translation carrier and trace pairing
jointly constrain cubic and quadratic first-action matching (ESTABLISHED
at coefficient level). No reference measure, displacement elimination,
section contraction, CW/arrow law or physical quotient is installed.
Their relevance to matter, observation, Einstein scale and anomalies is
NOT MODELED / UNDETERMINED here. No new conflict with an accepted survivor:
field-dependent/changed-endpoint survivors were always outside the class.

Choice-family delta0; no physical choice or prediction claimed. Existing
10/4/net6/0 bookkeeping is unchanged and is not an independence lower bound.
Source/ledger/pillar/canon verdicts and ordinary cadence are unchanged. One
scientific run is credited for replacing assumed universal algebra by actual
proofs; prior exclusions are reused, not counted as new physical shrinkage.

Exact next proof input: formal source-shaped exterior-coefficient/real-form/
Spin adapters that imply the three hypotheses for a specified source operator.
Do not rerun the same class exclusion or continue W2 as a source-faithful action.
For physical progress, only a live member escaping a named premise warrants
new testing under the existing program ranking.

## Verification

Final compilation, axiom audit, review disposition and process gates are recorded
in [the evidence](../../lab/process/shiab-classification-formalization.json) and
[the review](../../lab/process/hostile-reviews/2026-11-29-shiab-classification-review.md).
The new files import no repository hypothesis module: matrix primitives are
proved directly against pinned mathlib. No new axiom or proof placeholder.
