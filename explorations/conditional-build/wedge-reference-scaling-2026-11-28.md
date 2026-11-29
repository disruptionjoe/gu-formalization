---
title: Scale-invariant trace regularization cannot retain the leading wedge Einstein term
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: LB-CLASS
tier: T1
expected_delta: Decide whether a finite dilation-invariant regularization of native trace integration can supply a nonzero leading Einstein coefficient.
actual_delta: Every finite linear dilation-invariant functional kills the leading Einstein and sixth-order weights. A minimal invariant extension exists with a free weight-zero value, but no positive finite extension exists; admitting a one-end cutoff forces a logarithmic dilation defect. Observer-dependent references and anomalous schemes remain open.
class_covered: Finite-valued linear extensions of native trace Haar integration on explicitly declared function domains, invariant under fixed active scale dilation; existing leading own-wedge K95 homogeneous coefficient functions. No measure, continuity, Fubini or full theory symmetry is inferred.
premises:
- explorations/conditional-build/wedge-shape-factorization-2026-11-28.md
- explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- GEOMETER-VS-PHYSICS-OBJECTS.md
source_bridge:
  status: conditional
  reason: Native K95 coefficient weights belong to the existing leading GUstar reduction. Fixed active dilation invariance of a finite regularization is a tested repair property, not a source-required law, canonicity theorem or spacetime covariance requirement.
kill_condition: Exclude a nonzero leading Einstein coefficient from this finite linear fixed-dilation-invariant regularization class. Do not exclude observer-dependent references, scale anomalies, quantum induction, nonleading resummation or other source constructions.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
internal_target: WEDGE-INVARIANT-TRACE-REFERENCE
internal_target_verdict: nonzero Einstein coefficient impossible in the stated regularization class
canon_verdict_change: none
---

# Scale-invariant trace regularization cannot retain the leading wedge Einstein term

```yaml
program_target: LB-CLASS
tier: T1
expected_delta: Test native trace regularization as a source of the leading Einstein coefficient.
actual_delta: Nonzero scale weights vanish under a finite invariant functional; one-end cutoffs require an anomaly, and positive finite native extensions do not exist.
```

## Result and scope

**A regularization that keeps fixed fibre-scale dilation invariance cannot
produce the nonzero Einstein coefficient sought in the leading wedge repair.**
It also kills the sixth-derivative coefficient; it leaves the curvature-square
weight unconstrained. Thus removing the higher derivative weight in this way
does not recover Einstein gravity: it removes its leading coefficient too.

This does **not** prove that every canonical or observer-supplied reference
fails. Fixed active dilation invariance is stronger than coordinate covariance.
A reference transforming with the observer, an anomalous finite part, or a
nonleading/quantum completion can evade it. None is installed here.

| State | Finding |
|---|---|
| ESTABLISHED | The leading native coefficient weights are +1, 0, −1 for Einstein, algebraic curvature-square, and mixed sixth-order terms. |
| RULED OUT within scope | A finite linear invariant regularization of those coefficients with nonzero Einstein moment. |
| ESTABLISHED | Minimal signed invariant extensions exist; their weight-zero normalization is free. Positive finite extensions agreeing with native compact tests do not exist. |
| ESTABLISHED | Any finite linear extension admitting a smooth one-end cutoff has a compulsory logarithmic dilation defect on that cutoff. |
| NOT MODELED / UNDETERMINED | Source-selected reference, full-fibre physical action, observed Newton constant, regularized gauge/current composition, quantum or finite-kappa rescue. |

Weakest physical link: the regularization and leading reduction are not source
selected. Source-necessary exclusion: absent. Class-C representativeness:
unproved. SOURCE and GU* remain INCOMPLETE; no ledger verdict changes.

```gu-typed-objects
result: native homogeneous trace coefficient regularization and end-cutoff anomaly
carrier: scalar or tensor-valued density coefficients on positive trace scale times Lorentzian metric shape LAYER=ambient BRIDGE=declared_leading_wedge_reduction CHIRALITY=N/A
pairing: native K95 trace-reversed DeWitt; finite linear functional is not a positive measure or Krein norm ON=coefficient_functions
real_structure: real positive trace coordinate and real density coefficients; complex Mellin parameter is auxiliary
grading: scale homogeneity, not Clifford or physical chirality
action_owner: repository-construction existing leading own-wedge GUstar reduction
target: leading Einstein and higher-derivative coefficients via a linear functional MAP-TYPE=homomorphism
```

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification
> `INTERNAL_STRUCTURAL_ONLY`; read [routing](../../lab/methods/source-native-comparator-routing.md).
> K95 is not K77. A scalar density is not an indefinite quadratic form.
> Fibre integration is not the source observation contraction. Plancherel
> measure on spectral parameters is not a finite position-space reference.

## 1. Owned coefficients; no new reduction

**OWNED:** [shape factorization §3](wedge-shape-factorization-2026-11-28.md)
already derives, in a normalized base frame with `y=s ybar`, `s>0`,
`|det ybar|=1`,

    K_y(dy,dy)=K_ybar(dybar,dybar)-4(d log s)^2,
    dmu_K=2 ds/s dmu_shape,       sqrt|det y|=s^2.

After horizontal density, the leading coefficients are

    E(s,ybar)=s E(ybar),  Q4(s,ybar)=Q4(ybar),
    Q6(s,ybar)=s^-1 Q6(ybar).                         (1)

The full ambient horizontal metric still contains y. Vertical scale invariance
is not a pure Weyl gauge identity of the complete action. Q4 is a tensor
curvature form off conformal support; it is not silently replaced by two
Lorentz-scalar coefficients. Q6 is retained, not discarded. Work below uses
`ds/s`; restoring the constant factor2 multiplies all trace integrals and the
end defect by2, without changing any zero statement.

## 2. Finite invariant functional: exact class theorem

Let D be a real vector space of coefficient functions closed under
`(D_c f)(s,z)=f(cs,z)` for `c>0`; z denotes arbitrary shape variables. Let
`R:D -> V` be a finite-valued real-linear map to a real vector space of
coefficients. Assume

    R(D_c f)=R(f) for every admitted f and every c>0.   (2)

Finite-valued does not mean bounded, continuous, positive or a finite measure.
If `f(s,z)=s^p a(z)` is in D, linearity gives

    (c^p-1) R(f)=0.

For real `p != 0`, choose c with `c^p != 1`; hence `R(f)=0`.
This applies directly to the entire admitted tensor coefficient function;
it needs **no product reference or iterated integration/Fubini argument**.
An unresolved shape integral cannot overturn this conclusion while (2),
linearity, finiteness and coefficient-domain membership still hold.

Applied to (1): `R(E)=0`, `R(Q6)=0`; `R(Q4)` is not fixed by (2).
At other nonzero homogeneous weights the same argument applies, including the
constant-background density weight+2 when admitted. This is a leading
coefficient theorem, not permission to exchange regularization with an infinite
expansion in kappa, curvature, or quantum loops.

**Important countercontrol:** invariant extensions do exist on a small domain.
On

    D0=C_c(R_+) direct-sum span{s^-1,1,s},

write uniquely `f=g+a_-s^-1+a_0+a_+s` and define

    R_tau(f)=integral g ds/s + tau a_0.                (3)

The sum is direct because a Laurent polynomial vanishing outside a compact
interval is identically zero. For any real tau, (3) is linear, invariant and
agrees with Haar integration on compact tests. It kills the two nonzero
weights. Thus the theorem is not 'no invariant regularization exists'. In
the full shape space the free weight-zero datum is a linear functional on
shape coefficients, not necessarily one number. Adding `log s` to an invariant
domain forces `R(1)=0`, since `D_c log s=log s+log c`.

**Positivity obstruction:** there is no positive finite R on a domain
containing `1` and all compact tests that agrees with their Haar integrals.
Choose `0<=phi<=1` compactly supported in log scale with integral b>0.
For every N, N widely separated translates have disjoint support, so their
sum is <=1. Positivity and agreement give `R(1)>=Nb`, impossible for finite
R(1). Invariance of R is not needed here. Signed regularization therefore
cannot inherit positive-measure moment inequalities without a new proof.

## 3. End cutoffs force a defect

Let h(t) be smooth, zero for sufficiently negative t and one for sufficiently
positive t; set H(s)=h(log s). For a=log c,

    D_c H-H is compactly supported,
    integral [h(t+a)-h(t)]dt = a.                    (4)

Proof: write the difference as `integral_0^a h'(t+u)du`; h' has compact
support and integral1. Or integrate over a large finite interval and use
the two endpoint constants. Both signs of a are covered.

Any finite linear extension agreeing with native integration therefore obeys

    R(D_c H)-R(H)=log c.                             (5)

Consequently an invariant extension cannot include H. This is a domain
obstruction, not merely an adjustable value of R(1). A truncation using an end
cutoff must retain a scale dependence, transform its reference, or change some
other stated premise. The unavoidable defect (5) concerns that cutoff; it
does not determine a nonzero Einstein finite part. More generally on admitted
homogeneous functions, the dilation defect is `(c^p-1)R(s^p a)`.

## 4. Mellin and Plancherel: what transfers

**LITERATURE:** Mellin/scaleless-integral and harmonic-analysis methods are
standard. No mathematical or world-novelty claim is made. The GU contribution
is the explicit applicability test to the already-owned weights and its
remaining reference burden.

For native trace Haar density,

    M(z)=integral_0^infinity s^(z-1) ds/s.

At zero convergence requires Re(z)>1; at infinity Re(z)<1. There is **no
common strip** from which the whole integral has a uniquely specified Mellin
continuation. Split at mu>0 and put p=z-1:

    integral_0^mu s^p ds/s = mu^p/p      (Re p>0),
    integral_mu^infinity s^p ds/s = -mu^p/p (Re p<0).

Continuing the two pieces separately and adding assigns zero, including a
removable zero at p=0. This is a consistent scaleless prescription, not the
analytic continuation of a previously convergent whole integral. It supplies
no nonzero Einstein coefficient. Independent finite subtractions can change
values; then the invariance/normalization and observer data must be declared.
For comparison, the standard scaling argument for scaleless dimensional
integrals is given in [Abreu, Britto and Duhr 2022 §1.1](https://arxiv.org/abs/2203.13014).
That momentum-space prescription is not imported as a GU action measure.

The [van den Ban–Schlichtkrull Plancherel formula](https://arxiv.org/abs/math/0107063)
and its [representation-theoretic decomposition](https://arxiv.org/abs/math/0111304)
concern Schwartz/L2 spectral decomposition on reductive symmetric spaces.
Already on the trace factor `t=log s`, `1,e^t,e^-t` are not L2(R,dt);
`e^t` and `e^-t` are not tempered distributions on the full real t axis.
Fourier/Plancherel transformation therefore does not itself integrate these
coefficient functions to finite numbers. A declared distributional extension,
domain and renormalized evaluation would be needed and would face (2)–(5)
if it claims those properties. No claim is made that every symmetric-space
Plancherel component is non-tempered, or that Krein solutions inherit a
positive physical Plancherel norm.

Arthur-type truncation is not carried out: no arithmetic quotient or actual
native truncation datum has been selected. Independent schemes agreeing only
because both set scaleless integrals to zero would not supply a Newton scale.
Indefinite theta, arithmetic quotients and property(T) remain typed proposals,
not evidence. This does not exclude future source-backed constructions.

## 5. Countercontrols and surviving reference routes

`R_observer(f)=f(1)` has moments `(m_-1,m_0,m_1)=(1,1,1)` and is positive.
It is neither a native-Haar extension nor invariant under fixed `D_c`.
The scale1 can be specified relative to an observer section; this example does
not prove an extra dimensional scale must be freely imported. Its selection,
common gravity/gauge/fermion use and physical consequences remain unproved.
Similarly, integration on a fixed finite interval has nonzero moments and
fails (2). Transforming the interval along with a coordinate change preserves
coordinate covariance; it does not restore fixed-reference active invariance.

Thus a nonzero leading Einstein coefficient must leave the tested class via
a reference/domain, dilation defect, or changed linear/finiteness premises.
An observer-dependent or covariantly transformed rule can be natural without
satisfying (2). Do not equate 'canonical' with the particular invariance tested.
Nonleading finite-kappa resummation, nonhomogeneous data, native quantum
dimensional transmutation and additional couplings are not decided here.

## 6. Selection, verification and continuation

The retained-parent sequence already settled DAE reduction, ordinary local
gauge, literally visible frozen growth and stationary positive/passive quotient
compatibility. Repeating them is consumed. Same-wedge nonzero matter and its
physical dual/readout are not yet owned; unrestricted independent-bar current
freedom is already in [native on-shell current](native-onshell-current-2026-11-28.md).
All-real vacuum parity is consistent nonlinearly. Odd quadratic backreaction
alone does not decide a physical quotient without a complete receiver.
This wave pivots to the independent shared-reference prerequisite.

Exact probe and finite Lean cover scaling algebra, explicit Mellin and cutoff
controls and the finite core of the defects. The functional-domain, positivity
and native transfer arguments require independent written review; Lean does
not formalize the integrals or the full GU reduction. Internal reviews are
not external expert verification. No new physical choices or predictions.

Next scientific slot follows the existing LC cadence. For the subsequent B
selection, compare source2+1 physical current descent with an actual
observer-dependent common-reference composition test; do not repeat invariant
moment arithmetic or choose a finite part merely to recover gravity.
