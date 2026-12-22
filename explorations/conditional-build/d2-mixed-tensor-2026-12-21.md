---
title: A native coupled seed and finite realization of the full mixed response
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 2e2afaa2602aa9f1f87d6dac7986f3ff417b1438
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Identify an explicit native coupled tangent and realize its full mixed response in a finite forced tensor system.
actual_delta: ESTABLISHED independent native seed and exact finite mixed-response realization; uniform nonlinear inverse UNDETERMINED.
class_covered: B457 constant-eta zero-matter small-h D2 analytic map, W196 input families and W196 tensor W196 forced response, one common collar and original ordinary regulator.
premises:
- explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md
- explorations/conditional-build/d2-nonlinear-mixing-2026-12-21.md
- explorations/conditional-build/d2-tensor-response-2026-12-21.md
- explorations/conditional-build/d2-tensor-lift-2026-12-21.md
- explorations/conditional-build/d2-harmonic-inverse-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same reconstructed D2 action; no SOURCE or physical-state identification.
kill_condition: Failure of a mixed-response estimate would not prove nonlinear native nonexistence.
---

# The first nonlinear response now has a finite native realization

**ESTABLISHED:** an explicit nonzero coupled tangent can be formed from the existing W196 family, and its complete mixed metric response has an exact finite driven ODE realization. The construction retains the forced connection field, its source-determined, potentially nonzero kernel trace, and the original weak metric variation. It does not replace the response by the direct interaction vertex.

**UNDETERMINED:** a uniform bound for the preconditioned mixed response, the higher nonlinear remainder, an inverse at a nonstationary background, and actual nonlinear coupled convergence. The result supplies the finite operator realization needed for that test, not its successful outcome. Eight full U01 obligations remain open; U03 follow-ups remain deferred and E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: native coupled tangent and full mixed metric response
carrier: Hom_SO3(W196,E_real) inputs and Hom_SO3(W196 tensor W196,E_real) forced response LAYER=ambient CHIRALITY=N/A
pairing: original fibre-integrated weak metric variation ON=basic-metric-tests
real_structure: complexified real coefficient equations with conjugate clock characters
grading: normal kernel/image and tensor labels, not physical states
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: mixed derivative of the actual nonlinear connection-to-metric map MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: finite full mixed-response realization; actual_delta: ESTABLISHED, uniform estimate open.

## 1. Registered target and reuse

[Preregistration](../../lab/process/d2-mixed-tensor-preregistration-2026-12-21.json) was published at `b7e06ddba` before the new exact checks. E/R/U=.65/.02/.33, readiness-informed, one attempt, at most45 grouped controls and a bounded lexicographic scan of196 native grade-one labels.

B457 already permits unrestricted analytic auxiliary data. Removing W196 is therefore not a new enlargement of its nonlinear map. B453 already distinguishes point-value surjectivity from unrestricted surface-trace inversion. B481 owns the full chain-rule formula and sideband bookkeeping; it does not identify its forced PDE solution with a finite tensor descriptor. B486 identifies the homogeneous tensor fields with actual tangents. B492 bounds their stationary inverse with analytic loss. The new pieces here are the selected extra image vector and the **forced** finite-family identification below. No nonlinear inverse is inferred from a larger data space or a finite Fourier cutoff.

## 2. An explicit nonzero coupled tangent

Use B482's point y*=diag(-1,4,9,16), normal P=P(d rho), initial family r0=P² I_y, and its ordered ten labels:

    (0,4),(0,8),(0,9),(0,10),(1,8),(1,9),(1,10),
    (2,9),(2,10),(3,10),

where (i,j) means e_i gamma_j in the owned adapted frame. The preregistered lexicographic scan selects **(0,0)** immediately: its P² image is independent of the original ten. The exact eleven-column minor in the certificate has determinant **294912**, with its row coordinates and entries recorded. The normal has q=1/2. This evaluates native wedge/Clifford coefficients, not just label distinctness or dimension196.

Let H_lambda(w) be the B482 actual field and B_lambda(w) its B486 auxiliary-data lift. Let Qraw(lambda) be the original ten-by-ten integrated response of those ten fields, and qextra(lambda) the response of H_lambda(w_extra). Choose compatible small h, clock omega and regulator R as in section3; put nu=i omega. Define

    c*=Qraw(nu)^-1 qextra(nu),
    w*=w_extra-sum_l c*_l w_l,
    u+=B_nu(w*),  u=u+ + conjugate(u+).                 (1)

Then DG(0)u+=0. Its actual field has image trace P²I_y(w*), which is nonzero by the eleven-vector independence, regardless of the correction coefficients. Thus DS(0)u is nonzero and base-dependent. The two opposite nonzero characters cannot cancel identically. Both raw responses include the same original volume factor, so it cancels in c*. No extra h is inserted into B_lambda.

This is an exact parameter-dependent formula for a declared seed; it is not a numerical evaluation of Qraw, qextra or c*. The chosen parameters remain existential within the owned admissible class, not a certified value h=1/12. The additional label is fixed before those parameters or the response coefficients are used.

## 3. The forced tensor family and its common domain

Write W=U* tensor U as in B482, dim W=196, and W2=W tensor W, dim W2=38416. Use

    E_W2(rho)=Hom_SO3(W2,E_real(rho)).

The two factors are simultaneously transported by the clock-preserving affine group. Native wedge product, Clifford multiplication, Theta and Hodge star are natural under that same action. Consequently the full polarized quadratic source

    B_N(U,V)=-(2/3)*^-1[Theta(UV+VU)+(UV+VU)Theta
                                      -U Theta V-V Theta U]

applied to two W-labelled fields is a W2-labelled family. An individual fixed-label field need not be invariant. This is finite closure of the mixed derivative, not closure of the full nonlinear solution in W or W2.

Apply the same full native descriptor construction to W2. Its kernel block is

    C2,h=h^-1 I+G_W2+V_W2(h),  V_W2(h)=O(h).

On a fixed compact local collar G_W2 and V_W2 are bounded finite matrices. Hence C2,h is invertible for sufficiently small positive h. This is a fresh small-h bound for the larger representation, not an inference that the W bound automatically suffices. The normal image block A2 is invertible by the same semisimple normal-kernel theorem restricted to Hom_SO3. All label, geometric and frame derivatives remain.

Intersect this smaller interval and collar with B457's nonlinear neighborhood, B486's lift and B492's compatible-parameter wedge **before** fixing h,omega,R. B492's nontrivial analytic response conditions remain nontrivial after reducing the small-h interval and allowing arbitrarily small ordinary balls: the B482 limiting minor is unchanged. Its almost-everywhere clock construction and lift-pole exclusions therefore still apply. No regulator shape is changed or chosen after the seed. At fixed parameters, all finite input frequencies and their sums use the same smaller collar; the ODE coefficients are polynomial in frequency and have no frequency-dependent radial pole there.

## 4. Match the actual mixed auxiliary solution

For two input data c_nu=B_nu(w1), c_lambda=B_lambda(w2), let

    U=DS(0)c_nu, V=DS(0)c_lambda,
    Z=D²S(0)[c_nu,c_lambda].

B481 gives LZ=-B_N(U,V). It also identifies Z=M a_uv, where the mixed auxiliary solution satisfies

    LM a_uv=-B_N(U,V),  jets0..33 of a_uv at rho=1 are zero.

Normal-order M. At the initial face Z=M34 a_uv,34, since all lower jets vanish. The exact B453 identity Pi M34=0 therefore gives

    r_Z(1)=Pi Z(1)=0.                                   (2)

It does **not** give Z(1)=0. With source components (s0,s1)=-B_N(U,V) in kernel/image coordinates, the complete forced descriptor at mu=nu+lambda is

    C2 q_Z+D2,mu r_Z=s0,
    A2 r_Z'+B2,mu q_Z+E2,mu r_Z=s1.                     (3)

In this section B2,mu is a descriptor block, not the metric polarization in section5. Elimination gives

    F2,mu=-A2^-1(E2,mu-B2,mu C2^-1 D2,mu),
    r_Z'=F2,mu r_Z+A2^-1(s1-B2,mu C2^-1 s0),
    q_Z=C2^-1(s0-D2,mu r_Z),  r_Z(1)=0.                 (4)

In particular q_Z(1)=C2^-1 s0(1), generally nonzero. The sign and this forced trace are load-bearing.

The auxiliary mixed solution belongs to the W2 family: the two input-labelled auxiliary solutions, the quadratic source, M, the initial face and zero mixed jets are equivariant; analytic uniqueness preserves that family. Its image trace is(2). Conversely (4) has unique analytic image evolution and determines the kernel algebraically. Thus the actual mixed field equals the forced finite descriptor field, not merely its point value or leading symbol. Equality holds as germs and throughout the common connected neighborhood by analytic uniqueness. No inverse on arbitrary analytic surface traces is used.

## 5. A linear augmented system for the complete response

Let r_nu and r_lambda denote the finite homogeneous image states, with their kernel states reconstructed using the full W descriptor. Then

    p=r_nu tensor r_lambda,
    p'=(F_W,nu tensor I+I tensor F_W,lambda)p.            (5)

Each full input field is a finite linear function of its image state, polynomial in its frequency through kernel reconstruction. Therefore the source components in(3) are finite linear contractions S0(nu,lambda,rho)p and S1(nu,lambda,rho)p. They include all ordered products. Equations(4)-(5) form the finite triangular linear system

    [p]'   = [F_W,nu tensor I+I tensor F_W,lambda   0    ][p]
    [r_Z]    [A2^-1(S1-B2,mu C2^-1 S0)            F2,mu][r_Z],
    r_Z(1)=0.                                          (6)

Its matrices are specified by the owned descriptors and native polarization. They have not been assembled into a large numerical coefficient array in this run.

The original output is exactly

    D²G(0)[c_nu,c_lambda]=H_gT Z+B_metric(U,V),            (7)

with B_metric=B448's full quadratic metric polarization. Retain the original weak basic-test transpose and the fixed ordinary fibre integral. All needed finite field derivatives can be reconstructed from(4)-(6) and coefficient derivatives. For example

    q_Z'=C2^-1(s0'-D2,mu' r_Z-D2,mu r_Z')
                         -C2^-1 C2' q_Z.               (8)

The s0' term cannot be omitted. Substituting(5) supplies it without new unconstrained data. Thus the original output is a finite linear contraction of the augmented state and its known coefficient derivatives, integrated over the original regulator. No fibre-face term is dropped.

Denote the resulting bilinear output coefficient by H(nu,lambda)[w1,w2], so(7)=exp((nu+lambda)t)H(nu,lambda)[w1,w2]. The ODE gives an entire two-frequency response in the normalized field variables. This does not make the auxiliary lift B_lambda entire: its finite rational poles remain; equality with the Hessian is asserted where the lifts exist. Zero output at mu=0 follows from B452's complete weak-output identity. Z itself need not vanish there.

## 6. The exact next estimate, without claiming it passed

For the real seed(1), the first variation of DG(epsilon u) R_stat has the two sidebands

    E_(j+1),j r=H(i omega,i j omega)[w*, I10 Qraw(i j omega)^-1 r],
    E_(j-1),j r=H(-i omega,i j omega)[conjugate(w*), I10 Qraw(i j omega)^-1 r]. (9)

Here I10 inserts the ten fixed labels into W. The inverse is at the **input** frequency j. Inverting the output frequency would describe a different composition. The B486 lift is already included in the identification(7), so no old-bank h factor belongs in(9).

The principal-flag proof of B433/B482 also applies to the finite W2 representation: the kernel projector commutes with SO3 and the labels, and the constant-rank pencil identities restrict to Hom_SO3. The affine transport fixes its flag rank. Its full homogeneous propagator has a polynomial factor times exp(C|rho-rho0|(1+|mu|)). The two inputs obey the corresponding bound. Variation of constants in(4), with the polynomial-frequency source factors, gives on a fixed smaller collar and orbit chart

    ||H(nu,lambda)|| <= C (1+|nu|+|lambda|)^m
                                    exp(A(|nu|+|lambda|)),              (10)

for some finite constants at fixed h,R. A proof can use the complex-frequency scaling diag(s I_flag,I), s=1+|frequency|: every rescaled homogeneous block is O(s); no real-frequency spectral diagonalization is needed. Source and reconstruction add only finite polynomial factors. Original integration and finitely many weak-output derivatives preserve this type of bound. This is an upper bound, not a claimed growth rate.

Together with B492, (10) still permits exponential growth in |j| for(9). **No new cancellation or uniform norm bound has been proved.** Establishing a native factorization or a controlled bound for the actual contractions in(9), and then the higher-order remainder, remains the nonlinear-inverse target. Another finite cutoff, the direct source alone, or (10) alone cannot settle it. Kernel-assisted changes of correction bank remain possible, not supplied here.

## 7. Validation and continuation

The [probe](../../tests/program-focus/d2_mixed_tensor_probe.py) and [certificate](../../lab/process/d2-mixed-tensor-certificates.json) pass28 grouped exact controls. The extra image and its minor use native coefficients. The remaining controls test the forced Schur algebra, trace distinction, source derivative, Kronecker augmentation, chain rule, normalization and inference limits on exact finite matrices; they do not evaluate the native integrated H or assemble the full tensor matrices. The first execution compared two equivalent exponential expressions structurally; simplifying their difference repaired that harness check without changing a mathematical claim.

[Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-mixed-tensor-review.md) checks the native applicability proof and these limits. Outcome ESTABLISHED at the registered finite-realization scope; Brier .2318. B481's uniform nonlinear target remains UNDETERMINED.

Counter493->494, LB325->326; Joint17/24 and Merge18/24 unchanged, LC495 next due. Eight full U01 obligations remain, zero additions or closures. U03 follow-ups deferred, E1 unspent/not ready. The next ordinary test must address the actual preconditioned response(9) or another full coupled existence mechanism, not repeat the seed or tensor closure.
