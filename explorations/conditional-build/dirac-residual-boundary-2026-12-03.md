---
title: Native temporal Ward cancellation and the boundary-dependent constraint chain
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Evaluate the four-row acceleration remainder and its preservation without selecting a boundary rule or quotient.
actual_delta: Exact formal native temporal Ward cancellation; preservation reduces to a lower constraint bracket and a fixed-boundary realization, not a gauge verdict.
class_covered: GU* K95 own-wedge stationary large-coupling branch, native volume on a fixed compact nonnull product regulator; temporal differential order at fixed bounded spatial frequencies; formal bulk canonical coefficients.
premises:
- explorations/conditional-build/dirac-integrated-chain-2026-12-03.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/source-chimeric-trace-compatibility-2026-11-13.md
source_bridge:
  status: conditional
  reason: Own-wedge natural action and regulator do not select a physical boundary condition or identify the printed/completed-fermion dynamics.
kill_condition: A failure of the natural-lift derivative bound or boundary-order audit invalidates the Ward cancellation; null acceleration rows alone never establish gauge.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: No scientific cell, source, ledger, pillar or physical-choice change.
---

# Result and scope

program_target: LB-CLASS
tier: T1
expected_delta: Evaluate the residual four-row block and preserve its constraints.
actual_delta: Native temporal covariance gives an exact formal cancellation; the next bracket and its boundary domain remain to be classified.

This is wave3/3 of the existing physical-state packet, basis87f68ee9a2970196ac1ac77c7de0f76f79c7442c, counter221 (ordinary B). No additional stationary seed, boundary functional or physical norm is introduced. Two internal specialists and one hostile reviewer accepted the corrected formal-bulk scope; finite verification is recorded below.

```gu-typed-objects
result: native temporal Ward and canonical preservation identities
carrier: primitive metric perturbation on X4 and full displacement on Y14, K95 own-wedge stationary branch LAYER=ambient BRIDGE=own-wedge-canonical-variation CHIRALITY=N/A
pairing: original real trace/form pairing and native volume on fixed product regulator ON=bosonic_canonical_fields
real_structure: native primary-minus real carrier
grading: temporal jets and kernel/range splitting, not physical particles
action_owner: repository-construction -- normalized own-wedge first action
target: residual secondary and preservation operators MAP-TYPE=intertwiner
```

**GU-COMPARATOR-ROUTING — scope before inference.** `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Dirac/ADM/BRST are comparators; no signature direction is declared gauge. `observer_readout_premise`: no autonomous or global positive observer. `property_layer`: formal bosonic canonical coefficients and their boundary realization, not physical positivity or F/M/J readout.

## 1. Reuse: the actual four-row question

[Wave2](dirac-integrated-chain-2026-12-03.md) supplies the exact lower-block expression

    D=A22+Rm† C_RR Rm−Rm† B2_R−B2_R† Rm−D2† C_KK^-1 D2,
    Rm=P_R^-1 M,  D2=Pi B2−C_KR Rm.                    (1)

It proves D_ss invertible for the six spatial acceleration variables on a small positive-volume native patch at large |kappa|. The remaining theta=(00,01,02,03) block is

    Xi=D_theta,theta−D_theta,s D_ss^-1 D_s,theta.        (2)

That result did not evaluate Xi, compute the lower constraint brackets or realize a Hamiltonian boundary problem. It also corrected the illicit reuse of the stationary branch after arbitrary nonconstant fibre weighting. We retain native volume only.

## 2. Natural lift: what is and is not a gauge assertion

For an infinitesimal base vector field xi, the ordinary natural lift to the bundle of covariant metrics is

    Z_x=xi,
    Z_y=−(partial xi)^T y−y(partial xi).                 (3)

Pulling back by its flow transports the connection metric G_g, its LC spin connection, Clifford insertion, Hodge operation and the displacement tensor. This is natural covariance of the declared geometry. It does not preserve an arbitrary fixed regulator V or boundary trace. No gauge symmetry of that boundary-value problem follows.

At constant g0=diag(−1,1,1,1), write the base metric variation as

    p_xi=L1 partial_t xi+L0 xi,
    (L1 xi)00=−2xi0, (L1 xi)0i=xii, (L1 xi)ij=0.      (4)

L0 contains fixed base-spatial derivatives. L1 is an isomorphism onto the four temporal metric amplitudes. The native lifted variation of the stationary displacement in a coherent symmetric spin identification has the form

    v_xi=V2 partial_t²xi+V1 partial_t xi+V0 xi.         (5)

The order bound is explicit: Z contains one base derivative of xi, its tangent map and spin-frame adapter contain at most one further derivative. T is a tensorial connection displacement, so the inhomogeneous third derivative present in the LC connection cancels in A−B. The primitive epsilon is fixed to1, invariant under this common transport. Thus no third-time-derivative term occurs in v_xi. The finite controls check (3), (4), the pure-temporal Christoffel variation and its longitudinal order-two spin connection; they do not replace the naturality proof.

## 3. Highest temporal Ward coefficients

The linearized connection equation is

    E_v=P partial_t v+C v+M partial_t³p+B2 partial_t²p+lower.

Since the background solves its pointwise equation and the geometry is natural, substitution of (4)–(5) gives exactly

    M L1=0,
    P V2+M L0+B2 L1=0.                                 (6)

This conclusion concerns the interior connection equation and needs no boundary symmetry.

The formal metric equation from the same quadratic density has leading pieces

    E_p=A22 partial_t⁴p−M† partial_t³v+lower.

The time-degree-five identity is

    A22 L1−M† V2=0.                                    (7)

**Boundary-order proof of (7).** Let Rxi denote the field-dependent natural lift on the fields. Differentiate the action-covariance identity, including the moving-domain flux:

    D²S[h,Rxi]+DS[(DR[h])xi]
       =delta_h integral_boundary i_Z(L dvol),  h=(p,0). (7a)

The second term must not be dropped: stationarity was proved for compact connection variations, not arbitrary boundary lift variations. Expressing D²S through its bulk Euler operator adds the variation of the native boundary potential. All surviving fibre-boundary/lift terms have combined temporal degree at most4:

| Term | Largest temporal degrees | Total |
|---|---|---|
| Transport flux delta_p L times Z | 3+1 | 4 |
| beta[p_xi] times deltaTheta[p] | 3+1 | 4 |
| beta[p] times v_xi | 2+2 | 4 |
| Variation of beta[p_xi] and field-dependent lift | connection second jet, coefficient first jet and lift up to second jet | at most4 |

Here beta=(D_g B)[p] has order2, Theta depends on the first base jet of g, and T is tensorial after subtracting B. Terms DS[(DR[h])xi] obey the same bound. Native connection and metric variations are retained; this is not an assertion that their flux is zero. A base-time divergence can produce a degree-five density, but it is a time-endpoint term and vanishes for compact base-time support. It is not additional fibre flux. Integration by parts in time preserves combined derivative degree.

The unique degree-five bulk pairing is

    <p,(A22 L1−M† V2) partial_t^5 xi>.

Because no right-hand or fibre-boundary term in (7a) has that degree, its coefficient must vanish, establishing (7). Lower-degree boundary terms remain. Higher-time-derivative boundary actions, moving/reference-dependent regulators or another primitive realization are outside this proof. This establishes formal highest-temporal nullity, not covariance of the integrated metric equation at all orders.

Now Rm L1=0. Projecting (6) onto K gives D2 L1=0. Using skewness of P and the source isotropy Rm† M=0 gives

    Rm† B2 L1=M† V2.

Therefore (1) and (7) imply

    D L1=0,  D_s,theta=0,  D_theta,theta=0,  Xi=0.      (8)

This cancellation uses the actual covariance identities, not arbitrary choices of B2 or A22. It holds before taking the large-kappa limit; large kappa and the witness patch are needed for C_KK and D_ss inverses. It is a nullity theorem for a formal acceleration block, not a physical first-class theorem.

## 4. Preserve the null rows rather than call them gauge

After eliminating the six spatial acceleration pairs, let r denote (w,Q0,Q1,p0,p1), with inherited reduced bracket. Q2_theta=theta has primary momenta pi_theta=0. By (8), its Hamiltonian dependence is

    H=H0(r)+sum_a theta_a psi_a(r),
    psi_a=p1_a−ell_a(w,Q0,Q1).                         (9)

The six-pair Dirac elimination leaves the bracket of functions independent of Q2_s,pi_s unchanged: the lower-right block of its inverse bracket matrix is zero. Define

    Omega_ab={psi_a,psi_b},  chi_a={psi_a,H0}.

The next preservation condition is **not** Xi again:

    chi+Omega theta=0.                                (10)

In the temporal normal-form representative, ell is linear and contains no canonical momenta, hence

    Omega_ab=partial_(Q1_a)ell_b−partial_(Q1_b)ell_a
                 +{ell_a,ell_b}_w.                   (11)

This is the exact lower operator to compute. It includes native B1/B0, direct metric lower rows, the K elimination and the original symplectic pairing. When base-spatial derivatives are retained, (11) uses functional derivatives and formal operator adjoints; entrywise partial derivatives suffice only in a finite homogeneous coefficient control. Setting it to zero by appealing to base diffeomorphism covariance would ignore the regulator.

If Omega is invertible, (10) fixes theta as a further constraint and its preservation fixes the primary multipliers. If Omega is singular, each left-null vector gives a compatibility equation n†chi=0. On a constant-rank stratum, test whether this is an identity, a dependent equation or a new independent constraint; preserve new constraints in turn. In particular Omega=0 gives chi=0, not automatically first-class constraints. First-class closure requires all these brackets plus a boundary-preserving generator. The probe gives exact finite controls with identical Xi=0 and different outcomes, so neither zero Xi nor its time preservation can be replaced by a positivity claim.

## 5. Fixed regulator obstruction is concrete

The natural lift (3) generally has nonzero normal component on partial V. Take a fibre boundary face y00=−b and the pure temporal dilation partial0 xi0=a. Then

    Z(y00)=−2a y00=2ab !=0                              (12)

for nonzero a,b. A temporal tilt partial0 xii=a similarly moves the y0i coordinates at diagonal y. Thus arbitrary lapse/shift transformations are not tangent to a generic fixed compact fibre regulator. Transporting the regulator, adding edge variables or restricting allowed vector fields changes the boundary problem; none is adopted.

This does not prove that no boundary-compatible first-class subgroup exists, or that all tilts are physical. It shows why (8) cannot close the physical-state gate by itself. The current product-domain stationarity theorem permits compactly supported connection variations and correlated base-metric variations; it supplies no boundary phase-space completion under these lifted transformations.

## 6. Status, verification and budget disposition

**ESTABLISHED conditionally:** (8), the exact preservation equations (10)–(11), and non-preservation of generic fixed regulators by the natural lift. **UNDETERMINED:** actual native Omega/chi and their completed boundary domain, complete tilt/trace classification, physical positivity and transfer to the printed/completed-fermion equations. **RULED OUT:** interpreting null acceleration rows as a sufficient gauge proof; the report's finite controls isolate this inference, not source GU.

The same action/naturality/source block serves both residual cancellation and the boundary limitation. No physical current, record rule, scale or observer-activation result is co-delivered. `close_match`: a higher-derivative generally covariant bulk system with boundary-sensitive constraints, not an imported ADM quotient. The naturality/Schur reasoning is signature-independent given its premises; the native symbol and spatial regular block used here are K95-specific. No K77 rerun.

Verification: 50 exact checks first on the 9D toy and then on the full 14D native lift, plus finite Ward/constraint controls and five Lean lemmas. Two specialist reviews and one hostile review accept the stated scope. The boundary-order argument is a reviewed written proof, not a Lean formalization of the functional action. Native Omega and chi remain uncomputed; they are not missing action ingredients. Final acceptance and hashes are recorded in the evidence file. This consumes wave3/3, without completing the physical-state derivation. No new wave is silently granted. Revival requires a reasoned bounded extension for the explicit native lower Omega/chi computation and boundary realization, or a newly supplied derived constraint/state tuple with an actual transfer map. This is a budget stop, not a claim that the action cannot supply those coefficients. Ordinary selection then uses the existing next eligible priority, not another ruler or stationary-seed search.
