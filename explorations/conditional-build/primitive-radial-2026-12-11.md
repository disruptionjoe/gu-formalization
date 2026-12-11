---
title: Finite radial weights of the original D2 current do not bound coupled solution amplitudes
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS
tier: T2
expected_delta: Distinguish exact primitive coefficient asymptotics from nonuniform coupled solution behavior
actual_delta: ESTABLISHED finite Laurent radial coefficient structure and exact natural-tangent controls; full exterior realization UNDETERMINED
class_covered: Original D2 local finite-jet current on homogeneous own-wedge K95 branch in fixed natural Schur tensor-spin frame; nonzero sufficiently small h, compact spectator patch
premises:
- explorations/conditional-build/d2-common-functional-2026-12-08.md
- explorations/conditional-build/boundary-phase-space-2026-12-03.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- lab/process/primitive-radial-preregistration.json
source_bridge:
  status: conditional
  reason: Same single GU* D2 action and transmission; no source-selected physical state/domain or adjoint
kill_condition: None; finite local coefficients do not prove existence or exclusion of a coupled solution domain
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
---

# Local coefficients are controlled in type; the solution-domain bound is still open

program_target: LB-CLASS
tier: T2
expected_delta: Exact primitive radial structure and a coupled geometric tangent control
actual_delta: ESTABLISHED local finite-weight theorem; full exterior UNDETERMINED

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Representation weights, parametrized actions and elementary ODE controls supply no physical state or gauge claim.

```gu-typed-objects
result: finite-weight local primitive-current structure and compensated natural tangents
carrier: original D2 primitives on own-wedge homogeneous K95 branch LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: original variational current and native density, no positive norm ON=local-jet-slots
real_structure: real geometry, independent complex spinor bars; zero-matter background
grading: finite primitive jet order, radial powers and inverse-coupling germ
action_owner: repository-construction -- unchanged D2 own-wedge plus independent-bar functional, not W2 or eliminated metric action
target: coefficient bounds versus noncompact solution-domain estimates MAP-TYPE=conditional-construction
```

## Authority and reuse

Basis8262bef86; forecast/criteria a6dc93aa5 published before exact checks. Joe's Go accepts the preceding closeout's full-current next calculation. This uses the remaining bounded exterior-followup run2/2 for that prerequisite, **not** a generator-classification dispatch without a domain. Previous boundary wave history and D/E caps are retained; no third followup is implied. Counter342 is ordinary;343 next is LC. Same realization, action, native density, state/norm nonadoption. No physical choice is added.

The previous result evaluated a formal eliminated metric coefficient. This run instead audits the original local primitive potential, whose connection part and geometric concomitant are owned in [boundary phase space](boundary-phase-space-2026-12-03.md), equations(1)–(3). It does not repeat the formal tail or assume that the two potentials agree on coupled tangents.

## 1. Finite radial weight proposition for the original local current

Fix the Schur chart

```
y(r,w,S)=diag(r,I) y(1,w,S) diag(r,I), r>0,
y(1,w,S)=[[-1,w^T],[w,S−ww^T]], S positive definite.
```

Work over a relatively compact spectator patch in (w,S), with S uniformly positive. Use the natural transported tensor-spin frame of this fixed chart. The branch t_w(h) is the finite216 invariant tensor germ already owned; it is not replaced by the W2 real59 branch.

Fix the action-derived algebraic finite-jet potential/concomitant representative of the cited boundary owner. Arbitrary improvements theta→theta+dY are not included: a freely selected Y could introduce exp(r). The theorem also applies to improvements constructed by the same finite Laurent operations, not to every possible corner convention.

**Proposition (ESTABLISHED in this declared local frame and representative).** Every coefficient of the original local primitive symplectic current, before solving differential constraints or integrating out fields, belongs to a finite sum

```
sum_(k in K) r^k C_k(h,w,S),      K finite and independent of h,
```

where the C_k are analytic germs in h with at most the finite explicit pole1/h inherited from the mass term. This is a finite-power structural statement, not an evaluated list of coefficients or a universal exponent assigned to all tangent solutions. Tangent fields and their jets occupy separate slots.

**Proof by the actual construction.**

1. The displayed congruence and its inverse have exact integer radial powers. Inverse-y entries have weights−2,−1,0; det y=−r² det S. The native density in Schur coordinates is rho(S)dr times base/spectator volume. No radial denominator other than powers of r appears.
2. The ambient metric is the triangular lift built from y,K_y and Gamma_g. On the flat-base branch the lift is the identity. The adapted coframe and its inverse have finite radial powers. Christoffel/spin connections, Clifford maps, Hodge and the declared determinant weight are finite algebraic/differential operations in these entries. The determinant weight supplies r^-1, not an exponential. Inverses used here are geometric metric/frame inverses with monomial radial determinants; no spectral or Green operator is inverted.
3. The invariant displacement t_w(h) transports in a finite tensor/adjoint representation. Its coefficients at a reference point are analytic in h, and natural transport supplies finite radial powers. Spin components are expressed in the transported spin frame; an arbitrary radially varying frame re-expression is not silently used for this coefficient statement.
4. Primitive variations use identities such as delta G^-1=−G^-1(delta G)G^-1. A finite number of variations, contractions, products and coordinate derivatives preserves the finite Laurent ring. Transforming fibre derivatives into (r,w,S) likewise uses a finite Laurent Jacobian. Base integration by parts in the geometric concomitant changes finite jet order, not this closure.
5. The original action has finite polynomial degree in T and derivatives, and explicit1/h only in its quadratic mass term. Field variations hold h fixed. Thus uncontracted current coefficients have finite-pole h germs. Some poles are removable because T_w=O(h), but universal removability for every independent connection/epsilon slot is not asserted. No solution inverse or nonlocal reduction is included in this proof.

On a fixed compact spectator patch and compact punctured h interval, this gives a bound C(h) times a finite radial power for each coefficient. It excludes an e^(-hr) remainder **inside a local coefficient slot**. If an evaluated Laurent coefficient has a nonzero leading h term, the analytic-germ argument would preserve its nonvanishing at sufficiently small h. This run does not assert that the previous eliminated-current coefficient is that same coefficient.

## 2. Exact primitive geometric tangent injection

At flat base eta, choose local vector fields

```
xi_lapse=(t,0,0,0),
xi_scale=(x1²/2,t x1,0,0).
```

Multiplying by a smooth base bump equal to1 near the test cap yields compact-base-supported generators without changing these local jets. Direct calculation gives

```
Lie_xi_lapse eta: p00=−2, other entries0,
Lie_xi_scale eta: p11=2t, other entries0,
delta Gamma^a_bc = partial_b partial_c xi^a.
```

The natural lift is Z_xi=(xi,−(partial xi)^T y−y(partial xi)). Its base and weighted-fibre divergences cancel exactly. The original geometric action is natural under this simultaneous transport. Therefore transport of the known local homogeneous solution gives exact interior solution variations on the correspondingly transported finite regulator, at finite h in the branch's local existence interval. This does not impose a natural free-boundary Euler condition or construct an infinite-domain trace space.

The connection displacement is varied by **Lie_Z^natural T_w(h)**, retaining its tensor and spin identification. It is not set to−h delta J by fiat. On the neighborhood where the bump equals1, the lapse generator is affine, so invariance of the homogeneous tensor gives its natural Lie derivative zero there. Transition-region terms are retained. The quadratic scale generator is not an affine symmetry; its connection/frame variation must be retained. At xi=partial xi=0, second derivatives still change the ambient frame, so discarding a spin commutator in a fixed frame would be incorrect.

This supplies an exact geometric tangent family, but does not evaluate the original full current on that family. Matching the basic metric jets to the prior formal diagnostic alone cannot identify the two current densities or their corner terms.

## 3. Compensated embedding is an all-h control, not a physical gauge verdict

For the already-present moving natural-lift embedding X, let pi(Phi,X)=X*Phi, interpreted with the base/fibre geometric dependencies intact. On a finite reference region the transported functional factors through these pulled-back fields. For

```
delta Phi=Lie_Z^natural Phi,      chi=delta X composed X^-1=−Z,
```

delta(X*Phi)=0 exactly. A variational potential constructed in the pulled-back fields and pulled back along pi is basic: both it and its field-space exterior derivative annihilate these vertical relabelings. This holds off shell and at finite h; the probe checks scalar and covector chain rules and rejects the wrong embedding sign.

No new action, density or edge dynamics is introduced by this parametrization identity. However identifying this potential with the **previously used native extended potential** requires its constraint/Noether/corner comparison. That comparison has not been evaluated here. Thus this is not a first-class tilt/trace theorem, a proof of zero physical charges, or cancellation of the old metric-current coefficient. It is a control which any complete comparison must respect.

## 4. Why finite coefficients do not solve the domain problem

The exact control

```
(∂r+h)u=0,  u(r)=exp(−hr), h>0
```

has finite-weight local coefficients, yet its nonzero exponential solution is not any finite Laurent sum. Indeed if a nonzero finite Laurent solution had highest exponent k, the term h a_k r^k could not be cancelled by u' (whose highest exponent is k−1), a contradiction at h!=0. The probe checks one representative Euler-annihilator weight set; this written highest-exponent proof covers every finite set. Its squared-amplitude tail is exp(−2h)/(2h), finite for each h>0, while its h0 coefficient is constant and nonintegrable. This is a declared mathematical countercontrol, not a new GU action, norm or state choice.

Accordingly the previous nonuniformity concern splits in two. **ESTABLISHED:** original local coefficients have finite radial weights in the declared frame. **UNDETERMINED:** the radial amplitudes of actual coupled solution tangents and their full current/corner integrals. Eliminating fields or solving constraints can introduce a nonlocal inverse and leave the finite-weight class. A current bound that assumes every solution is a finite-weight jet would choose the answer rather than derive a domain.

The missing exterior object remains the preserved coupled perturbation/trace domain with finite integrable generators. The shortest remaining calculation is now sharper: evaluate the original primitive current and the native-to-pullback corner difference on the exact natural tangent injection above, then obtain a bound for nongauge coupled tangents. These are uncomputed owned contractions and solution estimates, not unspecified source equations. No arbitrary coefficient-growth bound alone supplies them.

## Verification, budget and closeout

[Probe](../../tests/program-focus/primitive_radial_probe.py) and [certificate](../../lab/process/primitive-radial-certificates.json):177 exact component checks, including128 connection-jet identities, Schur weights, density divergence, derivative closure control, nonweight solutions and compensated pullback signs. These are supporting checks; the finite-weight proposition is a written construction proof, not machine formalization of the entire D2 current. [Internal T2 review](../../lab/process/hostile-reviews/primitive-radial-2026-12-11.md).

Overall forecast UNDETERMINED, Brier0.095; fourth registered D2-boundary-realization attempt. Regular342→343/LB212→213. Exterior-followup2/2 used, original history preserved. No classifier wave, reduced signature, physical measure or MG1/MG5 gate supplied. No SOURCE, grade, ledger verdict, priority, bet or physical-choice change. Next slot is LC; no automatic further boundary continuation.

Plain English: the original current's local coefficients cannot hide an exponential radial boundary layer, but coupled solutions still can. We also have an exact family of field-and-boundary relabelings that leaves the pulled-back fields unchanged. Neither fact closes the exterior or classifies tilt and trace. The next useful calculation is the actual primitive current/corner comparison on those exact tangents, followed by the nongauge solution bound—not another formal coefficient expansion.
