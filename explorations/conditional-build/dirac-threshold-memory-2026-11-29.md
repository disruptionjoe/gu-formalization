---
title: Weak coupling exposes an already unstable discarded fermion cluster
status: exploration
doc_type: structural-result
created: '2026-11-29'
program_target: LB-CLASS
tier: T1
expected_delta: Separate interaction-created instability from exposure of pre-existing hidden growth; compute native memory and detectability, with CW admission only through an owned bridge.
actual_delta: The O8 record already has F-invisible growing and decaying clusters at zero coupling. For both k signs every nonzero coupling with absolute value at most 1e-9 exposes these clusters; visibility has zero onset threshold. The whole O8 record is observable at epsilon=0.01 and1. Exact elimination gives initial-data forcing and a nonzero memory kernel. CW admission and identity with bosonic wedge runaway remain a named bridge gap.
class_covered: Frozen K95 completed fermion O8 record, actual lower L, fixed spinor-only C4(T45), tangential axis1 k=+/-1, unrestricted coefficients and held F. Uniform small real coupling interval, not all strengths or a physical state domain.
premises:
- explorations/conditional-build/dirac-dressed-quotient-2026-11-29.md
- explorations/conditional-build/cw-state-lifting-2026-11-28.md
- explorations/conditional-build/cubic-global-check-2026-11-28.md
- explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md
- explorations/conditional-build/wedge-coupled-sector-2026-11-28.md
source_bridge:
  status: conditional
  reason: Completed frozen fermion coefficients and auxiliary readout are not a source-selected physical state/current; bosonic CW and own-wedge operators have different carriers and domains.
kill_condition: Certified unstable zero-coupling clusters with nonzero weak receiver exclude a positive small-coupling visibility threshold for unrestricted held-F data; no physical or source verdict follows.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: DIRAC-POSITIVE-WEAK-COUPLING-VISIBILITY-THRESHOLD
target_claim_verdict: EXCLUDED_IN_DECLARED_CLASS
canon_verdict_change: none
matrix_or_ledger_effect: Conditional evidence only; no source, cell, ledger, pillar or choice-budget change.
---

# The interaction exposes growth; it need not create it

**GU* conditional build.** The new coupling is not the origin of all the
growth seen in c39f7baa. The held completed fermion reference already has an
unstable discarded cluster at epsilon=0. The interaction makes that cluster
visible to F at arbitrarily small nonzero strength. This does not prove that
every instability at larger strength has this origin.

| State | Finding |
|---|---|
| ESTABLISHED | At k=+1 and -1, growing and decaying four-dimensional invariant subspaces exist throughout abs(epsilon)<=1e-9, near real parts +0.73493 and -0.73493. At zero they are F-invisible; at every nonzero strength in this interval F is injective on each tested subspace. |
| RULED OUT | A positive weak-coupling threshold below which this unrestricted held readout is free of exponential growth; stable full-state estimation from F at epsilon=0. |
| ESTABLISHED | Exact finite-dimensional memory equation; K_e(0)=-(9/200)e^2 I, while the first time derivative of its linear-in-e part is nonzero. A local negative contact value alone is not a decay law. |
| ESTABLISHED | The complete 1024-coordinate O8 record is observable at epsilon=0.01 and1, for both k signs; unstable states can have stable estimation error with a chosen mathematical observer. |
| NOT MODELED / UNDETERMINED | Full E1920 detectability at nonzero coupling, an all-strength phase diagram, a physical norm/rate, continuum irreversible decay, CW-admitted fermion data, or identity with the bosonic imaginary-connection runaway. |

```gu-typed-objects
result: weak-coupling visibility and finite memory of completed fermion coefficients
carrier: E=(S128)^15 through O8=(S128)^8 to S128 LAYER=ambient BRIDGE=completed-frozen-coefficient-reference CHIRALITY=S-FULL-DIRAC
pairing: auxiliary coefficient infinity norms; no physical probability ON=full-held-coefficient-carrier
real_structure: complex Fourier coefficients, real epsilon and k, K95 only
grading: auxiliary two-block matrix parity; not physical chirality or bosonic coefficient-conjugation parity
action_owner: repository-construction -- actual completed fermion lower operator and fixed-form compact insertion
target: held Dirac coefficient readout MAP-TYPE=intertwiner
```

## 1. Preflight and reuse

`program_target: LB-CLASS`; `tier: T1`; `expected_delta:` baseline versus
interaction-induced growth, memory and CW bridge; `actual_delta:` zero visibility
threshold, native memory coefficients and named transfer gap.
Basis f2a15bf39826628f619f12b8213b47a264bd684a; counter186. This is one combined
bounded run, advancing187; the next ordinary slot is LC. No new stationary seed.

Predeclared outcomes: if M0 is unstable but F-invisible and the insertion
exposes it, classify exposure. If M0 has no such instability, test creation.
Only an owned CW transfer licenses restricted-state calculations; otherwise
record the missing tuple. A finite memory term is not evidence of irreversible
records. Reuse c39f7baa's exact O8 closure and its epsilon=.01/unit certificates.
The new interval near zero is deliberately conservative, not a physical scale.

**Observer/readout premise:** a held F on an indefinite global coefficient
state; no demand that every partial view evolve autonomously or retain all modes.
**Property layer:** coefficient visibility and estimation, not probability,
positive physical energy, shared records or global finality.

## 2. Actual operator and zero-coupling visibility threshold

Keep the native lower term and conventions from the owner:

    M_e^full = M0^full + e V^full,   M0^full = L - ik N1,
    V^full = -N4 T_hat45,
    T45 = gamma4 gamma5/4,
    F = 3 Gamma_H zeta_H - 5 nu,   D = -ik gamma0 gamma1,
    F_full M0^full = D F_full.

O8 and its right inverse are exactly those of c39f7baa; this computational
record does not add a physical quotient. F is a single S128 readout, distinct
from the six-spinor literal section readout q. **F-invisible does not mean
literally q-hidden.** The two auxiliary 512-coordinate blocks remain invariant
under M0 and V separately.

**Notation from here on:** M_e, V and F denote the reduced O8 matrices,
with O8 M_e^full=M_e O8 and F_full=F O8. The certified four-dimensional
subspaces lie inside the 1024-coordinate record, not directly in E1920.
Every record trajectory lifts from initial data J8 z0 with the same readout;
an invariant or eigenvector lift to E1920 is not claimed.

For each k=+/-1 and each real-part sign, a verified invariant graph gives a
four-dimensional subspace X_e and reduced generator K_e with

    M_e X_e = X_e K_e,
    spec(K_e) inside disk( +/-0.73493205418446 + 0.142618151581387 i,
                          radius < 0.000613 ),
    |e| <= 1e-9.

These disks lie strictly in their respective half-planes. D has purely
imaginary spectrum. Therefore F X_0 K_0 = D F X_0 implies F X_0=0 by
spectral separation. At nonzero e the native identity instead gives

    (F X_e) K_e - D(F X_e) = e F V X_e.                 (1)

The certificate bounds a left inverse of Z_e=F X_e/e: its inverse defect is
less than .0066. Thus **F X_e has rank4 for every 0<|e|<=1e-9**.
This is a uniform interval result, not an extrapolation of sampled spectra.
The unstable subspace is already present at zero, and becomes visible with
linear-in-e amplitude. The visible forward response grows; the decaying
subspace also makes the compensating readout e^(Dt) F e^(-M_e t) grow.
Each remains finite on finite time intervals.

There is no positive onset threshold for visible growth in this unrestricted
class. We do not locate every exceptional point, prove every eigenvalue
semisimple, or classify all coupling strengths. Bounded oscillation of a
constant generator requires imaginary, nondefective eigenvalues; real
generator eigenvalues are not the PT-unbroken bounded case. The older
epsilon=.01 certificates remain valid, but this run does not certify a
continuous branch label all the way from 1e-9 to .01.

### Certificate method and ceiling

Schur vectors merely propose a dyadic invertible coordinate matrix T. Directed
80-digit intervals bound exact rational/radical native entries. Binary matrix
products have conservative complex dot-product error bounds. The transformed
matrix B=T^-1 M0 T is split 4+508; a verified complement resolvent bounds the
graph equation

    B21(e)+B22(e)U-U B11(e)-U B12(e)U=0.

On ||U||_infinity<=1e-5, the map has contraction <.612 and image norm
<4e-6, uniformly on the stated coupling interval. The eigenvalue disk follows
from ||K_e-center I||. Equation (1), a second Sylvester contraction and a
verified fixed left inverse prove the readout rank. Repeated eigenvalues at
zero are handled as a subspace; no simple-eigenpair assumption is used.
The bounds are external certificates, not Lean spectral theorems.

## 3. Memory, forcing and detectability

For a computational split, take Jx to have only nu=-x/5, so FJ=I, and let
Q=I-JF. Write z=Jx+y, x=Fz, y in kerF. This right inverse is a coordinate
choice for exact elimination, not a new physical rule. Define

    A_e=F M_e J, B_e=F M_e|kerF,
    C_e=Q M_e J, H_e=Q M_e|kerF.

Variation of constants gives the exact finite system

    x'(t)=A_e x(t)+B_e exp(H_e t)y0
           + integral_0^t K_e(t-s)x(s) ds,
    K_e(t)=B_e exp(H_e t) C_e.                         (2)

Here B_e=e B1, B1=FVQ, C_e=C0+e C1. Exact native Clifford arithmetic gives

    A_e = D - (e/10) gamma0 gamma5,
    B1 C0=0,  B1 C1=-(9/200)I,
    K_e(0)=-(9/200)e^2 I.                             (3)

The linear-in-e kernel is **not zero at later times**: B1 H0 C0 is nonzero.
For example, its Clifford blade gamma0 gamma3 has coefficient -3ik/40;
the certificate supplies all eight coefficients. Consequently the contact
value in (3) must not be read as a golden-rule rate. The initial-data term in
(2) carries hidden-state information; it is deterministic forcing, not noise
without a state ensemble. Different computational J change the memory/forcing
split while preserving the complete x response. A history-dependent positive
norm is not thereby identified with this kernel.

At e=0, the growing record subspace is unobservable to F, so the record is not
detectable: every output-injection error generator M0-GF retains it. Its
trajectory lift has zero full readout and cannot decay because its O8 image
grows. Thus full E1920-state detectability also fails, without an eigenvector
lift assumption. At
0<|e|<=1e-9 the **tested cluster** becomes observable, hence permits an
asymptotically stable estimation error on that cluster with a chosen linear
observer. The native state still grows. This does not certify full-carrier
detectability or provide a source-selected detector. Recovering cluster
coordinates requires division by e: the inverse readout has norm at least
1/(|e| ||Z_e||), so inference is not uniformly noise-robust as e approaches zero.

There is a stronger pointwise result on the **whole O8 record**, including
arbitrary initial coefficients invisible to F. At the already-owned strengths
e=1/100 and1, for both k signs, the matrix

    [F; FV; FVM_e; ...; FVM_e^7]                       (4)

has full column rank1024. Each 512 block has a verified left inverse of a
576-by-512 matrix; exact disjoint F output supports combine the two without
cancellation. The worst inverse defect is below .223. Since

    FV M_e^j = (F M_e^(j+1) - D F M_e^j)/e,

(4) has the same row span as ordinary observability derivatives through
order8. SVD only proposes a left inverse; propagated native-entry intervals
and explicit sparse-column summation bounds certify its defect. Thus the
record is observable, and permits stable linear estimation error, at these
points despite its growing states. Estimator design is not a physical norm,
native observer, or stabilization of the state. This does not establish
observability of the extra E1920 coordinates discarded by O8, nor uniform
noise robustness, nor observability at every intervening coupling.

This is the finite linear elimination / observability comparator, not a
physical measurement claim. See [Murray's state-estimation notes](https://www.cds.caltech.edu/~murray/books/AM08/pdf/lst-estimation_30Oct2020.pdf),
§§5.1–5.3. A continuum limit would additionally need a native spectral measure,
coupling density, initial-state class, scaling limit and proof of decay of the
memory. None is installed here. Existing literal q feedback under V already
prevents identifying this coupling with the owned one-way leak.

## 4. Unrestricted versus CW-admitted states

| Input class | Threshold / visibility | Memory / detectability |
|---|---|---|
| Unrestricted completed fermion O8 | ESTABLISHED: pre-existing F-invisible unstable cluster; zero visibility onset under weak V | ESTABLISHED: (2)–(3); not detectable at e=0; weakly coupled cluster observable; whole record observable at e=.01,1. Full E1920 nonzero-coupling detectability UNDETERMINED. |
| CW-admitted on this closure | NOT MODELED / UNDETERMINED: admission map not owned | NOT MODELED / UNDETERMINED: no induced hidden domain or compatible projected kernel supplied |

The CW owner acts on **bosonic adjoint one-forms** with a singular temporal
descriptor, for a selected printed low-Phi realization. The completed fermion
A0 is invertible. The own-wedge frozen runaway uses a third operator: the
corrected first-action realization at an analytic large-|kappa| background.
Its imaginary sector means coefficient-conjugation-odd Clifford grades0,3
mod4. It is not the odd/even spinor coordinate parity used in the certificate.

The wedge packets grow at arbitrarily large **normal Fourier frequency**.
The present clusters occur at fixed tangential k, with the full lower L.
Epsilon=0 removes the chosen insertion; it is neither a kappa limit nor a
normal-frequency limit. Thus coincidence with 24d1b75f/7eb04a55 is undetermined,
not established or ruled out. This result must not be presented as a second,
independent physical observer defect, nor as already cured by CW.

There **is** an owned connection-to-spinor **operator** arrow: the displayed
source coupling, p46 eq9.16, is audited in
[source-prescription-current](source-prescription-current-2026-11-13.md) §3.
A compatible bosonic history could control fermion coefficients. That arrow
is not a map from bosonic states to admitted fermion states.
[CW state lifting](cw-state-lifting-2026-11-28.md) explicitly withholds
fermion/own-wedge transfer; [cubic global check](cubic-global-check-2026-11-28.md)
leaves a common rule undetermined.

**Named bridge gap / revival tuple:** common background and real structure;
parameter and full momentum dictionary; a coefficient-controlled common-state
construction or fermion admission projector; preserved domain and evolution
compatibility; nontrivial retained states and readout/current descent. After
these are supplied, rerun (1)–(2) on that actual domain. A hand-selected stable
eigenspace is a comparator and cannot be credited as CW admission.

## 5. Linkage, validation and continuation

**Shared objects:** actual L, T45 insertion, O8, F and literal q. They link
zero-threshold visibility, memory and the known feedback result.
**Co-delivered:** coefficient-level instability origin and estimation cost
ESTABLISHED; physical positivity, current, records, CW gluing and one-way
irreversibility NOT MODELED / UNDETERMINED. No new choice family or prediction.
**Close match:** hidden unstable modes made observable by coupling; exact
finite-memory elimination. It agrees with these comparators and does not
identify auxiliary norms with physical probabilities.

Replay: `tests/program-focus/dirac_threshold_memory_probe.py`; certificates:
`lab/process/dirac-threshold-memory-certificates.json`. The finite Lean core
checks projection, weak receiver, output-injection, memory expansion and scalar
budget statements; it does not certify native spectra, PDE domains or quantum
irreversibility. Two specialists and one hostile reviewer inspect the exact
native scope and numerical bounds before internal acceptance.

Next ordinary slot: **LC at counter187**. On return to this branch, the
highest-value remaining input is the coupled CW/fermion admission bridge,
not another stationary seed or a dense arbitrary-strength spectral census.
