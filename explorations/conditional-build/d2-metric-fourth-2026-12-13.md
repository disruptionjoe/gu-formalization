---
title: D2 fourth-order metric coefficient on the own-wedge stationary germ
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T2
expected_delta: Evaluate the native metric degree4 coefficient on Tstar and control its analytic remainder
actual_delta: ESTABLISHED nonzero local order-h coefficient and small-h persistence; fixed fibre-integrated sharpness UNDETERMINED
class_covered: Existing D2 epsilon1 primitives on own-wedge zero-matter germ, native density and fixed compact product regulator, held K95
premises:
- explorations/conditional-build/d2-principal-order-2026-12-13.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Same conditional D2 construction, no authenticated SOURCE action or global realization
kill_condition: No scientific-class kill; test coefficient formula and scope only
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# The local metric fourth-order coefficient survives; its integrated value is a separate object

program_target: LB-CLASS

tier: T2

expected_delta: exact native metric principal coefficient, analytic finite-h control and integration scope.

actual_delta: ESTABLISHED local coefficient and small-h nonvanishing; fixed-regulator integrated sharpness UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Primitive D2, eliminated metric equations, W2 and printed dynamics remain distinct. No coefficient sign is a physical-energy statement.

Basis `58bb29b7bde534e7baa0a43400cfa7c34461d460`; [criteria and forecast](../../lab/process/d2-metric-fourth-preregistration-2026-12-13.json) published at `870105e2f` before computation. Ordinary B counter349, LB217. No newly ready packet or Tier1 acceptance supersedes the local U01 continuation. The previous run supplied mixed degree3 but left this contraction; broad C-hosting and observed-domain alternatives still lack the maps named in the [readiness audit](../../lab/process/drift-followup-2026-12-11.md). No cell, grade, ledger, cap, bet or physical-choice change.

## 1. Same construction and exact branch input

```gu-typed-objects
result: degree4 primitive metric coefficient on the convergent own-wedge germ
carrier: g on X4, independent ambient primary-minus T and independent fermion bars; zero matter LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: original real trace/top form, trace divided by128 for reporting ON=local-coefficient-tests
real_structure: K95 and native primary-minus real form, epsilon=1 local chart
grading: base derivative order, Clifford parity and analytic h order; not physical counts
action_owner: repository-construction -- existing D2 Sw+SF, T independent when varying g
target: primitive gg coefficient before fixed fibre integration MAP-TYPE=intertwiner
```

Reuse the [primitive order owner](d2-principal-order-2026-12-13.md), including its correction: base-compact p(x) is not fibre-compact. The fibre-boundary C13 stays in the original integrated action. Its metric Hessian has degree at most3 and cannot alter the degree4 coefficient studied here. No moving exterior, admitted state domain or new regulator is constructed.

The own-wedge equation, [dynamics §2](wedge-shiab-dynamics-2026-11-27.md), is

```
t+h[J+Pt+N(t,t)]=0,   Tstar(h)=h T1+h^2 T2+...,
T1=-J=Einstein_G,  T2=PJ.
```

The native Ricci endomorphism has eigenvalue1/4 on the four horizontal directions plus the vertical trace, and -5/4 on the nine vertical traceless directions; scalar curvature is -10. Thus T1 is the Clifford-vector one-form with coefficient21/4 on horizontal+trace and15/4 on traceless vertical. This is exact native geometry, not a W2 root coefficient. Affine homogeneous transport extends it to every y of the held signature. The same-action analytic germ and compact-seminorm convergence are already owned; only their geometric/IFT mechanism is reused from [homogeneous analysis](source-action-homogeneous-analytic-vacuum-2026-11-25.md), not W2's different residual tensors.

## 2. The coefficient is a curvature-action norm, with an indefinite pairing

Let b_y(p,xi) be the second-base-jet reference spin-connection symbol from the previous owner. Its metric4 bilinear coefficient, holding T independently fixed in the primitive Hessian, is

```
Q_y,h(p,r) = [2 Re tr H(b(p) Tstar(h) b(r)
                              + b(r) Tstar(h) b(p))] / (128 vol_G).
```

The quotient means the coefficient of the oriented top form, with normalized spin trace; it is not a new action normalization, norm or state law. Reported signs use the original Sw trace convention. The optional historical normalization `-Re I_trace/128` reverses all these signs and does not turn them into energy.

Define the already-owned curvature-action tensor

```
Omega_mu,nu(p,xi) = transpose(R_mu,nu^(2)) y + y R_mu,nu^(2),
R_mu,nu^(2)=xi_mu gamma_nu(p,xi)-xi_nu gamma_mu(p,xi).
```

It is vertical trace-free because `tr(y^-1 Omega)=2 tr(R^(2))=0`. With the native K_y and y inverse, set

```
B_y,xi(p,r) = (1/2) y^{mu rho} y^{nu sigma}
                    K_y(Omega_mu,nu(p),Omega_rho,sigma(r)).
```

**ESTABLISHED:** the leading coefficient is the exact tensor identity

```
Q_y,h(p,r) = -(39/2) h B_y,xi(p,r) + O(h^3).
```

This is not a positive norm: the ambient form is indefinite. No sign-definite claim is made over all covectors, metric amplitudes or fibres.

### Complete algebraic verification

In an orthonormal adapted frame, the carrier of Omega is `Lambda2 H* tensor V0`, dimension6 times9=54, where V0 is the traceless vertical space. For a single component Omega_mu,nu^a=1, the spin one-form is

```
b_mu = -gamma_nu,a/(4 m_nu),
b_nu = +gamma_mu,a/(4 m_mu),
b_a  = m_a gamma_mu,nu/(4 m_mu m_nu).
```

Here m_i are diagonal frame metric entries; a is vertical traceless. Insert T1 above and the native Hodge/Clifford H. Every diagonal coefficient is `-(39/2)m_a/(m_mu m_nu)` and all cross coefficients vanish. The probe checks **all1485 independent symmetric pairs** on this54-dimensional carrier, with exact wedge signs, Clifford multiplication and inverse-metric Hodge factors. This exhaustive finite bilinear identity plus tensorial naturality proves the formula for all Omega of this type, including the smaller image actually supplied by the primitive metric symbol. It is not extrapolation from selected metric amplitudes.

An independent ordered-word calculation gives the diagonal coefficient before inserting the native eigenvalues:
`-[sum_k lambda_k/2-lambda_mu-lambda_nu] m_a/(m_mu m_nu)`.
Here sum lambda=60 and both horizontal eigenvalues are21/4, giving `-(30-21/2)=-39/2`. This supplies a separate normalization check on the exhaustive probe.

The trace direction contributes to the coefficient even though Omega itself is trace-free. Replacing its21/4 with15/4 changes the answer and is detected. No hidden trace-field elimination has occurred.

## 3. Fixed native controls and what their signs mean

The twelve point/covector controls were frozen before computation. Each uses all ten symmetric metric amplitudes in order `(00,01,02,03,11,12,13,22,23,33)`. Both direct Clifford contraction and the geometric formula are evaluated independently. Inertia is certified by exact rational congruence, not approximate eigenvalues.

| Fibre point | xi | Rank | Inertia (+,-,0) of order-h coefficient |
|---|---|---:|---|
|y=eta|all four registered covectors|0|(0,0,10)|
|diag(-2,3,5,7)|(1,0,0,0)|6|(0,6,4)|
|same|(0,1,0,0)|6|(2,4,4)|
|same|(1,1,0,0)|6|(0,6,4)|
|same|(1,2,3,0)|6|(2,4,4)|
|diag(-3,2,4,9)|(1,0,0,0)|6|(0,6,4)|
|same|(0,1,0,0)|6|(2,4,4)|
|same|(1,1,0,0)|6|(2,4,4)|
|same|(1,2,3,0)|6|(2,4,4)|

The four null amplitudes in these rank6 controls are the linearized base-diffeomorphism **symbol** kernel `p=xi tensor v+v tensor xi`. They are not a completed canonical constraint classification or proof that four physical modes have been removed. The abstract B form may have additional degeneracies elsewhere; the table is not a global rank classification.

For the original fixed test y=diag(-2,3,5,7), xi=(1,0,0,0), p=r with p11=1,

```
Omega_01^(01)=1/2,
K_y(Omega_01,Omega_01)=-1/12,
y^{00}y^{11}=-1/6,
B(p,p)=1/72,
Q_y,h(p,p)=-(13/48)h+O(h^3).
```

Thus the local fourth-order coefficient is genuinely nonzero at sufficiently small positive h, on the actual convergent stationary germ. It is not merely allowed by a jet bound. The coefficient is zero at the observer-section control; restriction there still cannot settle the ambient primitive equation.

## 4. Why there is no h^2 term, and a finite-h bound

Let tau be Clifford parity. The compatible reference B has even Clifford grade, H has odd grade3, J is odd, P reverses parity, and N has parity `1+parity(input1)+parity(input2)`. The full real invariant space is tau-stable. Applying tau to the own-wedge equation shows that tau t(h) solves the equation at -h. Uniqueness of the local analytic germ gives

```
tau t(h)=t(-h).
```

The linear functional L_y,xi,p,r(T) defining Q has one odd H and two even b factors. Its real full-Dirac trace therefore vanishes on even T: `L(tau T)=-L(T)`. Hence `Q(-h)=-Q(h)` and every even Taylor coefficient vanishes. In particular the already-owned even T2=PJ cannot contribute. This protects these orders of this coefficient only; it is not an identity linking the other printed-system resonance or boundary-parity results.

Use any already-admitted finite-dimensional auxiliary norm and its own-wedge bounds s,k,n, with majorant m and radius r from the analytic owner. These are analytical control constants, not energy or a physical state. For0<|h|<rho<r,

```
||Tstar-hT1-h^2T2|| <= m(rho)(|h|/rho)^3,
|Q(h)-h q1| <= ||L|| m(rho) |h|^3/rho^3.
```

If q1 is nonzero, the sufficient condition

```
0<|h|<min(rho, sqrt(|q1| rho^3/(2 ||L|| m(rho))))
```

implies `|Q(h)| >= |h q1|/2`. This is a rigorous finite-h neighbourhood statement. No numerical norm constants or numerical radius are supplied, and it makes **no kappa12 or kappa1 claim**. Compact homogeneous transport gives the analogous bound for any fixed fibre-integrated linear functional, if its leading integral is nonzero.

## 5. Fibre integration is not a dispensable detail

For a pre-existing fixed compact fibre regulator V, the actual base metric row uses

```
q1,V(p,r)=-(39/2) integral_V B_y,xi(p,r) vol_G,
Q_V(h)=h q1,V+O(h^3).
```

The conventional base top-form factor is stripped consistently. The retained fibre-boundary C13 contributes only lower metric order. For a specified V the bounded linear functional L_V inherits the same cubic remainder estimate and sufficient nonvanishing condition with q1,V and ||L_V||. This is the exact next consuming object.

**UNDETERMINED (fixed-regulator integrated sharpness):** the existing local existence class allows an arbitrary fixed relatively compact product regulator but does not select a numerical fibre region/integration value. No evaluated nonzero q1,V for the intended physical metric row is supplied. A nonzero local coefficient does not prove its integral cannot cancel, because p(x) cannot be localized separately in y. We neither select a small favourable region after seeing the result nor replace the original measure. The two-sided exterior's global domain is a different unsupplied object and remains outside its cap here.

This is not a claim that the integration problem is impossible. The available remedies are an exact structural noncancellation theorem for a declared already-authorized regulator class, or evaluation for an already-owned specific V. Picking a regulator to make the coefficient positive would answer a different question. Elimination of T is also a different operation: the full coupled mixed degree3 blocks can yield effective metric derivatives of different order, so primitive gg4 is not a claim that the eliminated equation is fourth order.

## 6. Results, validation and handoff

| Object | Three-state result |
|---|---|
|Leading native metric coefficient and complete54-component identity|ESTABLISHED, coefficient -39/2 times the stated indefinite quadratic form.|
|Local metric degree4 on own-wedge stationary germ|ESTABLISHED at the fixed off-section test for sufficiently small nonzero h; cubic remainder criterion explicit.|
|Odd h parity of this coefficient|ESTABLISHED from Clifford grading and analytic-germ uniqueness.|
|Fixed-regulator integrated metric sharpness|UNDETERMINED; exact leading fibre integral named above.|
|Class-C membership, global domain/current, physical gauge reduction and positivity|UNDETERMINED; no new bridge to these claims.|

[Probe](../../tests/program-focus/d2_metric_fourth_probe.py), [certificate](../../lab/process/d2-metric-fourth-certificates.json), [review](../../lab/process/hostile-reviews/2026-12-13-d2-metric-fourth-review.md). The main three-state forecast .70/.05/.25 is scored on the stated coefficient-analysis outcome. The additional .65 judgement for local nonzero leading coefficient was recorded before execution but is not scored in the three-state ledger: its complement was not partitioned between RULED OUT and UNDETERMINED, and no probabilities are imputed afterward. The prior native mixed degree3 witness is reused, not rerun as a new discovery. W2's two sheets are not this germ. No matrix-cell, ledger, SOURCE, cap, bet or physical-choice promotion follows.

Plain English: the fourth-order metric term is real on the local D2 stationary branch; it was not an overestimate left by derivative counting. Its leading coefficient has an exact geometric formula, and parity plus convergence keep it nonzero at sufficiently small finite coupling. But the metric equation integrates over the fibre, and that final integral has not been fixed or shown nonzero. The most informative next step is a regulator-independent noncancellation test for this explicit integral, before spending another run on local coefficients or calling D2 inside or outside class C.
