---
title: Consistent traces separate forced algebraic data from free growing data
status: exploration
doc_type: structural-result
created: '2026-12-09'
program_target: LB-CLASS descriptor-to-state requirements
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Derive the complete fixed-frequency consistent-trace family and test whether constraints select against the owned growing mode.
actual_delta: ESTABLISHED complete linear forced descriptor reduction leaves114660 complex free coordinates and retains rate6 growth; the compulsory cubic algebraic trace is derived. Physical preparation and nonlinear stability remain UNDETERMINED.
class_covered: Finite regular constant descriptor pencils with invertible lower A and nilpotent index at most2; frozen K95 kappa12 printed equation at original signed p/m spatial frequencies and zero spatial control, with C2 forcing. No nonlinear constraint-manifold or physical-state selection theorem.
premises:
- lab/process/consistent-trace-preregistration.json
- explorations/conditional-build/error-trace-2026-12-09.md
- explorations/conditional-build/mean-residual-2026-12-09.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
source_bridge:
  status: conditional
  reason: The frozen printed equation and coefficient preparation are not a common SOURCE-selected action, physical state, current and boundary realization.
kill_condition: Only the inference that linear descriptor consistency itself removes the owned growing control; no prepared-solution, physical-state or SOURCE exclusion.
---

# Consistency forces an algebraic trace, not a stable preparation

program_target: LB-CLASS
tier: T2
expected_delta: Replace the necessary first-jet family by the complete linear consistent family, separating forced and free data.
actual_delta: A derived algebraic projector fixes the forced trace; growing data remain in its free complement.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). The general finite descriptor reduction is standard linear algebra and is proved here; no novelty claim. No spiral, prime-residue or musical structure is imported. The comparator contributes only the question: what is selected by equations versus supplied as a datum?

```gu-typed-objects
result: complete linear consistent-trace family and selection audit
carrier: finite complex descriptor spaces; native E229376 at fixed spatial Fourier labels LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: none needed for consistency or dimension; auxiliary coefficients only ON=trace_coordinates
real_structure: opposite Fourier labels paired by coefficient conjugation; no physical star inferred
grading: algebraic and finite-evolution blocks, perturbation order, Fourier labels; not particle grading
action_owner: source-print -- frozen low-Phi coefficient equation, not own-wedge Euler operator
target: algebraic trace projector and free evolution MAP-TYPE=homomorphism
```

## 1. Fixed scope and the selection question

[Preregistration](../../lab/process/consistent-trace-preregistration.json) at `30e2d750c` fixed the class and E/R/U=.65/.10/.25 before computation. This is one regular LB-CLASS run at318, with LC due next319. No physical preparation is chosen. D/E and bet budgets are unchanged.

The [previous result](error-trace-2026-12-09.md) excluded zero full cubic-error trace and counted only first-jet-compatible data. It explicitly left preservation open. Here we derive the **complete consistent traces of the fixed-frequency linear forced descriptor**. This is the operator governing the leading cubic correction. It is not the complete nonlinear constraint manifold: when forcing depends on the unknown field, its derivatives also require the coupled nonlinear equations.

## 2. General complete-trace theorem

Let T,A act on a finite complex vector space, with A invertible, and consider

    T y'(t)+A y(t)=-f(t),       f in C2.                    (1)

Set K=A^-1 T. Let J be K's spectral projector onto its generalized-zero space and Pi=I-J. Assume N=KJ satisfies N²=0. On im Pi, K_F is invertible. No diagonalizability or positivity is required.

Write g=A^-1 f. The algebraic part satisfies

    N y_J'+y_J=-Jg.

Applying N and differentiating gives the unique algebraic solution

    y_J=-Jg+NJg'.                                         (2)

The finite-evolution part obeys the ordinary forced ODE

    y_F'=-K_F^-1 y_F-K_F^-1 Pi g.                          (3)

Every initial value in im Pi gives one solution of(3). Conversely, every C1 solution of(1) has(2) and(3). Thus the complete consistent-trace family is

    H_cons(f)= -C0 f(0)-C1 f'(0)+im Pi,                   (4)
    C0=J A^-1,       C1=-NJ A^-1.

C2 forcing is a sufficient regularity assumption making(2) C1. The family(4) is preserved by the forced evolution in the precise sense that y(t) belongs to H_cons with f,f' evaluated at t. These are affine families for a specified forcing, not a selected homogeneous initial condition or a physical norm.

The same coefficients are obtained without choosing a basis from

    (A+zT)^-1 = z C1+C0+R_proper(z).                       (5)

Indeed (I+zN)^-1=I-zN, while the finite block is O(1/z). Therefore the polynomial part determines J=C0 A and the forced trace. This derivation also proves the converse: a regular pencil whose inverse grows at most linearly at infinity has no nilpotent block longer than2. First-jet compatibility alone misses the differentiated algebraic equations.

## 3. Native polynomial part from the owned full symbol

Fix T=P(dt), S=P(i k_spatial), A=12I+S. Write P(z)=zT+S and q(z)=-z²-r², where r² is the spatial covector square. The full owned symbol decomposition has generalized-zero sector of index2 and distinct nonzero squared eigenvalues4a q(z),

    a in {1,12,22,30,36,40,42,-1,...,-12}.

For large complex z, q(z) is nonzero. Its exact massive inverse decomposes as

    (12+P(z))^-1 = Z(z)/12-P(z)Z(z)/144
                 +sum_a [(12-P(z))/(144-4a q(z))] Pi_a(z). (6)

Here Z(z) and Pi_a(z) are the owned polynomial projectors. They are bounded as z tends to infinity, because P(z)/z tends to T and q(z)/z² tends to -1. Every nonzero-sector term in(6) is O(1/z). Hence the full inverse has polynomial degree at most1. This proves the index bound for K=A^-1 T, including the spatial lower terms; it does not assume that S commutes with T.

For implementation set

    p(X)=product_a (X+4a I)/(4a),
    Z0=p(T²),
    Z1=Dp_(T²)[TS+ST].

The derivative is noncommutative: for X^j it is sum_(b=0)^(j-1) X^b (TS+ST) X^(j-1-b). No commutation shortcut is made. Expansion of Z(z) gives Z0+Z1/z+O(1/z²), so

    C1=-T Z0/144,
    C0=Z0/12-(S Z0+T Z1)/144,       J=C0 A.                (7)

The change in q(z) has no order1/z term. This is why(7) uses TS+ST without a first-order denominator correction. In general J is **not** Z0; tangential lower terms change the constrained coordinates.

The probe checks the new source applications of J²=J, T C1=0, T C0+A C1=0 and C0 T+C1 A=0, and the forced algebraic descriptor equation. The full-operator statements follow from(5)–(7) and the previously proved symbol decomposition. Finite sparse tests are controls, not a dense full-carrier proof.

## 4. Complete dimension versus first-jet dimension

For the original p,m inputs, r²=585/4 and45, and at the zero-spatial control r²=0. A is invertible: the owned symbol polynomial at -12 is nonzero at these values (A=12I at zero).

Let d_a be the owned complex multiplicity of the nonzero squared block a. Its ± eigenvalues have equal multiplicity, so

    det(12+P(z))=12^114716 product_a(144-4a q(z))^(d_a/2).

The total sum d_a=114660. Each scalar factor has nonzero quadratic leading coefficient, giving degree114660 in z. For invertible A, this degree is the dimension of K's nonzero spectral space. Consequently:

| Quantity, per complex Fourier label | Dimension |
|---|---:|
| Full carrier | 229376 |
| First-jet-compatible affine family from the prior run | 122864 |
| Complete consistent affine trace family | **114660** |
| Forced algebraic coordinates | **114716** |
| Additional constraints beyond the first-jet test | **8204** |

The known rankT=122864 is unchanged by A^-1. Combined with the index≤2 result, these counts imply8204 size-two zero blocks and98308 size-one zero blocks for K. These are complex coefficient counts, not physical degrees of freedom, a real u(H) classification, a minimum external-datum cost, or an index of chiral particles.

## 5. The forced cubic trace is computable

At leading cubic order, use the previous source R3,k(0) with temporal dependence f_k(t)=exp(i omega_k t) R3,k(0). The forced algebraic initial component is therefore

    h_alg,k=-(C0+i omega_k C1) R3,k(0).                    (8)

This computes the compulsory component of every consistent trace. No free Pi component is set to zero or selected as physical. The certificate records all sparse coefficients. Illustrative components are:

| Input | Component | h_alg coefficient |
|---|---|---:|
| p | theta0 gamma12 | 12885154 i /4619 |
| m | theta0 gamma1 | 670173553/18476 |
| m | theta0 gamma01 | 10723 i /2 |

The opposite inputs are coefficient conjugates. In particular, the p source also has a nonzero forced component even though the previous single annihilator gave zero there. That earlier zero was correctly not called compatibility.

For each of the four source vectors the probe verifies

    J h_alg=h_alg,
    (A+i omega T)h_alg=-A C0 R3,
    T Z0(A h_alg+R3)=0.                                  (9)

The second equation solves the algebraic component only; the finite component still responds to the remaining projected source through(3). For the complete slow source at finite epsilon, use(4) with its actual derivative; (8) is specifically the leading cubic coefficient. No all-orders nonlinear initial trace or uniform remainder follows.

## 6. Selection audit: growth survives inside the derived free space

At zero spatial frequency A=12I and J=Z0. The owned real coefficient vector

    E=theta4(gamma5+gamma05)-theta5(gamma4+gamma04)

satisfies T E=-2E, J E=0. Thus E belongs to im Pi, and

    y(t)=c exp(6t)E

solves every row of the homogeneous descriptor for every complex c (real c also gives a real coefficient control). Full linear consistency therefore leaves its amplitude free. Deleting this branch would be an **additional selection condition**, not the algebraic constraint elimination just derived. This does not prove that a future action/domain/physical-state construction cannot select it.

For a prescribed scalar projection u'=6u+g(t), variation of constants gives

    u(t)=exp(6t)[u(0)+integral_0^t exp(-6s)g(s)ds].         (10)

Where the weighted infinite integral exists, removal of its exponential coefficient requires u(0)=-integral_0^infinity exp(-6s)g(s)ds. Equation(4) does not impose that relation on the free amplitude. We do not assume this integral exists for the native nonlinear history or adopt a future rule. On a finite horizon the corresponding condition likewise supplies an additional terminal/preparation datum.

An invertible coordinate change y=Qx transports T,A,f and the consistent family together; it cannot change the dimensions or remove this trajectory. Removing a mode requires a changed domain, restriction or evolution, whose compatibility must be proved. A spiral picture or an oriented embedding alone supplies none of those maps. This is the useful scoped selection diagnostic, not a global no-go for geometric selection or generation counts.

## 7. Outcomes, limits and next test

| Question | Three-state outcome |
|---|---|
| Complete consistent affine family for the regular index≤2 linear descriptor | ESTABLISHED |
| Native index bound, forced cubic component and full complex dimension | ESTABLISHED in the stated fixed-frequency printed class |
| Presence of the rate6 branch in the free consistent mean sector | ESTABLISHED |
| Consistency alone removes that growing branch | RULED OUT in this linear class |
| Physical preparation, positive state/current, nonlinear stable trace manifold or error cancellation | UNDETERMINED |

The mathematical delta is real: the compulsory algebraic cubic trace is now derived, and the first-jet count is sharpened by8204 constraints. The remaining free data are explicit rather than hidden in an assumed zero correction. Requirements(i)–(iii) stay open and separate. No action class, SOURCE verdict, ledger row, pillar, choice budget or priority changes.

The next useful native calculation is to express the same-order mean return as an affine function of the free consistent input data, retaining the forced part(8). That would determine whether cancellation is automatic, impossible in a declared class, or a preparation condition. It still needs a controlled nonlinear transfer before becoming a stability result. Ordinary selection applies; the next slot319 is LC.

## Verification and accounting

[Probe](../../tests/program-focus/consistent_trace_probe.py), [certificate](../../lab/process/consistent-trace-certificates.json), [limited Lean](../../Lean/GUFormalization/ConsistentTrace.lean), [internal T2 review](../../lab/process/hostile-reviews/consistent-trace-2026-12-09.md). Native generation and replay pass48 checks: dependency hashes, noncommutative polynomial derivatives, applied projector and descriptor identities, the previous range condition, opposite-label conjugation, exact native witnesses, free growing mode, and an independent small Weierstrass-block control. Four Lean cores cover affine/projector consequences and dimension arithmetic; the regular-pencil theorem, full native determinant and C2 solution construction are written proofs, not newly Lean-certified.

Forecast ESTABLISHED scores .195, first complete consistent-trace selection audit. Counter318→319, LB194→195. All bet and D/E counters unchanged; LC is next. No scientific ledger, action-class, SOURCE, pillar, physical-choice or priority change. The comparator supplied a diagnostic question only; no new irrational rotation, modular selector or observer embedding is introduced.

Plain English: the equations determine the algebraic correction needed at the start, and we have now computed it for the existing cubic source. They leave a smaller but still large family of freely evolving data. That family includes the growing mean mode, so consistency does not by itself choose a stable preparation. The next native test can use this derived family instead of guessing initial data; physical selection and nonlinear error control remain separate obligations.
