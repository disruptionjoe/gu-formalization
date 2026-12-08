---
title: Full harmonic evolution on the exact John phase family
status: exploration
doc_type: structural-result
created: '2026-12-07'
program_target: LB-CLASS
tier: T2
expected_delta: Test the preregistered full finite-time transfer statement without truncation or physical
  adoption.
actual_delta: ESTABLISHED an exact infinite-harmonic evolution and common generator domain on the existing
  single-phase class; unrestricted ambient well-posedness remains UNDETERMINED.
class_covered: K95 frozen printed nonlinear John connection prescribed into the full completed fermion
  coefficient operator; single-phase Bloch/Wiener class.
premises:
- lab/process/work-packets/john-transfer-2026-12-07.md
- explorations/conditional-build/john-nonlinear-family-2026-12-03.md
- explorations/conditional-build/john-finite-coupling-2026-12-05.md
source_bridge:
  status: conditional
  reason: Repository constructions; no common coupled source action, physical adjoint/state, boundary
    or calibrated detector.
kill_condition: No physical route killed; a failed bound is UNDETERMINED. Only the declared computational
  statement is tested.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Full harmonic evolution on the exact John phase family

program_target: LB-CLASS
tier: T2
expected_delta: Full finite-time transfer on the declared class.
actual_delta: ESTABLISHED an exact infinite-harmonic evolution and common generator domain on the existing single-phase class; unrestricted ambient well-posedness remains UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md). SOURCE adjudication separate. No physical state, norm, boundary law or action is adopted.

## Scope fixed before execution

Preregistered at `66e0b55cb`, basis `abda395ac`. Three John stages, interleaved with due LC after this stage. The exact nonlinear8D connection family already exists; rebuilding its cubic or periodic-family proof would duplicate owned work. Reuse its analytic family and all lower fermion terms. This is a prescribed connection/fermion construction, not a common nonlinear backreacted solution.

```gu-typed-objects
result: john-transfer-domain
carrier: complex E1920-valued single-phase Bloch profiles, Wiener Fourier space LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: computational projector norm, no physical pairing ON=coefficient_profiles
real_structure: owned primary-minus real connection; complex fermion coefficients, no physical adjoint
grading: harmonic index and amplitude order
action_owner: repository-construction -- frozen printed connection plus completed fermion equation
target: exact infinite-harmonic evolution MAP-TYPE=intertwiner
```

`observer_readout_premise`: no physical detector or autonomous F quotient. `property_layer`: restricted ambient coefficient histories. The class is declared for analysis, not selected as the physical state space.

## 1. The earlier nonlinear owner removes a false prerequisite

The seed and phase exactly match [John nonlinear family](john-nonlinear-family-2026-12-03.md): f=(1,1,0,0,6,0,...), seed theta6 gamma7−theta7 gamma6. Let c_e(theta) be its real analytic2pi-periodic profile, whose leading first Fourier coefficient is epsilon T/2. The old amplitude r is epsilon/2. Its radial frequency is

    omega(epsilon)=1+(2276/235)epsilon²+O(epsilon³).

The coefficient is reused, not rediscovered. The same-metric frozen equation is solved exactly by c_e(omega f.x), including arbitrarily many harmonics. The old fixed-frequency cubic obstruction remains valid; simply extending constant-frequency coefficients would fail. Radial rescaling changes both temporal and spatial phase components. No new background or clock is chosen.

## 2. Exact full phase equation

Use the old transverse momentum k4=−6,k10=5 in normalized normal coordinates. Write

    psi(t,x)=exp(i k.x) u(t,theta),
    theta=omega(epsilon)(t+p_sp.x).

Let A be the full old zero-harmonic generator, including L, and define on its actual raw Clifford realization

    P=N1+6 sqrt(|s4|) N4,   C=I+P.

The exact sparse computation establishes

    P²=37I,   C^−1=(P−I)/36,
    B_n=A−i n P  (at omega=1).

The last identity is checked on both owned first harmonics; its all-n extension follows from the owned linear principal symbol, not extrapolation from two samples. Direct substitution gives the full equation

    u_t = −omega C u_theta + A u + V_e(theta)u.       (1)

V_e is the owned linear Clifford insertion of c_e; no interaction channel or lower term is removed. This equation is not a finite-harmonic approximation and need not preserve the old F quotient.

## 3. Common Banach space and domain

Define Pi±=(I±P/sqrt37)/2 and

    |w|_* = |Pi+ w|_1 + |Pi− w|_1,
    X = l1(Z; E1920),  ||u||_X=sum_n |u_n|_*.

This is a computational norm. Pi± are complementary algebraic projections by the exact square identity; they are not physical-state projections. The transport group multiplies Pi± u_n by exp(−i n omega(1±sqrt37)t), hence is isometric for real omega. Its generator domain is

    D={u: sum_n (1+|n|)|u_n|_* < infinity}.

Since omega stays near1 and both speeds are nonzero, the same D works for every sufficiently small amplitude. A is bounded on X and D. Analytic V_e has absolutely summable Fourier coefficients and summable first moments; convolution is bounded on X and D. The Dyson/Picard expansion of the bounded perturbation of this group converges uniformly on compact time intervals. It supplies a unique mild evolution for every X datum and a classical evolution for D data. No appeal to a finite Galerkin cutoff is made.

The predecessor gives joint real analyticity in amplitude and fixed-period phase. Compactness of the phase circle supplies a common complex strip for a sufficiently small amplitude interval. Since c_0=0, Cauchy estimates give a uniform bound C|epsilon| exp(−sigma|n|) on its Fourier coefficients. Consequently ||V_e||_W tends to0 and its first moment is finite. The existence of C,sigma and an amplitude radius is qualitative; no numerical values are asserted.

## 4. What this does and does not resolve

**ESTABLISHED:** a full harmonic evolution domain on this exact phase class. At omega1 its spatial principal square is37n²−72n+11; only n=1 is negative among integer n. Large harmonics do not recreate arbitrarily fast principal growth along this particular line. This does not bound the other ambient frequency directions or remove the finite lower growth.

**UNDETERMINED:** unrestricted14D well-posedness, global spatial L2, physical admissibility, physical positivity/current, and an explicit numerical analytic-profile radius. The periodic plane/Bloch class is not global spatial L2. It is an exact restricted coefficient class, not a derived state-selection law.

Verification: [shared exact probe](../../tests/program-focus/john_transfer_probe.py), [certificate](../../lab/process/john-transfer-certificates.json); sparse native identities plus the written Banach-space proof. [Internal specialist review](../../lab/process/hostile-reviews/john-transfer-2026-12-07.md) checks the proof, not independent runtime execution. Lean's earlier finite operator lemmas are reused context; the infinite-dimensional argument is not formalized in Lean.

Forecast .65/.10/.25 resolves ESTABLISHED (Brier .195), named domain attempt1; historical full-transfer total unknown. Counter286→287, LB170→171. Due LC follows before stage2. No SOURCE, ledger, pillar, priority or choice-budget change.
