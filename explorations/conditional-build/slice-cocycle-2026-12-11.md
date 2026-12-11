---
title: The temporal slice-density mismatch is an exact local cocycle
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS
tier: T3
expected_delta: Classify the density cocycle and its action cost in a fixed multiplier class
actual_delta: ESTABLISHED trivial cocycle for positive smooth local densities; unchanged native branch still fails after determinant compensation
class_covered: Fixed-base temporal congruence on the nondegenerate Lorentz metric fibre; positive smooth local density multipliers, no physical adoption
premises:
- lab/process/slice-cocycle-preregistration.json
- explorations/conditional-build/temporal-dilation-quotient-2026-12-03.md
source_bridge:
  status: conditional
  reason: Fixed-base geometric measure and own-wedge coefficient branch; no physical quotient or SOURCE identification
kill_condition: None; no global positivity, gauge or GU exclusion
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
---

# An exact density mismatch with a nonzero action cost

program_target: LB-CLASS

tier: T3

expected_delta: identify the cocycle, its class, its correction and the loop test.

actual_delta: ESTABLISHED coboundary in the declared smooth local multiplier class; physical gauge status UNDETERMINED.

> **GU-COMPARATOR-ROUTING.** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing method](../../lab/methods/source-native-comparator-routing.md). The musical “comma” is vocabulary only. No musical structure, replacement measure, boundary law or state is adopted.

```gu-typed-objects
result: native fixed-base temporal density character and slice-transition cocycle
carrier: nondegenerate Lorentz metric fibre, K95 own-wedge witness geometry LAYER=ambient BRIDGE=native-metric-bundle CHIRALITY=N/A
pairing: positive integration density of indefinite geometry ON=metric_fibre_not_physical_probability
real_structure: real metrics; primary-minus real native connection for reused branch test
grading: density and Clifford grades, not particle or physical mode counts
action_owner: repository-construction -- native own-wedge parent; not printed endpoint or completed fermion action
target: relative density under temporal congruence MAP-TYPE=conditional-construction
```

## Fixed class and reused owners

Basis `bcc272465`; [criteria and forecast](../../lab/process/slice-cocycle-preregistration.json) published in `2f67f8656` before the computation. This is Joe's second bounded T3 comparator run, not another boundary-program wave. [Temporal-dilation quotient](temporal-dilation-quotient-2026-12-03.md), §§Q1–Q3, already owns the action, two FP densities, the non-scalar Gram mismatch and the leading determinant-weight residual. No prior result is regraded.

The declared correction class is **all positive smooth local functions f(y)** on the nondegenerate fixed-signature fibre, multiplying the native density. “Local” means a function of the metric at the same fibre point; no trajectory integral or fitted input dependence. The distinct restriction to **orbit-basic functions**, f(Phi_t y)=f(y), is a control, not a post-result replacement of the class.

[Exact probe](../../tests/program-focus/slice_cocycle_probe.py) and [certificate](../../lab/process/slice-cocycle-certificates.json) supply50 checks: FP factors, transition composition, correction and wrong-sign controls, exact weighted Euler identity, hash-authenticated prior full14 residual and independent coefficient-sum replay. This is a new classification of existing formulas, not a new quotient or an independent rerun of the whole boundary calculation.

## 1. The explicit cocycle

Let Phi_t(y)=D_t^T y D_t with D_t=diag(e^t,1,1,1), at **fixed base coordinates**. The owner gives det(Phi_t y)=e^(2t)det y and native density

```
nu = c_n |det y|^(-n/2) dy.
Phi_t^* nu = c(t,y) nu,       c(t,y)=e^t.
```

Indeed the congruence Jacobian on Sym_n is e^((n+1)t), while the determinant weight contributes e^(-nt). The positive multiplicative action cocycle satisfies

```
c(t+s,y)=c(t,Phi_s y)c(s,y).
```

Its additive version is b(t,y)=log c=t. This is an action-groupoid cocycle, not automatically curvature or a physical anomaly.

In the owned Schur chart y00<0,

```
y = [[-r^2, r w^T], [r w, S-w w^T]], r>0, S positive definite,
D=det S,   det y=-r^2 D,
nu=2c_n D^(-n/2) dr dw dS.
```

r transforms by e^t; w,S stay fixed. Write rho=2c_n D^(-n/2). For lapse slice r²=a0 and determinant slice r²D=d0, FP contraction with Z=r∂r gives

```
mu_lapse = rho sqrt(a0),
mu_det   = rho sqrt(d0/D),
mu_det/mu_lapse = sqrt(d0/(a0 D)) = exp(s(D)),
s(D)=1/2 log(d0/(a0 D)).
```

Thus the known mismatch is evaluation of the same character on the **orbit-dependent transition parameter**. It is not an unexplained numerical disagreement.

## 2. Coboundary classification

The owner already supplies a global coordinate

```
tau(y)=1/2 log(|det y|/d0),    tau(Phi_t y)=tau(y)+t.
```

Consequently b(t,y)=tau(Phi_t y)−tau(y) is exact. For a multiplier f, the transformed character is

```
c_f(t,y)=f(Phi_t y)c(t,y)/f(y).
```

Taking f=|det y|^(-1/2) gives c_f=1. **ESTABLISHED: the cocycle is trivial in the declared positive smooth local class**, globally on the nondegenerate fixed-signature fibre. The multiplier diverges toward det y=0; the degenerate locus is outside this class. No extension there is asserted.

All solutions are

```
f(y)=|det y|^(-1/2) F(sigma(y)),
```

where sigma is the determinant-slice representative and F is any positive smooth function on that quotient. To see completeness, invariance requires Z log f=−1; integrate along the already-owned global tau coordinate. The quotient factor remains functional freedom. This does not select a probability measure or fix its normalization/integrability.

For the basic-only control, f(Phi_t y)=f(y), so c_f=e^t: cancellation is **RULED OUT in that restricted correction class**. Equivalently, the nonzero character is nontrivial with only invariant coefficient functions. This contrast explains why the answer must name its coefficient class. It is not a claim of nontriviality in the broader declared class.

## 3. The old invariant vertical density is exactly this correction

In t=log r coordinates,

```
f nu = 2c_n D^(-(n+1)/2) dt dw dS.
```

The two compensated FP slice densities both equal 2c_n D^(-(n+1)/2). This is precisely the previously tested **pure-vertical determinant compensation**, not a new alternative. No measure is adopted.

Changing a density only as a bookkeeping trivialization is distinct from multiplying the action by it. If the compensation is used as the variational measure, the owned first-order Euler identity is

```
E_f(T)=E(T)+(1/2) sigma_P(d log f) T.
```

On the owned native stationary branch T_w=h T1+O(h²), dlog f is minus the oriented trace covector. The existing full14 certificate gives sigma_P(dlog f)T1=-99 gamma_a gamma13 for a=0,…,3 and -102 gamma_a gamma13 for a=4,…,12, with zero a=13 block. These are coefficients **before multiplying by h/2**. Thus unchanged branch reuse after this specific correction remains **RULED OUT in that declared class at leading order**. The new probe authenticates the old certificate/producer/dependency hashes and checks each coefficient independently from the T1 sums.

No conclusion that every possible F fails follows from this one compensation. No weighted branch is constructed. Nor does equal slice density repair the owner's non-scalar six-row Gram discrepancy, derive a reduced action, or prove first-classness. The **full natural lift** also transforms base time with Jacobian e^(-t), which cancels this fixed-base character; that is a different transformation and was already separated in the owner.

## 4. Does this meet MG3's loop test?

For any three local slices r_a(z),r_b(z),r_c(z), z=(w,S), define positive density transport C_ab(z)=r_b(z)/r_a(z). Then

```
C_ab C_bc=C_ac,       C_ab C_bc C_ca=1.
```

This supplies a concrete transport and an **open-path slice mismatch**, but every such closed slice loop has trivial product. The temporal group is R and the owned determinant section is global. This particular mismatch is therefore not evidence of nontrivial holonomy or curvature. No transport around loops in the quotient's other directions has been supplied by this density calculation.

MG3's broad hypothesis about native local-to-global obstructions remains **UNDETERMINED**. Its specific revival question now has an exact answer at density scope: there is a removable cocycle, not a nontrivial closed-loop comma. The musical “temperament” language may describe the compensating weight and its variational cost, but no choice-budget charge is incurred because no correction is adopted. Green defects and positivity failures are not reclassified as commas.

## Outcome and closeout

| Object | Outcome |
|---|---|
| Character and two-slice transition ratio | ESTABLISHED: e^t and sqrt(d0/(a0 detS)) |
| Cohomology in positive smooth local multipliers | ESTABLISHED: trivial, with determinant coboundary and arbitrary basic factor |
| Cancellation by basic-only multiplier | RULED OUT in that restricted class |
| Unchanged native stationary branch under the pure determinant correction | RULED OUT in the previously tested class; exact leading residual retained |
| Nontrivial closed slice-loop holonomy | RULED OUT for this explicitly defined density transport |
| Physical gauge quotient, state, positive current and MG3 general claim | UNDETERMINED; required reduced action/domain and boundary-compatible generators remain unprovided by this test |

Plain-English closeout: the slice disagreement can be removed by a local change of density, and the old invariant vertical density is exactly that change. But using it in the action changes the equations at leading order, so the calculation does not rescue the old stationary branch or establish gauge symmetry. The “comma” is a removable mismatch of density conventions, not a nontrivial loop obstruction. The single most informative next test is whether an action-derived reduced measure exists on a differentiable boundary-compatible phase space; it remains a separate construction obligation, not another slice-ratio test.

Forecast ESTABLISHED, Brier0.02. Regular334→335/LB206→207; existing LC cadence continues. No SOURCE claim, scientific ledger verdict, grade, packet cap, priority, physical-choice or broad hypothesis promotion. MG1/MG5 remain gated and MG2's tested controls remain unchanged.
