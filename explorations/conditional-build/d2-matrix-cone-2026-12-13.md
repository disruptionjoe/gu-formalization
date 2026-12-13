---
title: No fixed linear sign certificate for the full D2 leading metric matrix
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T1
expected_delta: Prove or exclude a fixed linear full-fibre sign certificate
actual_delta: RULED OUT fixed nontrivial linear sign contractions at the stated clock; integrated cancellation UNDETERMINED
class_covered: Same D2 leading metric4 coefficient, g0 eta, xi e0, all Lorentz-signature fibre metrics; six spatial metric amplitudes
premises:
- explorations/conditional-build/d2-metric-fourth-2026-12-13.md
- explorations/conditional-build/d2-fibre-moment-2026-12-13.md
source_bridge:
  status: conditional
  reason: Existing conditional D2 coefficient only, not source action or physical domain
kill_condition: Scoped technical sign-certificate exclusion only; no GU or action-class kill
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# The complete matrix does not restore a fixed-sign integration argument

program_target: LB-CLASS

tier: T1

expected_delta: decide fixed linear sign certificates for the complete leading metric matrix.

actual_delta: RULED OUT nontrivial fixed linear one-sign contractions in the declared coefficient class; universal integrated noncancellation and actual regulator value UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). No physical energy, stability, state, class-C membership or SOURCE verdict.

Basis `eed4e8e241d2639558f5da63d9dff06d808c1e84`. [Criteria and forecast](../../lab/process/d2-matrix-cone-preregistration-2026-12-13.json) published at `3946d2f9d` before computation. Ordinary B352/LB219; LC next355. The preceding scalar [shape moment](d2-fibre-moment-2026-12-13.md) made this full-matrix discriminator ready. Broader hosting/domain alternatives retain the unprovided maps in [readiness §4a](../../lab/process/drift-followup-2026-12-11.md). Tier1 review applies to this technical exclusion; no scientific matrix cell or ledger row moves.

## 1. Fixed object, not a chosen regulator

```gu-typed-objects
result: fixed-linear sign certificate classification for the leading primitive metric matrix
carrier: same D2 K95 g(x), independent T and bars, zero matter; six spatial symmetric metric amplitudes at xi=e0 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: original real trace normalized by128, q1=-(39/2)B; matrix contractions are auxiliary tests ON=leading-local-coefficient
real_structure: same epsilon1 real own-wedge construction
grading: base derivative order4 and leading h order, not physical spectrum
action_owner: repository-construction -- unchanged D2 Sw+SF and native density
target: arbitrary fixed real linear functional on Sym6 coefficient matrices MAP-TYPE=intertwiner
```

Reuse the [metric4 owner](d2-metric-fourth-2026-12-13.md). At xi=e0 the four p0mu directions are the algebraic gauge-symbol kernel; this is not a first-class constraint assertion. Let P be the remaining real symmetric3×3 amplitude, coordinates(11,12,13,22,23,33). Denote the corresponding quadratic-form matrix by B_y. A fixed linear sign certificate means a real linear functional ell on Sym6, nonzero on the coefficient span, with ell(B_y)>=0 for **every** allowed y (or <=0, by reversing ell). It is independent of y and of the eventual regulator.

Multiplying all matrices by -39/2 converts to q1 without changing the existence question. Multiplying each matrix by the positive native density also preserves the pointwise sign question. A y-dependent contraction is not this method: it cannot in general be pulled outside the fibre integral to test one base-only coefficient matrix.

## 2. Three frozen metrics and exact averages

All metrics were fixed before execution:

```
y0=diag(-2,1,1,1),
y1=diag(-4,1/4,1,1),
y2=[[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]].
```

Each has one negative and three positive eigenvalues. The off-diagonal y2 is a nondegenerate Lorentz metric, although xi is y2-null. The declared regulator class is the full Lorentz fibre, not a subsequently chosen common-time subdomain. No physical admissibility statement is inferred from that signature alone.

From the owned curvature response, set R_i to the boost with entries(R_i)0j=(R_i)j0=Pji/2, and Omega_i=R_i^T y+y R_i. Then

```
B_y(P,Q)=sum_ij [(y^-1)00(y^-1)ij-(y^-1)0j(y^-1)i0]
                         K_y(Omega_i(P),Omega_j(Q)).
```

The full inverse-metric cross term is essential. Exact controls give B_y0(P,P)=tr(P²)/8 and B_y2(P,P)=-(2P11²+P12²+P13²). The full y1 matrix is in the certificate.

Spatial O in SO3 fixes eta and xi. With L=diag(1,O), tensor covariance gives

```
B_(L y L^T)(P,Q)=B_y(O^T P O,O^T Q O).
```

Let barB_j denote normalized SO3 Haar averaging of this quadratic form. **This is a proof operation, not a new fibre measure, regulator or physical average.** Every rotationally invariant quadratic form on Sym3 has the form alpha tr(P²)+beta(tr P)². This follows from Sym3=scalar⊕traceless, with irreducible real traceless spin2 representation. Its coefficients can be recovered from the scalar direction and Frobenius operator trace:

```
v=B(I,I)=3alpha+9beta,
t=Tr_Frob(B)=6alpha+3beta,
alpha=(3t-v)/15, beta=(2v-t)/15.
```

The Frobenius coordinate Gram is diag(1,2,2,1,2,1). It is an auxiliary trace used to compute an invariant average, not an adopted physical norm.

| Orbit | alpha | beta |
|---|---:|---:|
| y0 | 1/8 | 0 |
| y1 | 1053/640 | 189/640 |
| y2 | -7/15 | -1/15 |

The resulting exact positive relation is

```
(16/21) barB0 + (128/567) barB1 + barB2 = 0.       (1)
```

The positive weights are a mathematical cone certificate. They are not weights assigned to a physical domain or density. In particular an orbit average over lower-dimensional sets is not a compact fibre regulator.

## 3. The finite samples are insufficient; the full orbit span is proved

The preregistered rational rotations from nonzero quaternions in{-1,0,1}^4 give40 distinct rotations. The three corresponding finite orbit lists span only **13**, not21, dimensions. The initial probe's expected full-rank assertion failed and was corrected to report13. No conclusion about arbitrary functionals is based on those finite samples, and no new sample metrics or rotations were chosen after seeing them.

To establish the continuous orbit span, use the exact infinitesimal action already defined by O^T P O. For the three standard skew generators J12,J13,J23, let L_a act on Sym3 by

```
P -> J_a^T P+P J_a,
M -> D_a(M)=L_a^T M+M L_a.
```

Starting from the three fixed B matrices, close their linear span under these three D_a. Exact rational elimination yields dimensions

```
3 -> 7 -> 12 -> 16 -> 21.
```

The certificate lists21 independent derivative-word columns, their seed/generator paths, the three generator matrices, and their nonzero determinant

```
-112260496773657258905015578854059456709375 / 75557863725914323419136.
```

This is an **unplanned analytic proof-method extension** after the preregistered finite sample failed to span Sym6. The original target was the fixed-linear full-fibre sign question; it and the three seed metrics, outcomes and forecast are unchanged. The finite-sample method did not itself succeed. Lie closure proves the same full-orbit span without choosing new sample metrics, rotations, domains or parameters. The span of the complete SO3 orbits contains their derivatives, since it is finite-dimensional and hence closed. Repeated differentiation therefore puts every listed column in that span. Rank21 exhausts Sym6. The fixed finite-rank13 certificate is retained separately as a control against confusing a finite sample with the full orbit.

## 4. The sign-certificate theorem — RULED OUT in the stated class

Suppose ell(B_y)>=0 for every Lorentz fibre metric y. Apply ell to(1). Each averaged scalar is nonnegative and each weight is positive; hence each averaged scalar is zero. On each compact SO3 orbit, ell(B_(L yj L^T)) is continuous and nonnegative. Haar measure has full support, so a zero integral forces that function to vanish identically. Thus ell annihilates all three full orbits and every derivative-word column. Their exact rank21 implies ell=0.

Therefore no nontrivial fixed linear functional has one sign throughout this coefficient class. The same applies with the sign reversed or to q1=-(39/2)B. The theorem includes contractions with positive or indefinite fixed test matrices; it is not merely a test of the ordinary matrix trace.

Equivalently, every nonzero fixed linear functional takes both signs somewhere in this full-fibre matrix family. This does not identify which full-dimensional regulator, if any, makes the **whole** integrated matrix vanish. No such regulator is constructed, fitted or adopted here.

## 5. Consequences and exact limits

| Question | Outcome |
|---|---|
| Can a fixed full-matrix linear sign contraction prove noncancellation on every allowed regulator? | RULED OUT in the fixed-clock leading-coefficient class above. |
| Is the leading matrix generically nonzero after integration? | ESTABLISHED at the preceding owner's positive ray-profile scope; unchanged. |
| Does any allowed smooth compact regulator cancel the full matrix? | UNDETERMINED: a regulator realization/whole-matrix moment proof would be needed; orbit balance alone is not it. |
| Does every regulator preserve the metric4 term? | UNDETERMINED; the present theorem removes one certificate method, not the proposition. |
| Does a restricted physical fibre domain or nonlinear matrix invariant work? | UNDETERMINED; no physical restriction adopted and no such invariant proved. |

The theorem is about the order-h primitive metric coefficient at one fixed clock. It does not decide finite-coupling cancellation, the actual unspecified regulator, an eliminated metric equation, class-C derivative-order convention, physical energy or constraints. The fibre-boundary primitive remains retained; this run does not reopen D2's capped exterior. Holding K95 and the conditional construction does not make this a SOURCE verdict.

**Continuation:** stop looking for a fixed linear sign certificate in this class. At the next ordinary B selection, compare the ready class-level alternatives with a genuinely different owned discriminator, such as a whole-matrix moment identity; do not start a regulator-fitting campaign. A C-membership verdict still requires its separately named primitive-versus-eliminated order convention. No priority change is installed.

## 6. Acceptance and closeout

[Probe](../../tests/program-focus/d2_matrix_cone_probe.py), [certificate](../../lab/process/d2-matrix-cone-certificates.json), [Lean fragment](../../Lean/GUFormalization/D2MatrixCone.lean), [reviews](../../lab/process/hostile-reviews/2026-12-13-d2-matrix-cone-review.md).26 grouped exact checks and four false-premise countercontrols. Two independent specialists plus hostile review accepted the stated scope, and the Lean fragment compiled with the pinned toolchain. The Lean fragment checks rational balance, its positive weights and the elementary nonnegative-sum argument; native geometry, Haar integration and the rational21×21 rank certificate remain exact prose/computation plus review, not fully formalized differential geometry.

Main forecast E/R/U=.25/.50/.25; RULED OUT Brier .375. Counter352->353, LB219->220; no cell, ledger, SOURCE, grade, bet, cap or physical-choice movement.

**Plain English.** Looking at the whole matrix does not supply the hoped-for fixed-sign shortcut: every fixed nonzero linear contraction changes sign somewhere in the allowed fibre. That is a limit on this proof method, not proof that integration cancels the term. The earlier generic survival result remains intact. The next useful test must use a different structural identity or an independently specified domain, rather than another fixed contraction.


### Status reconciliation

| Claim | Prior | Current | Weakest dependency | Current pointers updated |
|---|---|---|---|---|
| Fixed linear full-fibre sign certificate at xi=e0 | UNDETERMINED in the fibre-moment continuation | RULED OUT in the exact technical class | Native coefficient, covariance, Haar positivity and exact full orbit span | This owner, latest CURRENT-STATE result, reuse index and dated research/verification/next-step sections |
| Whole integrated metric4 cancellation/noncancellation | UNDETERMINED | UNDETERMINED | Actual shape moment or a different universal identity | No stronger statement introduced |

Searched the predecessor owner and current front-door/reuse references for fixed-sign/noncancellation wording. Dated predecessor next-test statements remain historical; the new latest result supplies the outcome. No canon, physics ledger or source-register claim is changed.
