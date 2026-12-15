---
title: Gyroscopic stability and dispersive energy require different native bridges
status: process
doc_type: comparator-assessment
created: '2026-12-15'
program_target: LB-CLASS
tier: T3
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
---

# Result

**ESTABLISHED reference controls:** indefinite mechanical energy can coexist with bounded linear motion, and positive damping can destabilize that motion; a negative constitutive coefficient can coexist with a positive dispersive energy coefficient. These are different mechanisms. **UNDETERMINED native application:** neither is licensed merely by K95's negative derivative directions or by paired growing/decaying eigenvalues.

Basis `d12f911fd263efcf04abb2890894ff7176ea3720`, freshly fetched main; local owner pointers read at this revision. Target LB-CLASS, tierT3: documentary dispatch and standard reference algebra, no scientific attempt or forecast. Before computing, fix the reference systems and tests below. Completeness: mechanism, exact control, native required objects, existing coverage, changed inference and continuation. No scientific status, grade, SOURCE, cap, bet, priority or physical choice changes. Pending D2 T1 acceptance remains prior.

> **GU-COMPARATOR-ROUTING.** Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`. See [lab/methods/source-native-comparator-routing.md](../methods/source-native-comparator-routing.md). Engineering mechanisms are LITERATURE/reference controls, not native physics. Held K95; K77 only an existing control. No damping, medium, norm or state is added to D2.

| Proposal | Disposition | Native dispatch / missing bridge |
|---|---|---|
| Gyroscopic stabilization and negative-energy damping | **Adapt together:** verify one exact classical control and keep a mode-energy diagnostic. | Require a same-action reduced symplectic structure, quadratic Hamiltonian, declared background/domain and a specified perturbation. Generic paired spectra or an indefinite coefficient form do not identify these. |
| Dispersion restores energy positivity | **Adapt with trigger:** inspect the elimination and reconstructed current, not only the effective coefficient sign. | Require a dynamic hidden block with response inverse/domain and the reconstructed same-action energy. Existing algebraic Schur elimination is not automatically temporal dispersion. |
| Propagating-band restriction | **Reuse / no new registration:** the mathematical operation is already in CW and scalar admission work. | The informative native test is preservation of the admitted domain under the actual coupled operator; a cutoff alone does not supply it. |
| Fifty-lens convergence | **Decline as evidence or priority score.** Correlated simulated suggestions identify questions, not independent support. | No claim of exhaustive absence from keyword counts. This note does not assess all fifty mechanisms. |

## 1. Exact gyroscopic control

On R² set J=[[0,-1],[1,0]] and consider

    qdd + (2 Omega J + gamma I) qdot - q = 0,
    E = (|qdot|²-|q|²)/2,
    Edot = -gamma |qdot|².

The characteristic polynomial is

    p(lambda)=(lambda²+gamma lambda-1)²+4 Omega² lambda².

At Omega=5/4 and gamma=0,

    p=(lambda²+4)(lambda²+1/4).

The four eigenvalues are distinct and imaginary, so every trajectory of this finite linear system is bounded. Its displayed conserved mechanical energy is indefinite. Removing the gyroscopic term gives real eigenvalues ±1, with multiplicity. This is a stability mechanism, not merely a change of inner-product coordinates.

Now set gamma=1 with Omega unchanged. The Routh first column is exactly

    1, 2, 25/4, -58/25, 1.

Two sign changes give two right-half-plane roots. More locally, implicit differentiation at gamma=0 gives real eigenvalue derivatives +1/3 on the slow pair ±i/2 and -4/3 on the fast pair ±2i. Thus arbitrarily small positive damping destabilizes the slow pair in this reference class. Energy still decreases: negative energy can become more negative as amplitude grows. “Energy decreases” is not a Lyapunov argument when the energy is indefinite.

This is a standard gyroscopic/dissipation-induced-instability control, consistent with [Bloch, Krishnaprasad, Marsden and Ratiu](https://www.cds.caltech.edu/~marsden/bib/1994/01-BlKrMaRa1994/BlKrMaRa1994.pdf). Their results have Hamiltonian/symmetry and dissipation hypotheses; this example does not assert that every damping law destabilizes every indefinite system. Nonlinear boundedness is not proved by the linear control.

**Native limit.** [Wedge-state-quotient](../../explorations/conditional-build/wedge-state-quotient-2026-11-28.md) already proves a scoped passive-storage obstruction on actual visible growing packets. A benign-ghost comparator does not remove those eigenvalues. [Faithful reduction](../../explorations/conditional-build/faithful-reduction-2026-12-08.md) and [unitarity assessment](unitarity-readout-assessment-2026-12-14.md) already separate positivity, boundedness and moving norms. The new reusable diagnostic here is the response of an identified energy-sign mode to a specified dissipative perturbation. No native damping term is selected.

## 2. Exact dispersive coefficient control

For a lossless Lorentz-oscillator reference response, with oscillator strength f>0,

    epsilon(omega)=1+f/(omega0²-omega²),
    d[omega epsilon]/domega
       =1+f(omega0²+omega²)/(omega0²-omega²)² >0

away from the poles. At omega0=1, f=3 and omega²=2, epsilon=-2 while the derivative is10. This demonstrates that the instantaneous sign of a reduced constitutive coefficient is not the sign of the corresponding dispersive energy coefficient. It does not by itself construct a propagating electromagnetic mode at that frequency.

The appropriate positive-energy statement uses passive response and a transparency window, including the medium's dynamical storage. [Welters, Avniel and Johnson](https://arxiv.org/abs/1405.0238) establish the relevant linear-response setting and relation to Brillouin energy. This formula is not a general prescription for absorbing media, an arbitrary frequency-dependent equation, or a quantum state. Differentiating an arbitrary GU coefficient with respect to a parameter would not establish the required interpretation.

**Native distinction that prevents a false dispatch.** The owned wedge reduction is a=Jv=v-M^-1 Dv, with M algebraically invertible and its evolution generator containing transverse derivatives but no time derivative. Spatial-frequency dependence from this elimination is not itself a hidden temporal oscillator. Its retained lower feedback already leaves the visible unstable cluster. See [elimination assessment](elimination-interface-assessment-2026-12-11.md), sectionA3, and the wedge owner sections1 and4.

For genuinely dynamical hidden variables, a frequency-domain Schur complement can be meaningful only after the hidden inverse and homogeneous hidden data are specified. The effective operator and its reconstructed current must then be compared on the same solutions. [D2 functional](../../explorations/conditional-build/d2-common-functional-2026-12-08.md), [E2 current](../../explorations/conditional-build/e2-action-adjoint-2026-12-08.md) and local coupled-block owners supply action variations and dual-current ingredients, not the positive stored energy of a dispersive medium. The [passivity audit](passivity-assessment-2026-12-15.md) identifies the remaining power-current/domain obligation. This is a missing bridge/realization, not an invitation to choose a medium that fixes the sign.

## 3. Reuse admission and correct the control-language shortcuts

The [admission/readout assessment](admission-readout-assessment-2026-12-14.md) already treats the free scalar real-frequency cone, finite-frequency closure and nonlocality. Keeping propagating Fourier data repeats this operation. It does not prove invariance under native interactions, identify a physical state or turn evanescent spatial behavior into temporal growth.

[OA2 detectability](../../explorations/conditional-build/oa2-detectability-2026-12-04.md) already distinguishes zero instantaneous output, invariant unobservable modes and asymptotic state estimation. Failure of detectability in a declared pair (A,C) does not prohibit every observer or prove slice ill-posedness. Hamiltonian spectral symmetry alone does not imply growth or a canonical stable graph; imaginary-axis eigenvalues and graph transversality matter. No new Riccati prescription is adopted here.

```gu-typed-objects
result: reference gyroscopic/dispersion controls and native applicability audit
carrier: real4-dimensional mechanical phase space; scalar material response; native K95 separate
pairing: indefinite conserved mechanical energy in reference; dispersive coefficient under passive-medium assumptions
real_structure: real mechanics and lossless scalar response; native independent bars unchanged
action_owner: reference systems are not D2; local D2 and wedge reductions cited at their own scope
domain: no native damping, spectral cutoff, state or boundary domain selected
target: distinguish stable indefinite energy, dissipative instability and hidden dynamic energy from negative differentiation directions
```

## 4. Outcome and next useful step

[Exact reference probe](../../tests/program-focus/gyroscopic_reference_check.py) checks the characteristic polynomial, energy balance, factorization, Routh column, infinitesimal damping shifts and dispersive derivative, with rejected missing-coupling/wrong-energy/nondispersive shortcuts. Universal reference conclusions use the displayed algebra, not a parameter sweep. No native simulation, sign classification or solver ran.

The first native dispatch must name the actual reduced action Hessian/symplectic form and perturbation, or the dynamic hidden-response inverse and reconstructed energy. If those are supplied under existing authority, test them directly; if not, attach to atlas U01/U05 without a new packet. These comparators do not outrank pending D2 acceptance or justify reopening a capped construction. The distinction between temporal and spatial elimination is the most useful refinement: frequency dependence alone does not establish dispersive energy storage.
