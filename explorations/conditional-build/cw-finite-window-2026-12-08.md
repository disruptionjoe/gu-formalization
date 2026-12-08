---
title: A finite readout window for the actual CW-shell interaction
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: BET-2PLUS1
tier: T2
expected_delta: Replace the qualitative weak-coupling output statement with an explicit finite-time coefficient bound and waveform margin for the actual periodic shell drive.
actual_delta: Explicit short-window rank8 coefficient readout bound and waveform tolerance under the actual complete CW-shell interaction; physical and spatial-packet transfer remain UNDETERMINED.
class_covered: K95 completed tangential O8 record, actual homogeneous generalized CW-shell coefficient at kappa1, held normal-jet completion and lower L, k=+/-1, baseline rank8 growing cluster and coefficient amplitude abs(epsilon)<=1.
premises:
- explorations/conditional-build/cw-driven-fermion-2026-11-29.md
- explorations/conditional-build/finite-readout-2026-12-04.md
- lab/process/cw-driven-fermion-certificates.json
source_bridge:
  status: conditional
  reason: The source vertex grammar does not supply the held completion, common coupled domain, physical detector or positive state/current; this is coefficient-level response only.
kill_condition: A failing exact intertwiner, receiver certificate or remainder estimate stops this finite-window construction; it does not exclude physical state rules or source GU.
classification: INTERNAL_STRUCTURAL_ONLY
canon_verdict_change: none
matrix_or_ledger_effect: LC evidence only; no scientific cell, ledger, pillar or choice-budget change.
---

# A visible signal on a stated interval

GU*, K95, conditional coefficient model. The connection is the **actual complete
homogeneous CW-shell mode**, not the old constant C4(T45) control. The result is a
short-time input/output bound, not a finite-strength long-time growth theorem.
The readout F remains a coefficient task map, not a physical detector.

```gu-typed-objects
result: Actual CW-shell finite-window coefficient readout
carrier: completed E1920 via O8=(S128)^8, baseline growing cluster C8, output S128 LAYER=ambient BRIDGE=held-section-normal-jet-completion CHIRALITY=S-FULL-DIRAC
pairing: fixed auxiliary coordinate infinity norms and Euclidean output Gramian ON=full-held-coefficient-carrier
real_structure: primary-minus real connection quadratures, complex fermion coefficients, K95 only
grading: auxiliary repeated spectral cluster, not physical chirality
action_owner: repository-construction -- printed connection mode and completed tangential fermion reference remain distinct owners
target: O8 and held F coefficient readout MAP-TYPE=intertwiner
```

## 1. Selection and fixed question

`program_target: BET-2PLUS1`; `tier: T2`; `expected_delta:` actual-shell finite
window and waveform margin; `actual_delta:` see certificate and disposition below.
Basis0b5486f8a, scientific295 (due LC). This bet has five remaining runs, others
four. One run advances295→296 and bet19→20, leaving four. No normal run priority
change or exhausted packet reset.

[Preregistration](../../lab/process/work-packets/cw-finite-window-2026-12-08.md),
commit833240787, fixes |epsilon|<=1, k=±1, entire rank8 baseline cluster and the
actual two quadratures. Forecast E/R/U=.80/.05/.15; this is the second registered
quantitative-coefficient-readout question, first attempt at this named test.
Historical total is unknown. Odds multipliers1: no posterior on GU.

Reuse: the prior off-shell finite-readout theorem does not transfer its constants
here. The earlier actual-shell result supplies the **joint** rank8 receiver and
verified spectral graph, including mixing of the old512 blocks. Those certificates
are hash-checked and reused, not freshly reproduced by this run. The new exact
probe reconstructs the native shell/vertex and operator majorants. No scalar
coupling approximation, parity restriction, fitted positive form or new stationary
seed is used.

The stronger normalizable spatial-packet transfer remains a different problem:
a spatially varying packet couples Fourier momenta. A coefficient waveform
estimate on a fixed-k record cannot replace its spatial evolution estimate.
The present bound is a prerequisite with a clear output, rather than a new
admission or positivity search. Source-native imposter/chirality routing was
checked; no conventional count or source family verdict is inferred.

**Property layer / readout premise:** partial fixed coefficient readout of the
full native finite record. No single positive global observer, autonomous F
dynamics under interaction, physical pairing or physical observability is assumed.

## 2. Exact owned system and inherited receiver

For either k sign, use

    x' = [M + epsilon V(t)]x,
    M = L - ik N1,
    V(t) = VR cos(omega t) - VI sin(omega t), omega=9999/400,
    F M = D F, D=-ik gamma0 gamma1.

Both VR and VI contain every companion row of the complete printed A1 mode;
its normal frequency is10001/400 and kappa=1. The exact O8 intertwining is
rechecked, not assumed from one compact connection component. The generalized
connection is not global spatial L2. Its real structure is primary-minus; no
physical fermion adjoint follows.

Let X:C8→O8 be the **exact baseline invariant graph** from the earlier certificate.
Its spectrum has positive real part; D has purely imaginary spectrum. Hence
FX=0 by the intertwining/Sylvester identity. This argument handles any defective
baseline cluster. The certified joint receiver G=F VR X has a left inverse of
infinity norm less than

    ell = 1/2500.

Thus ||Gv||inf >= ||v||inf/ell. This is for all eight columns together, preventing
cancellation between the two old baseline blocks.

We may take ||X||inf <= B=16, without recovering numerical eigenvectors. The
stored inverse-defect estimate is ||T* T-I||inf<1, so each Schur column has
Euclidean norm<sqrt2<2. In each512 block X=Ta+Tb K has four Ta columns,
508 Tb columns and ||K||inf<=10^-5, using the certified graph-image
bound (below4e-6), not rounding the stored binary64 radius downward. Its infinity norm is below
8+1016*10^-5<16. The two blocks have disjoint rows. Here T denotes the stored
Schur coordinate change, **not a time interval**.

## 3. Explicit finite-window theorem

All quantities below are auxiliary operator infinity norms. Fresh exact
rational/radical arithmetic gives integer upper bounds f>=||F||,
m>=||M||, d>=||D||, v0>=||VR||+||VI|| and w0=omega*v0>=sup||V'||.
Set

    a=m+v0, C=B f [d v0 + w0 + v0 a],
    delta*=1/(16 B f ell),
    T*=min(1/(a+d+delta*), 1/(3 C ell)).

These constants are fixed from the native matrices and prior certificate; they
are not physical scales. They are deliberately conservative.

For x(0)=Xv and |epsilon|<=1, let y=Fx. Because FM=DF and FX=0,

    y(t)=epsilon integral_0^t exp[D(t-s)] F V(s) U_epsilon(s) Xv ds.

Subtract epsilon*t*Gv. The elementary estimates ||U(s)||<=exp(as),
||U(s)-I||<=as exp(as), ||V(s)-VR||<=w0*s and
||exp(Dr)-I||<=dr exp(dr) give

    ||y(t)-epsilon*t*Gv||inf
      <= |epsilon| C exp[(a+d)t] t² ||v||inf/2.

On 0<=t<=T*, exp[(a+d)t]<=e<3 and 3 C ell t<=1. Therefore

    |epsilon| t/(2 ell) ||v||inf <= ||y(t)||inf
       <= 3 B f v0 |epsilon| t ||v||inf.                 (1)

The bounds hold at every time in this window, for every baseline-cluster input,
not only for selected vectors or a nonzero derivative at t=0. At epsilon=0 both
sides vanish: there is no coupling-uniform absolute signal lower bound.
No claim that x stays in the baseline cluster after coupling is needed.

## 4. Waveform tolerance and accumulated response

Let Vtilde(t)=V(t)+E(t), sup||E(t)||<=delta*, on the **same finite record**;
a bounded measurable E suffices. Duhamel applied to the full propagators gives

    ||F(Utilde-U)Xv||inf
      <= |epsilon| f B delta* t exp[(a+delta*)t] ||v||inf
      <= 3 |epsilon| t/(16 ell) ||v||inf.

Thus the lower slope in(1) can safely be replaced by1/(4ell). The perturbed
upper slope is H=3 B f(v0+delta*). A concrete waveform tolerance is established;
E need not preserve CW admission, so this theorem is a robustness statement,
not an assertion that every perturbation is an admitted connection.

For 0<T<=T*, define W_T=integral_0^T (F Utilde(t)X)* (F Utilde(t)X)dt using
ordinary coordinate adjoints **only**. Dimension conversion
||v||inf>=||v||2/sqrt8 and ||y||2<=sqrt128||y||inf yields

    epsilon² T³/(384 ell²) I8 <= W_T
       <= (128/3) H² epsilon² T³ I8.                    (2)

This Gramian is an auxiliary readout-conditioning object, not a conserved
energy or a physical probability pairing. Its small-coupling scaling is epsilon².
The waveform estimate does not itself certify a normalizable connection packet,
a full spatial fermion solution or a physical detector noise threshold.

## 5. Scope, next input and validation

The whole-rank receiver certificate and exact matrix bounds are enough for this
local quantitative response. They do not provide a positive conserved current,
joint fermion admission, physical coupling normalization, or SOURCE-selected
preparation. A physical state rule may exclude these baseline inputs.

Linkage: partial-view kernel and actual native vertex now give a finite
coefficient readout margin (ESTABLISHED); physical generation/current/domain
transfer remains UNDETERMINED. No matrix cell, ledger grade, SOURCE status,
pillar, choice-budget or priority change. Requirements(i)–(iii) remain open.

Next informative input: a spatial evolution/domain estimate for the actual
packet-driven completed system, with a local output comparison to this shell
control. Until then, do not call a localized coefficient evaluated at one point
a full packet-dynamics transfer. A common variational detector/current remains
the physical prerequisite.

The probe contains fresh exact closure and norm checks, a triangular growing
hidden-to-visible control, a zero-coupling control and a zero-receiver control.
The analytic Duhamel proof is written above; finite checks are not a replacement
for it. Certificate values, specialist findings and gate disposition follow.

## 6. Certificate and disposition

| State | Result |
|---|---|
| ESTABLISHED | Exact full shell/O8 closure, FM0=DF, rational matrix majorants; inherited full rank8 receiver retained. |
| ESTABLISHED | Bounds(1)–(2) for every baseline-cluster input, both k signs and abs(epsilon)<=1. |
| ESTABLISHED | Same-record operator waveform tolerance delta*=0.2872242647. |
| UNDETERMINED | Physical useful detection time, coupling normalization, spatially normalizable packet dynamics, long-time finite-strength growth, positive current and coupled state admission. |

The exact bounds are f=34, m=18, d=2, ||VR||<=82698, ||VI||<=4207771.
They give **T*=8.3215794258e-14** in coefficient-time units and robust lower
readout slope1/(4ell)=625. This tiny sufficient window is not a predicted
physical timescale or an upper limit on the actual visibility interval. The
coarse operator remainder dominates; no useful observation horizon is established.

[Certificate](../../lab/process/cw-finite-window-certificates.json),34 checks;
[review](../../lab/process/hostile-reviews/cw-finite-window-2026-12-08.md).
Forecast ESTABLISHED, Brier .065. Attempt count2 for registered quantitative
readout questions (named test1; historical total unknown). This is modest
quantitative closure of a coefficient prerequisite, not a change to the main
physical-state/current priority. Normal selection resumes at296.
