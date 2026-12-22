---
title: The fixed fibre boundary sources the temporal metric residuals
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 30cd4169ca7a85ecd5a098d3ad4e8c90d7560250
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Identify the exact native boundary source in homogeneous metric-residual preservation.
actual_delta: ESTABLISHED fixed-regulator balance, conditional four-row preservation and nonzero linearized boundary defect on owned counterfields; an admitted domain remains UNDETERMINED.
class_covered: Native zero-matter D2, original base-only-IBP metric row, fixed compact fibre regulator, natural local spin lift; spatially homogeneous specialization for propagation.
premises:
- explorations/conditional-build/dilation-local-identity-2026-12-03.md
- explorations/conditional-build/boundary-phase-space-2026-12-03.md
- explorations/conditional-build/d2-longitudinal-lift-2026-12-21.md
- explorations/conditional-build/d2-partial-propagation-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native reconstructed-action regulated balance, not a physical boundary law or SOURCE claim.
kill_condition: No new class or route kill; no vanishing boundary defect or domain existence is assumed.
---

# The four temporal rows have a boundary forcing term

**ESTABLISHED:** on actual zero-matter connection solutions, the original metric residual obeys an exact finite-regulator balance. In the spatially homogeneous class, once the six spatial metric rows vanish, the four remaining rows satisfy a first-order linear equation driven by an explicitly defined fibre-boundary functional. Zero boundary source and zero initial temporal rows imply their preservation.

This does **not** establish a boundary domain with zero source. The owned B470 counterfields have a nonzero **linearized** source, so the unrestricted domain does not already satisfy the condition. Full native L1/L2 remains **UNDETERMINED**.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix, ledger, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: original integrated metric balance with a finite-fibre boundary source
carrier: native primitive basic metric and ambient connection fields, zero matter LAYER=ambient CHIRALITY=N/A
pairing: original normalized real trace/action variation ON=basic-metric-tests
real_structure: real K95 with the owned natural local spin/frame transport
grading: base tensor density and boundary variation, not canonical constraint classes
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: original boundary trace to metric-residual divergence MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: source and propagation criterion;
actual_delta: ESTABLISHED at the stated conditional domain scope.

## 1. What is reused and what is new

[Preregistration](../../lab/process/d2-regulator-balance-preregistration-2026-12-21.json) was published at `0903a4716`: E/R/U=.85/.01/.14, verification-informed from the readiness derivation, before exact controls and independent acceptance. One attempt, at most40 grouped controls.

[Local naturality](dilation-local-identity-2026-12-03.md) already owns the natural lift, local density covariance and the symbolic variational identity. [Boundary phase space](boundary-phase-space-2026-12-03.md) owns connection/geometric potentials and moving-domain flux. Those results are reused; this is not a redispatch of the capped finite-jet current/cohomology, Legendre or boundary classification. No current improvement, symplectic exactness or new trace law is computed.

The new application is to the **original base-only-IBP metric row** on a fixed fibre regulator: extract its four boundary sources, derive the homogeneous residual ODE, and identify that source on B470's actual linear counterfields. This avoids replacing an integrated basic-metric equation by a pointwise ambient equation.

## 2. Original-row convention and exact boundary functional

Let X0 be a local base patch and V a fixed compact fibre region in the owned chart, with smooth or piecewise smooth boundary. Use the original D2 top-form L and the same real action normalization throughout. Base tests are compactly supported in X0. Take epsilon=1, zero matter, and connection displacement T in the owned primitive/spin trivialization. The epsilon row follows from the owned identity when E_T=0.

Define the symmetric tensor **density** E^{ab}(x) by

    delta_g S = integral_X E^{ab} p_ab d4x,

where both ordered indices are summed. It is obtained by base integrations by parts and then integration over V. All vertical geometric derivatives and faces remain in this original row. For independent symmetric coordinate slots, q_aa=E^{aa} and q_ab=2E^{ab} for a<b.

For a compactly supported base vector field xi, use the owned natural lift

    hatxi = xi^mu partial_xmu
            -[(partial xi)^t y+y(partial xi)]_ab partial_yab.

Write delta_xi T for the full natural variation, including its induced local spin/frame identification. It is not a componentwise Lie derivative with the frame frozen. The metric variation is Lie_xi g. Local naturality gives delta_xi L=Lie_hatxi L=d(i_hatxi L).

The original first-variation convention integrates the T derivative terms on Y, but performs **only base** integration by parts for the basic metric. Thus, on E_T=0,

    integral_X E^{ab}(Lie_xi g)_ab d4x
      = integral_(X0 times boundary V)
           [i_hatxi L - theta_T(delta_xi T)] =: B[xi].      (1)

Here the owned connection potential is

    theta_T(v)=(1/2) tr_b[v(Theta T-T Theta)],

with tr_b and orientation chosen consistently with L. Compact base support removes base-face terms. A local lift suffices; no global diffeomorphism or spin choice is asserted.

**Do not subtract a second geometric vertical potential in (1).** The original E^{ab} already retains that content. If one first integrates the metric variation by parts in the fibre, a different bulk row and an explicit geometric face must be used together. Mixing that bulk/face split with the original row double-counts it. The scalar control L=g_t T_y, T=t y on y in[0,1] illustrates this: the direct metric variation equals the geometric face after fibre integration, not their sum.

B[xi] is defined by the original face traces, not by setting it equal to a desired metric residual. Its dependence on xi is linear and finite-order in base jets. After base integrations by parts there are four source densities B_nu such that B[xi]=integral B_nu xi^nu d4x. They need not vanish even though the connection equation does.

## 3. Exact base coordinate identity

Expanding Lie_xi g in (1), using symmetry and compact support, gives

    B_nu = E^{ab} partial_nu g_ab
           -2 partial_a(E^{ab} g_bnu).                    (2)

No base metric-volume convention is hidden here: E and B are densities relative to d4x. Equation(2) is an integrated base identity, not a pointwise fourteen-dimensional divergence claim. All original fibre dependence is inside the integrated row and face functional.

This is the exact place the finite regulator enters preservation. Removing the right-hand side by an appeal to general covariance would be unjustified: a fixed fibre region is generally moved by the lifted flow, and theta_T also contributes. Merely cancelling i_hatxi L is insufficient.

## 4. Conditional homogeneous preservation

Assume actual fields and basic g=g(t) are spatially homogeneous and E^{ij}=0 for i,j=1,2,3. Set C=(E^{00},E^{01},E^{02},E^{03})^t,

    ell=(g00',2g01',2g02',2g03')^t, e0=(1,0,0,0)^t.

Equation(2) is

    B=e0 ell^t C -2 g' C -2 g C',
    C'=[-g^-1 g' +(1/2)g^-1 e0 ell^t] C -(1/2)g^-1 B.  (3)

Since the Lorentz metric is invertible and smooth, this is a linear inhomogeneous ODE for the residual along any such actual field. If B=0 throughout the interval and C(t0)=0, uniqueness gives C=0 throughout. Conversely, all ten metric rows zero implies B=0 by(2).

Thus, **within the actual connection-plus-six-spatial-row class**, full metric compatibility is equivalent to zero boundary source throughout the interval plus four zero initial temporal rows. This does not prove that B=0 is preserved from initial data, that it is an admissible boundary law, or that solutions satisfying it exist. It is not a Hamiltonian constraint count, physical gauge classification or a theorem for arbitrary inhomogeneous data.

For constant eta, in independent coordinate-slot residuals q=(q00,q01,q02,q03),

    B=(2q00',-q01',-q02',-q03').                           (4)

The off-diagonal factor2 in the definition of E is essential.

## 5. The owned counterfields carry a nonzero source

[B470](d2-partial-propagation-2026-12-21.md) supplies actual real connection tangents v_n at one fixed small-h system, with p=0, six spatial rows zero, and temporal residual q=(f_n,0,0,0), where

    f_n(t)=Re[i^-n exp(i omega t)(exp(i omega t)-1)^n],
    f_n^(n)(0)=n! omega^n !=0.

Linearizing(1)–(4) about the coupled stationary background yields

    delta B=(2 f_n',0,0,0),
    partial_t^(n-1) delta B_0(0)=2 n! omega^n !=0.        (5)

This identifies a nonzero **linearized boundary functional** on those actual tangents, with all original boundary terms retained. It is stronger than saying only that some propagation premise is missing. It is not a nonlinear six-row solution family or a direct component evaluation of every boundary coefficient.

The result gives a concrete test for a future admitted trace domain: does it eliminate this four-component source while retaining actual solution extension? Neither finite initial metric matching nor the connection equation alone does so. An all-time imposed equality is not automatically a derived selection rule.

On an existing identity-transmission interface, matched full fields/geometric jets and the same natural xi lift give opposite face integrands in(1); that internal contribution cancels. This is local gluing bookkeeping, not cancellation at an outer boundary, a completed exterior or a new boundary realization.

## 6. Verification and next step

[Probe](../../tests/program-focus/d2_regulator_balance_probe.py), [certificate](../../lab/process/d2-regulator-balance-certificates.json), [review](../../lab/process/hostile-reviews/2026-12-21-d2-regulator-balance-review.md). Twenty-one exact controls verify generic symmetric-coordinate Lie coefficients, three nonconstant lapse/shift metric ODE identities, flat slot factors, compact-test signs, geometric-face accounting and five B470 transient-source derivatives. The all-n statement reuses B470's proof, not extrapolation from those controls. Native naturality and boundary convention are reviewed separately.

The next scientific obligation is actual solution/trace control for the boundary source, or a full nonlinear all-ten-row construction. No new condition is adopted here. An unrestricted Volterra or finite-exponential-polynomial inverse is not supplied by the owned variable-coefficient auxiliary PDE; those shortcuts remain unproved.

Outcome ESTABLISHED, Brier .0422. Counter478->479, LB314->315; Joint16/24 and Merge15/24 unchanged. LC479 takes precedence next. Eight full U01 obligations remain, zero additions/closures; U03 deferred and E1 unspent/not ready. No scientific matrix, SOURCE or physical-state conclusion changes.
