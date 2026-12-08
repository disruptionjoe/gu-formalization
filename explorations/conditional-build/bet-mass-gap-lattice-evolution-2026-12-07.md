---
title: Constraint-compatible linear evolution on the full owned spatial lattice
status: exploration
doc_type: structural-result
created: '2026-12-07'
program_target: BET-MASS-GAP
tier: T2
expected_delta: Replace the exponential-root envelope with an explicit compatible linear evolution domain and projector estimate.
actual_delta: ESTABLISHED a complete temporal-branch domain with group bound exp(6 abs(t)), preserving native symbol constraints; finite initial-jet cost is explicit.
class_covered: Frozen complex K95 printed connection equation at kappa12 on the owned rank-two spatial lattice, full229376 coefficient carrier, homogeneous linear equation only.
premises:
- lab/process/work-packets/lattice-evolution-2026-12-07.md
- explorations/conditional-build/bet-mass-gap-lattice-growth-2026-12-05.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
source_bridge:
  status: conditional
  reason: Frozen repository realization, analytical branch norm and augmented time-jet data; no source-selected physical state, energy, adjoint or quantum mass observable.
kill_condition: A failed scalar reduction, constraint-preservation or group estimate would stop this declared construction, not adjudicate the source or bet.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Nonabsorbed LC evidence only.
---

# Constraint-compatible linear lattice evolution

program_target: BET-MASS-GAP
tier: T2
expected_delta: Compatible full lattice evolution rather than another root census.
actual_delta: ESTABLISHED temporal-branch evolution, exact native constraints and explicit finite-jet bound; nonlinear transfer remains UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`. [Routing](../../lab/methods/source-native-comparator-routing.md).

## Fixed question and reuse

Preregistered at `1b58290c6`, basis `33b5b268f`. LC due at291: MASS-GAP and2PLUS1 each have5 runs remaining; COSMOLOGY has4, so its tie preference does not apply. The MASS-GAP domain/projector step is executable from owned algebra; the competing physical detection transfer needs an unowned common physical map. One T2 run, zero new action variants. Counter291→292; MASS-GAP19→20/24. No priority change or scientific matrix/ledger absorption.

[Temporal growth](bet-mass-gap-lattice-growth-2026-12-05.md) owns the19 dispersion branches, sharp homogeneous rate6, integer spatial bound r²≥45 off zero, and the warning that eigenvalues alone do not control evolution. [Full symbol](printed-equation-jets-and-symbol-2026-11-27.md) owns the full229376 carrier polynomial. Those results are reused, not independently recomputed here. We now construct the missing *homogeneous linear* evolution on an explicitly stronger data space. This does not transfer the nonlinear resonant approximation.

```gu-typed-objects
result: full printed-lattice temporal evolution
carrier: full complex connection carrier E=Lambda1 tensor Cl14, dimension229376, on rank-two spatial Fourier lattice LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: declared coefficient l1 norm on temporal branch amplitudes, no physical energy ON=augmented_initial_data
real_structure: complex frozen printed operator; physical sharp adapter remains UNDETERMINED
grading: spatial integer labels and19 temporal mass branches with two signs
action_owner: source-print -- held low-Phi frozen endpoint kappa12, not own-wedge Euler or completed fermion operator
target: compatible evolution on augmented temporal-branch data MAP-TYPE=restriction
```

`observer_readout_premise`: no F/M/J detector or autonomous observed quotient is used. `property_layer`: restricted ambient coefficient histories. `close_match`: polynomial spectral decomposition of a constant-coefficient descriptor equation; computational control, not positive physical energy.

## 1. The native equation forces a square-free temporal equation

Use labels k=(k1,k4), k1=(21/2)n−3l, k4=6(n−l), n,l integers, with other spatial components zero. The previous coordinate embedding into the fixed positive spatial two-plane is retained. Write r²=k1²+k4². Let

\[
\mathcal A=\{1,12,22,30,36,40,42,-1,-2,\ldots,-12\},
\qquad \beta_a=36/a.
\]

The native constant-coefficient equation is

\[
(12I+P(\partial_tdt+ik))u_k=0.
\]

The full symbol polynomial is P² product_a(P²−4a q I)=0. Here q=−partial_t²−r²; scalar constant-coefficient operators commute with P. On any native solution P u=−12u. Substitution, dividing only by a nonzero numerical constant, gives

\[
L_k u_k:=\prod_{a\in\mathcal A}(\partial_t^2+r^2+\beta_a)u_k=0. \tag{1}
\]

This consequence holds componentwise, including for time distributions. It is order38. It is not a sufficient substitute for the native equation.

All beta_a are distinct and nonzero. Off the homogeneous label, r²≥45 and r²+beta_a≥9. At zero, beta_a never vanishes. Thus the38 temporal roots

\[
\lambda_{a,\pm}(k)=\pm\lambda_a(k),\qquad
\lambda_a(k)^2=-r^2-\beta_a
\]

are distinct at every lattice label. Choose lambda_a=i sqrt(r²+beta_a) when that argument is positive, and the positive real root otherwise. No root is zero. Nonzero labels have purely imaginary roots; at zero the real roots have absolute value≤6, and the rate6 native witness is already owned.

**ESTABLISHED:** no temporal Jordan factor t^j exp(lambda t), j>0, can occur in a homogeneous native solution at a fixed label. This follows from the square-free scalar annihilator. It does not contradict the nilpotent sector of the spatial symbol: on each characteristic exponential the native equation selects eigenvalue−12 of the corresponding covector symbol, not its generalized-zero sector. Distinct roots may still become close as |k| grows, so a raw-trace conditioning claim does not follow.

## 2. Impose the actual native kernels, not just scalar dispersion

Define finite-dimensional closed subspaces of E,

\[
K_{a,\sigma}(k)=\ker[12I+P(\sigma\lambda_a(k)dt+ik)],\quad \sigma=\pm1.
\]

No kernel dimension is inferred solely from dispersion. Zero-dimensional kernels, if any, contribute nothing. The candidate history is

\[
u_k(t)=\sum_{a,\sigma}e^{\sigma\lambda_a(k)t}b_{k,a,\sigma},
\quad b_{k,a,\sigma}\in K_{a,\sigma}(k). \tag{2}
\]

Every such history satisfies the native equation exactly. Conversely, every smooth single-label native history has this unique representation: (1) gives the38 exponentials, and their linear independence forces every coefficient to satisfy its native kernel equation. A distributional single-label solution of (1) is also a smooth exponential sum, so there are no hidden impulsive homogeneous solutions on an open time interval.

This is a complete representation of homogeneous native histories at each label, rather than deletion of inconvenient branches. It is **not** proof that arbitrary u_k(0) is admissible or uniquely determines the amplitudes. The declared state is the branch datum, equivalently a compatible augmented initial time jet. An imposed jump/initial impulse is not part of this open-interval homogeneous problem.

## 3. Closed Banach domain and a uniform evolution bound

The preregistered analytical state space is

\[
\mathscr B=\{b: b_{k,a,\sigma}\in K_{a,\sigma}(k),\quad
\|b\|_{\mathscr B}:=\sum_{k,a,\sigma}|b_{k,a,\sigma}|_1<\infty\}.
\]

Each component kernel is closed; evaluation at a component is continuous, so their intersection is a closed subspace of the l1 direct sum and is Banach. Evolution multiplies each component by its scalar exponential and hence preserves every native kernel. The two-sided group S(t) obeys

\[
\boxed{\|S(t)b\|_{\mathscr B}\le e^{6|t|}\|b\|_{\mathscr B}.} \tag{3}
\]

On the nonzero-spatial-label subspace it is isometric in this computational norm. The full space retains the homogeneous growing modes and the owned sharp rate6 witness. The nonzero-label subspace is a *linear diagnostic*, not an adopted nonlinear restriction; quadratic interactions already generate zero frequency.

Strong continuity follows by componentwise continuity and dominated convergence for |t|≤T. The generator domain is exactly

\[
\mathcal D=\{b\in\mathscr B:\sum_{k,a,\sigma}|\lambda_a(k)|\,|b_{k,a,\sigma}|_1<\infty\}.
\]

Finite-support data are dense. The instantaneous reconstruction Rb=sum_(a,sigma)b_(k,a,sigma) has operator norm≤1 into coefficient Wiener space. Thus u(t)=R S(t)b satisfies ||u(t)||_W≤e^(6|t|)||b||_B; reconstruction from initial data at time t does not have a time-independent norm1 bound. For data in D, time/spatial derivatives are summable since |k| is comparable to |lambda_a| up to fixed constants; the equation holds classically. General B data give a distributional native solution. The modes are quasiperiodic in the original spatial plane or periodic in the two abstract phase coordinates; no ambient spatial-L2 localization claim is made.

The construction does not prove a uniform bound on raw u(0)-based spectral projectors. It makes the analytical cost visible by using an augmented state norm, with the explicit comparison below. This is not a derived physical positive pairing.

## 4. Exact temporal projectors and the cost of recovering amplitudes

Let x=partial_t²+r² and

\[
E_a(x)=\prod_{b\ne a}\frac{x+\beta_b}{\beta_b-\beta_a}.
\]

Exact rational algebra verifies sum_a E_a=1, E_a(−beta_b)=delta_ab and (x+beta_a)E_a(x)=0 modulo product_b(x+beta_b). Thus u_a=E_a(partial_t²+r²)u solves its second-order branch and

\[
b_{a,\pm}=\tfrac12\{u_a(0)\pm \dot u_a(0)/\lambda_a\}. \tag{4}
\]

This needs native-compatible time jets through order37. It is not an arbitrary37-derivative choice added to the physics: it is a sufficient analytical coordinate system obtained from the finite scalar consequence. Minimal data/order are not determined here.

Let d_j=partial_t^j u_k(0), j=0,...,37, and define the explicit rational constant

\[
C=2\sum_a\prod_{b\ne a}\frac{1+|\beta_b|}{|\beta_b-\beta_a|}
=\frac{80247698773686030843808057785201021129130837}
{289353809484067341524386291446546432000}.
\]

Since |lambda_a|≥sqrt(6/7)>1/2 everywhere on this lattice, (4) and the coefficient-sum product bound give

\[
\sum_{a,\sigma}|b_{k,a,\sigma}|_1
\le C(1+r^2)^{18}\sum_{j=0}^{37}|d_j|_1. \tag{5}
\]

Indeed the sum of absolute coefficients of E_a(z+r²) is bounded by product_(b!=a)(1+r²+|beta_b|)/|beta_b−beta_a|, at most (1+r²)^18 times the product used in C. Also |b+|+|b−|≤|u_a|+|dot u_a|/|lambda_a|≤|u_a|+2|dot u_a|. Summing gives (5). The Fraction implementation independently reproduces C.

Summing (5) over labels and applying (3) bounds the reconstructed coefficient solution by e^(6|t|) times this weighted initial-jet norm. The spatial weight has order36 and is deliberately nonoptimal. The claim is a sufficient high-regularity estimate, **not** a proof that36 derivatives are necessary or that a standard minimal Cauchy norm has no loss.

## 5. What remains for the nonlinear approximation

| Question | Three-state outcome |
|---|---|
| Complete native homogeneous temporal decomposition per label | ESTABLISHED |
| Closed compatible branch-data domain and uniform group bound | ESTABLISHED |
| Temporal Jordan growth on this homogeneous lattice | RULED OUT by the simple scalar roots |
| Finite initial-jet comparison | ESTABLISHED, sufficient order37/weight36, not optimal |
| Minimal raw Cauchy trace and uniform raw-trace conditioning | UNDETERMINED |
| Compatible inhomogeneous source lift and nonlinear error theorem | UNDETERMINED |
| Physical positive energy/state or quantum mass gap | UNDETERMINED; not tested |

A residual estimate cannot yet be inserted into (3) without a bounded lift of the actual native forcing into B. The equation is a descriptor system with a singular time coefficient. The source may impose differentiated compatibility conditions, and the quadratic vertex may lose the regularity used in (5). Neither has been supplied by this homogeneous construction. The next useful MASS-GAP discriminator is the **native forced source-to-branch map and its derivative cost**, followed by whether the existing quadratic corrector/residual lies in that source class. Do not replace it with another eigenvalue census or assume Duhamel on the raw forcing.

`linkage`: the full printed-symbol identity, integer lattice geometry and all19 temporal kernels now jointly supply a controlled *linear* evolution on a declared augmented class. They do not supply the physical adjoint, boundary law, nonlinear admission or a quantum Hamiltonian. LC findings require separate lane-B rederivation before scientific matrix/ledger use.

## Verification and accounting

[Probe](../../tests/program-focus/lattice_evolution_probe.py), [certificate](../../lab/process/lattice-evolution-certificates.json), [T2 review](../../lab/process/hostile-reviews/lattice-evolution-2026-12-07.md):63 exact checks, including all19 projectors, scalar consequence, repeated-root and unconstrained-scalar controls, and independent Fraction majorant. The native full-symbol and lattice owners are hash-pinned reuse, not fresh full-carrier recomputation. Group/domain arguments are written proofs, not Lean certificates.

The first probe compared SymPy polynomials with different coefficient domains using object equality; it stopped despite a zero difference. The check was corrected to exact zero-polynomial equality, without altering the criterion or mathematical identity. Forecast .70/.10/.20 resolves ESTABLISHED, Brier .14; named attempt1, historical aggregate unknown. No SOURCE, matrix-cell, ledger-grade, pillar, physical-choice or priority change. Ordinary work resumes at counter292 under the existing queue.
