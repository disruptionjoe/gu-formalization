---
title: Exact moving Dirac readout meets discrete exponential modes
status: exploration
doc_type: structural-result
created: '2026-11-29'
program_target: LB-CLASS
tier: T1
expected_delta: Decide exact fixed-strength moving quotient boundedness and distinguish reversible exchange, discrete growth and continuum decay.
actual_delta: An exact eight-spinor record closes the full native interacting generator. At four declared parameter points its readout-visible eigenvalues have real parts of both signs, excluding a uniformly bounded moving Dirac readout with fixed unitary output dynamics or a uniformly bounded invertible output gauge. At unit coupling the original resonant coefficient witness w(k) excites these modes at both propagation signs. The insertion also sends literally hidden data back into the observed sector, so it is not the owned one-way leak.
class_covered: Completed frozen K95 E1920, actual lower L, fixed spinor-only C4(T45), real fixed coupling epsilon and tangential momentum; held seed F and fixed Dirac output norm. Four parameter points plus qualitative open neighborhoods. No K77 or source physical-state transfer.
premises:
- explorations/conditional-build/dirac-quotient-deformation-2026-11-29.md
- explorations/conditional-build/dirac-quotient-null-plane-2026-11-29.md
- explorations/conditional-build/joint-view-cover-2026-11-29.md
- explorations/conditional-build/bet-cosmology-tensor-envelope-2026-11-29.md
source_bridge:
  status: conditional
  reason: Frozen completed coefficient model, seed quotient and coefficient norm are not a source-selected interacting physical state, current or reality structure.
kill_condition: A readout-visible eigenvalue with negative real part makes the exact fixed-output moving readout unbounded as t tends to positive infinity; a nonzero original-w spectral residue distinguishes its exact resummation from bounded exchange.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: DIRAC-DRESSED-MOVING-READOUT-BOUNDEDNESS
target_claim_verdict: EXCLUDED_AT_DECLARED_PARAMETER_POINTS
canon_verdict_change: none
matrix_or_ledger_effect: Conditional-build evidence only; no source, matrix-cell, ledger or pillar verdict change.
---

# The held interaction has a third regime: exponential exchange

**GU* conditional build.** A finite discarded sector need not produce Rabi
oscillations: that comparator requires a suitable positive, self-adjoint
Hamiltonian. The held indefinite generator instead exposes exponentially
growing and decaying modes. It supplies neither a golden-rule decay law nor a
record mechanism.

| State | Finding |
|---|---|
| ESTABLISHED | Exact eight-spinor record closure; visible complex eigenvalues with real parts of both signs at the stated points; exact moving readout is bounded on each finite interval but unbounded uniformly on t≥0 in the fixed coefficient norm. Original resonant coefficient witness has nonzero residues at unit coupling and both k signs. |
| RULED OUT | Uniformly bounded exact moving readout through this F with fixed Dirac output evolution, or a uniformly bounded output gauge with uniformly bounded inverse, at those points. Pure bounded Rabi resummation of the original coefficient witness at unit coupling. Unchanged literal one-way observed→hidden splitting under this insertion. |
| NOT MODELED / UNDETERMINED | All-strength classification, physical positive norm/current/reality, continuum bath and golden-rule limit, a physically measured rate, records/decoherence, K77 transfer, changing the admitted domain or genuinely different history-dependent output norm. |

```gu-typed-objects
result: fixed-strength moving readout and discrete-spectrum classification
carrier: completed K95 E=(S128)^15 via O8=(S128)^8 to S128 LAYER=ambient BRIDGE=completed-frozen-coefficient-reference CHIRALITY=S-FULL-DIRAC
pairing: auxiliary positive coefficient norm for boundedness; no physical probability ON=full-held-coefficient-carrier
real_structure: complex coefficient matrices; real k and epsilon; no K77 transfer
grading: auxiliary matrix parity only; not physical chirality
action_owner: repository-construction -- completed lower operator and native fixed-form compact insertion
target: moving readout MAP-TYPE=intertwiner
```

## 1. Selection, reuse and outcomes stated before computing

`program_target: LB-CLASS`; `tier: T1`; `expected_delta:` fixed-strength exact
resummation; `actual_delta:` discrete visible exponential modes and a broken
literal one-way split. Basis e29645f99c82306879cdef7db64c67d4fab13f25,
counter184 after the directed LC cosmology slot.

21d7cd55 already excludes stationary frequency dressing: Fw=0 removes D1F
from the resonant compatibility equation. 62309165 closes the nonzero fixed
normal-control family for stationary continuation at two propagation axes.
No stationary seed or frequency fit is attempted. The new premise is exact
finite epsilon and moving readout. The LC comparator shows why a secular
first derivative alone cannot decide exact behavior: it can be a singular
limit of bounded beating.

Predeclared outcomes: visible inverse-time growth excludes uniform boundedness;
a bounded return would still need current/reality and interaction checks.
**Observer/readout premise:** an indefinite global state and moving auxiliary
quotient, with initial F. No claim requires every partial view to be autonomous.
**Property layer:** coefficient readout boundedness, not physical probability,
conserved energy or a shared-record layer.

## 2. Exact native reduction, with lower terms retained

Use horizontal Gram(-1,1,1,1), normal d=(2,2,2,2,6,12,-2,-2,-2,-4),

    M_e(j,k) = -ik N_j + L + e V,   V = -N4 T_hat45,
    T45 = gamma4 gamma5 / 4,  F = 3 Gamma_H zeta_H - 5 nu,
    D_j(k) = -ik gamma0 gamma_j.

The spinor insertion fixes form labels. L is the actual completed lower
operator, not a principal-only surrogate. Define the sufficient record

    O8 z = (zeta0,zeta1,zeta2,zeta3,nu,tau_N,zeta4,zeta5),
    tau_N = sum_(a=4)^13 gamma_a zeta_a / d_a.

A right inverse sets the displayed coordinates and

    zeta6 = gamma6 (tau_N - gamma4 zeta4/2 - gamma5 zeta5/2),

with the other normal slots zero. Exact rational Clifford arithmetic proves
O8 J8=I, O8 N_j=N_j^r O8 (j=1,2), O8 L=L^r O8,
O8 V=V^r O8, and F=F8 O8. Thus every reduced trajectory lifts from initial
state J8 z0 to a full trajectory with the same readout. An eigenvector lift
need not itself be an eigenvector; that stronger assertion is not used.

This is a 1024-coordinate computational record, **not** a chosen physical
quotient or new seed. Its exact zero pattern splits into two 512-coordinate
blocks. Exact F8 entry supports send the two blocks to disjoint output
coordinates, preventing cancellation of a visible residue across blocks.
The auxiliary parity is not an observed/physical grading.

## 3. Exact moving formula and the boundedness question

The unique readout with initial F and fixed D is

    F_e(t) = exp(D t) F exp(-M_e t).

It remains onto at finite t. Since D is skew-Hermitian in the declared
coefficient norm, exp(Dt) is unitary. A visible eigenvalue Re(lambda)<0 of
the native reduced generator therefore gives exponential growth of the
moving readout. Positive-real-part modes give growth of the fixed-readout response F exp(M_e t),
not of the compensating moving readout on those modes.
The minus sign in exp(-M_e t) matters.

A uniformly bounded invertible output change Q(t), with uniformly bounded
inverse, cannot remove this growth. Condition number alone is insufficient:
e^(-ct)I has condition number1. With unrestricted Q(t), any full-row-rank
W(t)=F exp(-M_e t) can be normalized using

    Q(t)=(FF†)^(1/2) (W(t)W(t)†)^(-1/2),   Q(0)=I.

This is a mathematical changed-output survivor, not a selected physical norm.
It explains why the exclusion must name its output premise.

## 4. Fixed-point spectral certificates

The replay uses numerical eigenpairs only as initial guesses. Native entries
are exact sums c_d sqrt(d), d in {1,2,3,6}, c_d in Q(i). Directed 80-digit
intervals enclose the exact native matrix, dyadic center, residual and
Jacobian discrepancy. A conservative IEEE binary64 dot-product bound controls
the approximate inverse defect. For f(x,lambda)=(Ax-lambda x, ell0 x-1),
its bordered Jacobian and inverse approximation Y obey

    eta >= ||I-Y B(center)||_infinity,
    beta >= ||Y f(center)||_infinity,
    q = eta + 2 ||Y||_infinity rho < 1,
    beta + q rho < rho,              rho=10^-12.

Banach contraction then encloses an eigenpair simple within the selected512 block in that ball.
No simplicity in the full1024 or1920 carrier is claimed. Interval
lower bounds certify visible F8 coordinates. The last row of the true bordered
inverse is minus the left eigenrow normalized by ell x=1; the inverse error
bound ||Y|| q/(1-q) certifies nonzero original-w residues where reported.
Finite Lean checks cover the record/descent algebra, support separation and
scalar contraction budget, not the native eigensystem or analytic exponential.

| j, k, epsilon | Re(lambda), one negative and one positive | Minimum visible coordinate lower bound |
|---|---:|---:|
| 1, +1, 1 | ±0.8203800785 | >0.0782 |
| 1, -1, 1 | ±0.8203800785 | >0.0782 |
| 1, +1, 1/100 | ±0.7350136669 | >0.00122 |
| 2, +1, 1 | ±0.8649804895 | >0.0608 |

The eigenvalues also have nonzero imaginary parts; they are not claimed real.
At unit coupling and both signs of k, the original owned w(k), Fw=0,
has certified nonzero spectral residue. At epsilon=1/100, its residue bound
is inconclusive; axis2 has no original-w adapter in this probe. These limitations
do not affect the operator-norm unboundedness certificates. Simplicity,
visibility and strict real-part sign persist in some open (k,epsilon) parameter
neighborhood at each held axis; no quantitative neighborhood or all-epsilon result is claimed.
Rates are dimensionless native coefficient rates, not physical decay constants.

## 5. What resummed, and what did not

At unit coupling the original first-order secular coefficient witness has exact exponential
components. This does not identify every spectral component descended from its
unperturbed resonance, or prove a small-epsilon asymptotic law. In particular,
pre-existing F-invisible growing modes can become visible through interaction.
The larger kernel of F is not identified with the literal kernel of q.
The result decides the requested boundedness alternative without mistaking
spectral exposure for a newly generated instability.

At each fixed tangential k this is a finite matrix. The hidden normal kernel
counts form/spinor components, not a continuum of normal-coordinate momenta.
A continuum claim needs an operator family M(k,eta), normal domain/reference,
bath state and spectral measure. Integrating tangential k may dephase; it does
not by itself give irreversible golden-rule decay.

[Rabi's finite-spin comparator](https://journals.aps.org/pr/abstract/10.1103/PhysRev.51.652)
and [Davies's weak-coupling decay theorem](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0219/PPN235181684_0219.pdf)
(pages147–158) concern additional norm, spectral and limit hypotheses.
[Reservoir mixing conditions](https://arxiv.org/abs/quant-ph/0602184) further
illustrate the missing bridge. They supply no native GU rule here.

## 6. Does it match the owned one-way leak? No, for unchanged literal q

Literal q has six spinor channels; F is only one quotient and factors through
q. For any spinor v set zeta5=v, zeta6=-gamma6 gamma5 v/2 and every other
slot zero. Call this K(v). Then tau_N=0 and qK=0, but exact algebra gives

    F V K(v) = -(3/2) gamma0 v != 0  (v != 0).

Hence q V K!=0: this insertion sends literally hidden data back into observed
data. The earlier one-way triangular evolution does not survive unchanged.
No irreversible physical leak, decoherence or persistent record follows from
this finite invertible evolution. A changed readout/admitted state could alter
the question and remains separately unselected.

## 7. Linkage, limits and next action

Shared objects: actual lower L, T45, native normal Gram, F and literal q.
They jointly settle moving-readout growth and the one-way-split comparison.
Physical norm/current, causal record, CW-to-view map, Einstein scale and
source-selected prediction remain NOT MODELED / UNDETERMINED. No new physical
choice, source verdict, ledger verdict or pillar change.

The next directed test is PH04 native CW-to-ADM constraint-map feasibility.
Revival of bounded dressing requires a native admission/current/norm reason
that changes the tested class; arbitrary output rescaling is not selection.
Do not re-open stationary seeds. Full row-Krylov expansion was slow and
undecisive; the eight-summary exact closure is the reusable shortcut.
