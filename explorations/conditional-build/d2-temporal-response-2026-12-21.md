---
title: Full weak temporal response completes the native homogeneous metric map to rank ten
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 1b6103f3947653fd864825962f6acb7cef514387
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Evaluate the four missing metric-response rows and test full native rank.
actual_delta: ESTABLISHED finite-frequency rank-ten integrated metric response on actual homogeneous connection solutions; nonlinear coupled realization UNDETERMINED.
class_covered: Same native D2 zero-matter small-h branch, constant basic eta, fixed generic nonzero clock frequency, ordinary common local fibre regulator and original weak metric variation.
premises:
- explorations/conditional-build/d2-image-values-2026-12-21.md
- explorations/conditional-build/d2-clock-feedback-2026-12-21.md
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Native reconstructed-action response on a local test domain, not SOURCE or physical admission.
kill_condition: No global exclusion; a failed finite bank could not exclude untested native responses.
---

# All ten metric rows can be corrected at a suitable fixed frequency

**ESTABLISHED:** choose a suitable generic nonzero temporal frequency, then sufficiently small positive h, then one ordinary compact local fibre regulator (which may depend on h). At those fixed choices, ten actual homogeneous connection solutions have an invertible ten-by-ten map to the original integrated metric row. The four temporal rows are supplied by the full lower-order coframe-shear and derivative response. They are not inferred from the rank-six principal source.

Consequently an arbitrary ten-component metric residual at that frequency can be cancelled by adding a linear combination of these homogeneous connection solutions, without changing the connection equation. This is a finite-frequency, linear response theorem. It also permits every basic metric amplitude at that frequency in a coupled linearized solution, after cancelling the residual of a particular metric-forced response.

**UNDETERMINED:** a frequency-uniform right inverse, a common domain for an infinite harmonic series, convergent nonlinear coupled correction, full constraint preservation and physical boundary/state admission. Eight full U01 obligations remain; U03 deferred, E1 unspent/not ready. No numerical h=1/12 claim.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: surjective native finite-frequency integrated metric response
carrier: real primary-minus u(H) connection one-forms and ten basic metric tests LAYER=ambient CHIRALITY=N/A
pairing: original real trace/top-form weak variation on fixed V ON=basic-metric-tests
real_structure: real equations complexified for an oscillatory character, with conjugate completion
grading: normal image and differential order, not physical gauge or particle count
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: homogeneous connection solutions to integrated metric covectors MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: complete the six-row response; actual_delta: ESTABLISHED rank ten in the stated local finite-frequency class.

## 1. Registration and reuse

[Preregistration](../../lab/process/d2-temporal-response-preregistration-2026-12-21.json) was published at `b7558fc24` before evaluating the bank: E/R/U=.40/.01/.59, one attempt. The bank fixed y=diag(-1,4,9,16), four nonnull fibre normals and all196 grade-one seeds e^i gamma_j per normal. No point, normal or seed search was added after the result. Outcome ESTABLISHED, Brier .7082.

[B438](d2-clock-feedback-2026-12-21.md) supplies the six spatial source directions and the shrinking-regulator transfer. [B453](d2-image-values-2026-12-21.md) supplies actual homogeneous germs with arbitrary normal-image point values. [Primitive blocks](d2-primitive-blocks-2026-12-12.md) supplies the complete weak mixed variation. The new calculation evaluates its four temporal leading-small-h rows, including the singular normal derivative. Prior targeted owners did not supply these four response columns. No corpus-wide novelty claim.

## 2. Pure temporal metric variations shear the coframe

Let p have only p00 or p0i, with dependence on t=x0 alone. At constant eta its Christoffel variation has only

    delta Gamma_0 = w tensor dt,
    w0=-(1/2) partial_t p00,   wi=partial_t p0i.           (1)

Its linearized base curvature is zero. These perturbations are infinitesimal flat-coordinate changes. To evaluate the part depending on derivatives of p, choose the flat-coordinate curve with first Jacobian J=I at the point; the constant p value can be subtracted because the primitive geometry at constant eta has no zeroth-order p dependence.

For the natural bundle map Phi(x,y)=(phi(x),J^-T y J^-1), the fibre differential at J=I has the lower-left block

    -C_mu,  C_mu=delta Gamma_mu^T y+y delta Gamma_mu.

Thus dPhi=Q at the point, and for the owned block-adapted coframe e=e0(y)Q,

    e0(y') dPhi = e0(y) Q.                               (2)

The induced orthonormal-frame adapter is the identity there, with its continuous local spin lift. This is stronger than asserting that the base Jacobian alone is identity. Natural curvature components in that frame are unchanged for this flat-coordinate variation; their coordinate-form legs are sheared. With U=e0 deltaQ e0^-1 and D_U the induced derivation on exterior-form legs,

    F_p=D_U F,    Theta_p=D_U Theta,
    S_p=D_U S-S D_U.                                     (3)

There is no Clifford-index rotation in D_U in this identification. Its only nonzero matrix entries replace a vertical coframe leg by dt. The sign in(2) is checked independently by differentiating J^-T y J^-1. The Hodge identity in(3) is independently checked from delta G^-1 for all14 one-form slots and all four shears.

These statements do not assert H_Tg[p]=0. T is held fixed in primitive coordinate one-form coefficients in the moving spin trivialization, not fixed in every moving differential coframe. In particular D_U t1 need not vanish.

## 3. Actual normalized first-jet limit

Fix any of the registered nonnull fibre normals n=ds. Write P=P(n), Pi the image projection. Use B453's auxiliary data with one fixed h-independent analytic extension per image basis vector and normalize the resulting homogeneous field by h. Its projected initial trace has a smooth finite-dimensional limit r0, with bounded tangential derivatives on a smaller initial patch. One may choose the extension so r0 is any desired image value at the selected point.

The exact [kernel-lower reduction](d2-kernel-lower-2026-12-16.md) gives the kernel component q through

    C_h q+D_tan r=0,  C_h=h^-1 I+O(1).

Therefore q=O(h), including fixed finite tangential jets. The image equation gives h partial_s r -> -P_im^-1 r0. Differentiating kernel reconstruction gives h partial_s q ->0: C_h^-1=O(h), while partial_s r and its fixed tangential derivatives are O(1/h). Connection and projector derivatives are bounded at the initial patch and retained. Thus for v_h, at the point,

    v_h -> v in im P,
    h D_B v_h -> n wedge d,  d=-P_im^-1 v.                (4)

This is an initial-point/jet small-h limit on a fixed finite family, not uniform control across a fixed-width collar. It uses the actual lower equations, not point-value surjectivity alone. A fixed complex character lambda is allowed; its tangential derivatives are bounded as h tends to zero. No simultaneous high-frequency/h limit is taken.

For the exact bank, choose a=e^i gamma_j, v=P²a, d=-Pa. Since zero is semisimple, these satisfy(4) without numerically inverting P. B453 supplies actual normalized fields realizing this limiting pair.

## 4. The full surviving temporal response

Write Tstar=h t1+O(h²). The native stationary branch obeys

    S t1={Theta,F}.

Its leading Einstein eigenvalues are21/4 on the four horizontal slots and the fibre trace, and15/4 on the nine traceless fibre slots. In the rational frame used here the trace is **slot7**, not the raw basis's slot13. This transport is explicitly checked.

In the full weak mixed variation, the curvature terms and mass term combine, using(3), to

    tr v[S_p t1-{Theta_p,F}-{Theta,F_p}]
       =-tr(v S D_U t1).                                (5)

The only other surviving term at h->0 is the derivative-on-v term multiplied by Tstar. Using(4), the coefficient for a unit metric-test derivative is

    C_p(v,d)=-tr(v S D_U t1)
       +(1/2)tr[(D_U Theta)((n wedge d)t1+t1(n wedge d))]. (6)

All products retain their matrix/exterior order. Terms containing b_p Tstar v, D_B Tstar, or two background displacements vanish in this fixed-frequency limit; b_p is bounded for fixed lambda. No derivative term is silently discarded: h D_B v has the finite limit in(4).

Base integration by parts substitutes **-lambda** for the metric-test derivative. Thus the temporal rows of the limiting density are -lambda C_p. The six spatial rows have degree at most3 in lambda and cubic coefficient -tr(v J3[p]), as established in B438. The normal derivative contribution has degree at most1 there; it cannot change that cubic coefficient. Common nonzero oriented frame-volume/trace normalizations are suppressed consistently in every row.

This is the original weak metric density. No fibre integration by parts, boundary-face cancellation, new regulator weight or capped Omega/chi computation is used.

## 5. Exact rank-ten certificate

The [probe](../../tests/program-focus/d2_temporal_response_probe.py) uses the native Clifford/exterior algebra and rational frame at y=diag(-1,4,9,16). For each registered seed/normal it builds v=P²a and d=-Pa, then evaluates the six spatial cubic rows and four full temporal linear rows. The resulting10-by784 rational matrix has rank10.

Already the rho normal, with components(-1,-1,-1,-1) in slots4..7 and squared norm1/2, supplies a ten-column minor. In the listed seed order,

    e0 gamma4, e0 gamma8, e0 gamma9, e0 gamma10,
    e1 gamma8, e1 gamma9, e1 gamma10,
    e2 gamma9, e2 gamma10, e3 gamma10,

the six spatial rows have entries only in columns5..10, with diagonal

    3/16, 2/9, 15/64, 8/81, 5/48, 15/256.

The four temporal rows have entries only in columns1..4, with diagonal

    1257, 111, 111, 111.

Rows are spatial11,12,13,22,23,33, then temporal00,01,02,03. The determinant is

    2652950875 / 262144 !=0.                              (7)

The temporal row signs include the weak transpose. Both the algebraic and kinetic pieces have rank4 on the full bank, but they must be added with their actual signs: dropping or reversing the kinetic term changes the native entries. The selected columns are independently replayed with full wedge products instead of the fast scalar-trace contraction. All other preregistered normals/seeds are retained in the certificate, not hidden after finding the minor.

## 6. Transfer to actual integrated rank and what it supplies

Let B0(lambda) be the full limiting point-density matrix on the selected ten actual solution families. Its spatial rows have degree<=3 and its temporal rows degree1. Equation(7) is the coefficient of lambda^22 in det B0(lambda). Hence that determinant is a nonzero polynomial.

Choose a fixed nonzero real lambda outside its finite root set, or lambda=i omega with omega real nonzero outside the corresponding finite set. Then choose h sufficiently small so the full actual point-density determinant remains nonzero. This order of choices is essential. The ten actual germs, and any finitely many needed particular responses, share a common neighborhood. Choose one sufficiently small ordinary fixed coordinate ball V inside it. The normalized integrals converge to the point densities as the ball shrinks, so the original integrated map

    Q(lambda,h,V):C10 -> C10

is invertible. Its inverse is a genuine finite matrix inverse on this fixed class. No uniform-in-frequency or uniform-in-h estimate is asserted.

Given a forcing at this frequency, B446 first supplies an actual particular connection response. Its integrated metric residual b can then be cancelled by the homogeneous coefficients -Q^-1 b, retaining the connection equation. Similarly B436/B446 supplies a particular response to any basic metric amplitude p; the same correction cancels its ten metric rows. Thus all ten metric amplitudes are realizable in coupled linearized solutions at the selected frequency. This is not a first-class constraint classification or physical graviton count.

For any fixed finite collection of **nonzero integer multiples of a generically chosen fundamental frequency**, polynomial root avoidance, small-h choice, common germ and regulator can be imposed simultaneously. This does not cover zero frequency or arbitrarily prescribed exceptional frequencies. The zero-character mixed metric response is zero, because every basic-metric variation enters through base derivatives. Nonlinear products can generate a zero harmonic; the present determinant cannot correct it. [B452 §3](d2-higher-compatibility-2026-12-21.md) separately proves its vanishing at each finite Taylor order in the constant-eta, fixed-V, character-preserving family. That restricted cancellation is reused, not extended to other backgrounds or domains. The result removes the four-dimensional cokernel only at the selected nonzero frequencies. It does **not** supply a single bounded inverse on an infinite-frequency function space or a complete finite-order nonlinear correction. Nonlinear convergence and full L1/L2 still need common-domain estimates and compatibility in the claimed solution class, or another actual existence theorem.

## 7. Verification and continuation

The [certificate](../../lab/process/d2-temporal-response-certificates.json) records the entire rational bank, selected minor and dependency hashes. Exact controls cover Hodge/shear signs, correct trace slot, native normal actions, complete temporal response, full-product replay and misleading-rank countercontrols. The weak transpose sign was made explicit before acceptance; flipping all four temporal rows leaves(7) unchanged. See the [independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-temporal-response-review.md) for the geometry and actual-jet proof review. No Lean or finite-h numerical certification is claimed.

**Next scientific obligation:** a common-domain, frequency-controlled right inverse for the coupled metric correction, or an actual nonlinear existence argument that avoids needing one. Repeating the finite rank result will not establish convergence. Eight full U01 obligations remain, zero top-level additions/closures. U03 deferred, E1 unspent/not ready. Counter454->455, LB296->297; bets unchanged. **LC455 is due next.**
