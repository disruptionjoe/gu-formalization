---
title: A nonlocal positive energy form measure on the unchanged interacting domain
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 278c1e0935d2c6a23e2c7d4384bbb415c721a773
program_target: BET-JOINT-WITNESS
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Test a same-action nonlocal energy observable on the existing full quantum form domain.
actual_delta: ESTABLISHED positive shifted-energy form measure and distributional longitudinal conservation; canonical local current, endpoint and native transfer UNDETERMINED.
class_covered: Unchanged LC455/475 strict-cone scalar Fock model, normalized Haar T2, same S,C,V,H and full Q; changed energy observable with existing proof shift96.
premises:
- explorations/conditional-build/lc-smoothed-witness-2026-12-21.md
- explorations/conditional-build/lc-quantum-fields-2026-12-21.md
- explorations/conditional-build/lc-quantum-current-2026-12-21.md
source_bridge:
  status: conditional
  reason: Supplied scalar comparator with no native K95 action, observable or domain bridge.
kill_condition: This changed observable does not retract the fixed local-composite exclusion or complete the original bet.
---

# Nonlocal energy localization survives on the same quantum domain

**ESTABLISHED, SPECULATIVE comparator:** the unchanged interacting Hamiltonian admits a positive, spatially countably additive energy **form measure** on its full energy domain Q. Its total is H+96, using the already owned lower-bound shift. It is not positivity of the unshifted Hamiltonian H. The construction replaces the excluded local derivative density by an explicitly nonlocal, positive-frequency density, without changing the action or strengthening the state domain.

Its matrix elements have a distributionally conserved longitudinal flux. That flux is reconstructed kinematically from conservation of the total energy; it is **not** an independently derived local Noether flux or a uniquely selected current. Quantum endpoint realization and native K95 transfer remain **UNDETERMINED**.

> GU-COMPARATOR-ROUTING — scope before inference. Classification: `CONVENTIONAL_COMPARATOR`. This supplied scalar comparator binds only its declared action, admission and observable. It is not evidence for or against Weinstein's source-native mechanism without a typed bridge. Read [source-native routing](../../lab/methods/source-native-comparator-routing.md).

K95 held; K77 unused control. Zero new action variants or physical choices. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap or priority change; no lane-B absorption.

```gu-typed-objects
result: positive nonlocal shifted-energy form measure
carrier: full admitted scalar Fock/Gaussian space and its fixed Q LAYER=toy CHIRALITY=N/A
pairing: positive Hilbert pairing, conjugate-linear first slot ON=full-quantum-energy-domain
real_structure: inherited real scalar Fourier field
grading: inherited positive-frequency split and particle number, not a native GU grading
action_owner: comparator -- unchanged LC455 smoothed Wick interaction
target: same-action nonlocal energy observable MAP-TYPE=domain-extension
```

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: full-Q changed-observable test; actual_delta: ESTABLISHED form measure, local Noether/endpoint and native bridge open.

## 1. Selection and minimal change

LC495 is due. Joint has7 runs left, Merge6, so Joint is selected by the unchanged rule. [Preregistration](../../lab/process/lc-nonlocal-energy-preregistration-2026-12-21.json) was published at `f9ac26b87` before controls: E/R/U=.85/.01/.14, readiness-informed by the explicit construction and preliminary independent review; one attempt, at most40 grouped controls.

LC455 owns the Hamiltonian; LC459 its cutoff limit; LC467 the classical flow; LC475 the quantum field equations on Q. LC483 excludes a particular equal-time local energy composite on Q, while explicitly leaving an action-related nonlocal density open. Targeted reading/search of those owners and the LC notes found no result giving the form measure below. This is a changed **observable**, not a new Hamiltonian or a re-run of its existence theorem. The inherited class description in the preregistration names real finite-Fourier smearings; the registered form-measure question additionally requires extension to spatial sets. Sections2-3 construct that bounded-measurable extension directly, without changing the field domain or using new input data.

Retain Lambda={(k,l): |k|>|l|}, omega_n=sqrt(k²-l²)>=1, Omega the inherited one-particle frequency, K=dGamma(Omega), S=(1-Delta)^(-1/2), phi=Sq, and the spatially constant covariance0<C<=8. In the inherited Gaussian realization,

    v(x)=(phi(x)^4-6C phi(x)^2+3C²)/4,
    V=integral v(x) dx, W=V+96>=0,
    Q=D(K^1/2) intersect D(W^1/2),
    h=K+V as a closed form, H its associated operator.

All spatial integrals use normalized Haar measure. LC475 owns a jointly measurable phi, its L4 spatial version almost surely, the multiplication realization of V, and strong Q continuity of U_t=exp(-itH). The Q norm is h[psi]+97||psi||². No change to C, S, the cone, normal ordering, interaction or Fock representation occurs here.

## 2. The free density as a bounded annihilation map

For finite oscillator vectors define

    (A psi)(x)=sum_(n in Lambda) sqrt(omega_n) a_n psi exp(in.x).

Spatial Parseval and the occupation definition of K give exactly

    ||A psi||²_(L2(T2;Fock))=||K^1/2 psi||².             (1)

Finite oscillator vectors are a core for this explicit free square-root form. Hence A extends uniquely to D(K^1/2) with (1). Equivalently its partial mode sums are Cauchy in L2(T2;Fock). This does not assert the point operator c(x) exists on Q for each fixed x.

For bounded measurable complex f, set

    k_f(psi,chi)=integral f(x)<A psi(x),A chi(x)> dx.

Then

    |k_f(psi,chi)| <= ||f||inf ||K^1/2 psi|| ||K^1/2 chi||. (2)

For f>=0 this form is positive. Its diagonal spatial density is integrable; it has no vacuum pair-creation component. In one-particle notation it is the second-quantized quadratic form of Omega^1/2 P f P Omega^1/2, where P is the existing cone projection. There is no new admission projection.

## 3. The interaction density uses the existing lower-bound shift

The pointwise identity is

    w(x):=v(x)+96=(phi(x)^2-3C)^2/4+96-(3/2)C² >=0.     (3)

Thus integral w=W as multiplication functions almost surely. For psi,chi in Q define

    w_f(psi,chi)=integral_Gaussian conjugate(psi)
                     [integral f(x) w(x) dx] chi dmu.

Tonelli and weighted Cauchy-Schwarz justify this expression and give

    |w_f(psi,chi)| <= ||f||inf ||W^1/2 psi|| ||W^1/2 chi||. (4)

No assertion that w_f sends Q into the underlying Hilbert space is needed. It is a form on Q. The constant96 is the already fixed proof shift from LC475/483, not a new counterterm in H and not a claim that its value is canonical or minimal.

Define e_f=k_f+w_f. Combining (2)-(4),

    |e_f(psi,chi)| <= ||f||inf E[psi]^1/2 E[chi]^1/2,
    E[psi]=||K^1/2 psi||²+||W^1/2 psi||²,
    e_1=h+96< , >.                                    (5)

The form is positive for f>=0 and satisfies e_conjugate(f)(chi,psi)=conjugate(e_f(psi,chi)). It is continuous on the unchanged full Q.

For fixed psi,chi its spatial density is L1: the free part follows from (1), and the Gaussian average of w(x)conjugate(psi)chi follows from (3)-(4). Hence E(B)=e_(indicator B) is a weakly countably additive form-valued measure, absolutely continuous with respect to spatial Haar measure. Its diagonal measures are finite and positive; total variation of a mixed measure is bounded by E[psi]^1/2 E[chi]^1/2. This is not a normalized probability measure or a bounded-operator POVM on the original Hilbert norm. It is an energy form measure on Q.

## 4. Same-action relation and cutoff agreement

At a symmetric finite Fourier cutoff use the inherited fields q_N,p_N. Put

    c_N(x)=(Omega q_N(x)+i p_N(x))/sqrt2
          =sum sqrt(omega_n) a_n exp(in.x).

Free-vacuum Wick ordering gives the exact operator-polynomial identity

    :(p_N²+(Omega q_N)²):/2 = c_N dagger c_N.            (6)

The aa and a-dagger-a-dagger terms cancel, and normal ordering removes the finite vacuum contraction. The original free density in LC483 is instead

    :(p_N²+(q_x,N)²-(q_z,N)²):/2.

Its spatial integral equals K_N, just as (6) does, because Omega² has symbol k²-l² on the admitted modes. Let delta_N be (6) minus that original density. Its spatial mean vanishes **as an operator polynomial**. On the mean-zero spatial Fourier modes define

    B_N=grad Delta^-1 delta_N,  div B_N=delta_N.         (7)

Thus the observable change is an exact nonlocal divergence improvement at finite cutoff. Both densities use the same Wick interaction and the same added proof constant96; these terms cancel in their difference. Equation(7) authenticates the action relation without pretending that the original local composite extends to Q.

The improvement uses Omega and the spatial inverse Laplacian and is nonlocal. It retains the supplied positive-frequency split, observer time, cone and torus geometry. No covariance or canonical observer independence follows.

For bounded f the interaction smeared cutoff v_N,f converges in Gaussian L2 to v_f: the LC455 pointwise Wick covariance estimate, integrated with |f|<=||f||inf, gives

    ||v_N,f-v_f||_2 <= ||f||inf sqrt((3/2)(C^4-C_N^4)).  (8)

Finite oscillator polynomials lie in L4, so (8) proves convergence of their interaction matrix elements. The free term converges for all D(K^1/2) vectors by (1). **No convergence of the interaction cutoff forms on all Q is asserted.** The full-Q form in (5) is constructed directly from the limiting multiplication field.

The old countersequence chi_n=a_(n,n-1) dagger a_(-n,2-n) dagger|0> has exactly zero vacuum matrix element for the new e_f: the free term preserves particle number, the Wick quartic creates four particles from the vacuum, and the proof constant creates none. The old local density still has its nonzero diverging coefficient. This explains the changed-observable recovery and leaves LC483 intact.

## 5. Conserved total and a distributional longitudinal flux

For arbitrary psi,chi in Q define E_t(f)=e_f(U_t psi,U_t chi). Strong Q continuity and (5) make E_t(f) continuous in t, uniformly bounded by ||f||inf E[psi]^1/2 E[chi]^1/2. Spectral calculus gives E_t(1)=E_0(1): the shifted total energy is conserved. This also holds for mixed matrix elements by polarization.

Define the mean-zero inverse Laplacian by spatial Fourier multiplier -1/|k|² for k!=0 and0 for k=0. For compactly supported smooth time tests and smooth spatial vector tests define

    J_t = -grad Delta^-1 partial_t E_t                 (9)

as a time-and-space distribution. More explicitly, on a vector test xi(t,x),

    J(xi)=-integral E_t(Delta^-1 div partial_t xi) dt.

Since E_t(1) is constant,

    partial_t E + div J=0                              (10)

in distributions. Spatially smooth time-dependent tests follow from the same bound and strong Q continuity; no pointwise time derivative, commutator [H,e_f], or unproved operator-domain inclusion is used.

This flux is a **kinematic reconstruction** from the conserved total, not an independently derived local Noether flux. Divergence-free currents can be added. The mean-zero longitudinal convention only fixes one representative using the supplied torus metric. At finite cutoff, applying this same convention to the two energy densities in(7) gives the algebraic difference J_new-J_old=-partial_t B_N. This does not assert conservation of their truncated totals under the full interacting H. No limiting original quantum current is presumed to exist.

In particular this is weaker than a current operator at each time, microcausal stress tensor, differentiable quantum field endpoint law, or a selection rule. A Hilbert-state endpoint one-form remains a different object. Those questions must not be declared solved by(9).

## 6. Validation and continuation

The [probe](../../tests/program-focus/lc_nonlocal_energy_probe.py) and [certificate](../../lab/process/lc-nonlocal-energy-certificates.json) pass29 exact controls with four planted errors. They check Wick square completion, annihilation normalization, pair cancellation, equality of integrated free energies, the nonlocal improvement, unchanged old countersequence, and flux signs. The full-Q and countable-additivity conclusions are the analytic proofs in §§2-3, not extrapolation from a finite mode bank.

[Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-lc-nonlocal-energy-review.md) checks the infinite-domain argument and its limits. Outcome ESTABLISHED for this changed observable; Brier .0422. No Lean or external certification.

Counter495->496, Joint17->18/24, Merge18/24 unchanged, LB327 unchanged, guessed actions6 unchanged. The original bet is neither physically completed nor killed. Eight full U01 obligations remain open, U03 follow-ups deferred, E1 unspent/not ready. **B496 resumes the native fixed-coupling mixed-response estimate.** A later Joint slot must address a specified quantum endpoint or stronger action-current bridge; it should not repeat the Hamiltonian, CCR, positive density bound or the kinematic flux construction.
