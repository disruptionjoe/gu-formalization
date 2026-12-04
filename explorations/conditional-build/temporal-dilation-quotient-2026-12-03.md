---
title: Temporal-dilation quotient geometry and the native-measure descent obstruction
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Classify dilation orbits, compare two FP slice measures and test reuse of native constraint/branch objects without selecting a quotient.
actual_delta: Temporal congruence has a smooth free proper quotient, but native fibre-weighted volume does not factor through Haar measure; two FP slices disagree. The invariant vertical-density replacement changes the native stationary equation at leading order.
class_covered: GUstar K95 flat-base own-wedge geometry, nondegenerate Lorentz forms and compact clock-admissible witness neighborhoods; fixed-base temporal congruence. Original base clock and g0 held for Gram comparison. Separate full14D native connection weight-residual test at large absolute kappa.
premises:
- explorations/conditional-build/boundary-regulator-2026-12-03.md
- explorations/conditional-build/boundary-closed-base-2026-12-03.md
- explorations/conditional-build/boundary-phase-space-2026-12-03.md
- explorations/conditional-build/dirac-integrated-chain-2026-12-03.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Native metric-bundle geometry and own-wedge branch do not select a physical quotient, trace law or source boundary prescription; SC-META-52 stays open.
kill_condition: A native Haar factorization or equal two-slice density defeats the fixed-base measure exclusion; vanishing actual weight residual defeats the branch-reuse exclusion. No general gauge or SOURCE verdict.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Internal conditional build only; no source, ledger, pillar or adopted physical choice.
---

# A smooth orbit space is not yet a gauge quotient

program_target: LB-CLASS
tier: T1
expected_delta: Orbit classification, two exact gauge-slice controls and native branch/constraint consequences.
actual_delta: Smooth temporal orbit quotient; non-Haar native volume and slice dependence; actual determinant-compensation residual prevents unchanged branch reuse.

**ESTABLISHED at scope:** temporal dilation is free/proper with a global determinant slice; its quotient has dimension9 (toy5). Two native FP slice densities and the owned six-row leading Gram differ as specified below. **RULED OUT in the declared class:** ordinary Haar factorization of the fixed-base native fibre-weighted measure, and unchanged stationary-branch reuse after multiplying the action by the pure-vertical determinant compensation. **UNDETERMINED:** a physical gauge quotient of the full natural lift, a reduced action/phase space, Omega/chi, charges and physical positivity.

This is Joe's explicitly confirmed **one additional B2prime run**, after the original boundary packet had already completed3/3. It is not retroactively inserted into that budget. Counter229 is ordinaryB; no LC slot displaced. Stop after this result; no new weighted background, stationary seed or chosen quotient.

> **GU-COMPARATOR-ROUTING — scope before inference.** INTERNAL_STRUCTURAL_ONLY; [method](../../lab/methods/source-native-comparator-routing.md). Faddeev–Popov, gauge slicing and orbifolds are typed comparators. Infinite orbit volume alone proves neither gauge redundancy nor a Hamiltonian first-class constraint.

```gu-typed-objects
result: temporal orbit, measure and branch-reuse discrimination
carrier: Lorentz metric fibre Sym_n at fixed base coordinates; native own-wedge connection in full K95 LAYER=ambient BRIDGE=native-metric-bundle CHIRALITY=N/A
pairing: positive density of indefinite metric and native real trace/form pairing ON=geometric_integration_not_physical_probability
real_structure: real metrics and primary-minus real connection
grading: orbit coordinates and Clifford grades, not particles
action_owner: repository-construction -- own-wedge parent, not printed/completed fermion action
target: proposed quotient descent MAP-TYPE=restriction
```

Observer/readout premise: no global positive observer, individual-view autonomy or new readout assumed. Property layer is geometric measure/action/constraint transfer; physical output remains gated. Reuse:389bcaef1 supplies exact density character;23c0b83da supplies the residual constraint formulas;1d10e9f74 supplies boundary variation and outstanding trace data. This tests their open orbit alternative, not another finite-cutoff search.

## Q1. Orbits: temporal subgroup versus all natural-lift Jacobians

Use Phi_t(y)=D_t^T y D_t, D_t=diag(exp(t),1,...,1). Its parameter is the negative of the corresponding natural base-time lift. On the entire nondegenerate fixed Lorentz-signature fibre,

    det Phi_t(y)=exp(2t) det y,
    tau(y)=(1/2)log(|det y|/d0),   tau(Phi_t y)=tau(y)+t.

Define sigma(y)=Phi_{−tau(y)}y. Then |det sigma|=d0 and

    y <-> (tau(y),sigma(y))

is a global smooth product R times Sigma_det. It proves freeness, properness (translation on the R factor), closed orbits and a global transverse slice. The orbit dimension is1; quotient dimension n(n+1)/2−1. There are no nontrivial finite-isotropy/orbifold strata or fixed points for this action. Degenerate metrics det y=0 are outside the carrier, not additional admitted strata. The locus y00=0 only defeats the lapse slice; it does not defeat the determinant slice.

This does not classify the full diffeomorphism group. For the separately defined finite-dimensional GL+(n,R) congruence action, transitivity has noncompact stabilizer SO(1,n−1), dimension n(n−1)/2 (6 in n4). That action is not free or proper. Its coarse orbit space is a point, itself a manifold; its nonproper action groupoid is not an orbifold presentation. Do not transfer this isotropy to the free temporal subgroup or infer gauge generators from either geometric quotient.

## Q2. Actual density and two transverse slices

In the invariant open set y00<0 write, with r>0 and d=n−1,

    y = [ −r²       r w^T  ]
        [  r w     S−w w^T ],    w in R^d, S positive definite.

Sylvester inertia via the Schur complement gives precisely one negative direction. The dilation acts r -> exp(t)r, leaving w,S unchanged. The coordinate Jacobian and determinant are

    |dy/d(r,w,S)|=2r^n,        det y=−r² det S.

Writing D=det S, the owned native fibre-weighted density is

    dnu=c_n |det y|^(−n/2) dy
        =2c_n D^(−n/2) dr dw dS
        =2c_n exp(t) D^(−n/2) dt dw dS,    r=exp(t).    (1)

It is relatively invariant with character exp(t). Haar measure of the additive R action is a constant multiple of dt. Thus (1) cannot be dmu_quotient times Haar measure with dmu independent of orbit position. This is a fixed-base statement. Disintegration with a weighted orbital measure exp(t)dt is possible, but that is not Haar and shifts its normalization when the slice is changed. A density-line-valued quotient is another possible construction, not a selected scalar reference.

For the two scalar gauge-fixing functions

    F_l=r²−a0,       ZF_l=2r²,
    F_d=r²D−d0,      ZF_d=2r²D,          Z=r partial_r,

perform the ordinary finite-dimensional FP insertion dnu delta(F)|ZF|. With the SAME invariant quotient coordinates w,S this gives

    dmu_l=2c_n sqrt(a0) D^(−n/2) dw dS,
    dmu_d=2c_n sqrt(d0) D^(−(n+1)/2) dw dS,
    dmu_d/dmu_l=sqrt(d0/(a0 D)).                       (2)

Using logarithmic fixing functions gives ZF=2 for both and the same answers; redefining the fixing function is not the discrepancy. It is not a missing coordinate Jacobian: w,S are already identical on both sides.

Choose a0=d0=2 so both slices pass through y*=diag(−2,1,1,1). For S=diag(q²,1,1), w=0, q close to1, the ratio is1/q. This supplies mismatch arbitrarily close to the owned witness, without extrapolating to a remote regulator. Each measure is nevertheless finite and positive on a compact reduced witness where D stays bounded away from0. It is not a canonical slice-independent finite measure. The whole reduced set R^(n−1) times SPD(n−1) has infinite measure already along w.

Clock guard: y00<0 does not mean dt is timelike. In these coordinates

    y^00=(w^T S^−1 w−1)/r².

The reduced witness must retain w^T S^−1 w<1 with a margin, plus compact r on each chosen slice, to reuse uniform clock bounds. The vertical orbit norm is K_y(Zy,Zy)=2(1−w^T S^−1 w), hence positive at the witness. Quotienting this one temporal-congruence orbit is not deletion of the four negative tilt/trace directions.

## Q3. Native quantities: what actually transfers?

### Six spatial rows: exact leading Gram, not full reduced constraints

Hold the original g0 and base clock dt, as in the owned integrated-chain calculation. On y=diag(−b,c1,c2,c3), the exact leading spatial-acceleration Gram is

    W_y(H,H)=sum_(a,j=1..3) (b−cj)² H_aj²/(16 b² ca cj). (3)

The n3 toy uses two spatial indices. At b=2,ci=1 it has rank6 (toy3). Put S=diag(q²,1,1),w=0. The lapse slice has b_l=2; the determinant slice b_d=2/q². In the same fixed H coordinates,

    W_d(H22)/W_l(H22)=(2−q²)²,
    W_d(H11)/W_l(H11)=(2−q⁴)²/(2−q²)².               (4)

These are unequal functions, so a common scalar FP normalization cannot repair the full matrix. Multiplying by the actual relative measure1/q does not make either density-valued matrix identical. Both matrices remain positive definite near q=1, so the rank witness survives this local control. Equality of rank is not equality of reduced dynamics or a proof of second-class status in a new action.

Equation(4) is the fixed-base fibre-only test, **not** a failure of a transported full natural symmetry. The full lift also changes the base clock, metric perturbations, jets and density. On that enlarged dictionary no reduced native action or constraint map has been constructed here. Replacing the ten-dimensional integral by a nine-dimensional slice is not covered by the old finite-reference stationary/Dirac theorem. Accidental agreement of selected integrated entries would not establish local descent of their density either.

### The tempting invariant vertical measure changes the branch equation

Multiplication by f(y)=|det y|^(−1/2) converts(1) into the owned pure-vertical DeWitt density:

    f dnu=2c_n D^(−(n+1)/2) dt dw dS.                 (5)

That measure is invariant and has a Haar product. This is an owned geometric alternative, not a freely fitted positive norm; adopting it as the action measure would still change the held theory. Here its branch-reuse test can actually be evaluated.

Write the owned fixed-geometry first-action density as

    L=<T,T>/(2h)+<T,J>+(1/2)<T,PT>+cubic(T),
    E(T)=kappa T+J+PT+N(T,T),       h=1/kappa.

P is formally self-adjoint in the native pairing (its first-order principal matrices are skew). Multiplying the action by f changes its connection Euler equation, after division by f, to

    E_f(T)=E(T)+(1/2) sigma_P(d log f)T.               (6)

This follows by applying P to fT in the varied quadratic term; no boundary condition removes the bulk product-rule term. f is independent of T in this variation. A two-component exact Euler check fixes the half factor.

On the authenticated own-wedge branch, T_w=hT1+O(h²), with

    (T1)_a=(21/4)gamma_a,   a=0,1,2,3,13,
    (T1)_a=(15/4)gamma_a,   a=4,...,12.

The unit trace direction is y/2 (norm−1), with y the fibre metric, not the fixed downstairs g0; d log f(y/2)=−1. In the oriented orthonormal K95 frame, xi=−e^13 and

    sigma_P(xi)T1=−*^−1{Theta,xi wedge T1}.

The full14D exact exterior/Clifford calculation has13 nonzero blocks:

    [sigma_P(xi)T1]_a = −99 gamma_a gamma_13   (a=0,...,3),
                         −102 gamma_a gamma_13 (a=4,...,12),
                         0                     (a=13). (7)

Independently, for a≠13 each coefficient in(7) is −2 sum_(b≠a,13) t_b = −2(60−t_a−t_13); the trace slot vanishes by the exterior product. This checks the sparse Clifford calculation against the native coefficients.

Therefore E_f(T_w) has leading h/2 times(7), nonzero for sufficiently small nonzero h. **Unchanged branch reuse is RULED OUT for this precise action-weight replacement.** This does not exclude a new weighted stationary solution, a compensating action term, or an actual quotient construction. None is built or adopted. Only the common leading T1 is used; the different W2 and own-wedge higher branches are not identified.

### Lower brackets, readouts and full natural covariance

The native formula Omega=E^dagger−E+U^dagger P_R^−1 U and chi from the full H0 remain the owners. Their native coefficient values/integrals were already uncomputed. A new slice does not evaluate them; a weight changes P/adjoints and fails the old branch, so substituting a quotient integral into the old brackets is unjustified. **Omega/chi, lapse/tilt classification and HKT remain UNDETERMINED.**

F/M/J of the shared completed-fermion graph are not bosonic canonical maps. The J in(6) is a curvature source, not that graph's right inverse. The bosonic section-contracted coderivative O(T_w) is owned, but no quotient-to-section/jet transport identifies its values across these fibre slices. No F/M/J response is imported or silently declared invariant.

Under the simultaneous natural transformation x0 -> exp(−t)x0, y -> Phi_t(y), dx0 supplies exp(−t), canceling the exp(t) in(1). Thus the full ambient covariance has not been disproved. Its physical gauge interpretation still requires the phase-space/charge degeneracy and boundary realization left open in B0/B3. A fibre-volume failure is not a gauge no-go for this different joint action.

## Disposition

| Requested test | Outcome at scope |
|---|---|
| Q1 temporal orbit geometry | ESTABLISHED smooth free/proper quotient, global slice; no orbifold strata inside carrier |
| Q2 native Haar descent / two-slice equality | RULED OUT for fixed-base native fibre-weighted measure; each compact slice measure finite |
| Q3 six-row leading coefficient | ESTABLISHED fixed-clock slice mismatch; local regular rank survives; full reduced brackets UNDETERMINED |
| Pure-vertical weight and original branch | RULED OUT unchanged branch reuse by actual full14D leading residual |
| Full natural-lift gauge quotient, current, positivity | UNDETERMINED; joint field/clock/section map and phase-space realization required |

Linkage: the same horizontal-volume factor controls Haar descent, slice dependence and the action-weight correction. Removing it geometrically does not preserve the native stationary equation. No single object resolves boundary covariance, first-class status and positivity together. All physical choices0; no SOURCE, ledger, pillar or ordinary queue change. K95-specific: branch, symbol residual and clock/Gram realization. Orbit and relative-density derivations are signature-independent on the stated nondegenerate congruence component, except the Lorentz Schur chart and positivity inequalities.

Verification: exact n3/n4 Jacobian/FP/Gram checks and full14D symbol, limited Lean algebra, two specialists and hostile review. These are not a machine-verified quotient field theory. The extra B2prime allowance is consumed1/1; original boundary3/3 remains consumed. The next revival input is a concrete joint natural-lift action/field/clock/trace map with a basic variational density, or a separately justified changed action/background. No new stationary seed, weighted completion or fourth original-packet wave is authorized by this result.
