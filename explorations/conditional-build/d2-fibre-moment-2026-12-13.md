---
title: D2 fibre integration reduces to a shape moment
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T2
expected_delta: Reduce the native leading metric4 fibre integral and classify noncancellation without choosing a regulator
actual_delta: ESTABLISHED ray reduction and generic noncancellation; unspecified-regulator value UNDETERMINED
class_covered: Same D2 own-wedge analytic zero-matter germ, K95, native density, compact fixed fibre regulators
premises:
- explorations/conditional-build/d2-metric-fourth-2026-12-13.md
- explorations/conditional-build/d2-principal-order-2026-12-13.md
source_bridge:
  status: conditional
  reason: Existing conditional D2 construction only, no SOURCE action identification
kill_condition: No scientific-class kill; exact coefficient and regulator scope only
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# Ray scaling cannot remove the leading term; shape integration can matter

program_target: LB-CLASS

tier: T2

expected_delta: exact native density, ray reduction, sign test and structural noncancellation.

actual_delta: ESTABLISHED shape-moment formula, exact sign changes and topological generic noncancellation; actual unspecified regulator and universal full-matrix noncancellation UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Coefficient mathematics, not energy, physical state, SOURCE or a class-C membership verdict.

Basis `036c696e799e54a72859280016eadfd2c18b26fc`. [Criteria and forecast](../../lab/process/d2-fibre-moment-preregistration-2026-12-13.json) published at `a4a0f11cd` before computation. Ordinary B350/LB218. The preceding [metric4 result](d2-metric-fourth-2026-12-13.md) changed the comparison: the local coefficient exists; integration is the next owned obligation. The broader class-hosting alternatives still lack their maps in [readiness §4a](../../lab/process/drift-followup-2026-12-11.md). No Tier1, packet, bet, cap or priority change; next LC is due at351.

## 1. Objects and limits

```gu-typed-objects
result: leading metric4 fibre coefficient and its regulator dependence
carrier: g(x), ambient independent T(x,y), independent bars, zero matter; K95 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: native real trace divided by128 and native coordinate volume; not a physical norm ON=local-coefficient-tests
real_structure: same epsilon1 real D2 own-wedge germ
grading: base derivative order4 and leading h order; no mode or generation count
action_owner: repository-construction -- D2 Sw+SF, original density and fibre boundary C13 retained
target: fibre integral of q1=-(39/2)B for base-only metric amplitudes MAP-TYPE=intertwiner
```

The [D2 functional](d2-common-functional-2026-12-08.md) admits a fixed relatively compact product regulator. No member is selected here. Base tests cannot be localized in y. C13 has metric-Hessian base order at most3 and cannot change the order4 term. The result concerns the primitive Hessian with T varied independently, not an eliminated metric action. The four negative differentiation directions are not fields being removed by integration.

Let y have signature (1 negative,3 positive), yi=y^-1, and use ten independent symmetric-matrix coordinates, off-diagonal entries once. Write

```
K_y(u,v)=tr(yi u yi v)-(1/2)tr(yi u)tr(yi v),
G_y=diag(y,K_y),
Omega_mu,nu(p)=R_mu,nu(p)^T y+y R_mu,nu(p),
B_y,xi(p,r)=(1/2)y^(mu rho)y^(nu sigma)
                         K_y(Omega_mu,nu(p),Omega_rho,sigma(r)).
```

R is the already-owned linearized curvature of g0=eta for fixed base covector xi. The preceding owner establishes q1=-(39/2)B and Q(h)=h q1+O(h^3). We do not replay its Clifford proof.

## 2. Native determinant and the ray formula — ESTABLISHED

In these coordinate conventions,

```
det K_y=-64(det y)^(-5),
det G_y=-64(det y)^(-4),
sqrt(abs(det G_y))=8 abs(det y)^(-2).
```

Proof: at diagonal y, six off-diagonal entries contribute factors2/(y_i y_j); the diagonal block is diag(1/y_i)[I-(1/2)11^T]diag(1/y_i), whose middle determinant is -1. The resulting product is -64(det y)^-5. Under y->P^T y P, the Sym4 coordinate map has determinant(det P)^5 and K pulls back naturally. This extends the identity to every nondegenerate real symmetric y by congruence. The exact probe checks the diagonal formula, symbolic shear covariance and the congruence determinant exponent. This is the ambient coordinate volume, not the induced fibre volume alone.

For c>0, Omega_cy=c Omega_y, K_cy=c^-2 K_y and B_cy=c^-2 B_y. The ambient density scales c^-8 and the ten-coordinate Lebesgue measure c^10. Thus the leading integrated coefficient is unchanged by a common dilation V->cV.

Define r=abs(det y)^(1/4), s=y/r, and Sigma={s: det s=-1, signature(1,3)}. This uses the existing determinant; no auxiliary norm is adopted. Let E be the coordinate Euler vector field. On Sigma set d_sigma=i_E(d^10y), with positive induced orientation. For F(r,s)=rs,

```
F^*(d^10y)=r^9 dr d_sigma,
q1,V(p,r_amplitude)=-156 integral_Sigma ell_V(s) B_s,xi(p,r_amplitude) d_sigma,
ell_V(s)=integral_{r>0:rs in V} dr/r.
```

The amplitude r_amplitude is distinct from the radial coordinate. For a ray interval a(s)<r<b(s), ell=log(b/a). For multiple intervals, widths add. The identity also holds for bounded measurable V with closure inside the Lorentz-signature component. Compactness prevents r=0 or fibre-degeneracy divergences. No integral over the entire unbounded fibre is licensed.

**Consequence:** uniform radial dilation does not change this leading coefficient. Radial width and shape weights still do. This is not a scale invariance of the full action or a statement about the full finite-h integrand.

## 3. Exact fixed tilted family — ESTABLISHED

The family, fixed before computing, is

```
y(w)=[[-2,w,0,0],[w,3,0,0],[0,0,5,0],[0,0,0,7]],
xi=e0, p=r_amplitude=p11, w real.
```

Its determinant is -35(6+w^2); the 01 block has one eigenvalue of each sign for every w. Only Omega01 is nonzero, with 01 block [[w,1/2],[1/2,w]]. Its y-trace is zero. Including the off-diagonal inverse-metric contractions gives

```
B(w)=(1/2-2w^2)/(6+w^2)^2,
q1(w)=39(4w^2-1)/[4(6+w^2)^2].
```

| Fixed control | q1 |
|---|---:|
| w=0 | -13/48, previous native witness |
| w=1 | 117/196 |
| w=+/-1/2 | 0 for this scalar component |

Normalization to det=-1 multiplies B by a positive ray factor; the sign change persists on Sigma. Positive integration density therefore supplies no fixed-sign argument for this component. A zero of this component says nothing about cancellation of the full ten-amplitude coefficient matrix. No cancelling regulator is constructed or selected.

## 4. What noncancellation can actually be proved — ESTABLISHED

Fix any compact smooth shape patch K with nonempty interior inside Sigma and a smooth positive inner radius a(s), both held fixed while comparing **all** smooth positive ray widths ell on K. This is a comparison of density moments, not a physical choice or a new boundary realization. Ray tubes over a patch can have corners: the moment integral is valid there as a compact piecewise-smooth integral, but this does not replace the smooth-boundary hypothesis of the upstream analytic owner. For that smooth-boundary class, keep smooth endcaps fixed outside a smaller interior patch and vary only its ray-transverse boundary by compactly supported smooth profile perturbations. The same nonzero-functional argument below applies to this local smooth family, with the unchanged remainder of the domain contributing a fixed constant. No boundary term is discarded.

For xi=e0,p11, the rational coefficient B is real analytic on Sigma and is not identically zero (the w=0 control). Sigma is connected: congruence is transitive and an orientation-reversing element of its Lorentz stabilizer identifies the two GL components; determinant normalization preserves this connected orbit. The real analytic identity principle therefore makes B nonzero on some open subset of every full-dimensional patch K.

Equip C-infinity(K), consisting of functions smooth through its boundary, with its usual C-infinity Frechet topology. Hence L(ell)=integral_K ell B d_sigma is a nonzero continuous linear functional on those profiles. Its kernel is a closed codimension-one hyperplane. On the open cone ell>0, L!=0 is relatively open and dense: at a zero profile, a small smooth bump supported where B has one strict sign changes L while retaining positivity. This proof does not choose that bump as the program's regulator. It classifies the entire declared profile class. If B has one strict sign across K, the intersection with the zero hyperplane is empty; no existence of a cancelling profile is claimed.

Thus generic profiles give a nonzero scalar metric4 moment and therefore a nonzero full metric4 matrix. “Generic” means this precise topology, **not** probability, naturalness, regulator independence, or a conclusion about the unselected V. The zero hyperplane refers to this scalar functional only, not to the full-matrix cancellation locus. No count of physical choices follows.

## 5. Finite coupling, remaining obligation, and changed picture

For a fixed compact V, the owned analytic germ gives a uniform cubic remainder under the continuous integral functional (the prior compact-seminorm majorant):

```
Q_V(h)=h q1,V+R_V(h),  |R_V(h)| <= C_V,rho |h|^3,
0<|h|<min(rho,sqrt(|q1,V|/(2 C_V,rho))) => Q_V(h)!=0,
```

when q1,V!=0 and C_V,rho>0. If the remainder bound is zero, nonvanishing is immediate throughout the controlled interval. Constants are conditional symbolic bounds from the existing germ on that compact V, not computed numerical radii or claims at kappa12. For each fixed smooth regulator with nonzero leading moment this supplies sufficiently-small finite-h persistence; the piecewise-smooth moment controls alone are not a new analytic boundary-domain theorem. Neither the radial homogeneity nor a uniform h-window over all profiles follows for the full finite-h coefficient.

| Question | Result and exact scope |
|---|---|
| Does common radial dilation force cancellation? | ESTABLISHED: the leading integral is unchanged. |
| Is the fixed p11 coefficient sign-definite over the fibre? | ESTABLISHED: the exact tilted family has both signs. |
| Does leading metric4 survive for generic allowed ray profiles? | ESTABLISHED: open dense noncancellation on each fixed full-dimensional compact shape patch. |
| Does it survive for the actual unspecified regulator, or every full matrix regulator? | UNDETERMINED: the integrated shape moment or a universal matrix noncancellation theorem is still required. |
| Does this settle class C, physical positivity or a global domain? | UNDETERMINED: the existing order convention, hosting and domain obligations remain separate. |

The missing object is now an explicit shape moment, not a ten-dimensional unidentified integral. The most informative ordinary-B continuation is a structural test for whether the **full** matrix admits a sign-definite contraction on the existing regulator class; if no such owned discriminator is ready, return to normal class-level selection rather than sampling regulators. Next native slot is LC at counter351.

## Verification and plain-English closeout

[Exact probe](../../tests/program-focus/d2_fibre_moment_probe.py), [certificate](../../lab/process/d2-fibre-moment-certificates.json), and [independent review](../../lab/process/hostile-reviews/2026-12-13-d2-fibre-moment-review.md). Nineteen grouped exact controls and three planted failures cover coordinate-volume normalization, shear covariance, complete two-form contraction, sign, scaling and radial width. Genericity and the compact-uniform analytic consequence are proofs above, not finite sampling. Main forecast E/R/U=.75/.05/.20; ESTABLISHED score .105 under the ledger's sum-squared convention.

**Plain English.** The fourth-order term survives fibre integration for a precisely defined generic class of the already-allowed regulators. Overall fibre scaling cannot remove it, but changing shape weights can affect its value: one tested component genuinely changes sign. This supplies a stronger structural statement without choosing a regulator or proving universal noncancellation. The next useful question is whether the whole coefficient matrix has a sign-definite contraction that would settle every regulator in the stated class; SOURCE and physical-state requirements remain unchanged.
