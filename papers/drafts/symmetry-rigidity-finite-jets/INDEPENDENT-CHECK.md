---
title: Independent finite-certificate recomputation
status: process
doc_type: verification-note
created: '2026-12-11'
tier: T3
claim_effect: none
basis_commit: 94f1d55cea7a4b962b6907d248f2fc1901cd803e
---

# Result: independent finite checks agree

**ESTABLISHED:** the finite outputs listed below agree under an independently written implementation. This is verification of existing results, not a new scientific result or a paper-status promotion. **UNDETERMINED by this check:** analytic CK existence, orbit saturation, complete coefficient naturality, spin geometry and physical applicability. Those retain their written-proof and review custody.

The [standard-library checker](independent_check.py) uses `fractions.Fraction` and its own rational row reduction, matrix products and determinant elimination. It imports no repository probe, SymPy, NumPy or original native basis. The existing certificates are loaded only as final comparison oracles. Shared mathematical premises and the same interpreter remain common dependencies; this is implementation independence, not independent evidence for GU.

## Fixed check scope

Before computation, the bounded verification scope was fixed to the normal fixed-space dimensions and trace line, trace-conormal dual norm, invariant-polynomial Jacobian, degree0–32 counts and manuscript custody. Success requires exact agreement and fresh replay; any mismatch must be reported rather than repaired in the old owners. No forecast or scientific counter credit applies to this process replication.

| Item | Independent path | Exact result |
|---|---|---|
| SO(3)-fixed covectors | Ten ordinary eta-self-adjoint matrix basis vectors; commutators with three rotation generators; rational rank | Dimension2 |
| Connected Lorentz-fixed covectors | All six generators; rational rank9 and direct trace-annihilation checks | Dimension1, exactly trace |
| Trace conormal | Build vertical Gram `tr(AB)-tr(A)tr(B)/2`; solve against `-tr(A)/8` | Dual `I/8`, squared norm `-1/16` |
| Independence of p2,p3,p4 | Differentiate on diagonal `(x,y,z,-x-y-z)` at `(1,2,3)`; rational determinant | 24,192; degree6 scaling checked |
| Weighted monomial counts | Generating-product recurrence plus independent bounded triple enumeration | All33 degree counts and cumulative counts match; cumulative32=351 |
| Fault detection | Corrupt fixed dimension, determinant and dual norm separately | All three rejected |
| Draft custody | Hash TeX and build script against unchanged premise ledger | Match |

139 finite assertions pass on production and fresh replay. The [certificate](independent-check.json) pins the two owner certificates, manuscript and premise ledger by SHA-256. This does **not** claim replay of all306 and488 original checks or their Lean cores. The local analytic Dirac example is not identified with GU's source operator. No positive physical state, current or boundary law follows.

## Reproduce and failure behavior

From repository root:

```sh
python3 papers/drafts/symmetry-rigidity-finite-jets/independent_check.py --verify
```

Without `--verify`, the script writes its own certificate. Verification fails on any changed input hash, changed result or disagreement. It does not update scientific owners or the premise ledger. A hash failure calls for inspection; it is not evidence that a theorem failed. The PDF was not rebuilt or visually inspected in this run, and its old rendering receipt is not reported as fresh validation.

## Selection and readiness

The authorized bank track and publication-bound independent-recomputation request motivate this work. At this basis, the ordinary counter is344, the D2 exterior followup is exhausted, D3 lacks its common realization, and all discovery bets are at their recorded caps. None was reopened. A possible stationary-Hessian comparison was dropped **before computation** because the [actual Euler owner](../../../explorations/conditional-build/source-action-dynamics-and-continuation-2026-11-25.md) explicitly distinguishes it from the restricted constant-density gradient (the invariant trace divergence is -4). Its Jacobian must not be relabeled an action Hessian.

Planning lenses: representation theory, reproducibility, proof boundary, editorial custody and adversarial scope. They selected independent finite verification over another original-probe replay or an unrelated PDF rebuild; the lenses are planning aids only.

The draft now has a small independently reproducible verification entry point. Its lifecycle remains **working draft**, exactly as in the [review](review.md). The next manuscript action remains author review of the contribution framing and a separate staging decision; no public posting or submission is authorized or performed. No new scientific correction was found in the tested finite scope. No claim is made that this completes all publication checks.

This process run changes no scientific counter, forecast outcome, packet/bet cap, priority, SOURCE status, ledger grade or physical choice. The complete analytic argument and the common GU physical realization remain separate from this finite verification.
