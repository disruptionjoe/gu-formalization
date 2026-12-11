---
title: D2 transparent exterior, branch-relative action and a nonzero embedding corner shift
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS
tier: T2
expected_delta: Extend the same moving transmission prescription and test absolute and relative boundary phase-space normalization
actual_delta: Homogeneous zero-matter exterior and fixed-domain branch subtraction are typed; an exact nonzero translation-dilation corner shift prevents identifying fixed-domain equivalence with a completed moving phase space
class_covered: Same D2 K95 action and identity transmission, bosonic homogeneous cover at sufficiently small positive inverse kappa, finite regulators before exterior limits, independent bars and natural-lift embeddings
premises:
- lab/process/d2-exterior-preregistration.json
- explorations/conditional-build/d2-boundary-realization-2026-12-11.md
- explorations/conditional-build/d2-common-functional-2026-12-08.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Same single GU* action and conditional transmission attempt; no source-selected global spinor or physical boundary state
kill_condition: None; divergent absolute background action is not a phase-space nonexistence theorem
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
---

# A relative action survives; its corner normalization is consequential

program_target: LB-CLASS

tier: T2

expected_delta: complete more of the same transparent exterior, not select a second boundary candidate.

actual_delta: ESTABLISHED branch-relative fixed-domain equivalence and an explicit moving-corner shift; full differentiable realization UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Relative actions and embedding potentials are mathematical comparators, not a positivity or gauge premise. K95 held; no new K77 calculation.

```gu-typed-objects
result: branch-relative exterior normalization and its corner variation
carrier: same D2 primitives on natural metric-bundle homogeneous cover, zero-matter background and transported regulator embeddings LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: native positive integration density and variational presymplectic potential, not physical energy ON=distinct_density_and_boundary_fields
real_structure: primary-minus bosonic geometry, independent complex dual fields; no new physical adjoint
grading: field-space and spacetime form degree, not physical degrees of freedom
action_owner: repository-construction -- unchanged own-wedge plus independent-bar D2, not printed endpoint or stationary59 polynomial
target: same-transmission exterior and relative normalization MAP-TYPE=conditional-construction
```

## Frozen selection and accounting

Basis `f6a583ffecc6fdf96ca929cebcea248a6f1c48cd`; [criteria, cost and forecast](../../lab/process/d2-exterior-preregistration.json) published at `6c6582931` before exact checks. Joe's Go resumes the exterior of the **same** selected transmission relation. This is boundary-construction wave2/3; one wave remains, no D/E or bet reset. Counter338 is not an LC slot; after this scientific wave counter339 makes the existing LC cadence due.

The new question is whether continuing the identical fields to their natural homogeneous exterior and subtracting their already-owned branch density supplies a finite variational realization. It does not repeat the finite-face cancellation. The coefficient of subtraction is fixed by the branch, not fitted to positivity or a charge. No replacement measure, norm, preparation, spinor state or second action candidate is selected. A final asymptotic/charge law remains to be constructed; these test premises do not count as a derived physical rule. Conditional specification groups and their unproved independent size remain as in wave1.

## 1. A genuine exterior background, with its precise ceiling

The [homogeneous owner](source-action-homogeneous-analytic-vacuum-2026-11-25.md), §A, proves that the flat-base native metric is homogeneous under the oriented affine group and that an isotropy-fixed adjoint tensor determines an invariant section on the homogeneous associated cover. Reuse that **geometry/transport construction**, with the actual own-wedge branch from [wedge dynamics](wedge-shiab-dynamics-2026-11-27.md), not the distinct W2 coefficient polynomial or the printed connection equation.

For its invariant value t_w(h), the extension T_h([a])=a·t_w(h) is well-defined by isotropy invariance. It gives identical finite jets in overlapping charts, so the chosen transmission relation holds across their seams. Epsilon is the inherited identity representative; independent matter and bars are zero on this background. This does not establish a global nonzero spinor perturbation bundle on the original uncovered space, nor a completed fibre-integrated primitive metric equation for arbitrary infinite-domain perturbations. The underlying invariant tensors can be transported without making that stronger claim.

Homogeneity makes the normalized bosonic scalar density ell(h) constant. The owned exact arithmetic is

```
Ric eigenvalues: 1/4 (five times), -5/4 (nine times), R=-10,
<J,J> = -[Ric^2+(5/2)R^2] = -2115/8,
ell(h) = 2115h/16 + O(h^3),       h=1/kappa.
```

Analyticity gives a sufficiently small positive interval on which ell(h)>0. No numerical interval reaching kappa12 or kappa1 is inferred. Zero matter makes the D2 action density equal to the own-wedge density on this background.

## 2. Absolute action diverges, but that is not the deciding objection

At fixed base coordinates the native fibre density is

```
nu = c_n |det y|^(-n/2) product dy_ij,
Phi_s(y)=diag(exp(s),1,1,1)^T y diag(exp(s),1,1,1),
Phi_s^*nu = exp(s) nu.
```

The [regulator owner](boundary-regulator-2026-12-03.md) supplies disjoint translated witness shells with volumes exp(k s0)nu(U), s0>0. Their sum diverges. Multiplying by a finite positive base volume and the nonzero homogeneous ell(h) proves infinite absolute action on this full-orbit exterior; its signed exhaustion is positive for small h>0. This conclusion concerns the unrenormalized background integral only. Infinite action on a stationary background does **not** establish failure of local Euler equations, relative action, currents or a phase space.

## 3. Additive branch subtraction really preserves fixed-domain equations

The D2 ambient metric uses a triangular horizontal/vertical lift with determinant one. Thus at fixed metric-bundle coordinates

```
mu = dmu_G = c_n |det y|^(-n/2) d^n x product dy_ij,
delta_g mu = 0.
```

The density also has no dependence on epsilon, varpi, Chi or barChi. At fixed h define on every finite regulator

```
L_rel(Phi) = L_D(Phi) - ell(h) mu.
```

The subtracted density is independent of **all primitive fields**. Therefore every fixed-domain Euler row and its fixed-domain variational potential/current can be kept unchanged. The primitive metric is still varied with its full connection and split-connection dependence and its fibre integral. No compact-support restriction on g is used to prove this identity. The background relative density is exactly zero, not just zero to first order in h.

This is an additive normalization of the existing functional on finite domains, not an additional interacting action. It is unlike the [slice-cocycle](slice-cocycle-2026-12-11.md) multiplicative weight, which differentiates into a new Euler term. Field-dependent subtraction would also change the rows; the probe rejects that mutation. The actual coefficient ell(h) is determined implicitly by the existing analytic branch, and no independent numerical constant is fitted.

The same measure is invariant under the **full natural base lift**. With A=partial xi, the fibre coordinate divergence is −(n+1)tr A and the density contributes n tr A; the base contributes tr A. Their sum is zero. Cross derivatives of A enter triangular Jacobian blocks and do not change this determinant. Consequently the subtracted finite-regulator volume is constant when the entire region is transported by that lift. This statement concerns the sum over the whole boundary, including time caps. It does not say each cap/corner potential is unchanged.

## 4. Exact corner shift: translation against temporal dilation

Use the owned Schur chart

```
y=[[-r^2, r w^T],[r w, S-w w^T]], r>0,
mu=rho(S) dt dr dw dS d^3x,   rho(S)=2 c_4(det S)^(-2).
```

A natural affine time translation/dilation moves the reference domain by

```
X_(a,b): t'=exp(b)t+a,       r'=exp(-b)r,
```

with w,S and spatial x unchanged. Its full Jacobian is one. On a reference time cap Sigma:t=0, take r in[r1,r2] and fixed compact spectator region. Let V0 be its cap flux volume ∫Σ i_(∂t)mu in the declared t-coordinate convention at b=0 (positive and finite for this test). For the standard kinematic moving-domain contribution

```
Theta_bg = ell integral_Sigma X^*(i_chi mu),
chi=delta X composed with X^-1,
```

pullback gives the exact field-space one-form

```
Theta_bg = ell V0 exp(-b) da,
Omega_bg = delta Theta_bg = ell V0 exp(-b) da wedge db.
```

Convention: Omega(delta1,delta2)=delta1Theta(delta2)−delta2Theta(delta1) for commuting parameter variations. The branch-relative subtraction therefore shifts this kinematic corner sector by **−ell V0 exp(-b) da wedge db**. It is nonzero even though the whole transported-volume subtraction is constant and all fixed-domain Euler rows agree.

Independent Stokes check: at a=b=0, T=partial_t and D=t partial_t−r partial_r have [T,D]=T and both preserve mu. In the (t,r) factor, i_T i_D(dt wedge dr)=r, so the corner difference is ell(r2−r1) times spectator volume. The Maurer–Cartan term delta_a chi_b−delta_b chi_a=−[chi_a,chi_b] is included. Omitting it or reversing the orientation changes the answer; exact controls check both. Contributions at initial/final caps cancel in the full action variation; this does not make the individual cap two-form zero.

This is an **explicit normalization shift in the declared kinematic embedding-potential convention**, not the complete native D2 symplectic form, a physical charge, or a first-class/gauge test. A Noether-charge corner improvement can change that convention and must be stated and checked with the full primitive potential. A field-space-exact scalar counterterm cannot cancel this nonzero curl by itself. No improvement is silently chosen here. On the growing fibre exhaustion the displayed V0 diverges; simply making the background action zero therefore does not by itself make this corner comparison finite.

## 5. What remains, and the next discriminating computation

**UNDETERMINED:** an exterior perturbation/trace domain on which the *full branch-relative primitive current and its specified corner improvement* have finite, integrable natural-lift generators and are preserved by evolution.

The first/second metric variations and native current coefficients are owned-but-uncomputed work, not missing source formulas. In particular a basic p(x)=delta g(x) with compact base support is generally nonzero over the whole noncompact fibre. Defining all perturbations to have compact ambient support would force these basic metric variations to vanish and would evade the requested class. That shortcut is not used. The invariant zero-matter background is not a proof of convergence for these perturbations.

The next concrete test is the fibre asymptotic of the same-action primitive metric Hessian/current on a nonzero compactly base-supported basic metric variation, retaining its induced connection and split-connection terms. It must be combined with an explicit corner convention, not inferred from the now-finite background relative density. A convergent coefficient or a non-canceling divergent term would genuinely distinguish the surviving exterior construction.

| Requested object | Outcome |
|---|---|
| Homogeneous zero-matter bosonic exterior and identity transmission | ESTABLISHED at associated-cover tensor scope |
| Finite unrenormalized background action | ESTABLISHED divergent in the full-orbit exterior for sufficiently small positive h |
| Additive branch-relative normalization, fixed-domain Euler/current equivalence | ESTABLISHED |
| Full natural-lift invariance of the subtracted volume | ESTABLISHED, with both base and fibre Jacobians |
| Unchanged kinematic embedding corner form after subtraction | ESTABLISHED nonzero shift, formula above; not a physical obstruction theorem |
| Full differentiable generators, tilt/trace classification, reduced signature | UNDETERMINED |
| Positive state, compatible physical current, reduced measure; MG1/MG5 gates | UNDETERMINED; gates not met |

The negative frozen fermion principal covectors are still not coefficient fields to eliminate. No reduction of them is claimed. Infinite native volume is not a probability, and subtracting an action constant does not normalize a state measure.

## Verification and closeout

[Probe](../../tests/program-focus/d2_exterior_probe.py) and [certificate](../../lab/process/d2-exterior-certificates.json):41 exact controls, including n3/n4 lift divergence, independent determinant derivative, triangular lift, native Ricci arithmetic, subtraction mutations, explicit embedding pullback, corner/Stokes sign and Maurer–Cartan check. Producer and full replay pass. One initial SymPy structural-equality assertion was replaced by an expanded zero identity; no mathematical criterion changed. Homogeneous extension and divergence are written arguments reusing their authenticated owners, not a new PDE or measure-theory formalization. [Internal T2 review](../../lab/process/hostile-reviews/d2-exterior-normalization-2026-12-11.md) is not external or Lean certification.

Overall forecast target UNDETERMINED, Brier0.06, second registered attempt for D2-boundary-realization. Regular338→339/LB209→210; boundary-construction2/3, no completed generator classification or D3 consumption. The due LC slot is next under existing cadence. No SOURCE, grade, ledger verdict, priority, second candidate, physical-state adoption or bet budget change.

**Plain English:** the same transmission construction has an actual homogeneous background exterior. Its infinite background action can be normalized away without changing the bulk equations, so infinity alone is not the obstruction. But that normalization has a nonzero moving-corner effect, which must be handled before calling the boundary generators differentiable. The next informative calculation is the full metric/current asymptotic and corner cancellation on this same exterior; tilt/trace classification remains open.
