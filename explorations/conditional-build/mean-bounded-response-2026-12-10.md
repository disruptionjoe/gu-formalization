---
title: Bounded mean response in the unchanged consistent-trace bank
status: exploration
doc_type: structural-result
created: '2026-12-10'
program_target: LB-CLASS descriptor-to-state requirements
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Distinguish failure of source cancellation from unavoidable unbounded mean coefficient response.
actual_delta: "RULED OUT bounded quartic growing-block mean response in the unchanged16-parameter bank, even with arbitrary free mean trace: an exact bank-independent secular slope survives exponential cancellation. Actual nonlinear fate remains UNDETERMINED."
class_covered: Frozen K95 printed kappa12 formal fixed-time epsilon hierarchy through order4; unchanged16 real cubic trace parameters and arbitrary independent growing mean trace; exact42-state realization and coefficient boundedness for t>=0. No all-preparation or physical-stability verdict.
premises:
- lab/process/mean-bounded-response-preregistration.json
- explorations/conditional-build/mean-output-null-2026-12-10.md
- explorations/conditional-build/mean-trace-map-2026-12-10.md
source_bridge:
  status: conditional
  reason: The printed formal coefficient hierarchy does not supply a common nonlinear action, physical state, boundary law or uniform epsilon remainder.
kill_condition: An exact unavoidable secular output excludes bounded response only in this unchanged preparation bank; a failed spectral or output identity invalidates the diagnostic.
---

# Can a nonzero source nevertheless have a bounded mean response?

program_target: LB-CLASS

tier: T2

expected_delta: exact bounded-response feasibility after source-nullness failed.

actual_delta: RULED OUT in the fixed bank; free mean trace can cancel exponentials but not the bank-independent linear response.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Basis `ec64fcf5c14ee83462fa048d80d7e3427c046887`; preregistration `89cc8233f` published before computation. Regular324 follows accepted LC323 `4d2c8d022`. [Geometry versus physics](../../GEOMETER-VS-PHYSICS-OBJECTS.md), especially T09–T17, bounds the inference.

```gu-typed-objects
result: bounded growing-block quartic mean response in the frozen consistent-trace bank
carrier: K95 printed E229376 signed p/m and mean coefficients, represented by exact42-dimensional real augmented state LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: fixed auxiliary finite-coordinate boundedness, not physical energy ON=coefficient_histories
real_structure: conjugate opposite Fourier labels and real positive-label coordinates
grading: formal fixed-time epsilon order and temporal spectral block; not particle grading
action_owner: source-print -- frozen low-Phi printed equation, not own-wedge Euler or completed fermion operator
target: cubic preparation to quartic mean response MAP-TYPE=homomorphism
```

## 1. Frozen objects and a genuinely different question

The [previous test](mean-output-null-2026-12-10.md) excluded identically zero growing mean source in this bank at derivative4. A nonzero source alone does not exclude a bounded forced response. Here the free mean trace is allowed independently, exactly as preregistered.

Reuse its exact reduced realization

    z'=A z, z(0)=Z(1,c), c in R^16, F(t)=C exp(At) Z(1,c).

A is42 by42 rational, Z is42 by17 rational, and C is30 by42 over Q(sqrt(3)). These are the same matrices whose ambient embedding was certified in [mean-output-null](../../lab/process/mean-output-null-certificates.json). No dense native recomputation, altered bank, output selection or stable-subspace choice is made. The30 nonzero output coordinates belong to a=-12 and a=-1 blocks; the predecessor retains all growing mean blocks, including zero coordinates.

For each block the owned quartic response equation is

    y_a'=lambda_a y_a+(lambda_a/12)F_a(t),
    lambda_a=6/sqrt(-a)>0, y_a(0)=xi_a.               (1)

All xi_a are allowed. Boundedness uses a fixed auxiliary coordinate norm; in this finite realization equivalent coordinate norms give the same bounded/unbounded distinction. Nothing here supplies an energy or physical detector.

## 2. Exact spectrum: secular forcing, not an unstable source eigenvalue

The characteristic polynomial is

    x^8 (x²+9)(x²+36)^2(x²+144)^2(x²+324)^2
        (x²+576)(x²+729)
        (4x^4+2592x²+6561)
        (25x^4+6360x²+30276)
        (25x^4+16485x²+30276)^2 / 62500.

Let q be the monic product of its distinct nonzero factors. The probe verifies

    A² q(A)=0, A q(A)!=0, gcd(q,q')=1.

Every nonzero root of q is purely imaginary: each quadratic has that property; each quartic is a quadratic in x² with positive coefficients and positive discriminant, hence two strictly negative real x² roots. Squarefreeness removes nonzero Jordan secular terms. The only unbounded source evolution is a size-two zero Jordan block, not an eigenvalue with positive real part.

Since q is even, the zero spectral projector and nilpotent part are

    P0=q(A)/q(0), N=A P0,
    P0²=P0, [P0,A]=0, N²=0.

The exact ranks are rank P0=8 and rank N=1. Thus

    F(t)=C P0 z0+t C N z0+C exp(At)(I-P0)z0,         (2)

where the final term is a bounded finite oscillatory sum. This decomposition is exact for the formal coefficient system, with no sampled-time inference.

## 3. An unavoidable slope unaffected by any bank parameter

Compute L=C N Z. Every one of its16 parameter columns is exactly zero, whereas its affine column is nonzero in every stored output coordinate:

| Block and coordinate masks (form, Clifford) | Source slope s |
|---|---|
| a=-12, (2^k,2^k), k=1,...,13 | -3610240 sqrt(3)/403 |
| a=-12, (2^k,2^k+1), k=1,...,13 | 1805120/403 |
| a=-1, (16,32) and (16,33) | -196512072/4619 |
| a=-1, (32,16) and (32,17) | 196512072/4619 |

Consequently source-slope cancellation has matrix rank0 and augmented rank1. A particularly small dual separator is the unit row selecting output index1 (zero-based): it annihilates all16 bank columns and returns1805120/403 on the affine column. The [certificate](../../lab/process/mean-bounded-response-certificates.json) stores all30 rows, masks, bank labels and the exact projector polynomial.

The obstruction is therefore stronger than merely finding a badly chosen trace: the entire unchanged bank has the same nonzero secular slope. It remains a bank-scoped result; this computation does not establish that every consistent cubic trace has that slope.

## 4. Why a free mean trace cannot fix it

For source b+s t, a particular solution of (1) is

    y_part(t)=-s t/12-b/12-s/(12 lambda).

Each oscillatory source component has a bounded particular solution because lambda>0 is not an eigenvalue of A. The probe certifies this nonresonance, and an inverse polynomial for A-lambda I, for lambda=sqrt(3) and lambda=6.

Equivalently, let

    K_a=(lambda_a/12) C_a(A-lambda_a I)^(-1).

Then the complete response is

    y_a(t)=K_a exp(At)z0+exp(lambda_a t)[xi_a-K_a z0]. (3)

A free choice xi_a=K_a z0 cancels the homogeneous exponential. That choice is permitted for the feasibility test, not adopted as a physical preparation rule. Its remaining secular slope is always -s_a/12. Any other xi_a leaves an exponential as well; no constant homogeneous amplitude can cancel a linear term for all t>=0. Thus no bank parameter c or independent xi yields bounded response in all growing mean outputs. For example, output index1 has response slope -451280/1209 regardless of c.

A scalar exact control makes the distinction explicit: y'=y+t/12, y(0)=-1/12 has solution -(t+1)/12. The exponential is canceled and the response is still unbounded.

## 5. Outcomes and limits

| Question | Status |
|---|---|
| Does the reduced source generator itself have positive-real-part spectrum? | RULED OUT in this exact42-state source realization; its nonzero roots are imaginary. This says nothing about the separate mean response or full carrier. |
| Does this bank alter the secular source slope? | RULED OUT; all16 slope columns vanish exactly. |
| Can arbitrary mean trace yield bounded quartic response in this bank? | RULED OUT; the nonzero linear response survives exponential cancellation. |
| Can a larger native consistent-trace class alter the slope? | UNDETERMINED; not tested or enlarged here. |
| Does actual nonlinear evolution remain unbounded? | UNDETERMINED; a uniform remainder/common-domain realization is missing. |
| Is the source zero Jordan direction physical, gauge or observable? | UNDETERMINED; coefficient maps are not calibrated detectors or derived physical observables. |

In particular, an unbounded epsilon4 coefficient on the half-line does not prove an actual small-epsilon solution is unbounded. A perturbation expansion may cease to be uniform. The finding removes one proposed bounded-coefficient preparation route, not all admitted domains, invariant pockets or GU. The earlier source-null result and its corrected observation-closure warning remain intact.

## 6. Single most informative next test

Without adding an arbitrary seed, ask whether the same secular functional C N annihilates the **full owned consistent-trace tangent space**, or only the source-generated16-parameter bank. Derive that test from the native descriptor/projector, preregister its class and resource bound, and return an exact factorization or a native trace counterexample. This could turn the present bank result into a class-level statement, or identify the precise preparation freedom the bank omitted. Do not call an enlarged, tuned witness a physical rule.

## Verification and accounting

The [probe](../../tests/program-focus/mean_bounded_response_probe.py) checks40 exact identities, including the characteristic polynomial, annihilator, imaginary-spectrum conditions, spectral projector, affine slope, dual separator and response/resolvent identities. It reads the frozen owner certificate and records its hash. Continuous-time boundedness follows from the reviewed finite-dimensional spectral argument, not finite sampling. Internal T2 review and replay passed before acceptance. No SOURCE, grade, priority or physical-choice change is made.

Acceptance: 40 exact assertions pass on generation and replay; [internal T2 review](../../lab/process/hostile-reviews/mean-bounded-response-2026-12-10.md) accepts at scope. Forecast RULED OUT, Brier 0.375, registered attempt1 for this question. Regular324->325; LB198->199; bets unchanged. No source, ledger, grade, priority, packet-cap or choice-budget change.

Native focus, delta, kill-target, frontmatter, routing, path-hygiene, roadmap-link and whitespace checks pass. The typed-carrier audit retains the same four inherited defects, with no new defect. Protected science, prior forecasts/reuse, packet budgets, LC accounting, local links and the exact19-file session footprint were checked against the frozen basis.
