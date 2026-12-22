---
title: The leading native mixed response has a bounded nonzero preconditioned limit
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: b399dbb3b0cc3e1946d543fae62ba9356ebaf5aa
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test the leading native preconditioned mixed response in the ordered point and small-coupling limit.
actual_delta: ESTABLISHED bounded rank-four limiting response and vanishing correction-correction leading bank; fixed-parameter estimate UNDETERMINED.
class_covered: B493 W196 coupled seed and full forced mixed response on B457 constant-eta zero-matter small-h D2 map; R to zero then h to zero at fixed frequencies then large input frequency.
premises:
- explorations/conditional-build/d2-metric-quadratic-2026-12-21.md
- explorations/conditional-build/d2-temporal-response-2026-12-21.md
- explorations/conditional-build/d2-mixed-tensor-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same reconstructed D2 functional; no SOURCE or physical-state identification.
kill_condition: An ordered limiting estimate cannot establish or exclude a fixed-parameter nonlinear inverse.
---

# Leading nonlinear mixing does not add a frequency loss in this ordered limit

**ESTABLISHED:** in the stated ordered limit, h times the actual B493 mixed response composed with the stationary input inverse is bounded at large frequency. Its limiting matrix is nonzero and has rank four. An exact native calculation finds that all 1,000 leading correction-correction coefficients vanish. Consequently the subtraction that makes B493's seed satisfy the coupled linear equations leaves this leading mixed coefficient unchanged.

**UNDETERMINED:** a uniform estimate at fixed positive h and fixed regulator, the higher nonlinear remainder, actual nonlinear coupled solutions and the full U01/U03 bridges. The conclusion concerns h times the preconditioned response after taking R to zero and then h to zero, before taking frequency large. It is not a bound uniform in these parameters.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: leading native input-preconditioned mixed metric response
carrier: W196 input labels and W196 tensor W196 forced coefficient family LAYER=ambient CHIRALITY=N/A
pairing: original weak basic-metric variation ON=basic-metric-tests
real_structure: complexified real coefficient equations, conjugate clock modes
grading: normal kernel/image, not a physical state grading
action_owner: repository-construction -- unchanged D2 Sw with matter zero
target: ordered limit of the Hessian composed with stationary right inverse MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: leading native preconditioned-response diagnostic; actual_delta: ESTABLISHED at ordered-limit scope, fixed-parameter estimate UNDETERMINED.

## 1. Registration and exact scope

[Preregistration](../../lab/process/d2-mixed-leading-preregistration-2026-12-21.json) was published at `7a4cf2c2c` before controls. E/R/U=.80/.02/.18, readiness-informed by owner formulas and independent preliminary review. One attempt, at most45 grouped controls. The selected eleven-by-ten input bank and all ten metric rows were fixed in advance. The vanishing subbank and explicit limiting matrix are outcomes, not selection criteria used to change the bank.

B448 owns the complete quadratic metric variation. B454 owns the small-h initial jets and leading stationary response. B493 owns the full forced mixed solution, its source-dependent kernel trace and the chosen nonzero coupled seed. This run evaluates their actual leading contraction, rather than repeating the chain rule or changing the correction family. The original nonlinear map, regulator shape and action are retained.

## 2. Order of limits and coupled seed

Let Qraw(lambda;h,R) be the original ten-column weak metric response and Hraw(nu,lambda;h,R) the full B493 bilinear response. Begin with the raw composition

    Hraw(nu,lambda)[wstar(h,R), I10 Qraw(lambda)^-1 r].       (1)

The common regulator-volume factor cancels in (1). First shrink the ordinary ball to y*=diag(-1,4,9,16), then take h to zero with nu and lambda fixed and outside the limiting response zeros. Finally take |lambda| to infinity, with nu fixed. One can use generic nonzero imaginary nu and imaginary lambda. No fixed h or fixed R is selected by this diagnostic.

B493's extra label is wextra=(0,0); the ten correction labels are

    (0,4),(0,8),(0,9),(0,10),(1,8),(1,9),(1,10),
    (2,9),(2,10),(3,10).

The pointwise small-h stationary response is Q0(lambda). In particular the seed has the finite limit

    wstar0=wextra-I10 Q0(nu)^-1 qextra0(nu).               (2)

The full Q0(nu), with its lower coefficients, belongs in this formula. Its leading large-frequency matrix cannot replace it. Section4 proves that the unknown subtraction does not affect the coefficient tested here.

## 3. Retain the forced field before taking the limit

At the initial face rho=1, the homogeneous inputs have the B454 limits

    U -> v=P²a,       h DB U -> n wedge d,  d=-Pa,
    V -> v'=P²a',     h DB V -> n wedge d', d'=-Pa',

with n=d rho and q(n)=1/2. These leading fields and derivatives do not depend on the fixed clock frequencies. For the actual mixed field Z, B493 gives

    rZ(1)=0, qZ=C2,h^-1 s0,
    rZ'=A2^-1(s1-B2,mu C2,h^-1 s0), mu=nu+lambda.

At fixed frequencies, s0,s1=O(1), C2,h^-1=O(h), and the other displayed derivative blocks are bounded as h->0. Thus Z=O(h) and rZ'=O(1). Differentiating the kernel reconstruction retains s0': it is O(h^-1), since an input normal derivative is O(h^-1). Therefore qZ'=O(1), not necessarily O(h), and DB Z=O(1). Tangential derivatives at the initial face obey the same fixed-frequency bounds by the finite equivariant family. These are face estimates; no uniform h estimate away from that face is asserted.

In the full linear metric response H_gT Z, the curvature variation times Z is O(h); the kinetic terms contain DB Z times Tstar=O(h), or DB Tstar=O(h) times Z; and the mass variation has h^-1 Z Tstar=O(h). Terms involving the varied connection b_a and cubic terms are smaller or O(h). Thus H_gT Z=O(h). This conclusion accounts for the forced source derivative instead of setting the full mixed trace to zero.

Only the direct quadratic kinetic and mass terms survive after multiplying the full response by h. For a basic metric test a, define the native bilinear coefficient

    C_a(v,v') = 1/2 tr Theta_a[
       (n wedge d)v' + v'(n wedge d)
       +(n wedge d')v + v(n wedge d')]
       +1/2 tr[v S_a v' + v' S_a v].                    (3)

At constant eta, Theta_a and S_a have exactly one base derivative of a. Terms with b_a have at most two derivatives but carry no h^-1 singularity here; cubic terms contain Tstar=O(h). The weak temporal transpose therefore gives

    lim_h->0 h Hpoint(nu,lambda)[w,w']
          = -(nu+lambda) C[w,w'].                       (4)

This uses the complete B448 polarization; it does not discard a competing h^-1 term.

## 4. Exact native coefficient bank

The probe constructs all ten variations from the native Christoffel lift at eta:

    Gamma_mu^a_b = eta^az (xi_mu p_zb + xi_b p_zmu - xi_z p_mub)/2,
    C_mu = Gamma_mu^T y + y Gamma_mu,
    delta Q = [0,0;-C,0],  U=e0 delta Q e0^-1.

Here xi=(1,0,0,0), and e0 is the owned rational adapted coframe. Since e=e0 Q with e0 depending on y but not the primitive base metric, these variations give Theta_a=D_U Theta and S_a=D_U S-S D_U. This assertion about the algebraic coframe/Hodge tensors is valid for all ten p; it does not assert the flat-coordinate formula for the curvature variation on spatial p. Independent inverse-Gram differentiation checks S_a on all14 one-form slots for every row.

Rows are ordered 11,12,13,22,23,33,00,01,02,03. Evaluating (3) for eleven first labels and ten second labels gives **1,000 zero correction-correction entries** and these11 nonzero extra-label entries:

| Metric row | Second label | C[wextra, label] |
|---|---|---:|
| 11 | (0,4) | 286 |
| 11 | (1,8) | -54 |
| 12 | (1,9) | -64 |
| 13 | (1,10) | -135/2 |
| 22 | (2,9) | -256/9 |
| 23 | (2,10) | -30 |
| 33 | (3,10) | -135/8 |
| 00 | (0,4) | 5522 |
| 01 | (0,8) | 572 |
| 02 | (0,9) | 572 |
| 03 | (0,10) | 572 |

Consequently C[wstar0,I10 z]=C[wextra,I10 z] for every z, independently of the coefficients in (2). This is an exact protection against cancellation by the coupled-seed subtraction at this order. It is not a statement that the full finite-h subtraction is irrelevant.

## 5. Explicit large-frequency limit

B454 supplies, with unknown lower terms retained,

    Q0(lambda)=D(lambda)(Qlead+o(1)),
    D(lambda)=diag(lambda³ I6,lambda I4),
    det Qlead=2652950875/262144 != 0.

**Inherited sign correction:** B454’s prose lists positive temporal entries in Qlead, but its exact certificate and weak-transpose convention give **-1257,-111,-111,-111**. The four sign flips leave its determinant unchanged. This run authenticates the complete Qlead against B454’s selected certificate columns and uses their negative temporal signs. The earlier rank/nonzero-determinant result is unaffected; the positive-sign prose must not be reused.

Thus Q0^-1=(Qlead^-1+o(1))D^-1. The row-scaled remainder is a finite negative-power polynomial here. For the coefficient matrix Cextra in section4,

    -(nu+lambda) Cextra Q0(lambda)^-1
       -> -Cextra Qlead^-1 diag(0_6,I4).                (5)

The first six residual columns tend to zero. The last four columns, labelled00,01,02,03, are

    row11:  (286/1257, 0, 0, 0)
    row12:  (0,0,0,0)
    row13:  (0,0,0,0)
    row22:  (0,0,0,0)
    row23:  (0,0,0,0)
    row33:  (0,0,0,0)
    row00:  (5522/1257,0,0,0)
    row01:  (0,572/111,0,0)
    row02:  (0,0,572/111,0)
    row03:  (0,0,0,572/111).

This matrix has rank four. It is the ordered limit of **h times** (1). It establishes neither h-uniform boundedness nor fixed-h boundedness of (1). The conjugate seed sideband has the same leading coefficient and frequency limit, by the real equations and the vanishing subbank. There is no extra h in the B486 lift normalization.

## 6. What this changes and what it does not

The leading native interaction does not itself create an extra frequency loss after stationary input preconditioning in this ordered limit. The exact zero subbank is a concrete candidate cancellation to seek in the full response, not a general protection theorem. A next ordinary B test should determine whether a corresponding finite-h factorization or bounded remainder survives on the original fixed regulator. B492's stationary inverse and B493's mixed response still allow exponential upper bounds separately; (5) does not improve those fixed-parameter bounds.

The countercontrol h*lambda has zero small-h limit at every fixed frequency and is unbounded in frequency for every fixed positive h. Thus exchanging the limits would be invalid without new estimates. Higher nonlinear orders also remain separate.

[Probe](../../tests/program-focus/d2_mixed_leading_probe.py) and [certificate](../../lab/process/d2-mixed-leading-certificates.json):32 grouped exact controls, native coefficients, full wedge-trace replay, planted kinetic/mass omissions and weak-sign control, and ordered-limit countercontrols. Review’s complete-matrix comparison caught the inherited four-sign prose error after the first determinant-only check; the final probe rejects that matrix despite its unchanged determinant. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-mixed-leading-review.md) addresses the native transfer and strongest overclaim. Outcome ESTABLISHED at the registered diagnostic scope; Brier .0728.

Counter494->495, LB326->327; Joint17/24 and Merge18/24 unchanged. LC495 is next under existing precedence. Eight full U01 obligations remain open, zero additions/closures. U03 follow-ups remain deferred; E1 unspent/not ready. No Joe decision or reprioritization.
