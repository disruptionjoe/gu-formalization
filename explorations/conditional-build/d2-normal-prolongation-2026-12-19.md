---
title: Native differentiated constraints retain a tangential second-order image term
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: 11f1f10ca4b972699ca5d582e26250061f4cc287
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test a first-order prolongation route to actual variable-coefficient boundary extension.
actual_delta: ESTABLISHED cancellation of the kernel quadratic term and an exact nonzero native image quadratic term; first-order factorization and actual extension UNDETERMINED.
class_covered: Actual local D2 zero-matter real small-h own-wedge germ, invariant imaginary connection tangent sector, smooth nonnull base normal, invertible kernel compression; native orthonormal symbol tau0 and tangent1.
premises:
- explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md
- explorations/conditional-build/d2-reduced-symbol-2026-12-16.md
- explorations/conditional-build/d2-variable-jets-2026-12-19.md
source_bridge:
  status: conditional
  reason: Local same-action tangent order calculation, not a physical domain or SOURCE system.
kill_condition: Failure of the inherited cancellation or native nonzero certificate defeats this scoped order statement, not all analytic extension routes.
---

# Differentiating the constraint does not immediately remove the second derivatives

**ESTABLISHED:** after differentiating the actual algebraic constraint, second tangential derivatives of the kernel amplitude cancel, but second tangential derivatives of the image amplitude survive in the native imaginary sector. **UNDETERMINED:** whether those derivatives can be replaced using the existing constraint, whether an enlarged first-order normal form exists, and whether compatible analytic boundary data extend to actual solutions.

This is an exact partial test of a route to the existence theorem, not the theorem and not a no-go for it. Held K95; K77 unused control. No new action, clock, state, norm, boundary realization, cap, priority, SOURCE, grade, scientific matrix verdict or physical choice.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md).

program_target: LB-CLASS; tier: T2; expected_delta: native first-order prolongation discriminator; actual_delta: ESTABLISHED residual order, actual domain UNDETERMINED.

```gu-typed-objects
result: differentiated native constraint principal-order classification
carrier: imaginary primary-minus connection one-forms on K95, other tangent fields zero LAYER=ambient CHIRALITY=N/A
pairing: inherited indefinite trace/form pairing; exact matrix coordinates only ON=local-linearized-fields
real_structure: i times real Clifford grades 0,3 mod4
grading: normal kernel/image amplitudes, not gauge-removal of negative differentiation directions
action_owner: repository-construction -- unchanged real zero-matter D2 own-wedge germ
target: normal constraint prolongation MAP-TYPE=intertwiner
```

## 1. Selection, reuse and boundary of the test

Ordinary B420/LB270 follows completed LC419. No unfinished Tier1 was identified on the selected chains. [Formal jets](d2-variable-jets-2026-12-19.md) give compatible jets to every order but not convergence. [Frozen trace extension](d2-frozen-trace-2026-12-19.md) gives a real extension theorem for frozen coefficients, not the actual varying coefficients. Direct application of the first-order analytic Cauchy theorem to the reduced second-tangential-order equation is unjustified.

The ready native test is whether one differentiation of the algebraic constraint yields a first-order system. This could remove that obstacle; if only part cancels, it identifies the exact remaining normal-form question. It is not another formal-jet or frozen-root calculation. No capped exterior is reopened. U01/ROR42 is the target; no physical matrix cell can move from this order result.

[Preregistration](../../lab/process/d2-normal-prolongation-preregistration-2026-12-19.json), published at3b9c673f7 before computation, fixes E/R/U=.75/.05/.20 and the bounded seed order. Forecast is informed by the constant-rank identity, not odds on actual existence. The registered E outcome is an exact order classification, including a nonzero surviving term. The budget is at most112 fixed seed/direction probes, stopping at the first witness, and at most40 auxiliary checks. Nine seeds, five small exact blocks and ten checks suffice.

The actual invariant imaginary sector and pointwise metric decoupling are inherited from [stationary conjugation](d2-stationary-conjugation-2026-12-19.md) and [coupled sector](wedge-coupled-sector-2026-11-28.md). We do not drop a metric equation by hand. The normal is a nonnull base conormal on a compact chart; h is sufficiently small and nonzero for the owned full kernel compression to be invertible. No kappa12 threshold is asserted. Observer/readout premise: full reconstructed tangent amplitudes, no observed quotient or positive physical norm.

## 2. Differentiate the actual equation

Use the [exact reduced-symbol notation](d2-reduced-symbol-2026-12-16.md), in smooth moving kernel/image frames:

    Cq+Dr=0,
    A partial_t r+E_tan r+Bq=0.

C,A are invertible order-zero maps. D,B,E_tan have tangential order at most1. Their lower terms retain inverse, projector, frame and connection derivatives. Let D_t denote differentiation of its coefficient functions in this coordinate frame, not a new composition with partial_t. Differentiating the first row and substituting the second gives

    partial_t q = C^-1 D A^-1 B q + C^-1 D A^-1 E_tan r
                  -C^-1 C_t q -C^-1 D_t r.              (1)

All products remain differential compositions. D differentiates A^-1 and the moving inclusions; all frame/projector and coefficient derivative terms are retained. C^-1 is the exact left multiplier in(1), while C_t is explicit. These terms affect lower-order coefficients. Defining the q evolution by(1) would preserve Cq+Dr=0 if a sufficiently regular solution of the enlarged system existed, since its time derivative is then zero. That observation alone gives no existence estimate.

At a point let P_tau be the native normal principal map, Pi its kernel projector, Q=I-Pi and G its inverse on the image, zero on the kernel. For a real tangential covector eta the relevant second-order coefficients before the invertible left factor C^-1 are

    S_q(eta)=Pi P_eta G P_eta Pi,
    S_r(eta)=Pi P_eta G P_eta Q.                         (2)

These are real differential symbols; Fourier conversion contributes the common factor i² and cannot change vanishing.

The [closed-time owner](wedge-kernel-constraint-2026-11-28.md), §2, already proves

    Pi P_beta G P_alpha Pi + Pi P_alpha G P_beta Pi=0.

Therefore S_q vanishes identically; polarization cancels the symmetric second-derivative tensor. The q-to-q operator in(1) has order at most1 even with actual variable coefficients. This inherited identity ends in Pi on both sides. It does not establish S_r=0.

## 3. Exact native surviving term

Use the inherited K95 orthonormal signs eta=(-1,+1,...,+1,-1,-1,-1,-1), nine positive slots, normal tau=e^0 and tangent eta=e^1. Sparse symbols are the already authenticated Clifford anticommutator

    (P_j w)_a=-sum_b eta_j eta_b {gamma_a gamma_j gamma_b,w_b},

with distinct a,j,b. The probe reuses the exact26-coordinate invariant-block constructor from the boundary-admission owner to obtain Pi and G. On every used block it checks Pi²=Pi, P Pi=Pi P=0, PG=GP=I-Pi and G Pi=0. No pseudoinverse norm or new representation is selected.

The first nonzero residual appears at the ninth registered seed:

    r = i e^2 tensor 1,       Pi r=0,
    D(eta)r=Pi P_1 r=-2i e^0 tensor gamma_0 gamma_1 gamma_2.

Its S_r output, with Clifford products in increasing index order, is

    S_r(e^1)r = i[(11/6)e^1 tensor gamma_0 gamma_1 gamma_2
                    +(1/6)sum_(a=3)^13 e^a tensor gamma_0 gamma_2 gamma_a].  (3)

It lies in the normal kernel and is nonzero. In particular the coefficient11/6 gives an exact certificate. Since C^-1 is invertible on that kernel, multiplication by the actual lower-block inverse cannot make(3) zero. Thus the actual q evolution in(1) has tangential order exactly2 on image amplitudes at this native point. Frame/coefficient derivatives cannot cancel a nonzero highest-order coefficient. Homogeneous frame transport provides the corresponding local native statement; no full-matrix or all-covector census is inferred.

All displayed coefficients are rational; the common i places the vectors in the real imaginary primary-minus carrier. The output Clifford grades are3, compatible with that sector. This is neither the earlier nonzero quadratic term in the r evolution nor a claim that the negative differentiation directions have become coefficient constraints.

## 4. What this does and does not decide

The unmodified one-step differentiated equations are not a system first order in all derivatives: a second tangential derivative term is explicitly present. However, r in(3) has D(eta)r nonzero. Therefore this witness does **not** decide whether

    S_r(eta)=F(eta)D(eta)                               (4)

for a compatible linear-in-eta symbol F. Such a factorization could permit substitution of tangential derivatives of Cq+Dr=0, including its lower terms. Nor does the result rule out additional prolonged variables, a different analytic normal form, or a variable-coefficient estimate without a first-order form.

The next sharp test is(4), with mixed-covector polarization and actual lower-order closure. A vector in ker D(eta) with nonzero S_r(eta)r would refute factorization at that covector. Pointwise factorization alone would not supply a common differential operator F or its subprincipal compatibility. No additional seed search was performed after the registered first witness; this remaining question is recorded rather than silently answered by changing the test.

Actual analytic boundary extension remains **UNDETERMINED**. Formal-jet uniqueness and the frozen analytic theorem remain valid at their scopes. Neither is promoted to an actual solution domain here.

## 5. Validation and continuation

[Probe](../../tests/program-focus/d2_normal_prolongation_probe.py) and [certificate](../../lab/process/d2-normal-prolongation-certificates.json) pin owners and exact sparse coefficients. Nine registered seeds and five exact normal blocks produce the witness; ten checks cover image/kernel placement, sector reality, inherited quadratic cancellation and variable-coefficient differentiation/sign controls. The all-covector kernel cancellation is inherited from its invariant proof, not inferred from these samples. The descriptor differentiation control is not substituted for the native symbol.

Outcome ESTABLISHED for the declared order test; actual extension and factorization UNDETERMINED. Counter420->421; LB270->271; bets unchanged. No matrix-cell/intersection/shrinkage, SOURCE, grade, ledger verdict, cap, priority or physical-choice change. The next ordinary same-action test is the factorization/closure discriminator just stated, not another frozen estimate or formal-jet run.

Acceptance: [T2 specialist review](../../lab/process/hostile-reviews/2026-12-19-d2-normal-prolongation-review.md).
