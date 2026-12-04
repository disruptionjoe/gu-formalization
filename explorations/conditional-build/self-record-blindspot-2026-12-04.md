---
title: Self-record representation does not force a blind kernel
status: exploration
doc_type: structural-audit
created: '2026-12-04'
program_target: LB-CLASS
tier: T1
expected_delta: Test the representation-only self-blind-spot claim against a complete
  self-coded record and separate universal valuation closure.
actual_delta: 'RULED OUT the representation-only universal blind-kernel claim: a complete
  injective record can contain a code for its own map. OVST excludes universal valuation
  enumeration, not injective state records.'
class_covered: GU-independent set maps with fixed decoded self-code; finite two-state
  and rational linear controls. No universal valuation enumeration or bounded observer
  capacity assumed.
premises:
- papers/published/observer-value-selection-theorem/observer-value-selection-theorem-2026-07-11.md
- explorations/conditional-build/joint-record-transfer-2026-11-29.md
- lab/process/recursion-tests.json
source_bridge:
  status: conditional
  reason: Abstract record maps, not a source-GU observer or physical measurement instrument.
kill_condition: An injective state record with a correct stored representation of
  its own map refutes the claim under representation-only hypotheses.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Scientific count/evidence only; no scientific cell, SOURCE
  or ledger change.
---

# Self-code is not universal self-valuation

program_target: LB-CLASS
tier: T1
expected_delta: Decide whether a stored self-map representation forces a nontrivial record kernel.
actual_delta: RULED OUT under the stated representation-only hypotheses; no irreducible kernel follows.

GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY. GU-independent record mathematics; no SOURCE claim. [Routing](../../lab/methods/source-native-comparator-routing.md).

```gu-typed-objects
result: self-coded complete record counterexample
carrier: abstract sets and rational vector spaces LAYER=toy BRIDGE=none-required-GU-independent CHIRALITY=N/A
pairing: none required ON=abstract_state_space
real_structure: rational linear control or sets
grading: state completeness versus valuation universality
action_owner: repository-construction -- fixed countermodel, arbitrary state dynamics
target: record with left inverse MAP-TYPE=homomorphism
```

## Fixed question and criteria

Preregistered at0754f0fd0 before this calculation. The claimed implication is: storing a representation of one's own record map forces a nontrivial, irreducible self-record kernel. Define **complete state record** as an injective map with a recovery map; define **consistent self-code** as a stored symbol whose decoder is the actual record map. These definitions do not require the observer to enumerate every valuation of itself, prove its own consistency, or physically measure itself. Stronger notions require explicit additional hypotheses. The user asks for both finite and general settings; one finite countermodel refutes the universal representation-only implication in either class containing it.

## Exact countermodel and proof

Let S={0,1}, C={c}, V=S×C. Define q(s)=(s,c), and decode(c)=q. The first projection recovers s; the second supplies a code for the very map q that produced the record. Thus q is injective and its self-code is correct for both states. Defining a fixed symbol first and then its decoding table is finite and non-circular. A second, explicitly typed countermodel takes the whole observer state as S×C, q'=id on S×C, and decode'(c)=id. The metadata cell remains fixed. The code need not encode all other maps, future theories or arbitrary self-valuations.

More generally the construction works for every set S. Every task f:S→W factors as f∘π1 after q. Every evolution A:S→S descends through q via (s,c)↦(A(s),c), so the fresh-information criterion supplies no obstruction. This is a countermodel to a logical necessity, not a proposed physical observer.

Linear control: E=Q² and R(x)=(x,0) in Q²×Q, with the fixed zero symbol decoding to this declared R. Its kernel is zero, projection recovers x, and for arbitrary 2×2 A the extension B=R A π satisfies BR=RA. A varying code for an arbitrary family of maps is not assumed. The alleged universal theorem needs such extra expressive/capacity assumptions before they can be tested.

## What OVST does prove, and the missing bridge

The published [OVST](../../papers/published/observer-value-selection-theorem/observer-value-selection-theorem-2026-07-11.md) considers T:A×A→B and a fixed-point-free α:B→B. For any row a, d(x)=α(T(x,x)) cannot equal T(a,x), since equality at x=a gives a fixed point. Hence no such T enumerates every B-valued valuation of A. **ESTABLISHED standard diagonal exclusion**, unchanged by this result.

An omitted valuation is an element outside an evaluation map's image. A record kernel is a collision inside a state-to-record map's domain. Neither determines the other without a map connecting these types. For example, all16 Boolean two-state evaluation tables fail diagonal enumeration while the two-state record q above is injective. No contradiction occurs.

The legitimate combined implication is only conditional: if an independently justified argument supplies x≠y with Rx=Ry and task(x)≠task(y), task cannot factor through R. For linear maps z=x−y lies in kerR but not ker(task). This is precisely the existing fresh-information criterion. OVST alone does not supply that pair. Even a task-specific blind spot is not irreducible under unrestricted record refinement: replacing R by (R,task) makes that task readable. Example R=(1,0), task=(0,1) has witness z=(0,1), and the refined record is the identity. Capacity, allowed refinements or instrument restrictions would be new assumptions.

| Requested claim | Three-state result |
|---|---|
| Correct self-code forces nontrivial state-record kernel | RULED OUT by the fixed finite countermodel |
| Complete enumeration of all valuations with fixed-point-free negation | RULED OUT by the standard OVST/Lawvere diagonal theorem |
| A task separating record-identified states needs fresh information | ESTABLISHED, reused quotient-factorization criterion |
| Self-reference forces an irreducible blind spot in physical observers | UNDETERMINED without a physical observer/access/capacity model; not inferred from the countermodel |
| New positive self-blind-spot theorem for Drafting Factory | Not established; no candidate submission |

## Prior-art comparison and novelty boundary

| Source | Known statement / relevance | New here |
|---|---|---|
| F.W. Lawvere (1969), “Diagonal Arguments and Cartesian Closed Categories,” LNM92,134–145; [author's reprint](https://www.tac.mta.ca/tac/reprints/articles/15/tr15abs.html), [original text](https://www.its.caltech.edu/~matilde/LawvereDiagonalArgCartesianClosedCats.pdf) | Weak point-surjectivity entails fixed-point property; fixed-point-free negation precludes universal enumeration. | No new diagonal theorem. |
| N.S. Yanofsky (2003), *Bulletin of Symbolic Logic*9(3),362–386, [arXiv math/0305282](https://arxiv.org/abs/math/0305282) | Unified account of diagonal nonrepresentability and fixed points. | No general self-knowledge theorem extracted. |
| Published OVST and joint-record-transfer b9a0e526 | Respectively valuation exclusion and task factorization through a record. | The proposed bridge is rejected by a typed countermodel; no novelty claim for the elementary mathematics. |

Search scope: these primary diagonal sources, published OVST and the owned record theorem were compared. This is not an exhaustive survey of epistemic logic, computability or physical self-measurement no-go theorems. No publishable novelty is asserted. Confidence is exact in the stated formal class, not a probability about all physical observers.

## Verification, power and disposition

11 exact Python checks: two-state self-code/recovery, all16 Boolean diagonal tables, all16 binary record/task factorization pairs, rational left inverse/kernel, arbitrary symbolic 2×2 evolution, and removable task-blindspot witness. [Lean certificate](../../Lean/GUFormalization/RecursiveRecords.lean) proves abstract recovery/injectivity/self-code, task/dynamics factorization, zero linear kernel, the standard diagonal exclusion, collision obstruction and task refinement. It does not formalize physical self-measurement or assert universal valuation closure. Reproduce with `python3 tests/program-focus/recursion_tests_probe.py selfrecord --verify`; Lean4 v4.32.0-rc1 and the locked Mathlib dependency.

The finite control can decisively falsify a universal representation-only implication. It cannot decide a claim strengthened with computable universal semantics, finite capacity, restricted instruments or epistemic certainty. Those hypotheses would require a separately declared attempt. GU signature, large kappa, stationary branch and boundary regulator play no role here.

Two specialist and one hostile internal review accepted the scoped result; Lean compiled without sorry and all11 exact checks passed. Their disposition is recorded in the existing [review note](../../lab/process/hostile-reviews/recursion-tests-2026-12-04.md). Forecast E/R/U=.65/.20/.15; actualR, Brier1.085, attempt1 for this named requirement. No positive theorem is sent to Drafting Factory. No SOURCE, ledger, pillar, physical rule, choice-budget or priority change.
