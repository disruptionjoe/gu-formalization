---
title: Full-time mean output-nulling in the fixed consistent-trace bank
status: exploration
doc_type: structural-result
created: '2026-12-10'
program_target: LB-CLASS descriptor-to-state requirements
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide whether the same finite preparation bank cancels the complete growing quartic mean source rather than only its first two derivatives.
actual_delta: "RULED OUT full-time growing-source nullness in the unchanged 16-real-parameter bank: first incompatible derivative 4, matrix rank 9 versus augmented 10. Bounded response, larger preparations and physical stability remain UNDETERMINED."
class_covered: Frozen K95 printed kappa12 constant coefficient descriptor; formal fixed-time epsilon hierarchy through order 4; unchanged 16 real source-generated consistent-trace parameters; all 12 growing temporal mean blocks. No all-preparation or physical-stability result.
premises:
- lab/process/mean-output-null-preregistration.json
- explorations/conditional-build/mean-trace-map-2026-12-10.md
- explorations/conditional-build/consistent-trace-2026-12-09.md
source_bridge:
  status: conditional
  reason: Printed coefficient equation and finite trace bank do not supply an action-owned nonlinear realization or physical state, current and boundary law.
kill_condition: An exact derivative separator excludes full-time source nullness only in the unchanged bank; a failed embedding or closure identity invalidates its certificate.
---

# Does early cancellation survive the complete coefficient dynamics?

program_target: LB-CLASS

tier: T2

expected_delta: exact all-time output-nulling decision in the bank already tested.

actual_delta: RULED OUT full-time growing-source nullness in the unchanged 16-real-parameter bank: first incompatible derivative 4, matrix rank 9 versus augmented 10. Bounded response, larger preparations and physical stability remain UNDETERMINED.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Basis `c340b1f838d3f0e5dde797cfb779f6864277b917`; preregistration `2f747760f` published before computation. Regular 322; LC remains next at 323. Forecast E/R/U=.20/.65/.15 concerns full-time source nullness in this bank only.

```gu-typed-objects
result: unchanged-bank full-time growing mean-source nullness
carrier: K95 printed E229376 at signed p/m labels and mean; finite reachable real coefficient subspace LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: exact coefficient output maps only; no physical energy or positive norm ON=coefficient_histories
real_structure: opposite Fourier coefficients conjugate, positive-label coefficients split into real and imaginary coordinates
grading: epsilon order, source time derivative and temporal spectral block; not particle grading
action_owner: source-print -- frozen low-Phi printed equation, not own-wedge Euler or completed fermion operator
target: consistent cubic trace to growing quartic mean source MAP-TYPE=homomorphism
```

## 1. Same system, same bank, stronger question

The [preceding result](mean-trace-map-2026-12-10.md) derived the complete finite-time affine map and found exact cancellation of F(0) and Fprime(0):60 equations, rank 4, 16 real bank coordinates. Its witness was not claimed to cancel later derivatives. We retain exactly that bank: Pi_k times U_k, f_k, T f_k, S_k f_k, with real/imaginary quadratures at k=p,m and opposite-label conjugates. No seed, operator, phase or norm changes after computation.

The [geometry-versus-physics routing](../../GEOMETER-VS-PHYSICS-OBJECTS.md), especially T09–T17, continues to control the inference. These are formal fixed-time coefficient equations. Identifying their solutions with derivatives of actual nonlinear histories needs a sufficiently epsilon-differentiable common-domain realization. The printed equation is not the action Euler equation; no common action/state/boundary construction or SOURCE transfer is supplied here.

## 2. Exact derivative chain

Reuse the predecessor's demodulated cubic dynamics

    v_kprime=G_k v_k+b_k,
    G_k=-D0,k A_k-i omega_k I,
    b_k=-D0,k f_k,
    e3,k=exp(i omega_k t)(h_alg,k+v_k).

Let C map the positive-label v components, with their conjugates, into all twelve growing mean blocks. Write the source as

    F(t)=q0+q1 t+C v(t),
    q0=mathcalG[R40+sum B(U_-k,h_alg,k)],
    q1=mathcalG R31.

Then

    F(0)=q0+C eta,
    Fprime(0)=q1+C(G eta+b),
    F^(j)(0)=C G^(j-1)(G eta+b),   j>=2.                (1)

The script checks the first two derivative systems against the preceding certificate before advancing. Each propagated bank vector satisfies the complete native finite descriptor equation. Every coefficient of every growing block is retained, rather than selecting a favorable output.

At derivative j, stack M_j c+q_j=0. A dual vector w with w^T M_j=0 but w^T q_j nonzero proves incompatibility in this bank. Since the finite constant-coefficient source is analytic in time, a nonzero unavoidable derivative excludes identically zero source on any interval containing0. It does not prove a positive exponential amplitude: a nonzero forcing can still produce a bounded or non-exponential particular solution with an appropriate independent mean trace.

## 3. Full-time acceptance needs observation closure

Introduce the homogeneous augmented state z=(v,1,t), so zprime=A_aug z and F=C_aug z. The initial state is affine in the same 16 parameters. The exact reachable span is generated by the17 initial columns and their successive images.

**A corrected implementation check matters here.** The first probe incorrectly treated closure of this reachable span, together with feasible early derivatives, as sufficient for all-time cancellation. The independent reviewer and lead identified the flaw before acceptance or forecast scoring. Reachable closure can mix different bank columns and therefore does not close the derivatives of a selected combination.

Exact regression: K has ones at(1,2),(2,3), C=(1,0,0), and z=e3. Starting with all three coordinate directions, the reachable span is already closed, while Cz=CKz=0 and CK²z=1. The weak acceptance test would incorrectly pass this example. The corrected probe requires closure of the **full observation row space**, not just reachable closure or stabilization of the compressed 16-column cancellation matrix.

At reachable closure, choose independent actual state columns R and their known successors. Compute the reduced generator A_r, initial affine map Z and output C_r, and verify exactly

    R A_r = A_aug R,
    R Z = all 17 initial columns,
    C_r = C_aug R.                                      (2)

The first identity is checked against actual native successor vectors, without constructing a dense ambient matrix. The current output rows are cross-checked against the unreduced computation.

Now form O_j=stack(C_r,C_r A_r,...,C_r A_r^j). If rank O_j=rank O_(j-1), its row space is A_r-invariant. Consequently a state satisfying O_j Z(c)=0 has F(t)=0 for every finite t in this constant descriptor. This is the acceptance certificate. Otherwise the derivative constraints continue, stopping at an exact incompatibility or at the preregistered derivative 24 cap.

## 4. Results

**RULED OUT in the declared bank:** no one of its consistent traces makes every growing quartic mean source identically zero. The first incompatible derivative is4.

| Highest derivative imposed | Coordinate equations | Matrix rank | Augmented rank | Outcome |
|---|---:|---:|---:|---|
| 0 | 30 | 2 | 2 | ESTABLISHED feasible |
| 1 | 60 | 4 | 4 | ESTABLISHED feasible; predecessor reproduced |
| 2 | 90 | 6 | 6 | ESTABLISHED feasible |
| 3 | 120 | 8 | 8 | ESTABLISHED feasible |
| 4 | 150 | 9 | 10 | RULED OUT simultaneous cancellation |

The [certificate](../../lab/process/mean-output-null-certificates.json) contains the full matrices, an exact feasible trace through derivative 3, and a dual separator satisfying w^T M4=0, w^T q4≠0. Thus for any bank trace canceling derivatives 0–3, at least one growing-source fourth derivative must be nonzero. The certificate is exact over the real algebraic coefficients; no tolerance or numerical rank is used.

The reachable real augmented-state dimension is 42, with closure at derivative 3. Its observation rank is 8 then and 10 at derivative 4: this directly demonstrates why reachable closure alone would have returned a false positive. The repaired implementation was not a change to the bank, outcome criteria or hypothesis. The earlier provisional result was never accepted, published or scored. The counterexample and correction are preserved in the probe and certificate.

This is a restricted diagnostic, not a matrix-cell or SOURCE kill. The large witness coefficients from early feasibility give no naturalness or small-error guarantee. No derivative beyond the first exact incompatibility was computed: the declared stopping rule applies.

## 5. What this can and cannot settle

The question is source nullness, not boundedness of every history. Even if F(t)=0, the growing mean response is exp(lambda_a t)xi_a; its free mean trace must separately be specified. Free cubic mean modes remain, as do other Fourier outputs, higher epsilon orders and nonlinear remainder control. A source-null witness would be conditional coefficient preparation, not a derived physical law. A failed witness or bank would exclude neither the full consistent-trace space nor other mechanisms for bounded response.

No SOURCE verdict, ledger grade, packet cap, priority, physical datum or choice-budget change is made.

## 6. Next discriminating test

After the due LC slot, reuse the exact 42-state realization to distinguish **nonzero source** from **unavoidable unbounded response**. Determine whether its forcing admits a bounded mean particular solution together with a compatible mean trace, with criteria and the same bank fixed first. A forced output need not force exponential growth; conversely, persistent polynomial or resonant forcing may leave an obstruction even after homogeneous exponential cancellation. Do not enlarge the bank merely to undo this result. The unresolved physical preparation law remains separate.

## Verification and accounting

936 exact assertions pass on generation and replay; [internal T2 review](../../lab/process/hostile-reviews/mean-output-null-2026-12-10.md) accepts at scope. These include repeated projector checks, not 936 independent scientific findings. Forecast RULED OUT, Brier 0.185, registered attempt 1 for this diagnostic. Regular322->323; LB197->198; all bets22/24 unchanged; LC next323. No ledger, pillar, SOURCE, priority or choice change. No physical preparation is adopted.

Native gates: focus, conditional delta, kill target, frontmatter, routing, path hygiene, roadmap links, new-note links and whitespace pass. The typed-carrier audit reports the same four inherited defects, with no new defect. Protected science, old forecasts/reuse, packet/bet budgets and the exact13-file footprint were checked against the basis.
