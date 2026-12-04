---
title: 'Native-volume regulators: dilation exclusion and a compact rotational control'
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Classify symmetry-compatible regulator families without changing native
  density or the stationary branch.
actual_delta: No positive-volume finite native reference is invariant under complete
  temporal dilation; compact rotational regulators preserve local rotations but not
  the missing temporal gauge or global torus rotations.
class_covered: GU* K95 constant-base native metric bundle, complete temporal congruence
  or full congruence-invariant fibre sets containing an open witness neighborhood;
  unweighted native volume. Compact rotational ball is a local control, not adopted.
premises:
- explorations/conditional-build/boundary-closed-base-2026-12-03.md
- explorations/conditional-build/dirac-integrated-chain-2026-12-03.md
- explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md
source_bridge:
  status: conditional
  reason: Own-wedge construction is not the printed/completed-fermion system; SC-META-52
    does not supply a boundary prescription.
kill_condition: A finite native-volume dilation-invariant set containing the witness,
  or failure of native measure scaling, defeats the tested exclusion. Noncompact/regulator-changing
  completions remain open.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: No scientific cell, source, ledger or pillar verdict; zero
  adopted physical choices.
---

# Native-volume regulators: dilation exclusion and a compact rotational control

program_target: LB-CLASS
tier: T1
expected_delta: Test conical/dilation-invariant references against all held assumptions.
actual_delta: Exact orbit/volume obstruction, with a compact larger local symmetry control.

**ESTABLISHED:** complete temporal dilation forces infinite native fibre-weighted volume on any invariant set containing an open witness neighborhood. It also prevents a compact uniformly-nonnull reference. **RULED OUT in this class:** using a scale-invariant/conical regulator with that symmetry while retaining the previous finite unweighted native reference. **UNDETERMINED:** a selected moving reference, renormalized noncompact phase space, integrable charges or lapse/tilt classification. A smooth compact rotation-invariant control survives with a smaller symmetry, at the limits below.

```gu-typed-objects
result: regulator symmetry and native-volume obstruction
carrier: open Lorentz metric fibre Sym_n, n3 toy/n4 K95, constant base metric LAYER=ambient BRIDGE=native-metric-bundle CHIRALITY=N/A
pairing: positive volume density of indefinite native metric; not positive physical energy ON=integration_measure
real_structure: real symmetric metrics
grading: congruence orbit and shape/scale, not physical states
action_owner: repository-construction -- unweighted own-wedge action
target: invariant reference family MAP-TYPE=homomorphism
```

**GU-COMPARATOR-ROUTING — scope before inference.** INTERNAL_STRUCTURAL_ONLY; [routing](../../lab/methods/source-native-comparator-routing.md). No regulator or boundary law adopted. No global positive observer imposed; property layer is native reference integration, not physical probability. Wave2/3 follows the closed-base control; scheduled LC follows this wave at counter227.

## 1. Freeze the actual acceptance conditions

Keep the native stationary branch and a positive-volume neighborhood of y*=diag(−2,1,1,1), the native density (constant overall multiple allowed), the compact uniformly nonnull reference needed for the existing inverse bounds, and the temporal Ward proof. Test complete flows, not merely tangency at one point. A new weight, removal of a face to infinity, finite-part subtraction or selected moving section is not a free solution to these conditions. These were hypotheses of the previous estimates; failure to reuse them is not proof no different estimates exist.

## 2. The native density, not a guessed sign-weight

At constant base g, G has horizontal y and vertical trace-reversed K_y. The horizontal/vertical change from coordinates is triangular, so the density is the product. On Sym_n,

    |det K_y|^(1/2)=c_n |det y|^(-(n+1)/2),
    dnu_native=c_n |det y|^(-n/2) product_(i<=j)dy_ij.   (1)

The extra factor |det y|^(1/2) is horizontal volume. c_n is positive and constant; the trace eigenfactor1−n/2 is nonzero for n3/4. Indefiniteness does not turn this into a signed measure.

For congruence Phi_S(y)=S^T y S,

    |Jac Phi_S|=|det S|^(n+1),
    Phi_S^* dnu_native=|det S| dnu_native.              (2)

The **pure vertical** DeWitt density would instead be invariant. We do not silently substitute it. Under a simultaneous base coordinate transformation the full ambient volume is covariant; (2) concerns changing a fibre set at fixed base coordinates, as required by the held regulator.

## 3. Complete temporal dilation cannot have the held finite reference

Let D_t=diag(e^t,1,...,1), Phi_t(y)=D_t^T y D_t. This is the same flow as the natural temporal lift with its parameter reversed. Then y00 scales by e^(2t), and native fibre volume scales by e^t.

Choose a small positive-measure subset U of the witness neighborhood with −y00 in[c,d],0<c<d. Select h with e^(2h)>d/c. If V is invariant under all Phi_t and contains U, the disjoint sets Phi_(kh)(U), k=0,1,..., lie inside V and have measures e^(kh)nu(U). Their sum diverges. Hence nu(V)=infinity. The opposite orbit approaches y00=0 and the forward orbit is unbounded. At the diagonal witness q(dt)=y^00=−(1/2)e^(−2t) approaches0, so no uniform nonnull inverse bound survives along the complete orbit.

This proves the exclusion analytically for n3 and n4. The exact probe confirms the native density/Jacobian exponents and shell inequalities. A bounded time-window or clipped cone restores finite volume by restoring a non-invariant face. Even using only vertical DeWitt measure would give infinitely many equal-measure disjoint shells, not a finite cure. No stationary branch is re-solved or replaced.

Ordinary scalar cones y -> lambda y are a different flow: (1) scales their native volume by lambda^(n/2). The same disjoint-shell argument independently excludes a finite positive-volume scalar cone containing the witness. Do not identify scalar dilation with temporal congruence.

A regulator invariant under the full connected GL congruence action is still stronger: congruence is transitive on the Lorentz-signature fibre, so any nonempty invariant open set is the full signature component. Ratios cannot cut a proper fully invariant open region. This also does not remove the fixed-clock null locus or supply a finite native volume. Partial conical families not containing complete temporal-dilation orbits are outside that exclusion and must name their actual stabilizer.

## 4. A surviving compact control, and its topology limit

Consider, solely as a declared control, the small Frobenius ball

    V_delta={y: ||y−y*||_F²<=delta²}.

For sufficiently small delta it lies in the owned witness neighborhood. It uses the native density without a weight, so the pointwise stationary branch and native-volume spatial regularity estimate extend by the same positive-integral argument; products of intervals were sufficient, not essential to positivity of W_ss. The highest Ward boundary-order proof still has a fixed smooth face and no added temporal derivatives. The inherited metric stationarity is the original integrated-base argument, not a new pointwise metric Euler assertion. The round region is invariant under S=diag(1,R), R in SO(n−1); at its center any infinitesimal affine stabilizer must fix y*, and preservation of the ball requires an Euclidean-orthogonal congruence action. The intersection is the spatial rotation algebra so(n−1), dimension1/3 for n3/4. Temporal dilation fails to fix its center. Noncompact boosts preserving y* fix the center but fail to preserve its Euclidean Frobenius ball.

This enlarges the **local affine** natural-lift subgroup over an unquotiented base: translations plus spatial rotations, dimension n+(n−1)(n−2)/2. It does not produce arbitrary local gauge functions. On the fixed spatial torus from B0, continuous rotations do not descend through the lattice; only lattice-preserving discrete rotations may remain. Thus the connected **global** group on that same torus is still R×T^(n−1). This control does not meet a demand for a larger global torus subgroup. It is not a scale-invariant regulator and is not an adopted boundary prescription. Discrete stabilizers and shape families beyond these are not classified.

Uniformly nonnull dt is not a nonnull boundary conormal assumption. A round face can have mixed or null normal type; no P_normal inverse, ellipticity or Witten boundary condition is inferred.

This countercontrol is important: failure of a coordinate box does not rule out every compact symmetry-compatible boundary. In particular it does not yet trigger the proposed null-boundary detour.

## 5. Decision and exact survivors

The conical/full-dilation route is killed only with finite native reference and witness assumptions retained. Enlarging the local rotational subgroup is possible without changing density; recovering temporal gauge through this route is not established. A covariantly transported boundary/embedding, asymptotic decay/renormalization, or an actually different derived reference is UNDETERMINED and would carry additional input. Merely choosing a nonconstant weight cannot reuse the old stationary branch (wave2 physical-state owner).

Signature-specific: the branch/witness and K95 ambient construction are held; congruence Jacobian, disjoint-shell argument and local compact-control algebra do not depend on the particular inertia beyond the stated open nondegenerate signature component. Toy/full exact checks and limited Lean scale arithmetic support the written argument; no measure-theory theorem or phase-space completion is machine-proved. Linkage: native measure and regulator control both canonical estimates and admissible symmetries; neither delivers physical positivity or Einstein scale. No choice, source, ledger or pillar change.
