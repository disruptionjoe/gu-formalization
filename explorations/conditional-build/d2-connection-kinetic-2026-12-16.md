---
title: The six mixed-coupling directions retain first-order connection pairing
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: 8fa7a99bf5a0d56927e790a9e1785812f70fff31
program_target: LB-CLASS
tier: T1
expected_delta: Determine whether the six active grade1 directions are null against every allowed connection variation at first order.
actual_delta: ESTABLISHED restricted kinetic rank6, actual grade2 dual determinant64 and alternating normal-current restriction rank12.
class_covered: Fixed-metric zero-matter D2 connection block at the inherited Kerr-Schild point and base covector dt; six declared grade1 variations and the full allowed primary-minus real dual carrier.
premises:
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-weighted-saddle-2026-12-15.md
- explorations/conditional-build/d2-integrated-mixed-2026-12-15.md
source_bridge:
  status: conditional
  reason: Local normal-current coefficient on reconstructed D2, not a completed physical phase space or SOURCE identification.
kill_condition: Rank below six refutes the proposed full detection of these six directions; no physical-state mechanism is killed.
missing_object: Full coupled constraint and admitted-solution reduction with compatible conserved current.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Isotropic does not mean kinetically null

**ESTABLISHED:** the same six real grade1 connection directions that detect the D2 mixed metric response have independent images under the native first-order connection symbol. Six allowed real grade2 dual variations pair with them by a matrix of determinant64. Their combined twelve-dimensional local normal-current restriction is alternating and nondegenerate, rank12.

**RULED OUT in this fixed local class:** treating their zero same-grade or weighted TT block as proof that these six directions are in the radical of the connection normal pairing. **UNDETERMINED:** their role in the full coupled constraint and admitted-solution reduction. They can still enter constraints involving metric and other connection components. No physical canonical-pair count is asserted.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 only an existing control. No SOURCE, grade, ledger verdict, scientific cell, cap, priority or physical-choice change.

program_target: LB-CLASS; tier: T1; expected_delta: first-order connection radical discriminator; actual_delta: ESTABLISHED six non-radical directions; observer_readout_premise: not applicable.

## 1. Selection, reuse and forecast

Fresh basis8fa7a99bf, ordinary B385/LB244; prior T1 complete, LC next due387. The [integrated result](d2-integrated-mixed-2026-12-15.md) retains mixed rank at least6 and a weighted saddle. Its weights suppress TT degree1. That does not say the suppressed block is zero or that its variables are multipliers. Before attempting such an interpretation, inspect the actual lower-order kinetic pairing on the exact same six directions. No new metric, clock or action candidate is tried.

The full fixed-geometry boundary rank and opposite-parity isotropy are already owned in [boundary admission §1](boundary-admission-wave-2026-12-04.md). They are **reused**, not recomputed or claimed new. This result identifies where the six recently selected mixed-coupling directions sit in that pairing, using the actual inherited non-diagonal metric frame and base normal. It does not deliver a new full boundary-rank theorem. Broad matrix hosting targets still lack the maps in [readiness §4a](../../lab/process/drift-followup-2026-12-11.md); no newly ready packet or admitted physical domain appeared.

[Preregistration](../../lab/process/d2-connection-kinetic-preregistration-2026-12-16.json)878016dd2 preceded computation. E/R/U=.60/.25/.15, result E, Brier .245. Clifford grades suggested a possible dual sector, but its rank had not been computed. This tests a fixed local subspace and updates no odds for general GU viability. No scientific matrix cell or intersection moves: this alternating current coefficient is not a positivity test.

```gu-typed-objects
result: restricted native first-order connection rank and normal-current pairing
carrier: real grade1 six-plane plus real grade2 six-plane in local u(H)-valued one-forms LAYER=ambient CHIRALITY=N/A
pairing: native real normalized trace/top-form current coefficient ON=fixed-metric-connection-variations
real_structure: primary-minus Clifford adjoint; real grades1 and2 are skew
grading: Clifford grade for test bookkeeping, not physical chirality
action_owner: repository-construction -- unchanged D2 Sw plus SF, zero matter
target: local first-order connection symbol and normal-current restriction MAP-TYPE=restriction
```

## 2. Exact operator and fixed inputs

The [primitive variation Eq(12)](d2-primitive-blocks-2026-12-12.md) supplies

    H_TT[t] = -{Theta,D_B t} + {D_B Theta,t}/2 + kappa S t
              + terms algebraic in T and t.

Thus the formal real-derivative symbol is

    K_xi(t) = -{Theta,xi wedge t}.

Braces are ordinary ordered sums. Neither a commutator nor a fermion operator is substituted. The algebraic terms, background connection and kappa do not enter this first-order coefficient. Their effect on constraints and evolution is not being discarded from the full system.

Keep y*=eta+ww^T/16, w=(1,1,0,0), xi=dt and the rational frame from [null mixed](d2-null-mixed-2026-12-15.md). In the adapted frame xi'=e^0+e^1/15. The Gram diagonal is

    (-15/16,16/15,1,1,2,6,12,-4,-2,-32/15,-32/15,15/8,15/8,2).

The common nonzero volume factor is stripped exactly as in that owner; the trace is normalized by128. The following indices belong to this computational frame, not physical component labels. With gamma_ab=gamma_a gamma_b, the predeclared six directions in order are

    t = (e^12 gamma_0, e^12 gamma_2, e^12 gamma_3,
         e^11 gamma_0, e^11 gamma_2, e^8 gamma_0).

They are precisely the actual dual tests used for the preceding mixed minor. The full independent connection carrier is not restricted to grade1. The [primary-minus rule](native-john-real-form-2026-12-03.md) gives gamma_I^sharp=(-1)^[r(r+1)/2]gamma_I, so real grades1 and2 both lie in the allowed skew real class.

## 3. Rank and the actual dual

For each t_j compute K_xi(t_j) as a13-form with Clifford coefficients. All output coefficients are grade2. The six columns in this45-row coordinate output have rank6. To authenticate a native pairing rather than a coordinate rank, select the following real grade2 one-forms:

    u = (e^13 gamma_(8,13), e^13 gamma_(11,13), e^13 gamma_(12,13),
         e^3 gamma_(0,12), e^2 gamma_(0,11), e^2 gamma_(0,12)).

Here gamma_(a,b) means gamma_a gamma_b; the commas separate Clifford indices. These tests are the nonzero coordinate duals selected by exact row elimination to exhibit rank, not a preferred physical boundary law.

Let B_ij be the normalized top-form coefficient tr[u_i K_xi(t_j)]. Exactly,

    B = 2 * [[0,0,0,0,0,1],
             [0,0,0,1,0,0],
             [1,0,0,0,0,0],
             [0,0,1,0,0,0],
             [0,0,0,0,1,0],
             [0,1,0,0,0,0]],       det B = 64.

In the ordered basis(t,u), the actual derivative pairing is

    J = [[0,-B^T],[B,0]],   J^T=-J,   rank J=12,   det J=4096.

Both same-grade blocks vanish. That makes them isotropic relative to this12-plane, not radical. In particular no nonzero combination of the six t_j pairs to zero against every allowed connection variation. These two six-planes are complementary Lagrangian halves **of this finite nondegenerate restriction only**, not proven polarizations of the full solution trace space.

An independent blade check uses t1=e^12 gamma0 and u3=e^13 gamma12 gamma13. Only the relevant Theta triple(0,12,13) contributes; the Clifford squares cancel the inverse-Hodge factors and the result is+2. The transformed xi1 component contributes zero to that pairing. This explains the integer minor without treating its normalization as physical.

## 4. Identification with the action's normal current

At fixed B and Theta, the [owned primitive potential](wedge-shiab-action-recheck-2026-11-27.md) is

    theta_T(v) = (1/2) tr[v(Theta T - T Theta)].

For independent variations u,v use omega_T(u,v)=delta_u theta_T(v)-delta_v theta_T(u). Graded cyclicity gives

    omega_T(u,v) = tr[Theta(uv-vu)],
    xi wedge omega_T(u,v) = tr[u K_xi(v)].

The probe independently computes the potential curl and verifies this last equality on all144 entries of the selected12-plane. Its sign matches the declared orientation and variation order. Thus J is a restriction of the local normal presymplectic-current coefficient, not merely an auxiliary skew matrix. A different consistent orientation flips its sign and leaves rank unchanged.

This is before solving the coupled equations, restricting to an admitted trace domain, quotienting degeneracies or integrating a completed solution-space current. Fixed-metric connection variations need not by themselves extend to coupled tangent solutions. Conservation on the full on-shell tangent system and finite boundary generators remain separate. The full presymplectic current includes metric variations and their higher jets; the present restriction cannot classify its full radical.

## 5. Consequences and limits

The weighted TT block vanished because a first-order term was suppressed by the metric2/connection1 weights. The native first-order form still pairs every one of the selected grade1 directions with an allowed grade2 direction. Deleting those grade2 variations would be an additional restriction, not a consequence of a zero same-grade block or a changed positive coefficient norm.

This refutes only the inference “zero weighted TT or zero same-grade pairing implies these six directions are kinetic null/multiplier directions.” It does not prove absence of canonical constraints, nor that no linear combination with metric or other connection variables can be gauge. The first-order constraint chains and their preservation must still be derived on the full declared system. The six signs in the earlier weighted symmetric coefficient and the rank12 of this alternating current answer different questions; an alternating form has rank, not a positive/negative inertia.

[Certificate](../../lab/process/d2-connection-kinetic-certificates.json):27 exact controls, actual trace-dual minor, normal-current identity on144 entries, opposite-grade structure, zero covector, linear scaling and wrong-bracket control. [Probe](../../tests/program-focus/d2_connection_kinetic_probe.py) supports deterministic nonwriting replay. [Lean](../../Lean/GUFormalization/D2ConnectionKinetic.lean) checks limited integer determinant/dimension facts only. [Reviews](../../lab/process/hostile-reviews/2026-12-16-d2-connection-kinetic-review.md) check native algebra, variational current and overclaim boundaries independently.

B385->386, LB244->245; bets unchanged, LC due387. Requirements(i)-(iii), LT-SM8 and class-C hosting remain under their existing owners. No new full boundary-rank computation is needed: the next substantive constraint step must combine the metric higher-derivative variables with connection equations and the admitted tangent domain, rather than declaring the six selected directions multipliers from their weighted block.

Plain English: the coupling directions are not motionless multipliers merely because a leading approximation hides their first-order term. They have exact allowed partners in the action's local current. This sharpens what a genuine constraint reduction must handle; it does not yet say which physical degrees of freedom survive.
