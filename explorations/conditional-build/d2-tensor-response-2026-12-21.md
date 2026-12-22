---
title: The complete native metric response has a finite tensor-label clock ODE realization
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: d7e73140625ea2bb52b1c2988c0bb5f5c322dab6
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Realize the full ten-row native response in an exact finite clock ODE family.
actual_delta: ESTABLISHED W196 tensor-label realization, full initial-jet transfer and integrated rank ten; nonlinear inverse remains UNDETERMINED.
class_covered: Native zero-matter constant-eta small-h branch, local one-clock tensor-equivariant real connection families and ordinary fibre regulator.
premises:
- explorations/conditional-build/d2-clock-source-2026-12-21.md
- explorations/conditional-build/d2-clock-compatibility-2026-12-21.md
- explorations/conditional-build/d2-clock-analytic-2026-12-20.md
- explorations/conditional-build/d2-temporal-response-2026-12-21.md
source_bridge:
  status: conditional
  reason: Reconstructed-action linear response, not SOURCE, physical admission or nonlinear solution closure.
kill_condition: A frequency upper bound or point minor does not prove a uniform nonlinear inverse.
---

# An exact finite ODE now carries all ten native metric response rows

**ESTABLISHED:** the ten seed responses from B454 can be realized by one finite tensor-label clock ODE, with all geometric, label and background lower terms retained. The actual small-h first jet reproduces the kinetic contribution in the owned rank-ten certificate. A generic fixed frequency, sufficiently small h and then a sufficiently small ordinary regulator give an invertible integrated ten-row response in this family.

This is an alternative linear realization of the response, not equality with the earlier auxiliary-jet bank. It makes a finite native ODE and its original integrated output available for high-frequency analysis. **UNDETERMINED:** a lower singular-value estimate, a right inverse at nonstationary backgrounds, nonlinear closure, full L1/L2 and E1 readiness. No full U01 obligation closes.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No scientific matrix cell/intersection, ledger verdict, SOURCE, grade, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: finite tensor-equivariant full native linear response realization
carrier: full real primary-minus connection coefficients with W196 auxiliary tensor labels LAYER=ambient CHIRALITY=N/A
pairing: original integrated weak basic metric variation ON=held-basic-metric-tests
real_structure: real tensor labels and real Clifford coefficients, complexified only for frequency
organization: normal kernel/image and principal flag, not particle or gauge decomposition
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: finite ODE realization of full integrated metric response MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: finite native full response; actual_delta: ESTABLISHED in the declared linear class.

## 1. Registration and why this is a different step

[Preregistration](../../lab/process/d2-tensor-response-preregistration-2026-12-21.json), published at `968deee42`: E/R/U=.65/.02/.33, readiness-informed, one attempt, cap40 grouped controls. B481 left the nonlinear inverse open and explicitly excluded another finite cutoff as its solution. Here the target is a new realization of the underlying response, not another cutoff or amplitude order.

[B436](d2-clock-source-2026-12-21.md) gives an exact tensor-equivariant ODE for the W40 metric-source envelope. [B437](d2-clock-compatibility-2026-12-21.md) gives an invariant homogeneous family, but not ten-row surjectivity there. [B454](d2-temporal-response-2026-12-21.md) gives a complete ten-row minor using arbitrary local homogeneous germs. The bridge below puts its ten grade-one seeds in a lawful finite clock family. Targeted reuse found no prior such full-response realization. The source derivative, old minor and flag algebra are reused, not claimed as new computations.

## 2. A canonical grade-one tensor-label family

At Gamma=0, under constant-Jacobian affine changes, the tangent of the metric bundle has the equivariant splitting

    U=V plus Sym²(V*),   V=R4,   dim U=14.

This is affine/local naturality, not a splitting under arbitrary diffeomorphisms. Let W=U* tensor U, dimension196. The clock-preserving affine group acts by the natural tensor representation; translations act trivially on W. The full ambient metric G_y=diag(y,K_y), with the owned trace-reversed K_y, supplies Clifford multiplication c_y on tangent vectors. Define

    I_y(alpha tensor v)=alpha tensor c_y(v).             (1)

This identifies W with the grade-one End(S)-valued one-forms in the native real primary-minus carrier. If gamma notation starts with covectors, insert G_y-sharp before c_y. It is the **ambient** metric, not merely the basic metric. Naturality of the Clifford relation and Chevalley identification makes (1) intertwine affine transport and the metric-dependent spin-frame transition. Spin acts on End(S) by conjugation, so its central sign is irrelevant. Grade one is preserved and belongs to the owned real sector.

At a clock representative the SO3 module U is 3V0+2V1+V2. Consequently

    W = 14V0 + 21V1 + 15V2 + 5V3 + V4,                 (2)

where dim V_l=2l+1. This is a consistency check of the tensor carrier, not a physical multiplicity statement.

With rho=-y^-1(dt,dt)>0 and H=SO3, use the finite bundle

    E_W(rho)=Hom_H(W,E_real(rho)).                       (3)

Here E_real is the full real-Clifford-coefficient sector of the primary-minus carrier, not the separate imaginary coefficient sector.

Let P=P(d rho). The initial map

    r0=P² I_y at rho=1                                 (4)

is H-equivariant and image-valued, because the normal symbol has semisimple zero. This is one map whose values are labeled fields. It does not assert that evaluation at one universal fixed label is onto E_real.

Use the B454 point y*=diag(-1,4,9,16), on the rho=1 orbit. The clock-preserving map A=diag(1,1/2,1/3,1/4) sends the standard representative eta to y* by inverse congruence. Fix ten **distinct** labels w_l through I_y*^-1 so that I_y* w_l is the B454 seed a_l, in its certified order:

    e0 gamma4, e0 gamma8, e0 gamma9, e0 gamma10,
    e1 gamma8, e1 gamma9, e1 gamma10,
    e2 gamma9, e2 gamma10, e3 gamma10.

Transport the initial family and labels together. At y*, (4) evaluated at w_l is exactly P²a_l. The label choice is finite analytic test data, not an adopted physical field or a frequency-dependent fit.

## 3. Exact ODE with all label derivatives

The B436 derivation applies to (3): L acts on the native factor while orbit transport differentiates both that factor and the W* representation. Normal kernel/image projectors and all-covector zero compression commute with H. In analytic frames the exact homogeneous equations are

    C_h q+(D0+lambda D)r=0,
    A r_rho+(B0+lambda B)q+(E0+lambda E)r=0,
    C_h=h^-1 I+G_W+V_W(h),  V_W(h)=O(h).                (5)

A is invertible on the normal image. G_W includes the label/orbit/frame terms; it is not the old invariant-only lower matrix. For fixed finite W on a compact collar it is bounded. Thus C_h^-1 exists for sufficiently small nonzero h. No numerical interval containing h=1/12 is claimed.

Elimination gives the actual finite ODE

    r_rho=F_lambda r,
    F_lambda=-A^-1[(E0+lambda E)
                    -(B0+lambda B) C_h^-1(D0+lambda D)],
    q=-C_h^-1(D0+lambda D)r.                            (6)

All coefficients are analytic on one local complex rho disk and polynomial of degree at most two in lambda. Linear ODE existence on a smaller fixed disk holds for every finite lambda; its coefficients have no frequency-dependent singularities in rho. The solution depends entire-holomorphically on lambda. Orbit transport recovers actual fields exp(lambda t)T_l(y) solving L T=0 on a common local neighborhood. This is a finite matrix system, not a claim that its coefficient matrices or integrated outputs have been numerically assembled in this run.

The constant-basic-metric independence used by B436 justifies this covariance for the zero-matter connection equation. The metric row below is evaluated directly at held g0=eta on V; its covariance under the larger group is not assumed.

## 4. Initial jets, including the singular kinetic term

Choose (4) as h-independent initial image data. For each fixed lambda all tangential/orbit derivatives at rho=1 are bounded as h approaches zero: they act in fixed finite representations and analytic frames. Equation(5) gives

    q=O(h),      h partial_rho r -> -P_im^-1 r0.          (7)

Here the h^-1 identity term in the full image equation is retained. Differentiating q=-C_h^-1 D_lambda r gives h partial_rho q ->0: C_h^-1=O(h), its rho derivative is O(h²), D_lambda and its derivative are bounded at fixed lambda, and r_rho=O(1/h). Bounded frame derivatives do not change these limits.

Therefore the evaluated actual field for seed a_l satisfies, at y*,

    T_l -> v_l=P²a_l,
    h D_B T_l -> d rho wedge d_l,  d_l=-P a_l.           (8)

The normalization is important: these ODE fields already have image value r0; they are not multiplied by the auxiliary bank's extra h. They reproduce its **normalized limit**, not its finite-h solution. Matching v_l without (8) would miss B454's kinetic contribution. No uniform h limit on a fixed-width collar, or simultaneous high-frequency/small-h limit, is asserted.

## 5. Original metric output and inherited rank ten

Evaluate the full original weak mixed metric variation on these fields, using base-only integration by parts and every fibre-face-sensitive term. For fixed lambda, (8) gives precisely B454's limiting temporal coefficients

    -lambda[-tr(v S D_U t1)
      +(1/2)tr((D_U Theta)((d rho wedge d)t1+t1(d rho wedge d)))].

Its six spatial cubic coefficients depend on v alone; the normal-jet term cannot change their cubic coefficient. Thus the coefficient of lambda^22 in the point-density determinant is the same authenticated number

    2652950875/262144 != 0.                              (9)

The probe checks the stored minor, selected labels and determinant arithmetic; it does not rerun the old784-column search. The new transfer is (1)–(8).

Choose a nonzero fixed real or imaginary lambda outside the limiting determinant's finite exceptional set, then sufficiently small h preserving the point minor. The ten ODE fields share an actual analytic collar. Finally choose an ordinary fixed coordinate ball V around y* inside it. Volume-normalized integrated responses converge to the point densities as V shrinks. Their ten-by-ten matrix Q_ODE(lambda,h,V) is therefore invertible for sufficiently small V. The regulator need not respect the clock group; no new regulator shape, weight or boundary law is chosen.

Explicitly, flattening (3) in a finite basis, the fundamental matrix of (6), the reconstruction of q and its derivatives, orbit/label transport, and the original weak metric differential expression determine Q_ODE by an ordinary fixed compact integral. This is a finite ODE/output realization of the full response. It need not equal B456's Q(lambda) away from the small-h point limit. Its zeros and inverse estimates must be studied on their own merits.

## 6. Forward bound: the flag proof transfers, not a lower bound

The stronger B433 estimate can be checked on (3), without dropping its new lower terms. For the normal/clock pencil on this finite family, restricted kernel rank is constant: the ambient analytic kernel projector and group inverse commute with H, act trivially on W*, and preserve the real sector. Set

    T=A^-1 P_RR(dt), U=A^-1 P_RK(dt), D=P_KR(dt).

The kernel Schur complement gives D T^j U=0 for all j. The finite Krylov span Vflag=sum im(T^j U) is T-invariant, contains im U and lies in ker D. Writing F_lambda=F0+lambda F1+lambda² F2, the exact eliminated coefficients satisfy

    F1 Vflag subset Vflag, im F2 subset Vflag, F2 Vflag=0.

This algebra allows arbitrary actual kernel inverse and label-dependent lower blocks. F0 need not preserve the flag. Clock dilation x0->a x0 normalizes the clock group and acts on the same tensor W; its principal transport keeps the flag rank constant in rho. A flag-adapted analytic frame contributes its derivative only to F0.

With s=sqrt(1+|lambda|²), conjugating by diag(s I_flag,I_complement) bounds the full generator by C s on a smaller complex disk, including the possibly nonzero lower-left F0 block. Ordered ODE integration gives

    ||U_lambda(rho,rho0)|| <= C s exp(C|rho-rho0|s).       (10)

Kernel reconstruction and finitely many output derivatives cost polynomial factors absorbed into a larger exponential. Thus Q_ODE is entire of finite exponential type. The proof is the same algebra as B433, now with the tensor-family rank and dilation hypotheses checked explicitly. It supplies no lower singular-value bound. A finite ODE is not automatically an exponential polynomial or a rational transfer function, and finite exponential type still permits the B458 inference obstruction.

## 7. Outcome, verification and continuation

The registered finite-realization target is ESTABLISHED, not the larger nonlinear convergence goal. The fixed-label family is linear in W; quadratic interactions generally leave that W-linear family. No closed nonlinear finite reduction is asserted. Neither an invariant positive form nor a physical admission domain follows.

[Exact probe](../../tests/program-focus/d2_tensor_response_probe.py), [certificate](../../lab/process/d2-tensor-response-certificates.json) and [independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-tensor-response-review.md) record29 exact grouped controls and distinguish the tensor/naturality and inherited-minor controls from the analytic proof. The first temporal-row replay omitted the weak-transpose minus in the harness comparison; it was corrected to -(mass+kin), consistent with the unchanged owned matrix and displayed -lambda formula. No full coefficient census, numerical finite-h response, Lean or external-expert certification is claimed.

The next main-lane task is to analyze the actual ODE/output pair for a quantitative lower bound or construct a nonstationary inverse; generic entire-function or finite-cutoff arguments alone are exhausted. LC483 is due first. Counter482->483, LB317->318; bets16/24 unchanged. Forecast E/R/U=.65/.02/.33, outcome E, Brier .2318. Eight full U01 obligations remain; U03 deferred, E1 unspent/not ready. No top-level obligation added or closed.
