---
title: The actual quadratic metric source and its remaining forced compatibility test
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 2122766d24ad6f3147078605ec3f517a9daeb155
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide second-order integrated metric compatibility of actual nonlinear connection corrections.
actual_delta: UNDETERMINED full cancellation; ESTABLISHED exact weak quadratic source, common-domain interacting connection family tangent to coupled solutions, and zero-output channel cancellation.
class_covered: Same D2 zero-matter small-h real branch, constant basic metric at first order, analytic connection tangents, fixed compact fibre regulator inside a common germ; base integration by parts only.
premises:
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-quadratic-source-2026-12-21.md
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native conditional action and weak equations only; no SOURCE identification or physical domain.
kill_condition: No full U01 or physical-state exclusion; a nonzero residual alone does not exclude correction freedom.
---

# The source is explicit; nonzero-frequency cancellation is not proved

**UNDETERMINED:** whether B442's spatially varying interacting tangents extend to solutions of both coupled equations at second order. B446 supplies actual connection corrections, but their integrated metric residual and the full available correction image have not been evaluated. Neither rank six nor covariance settles that question.

**ESTABLISHED:** the exact original weak quadratic metric source below, with all ordered geometry-response terms; it contains at most two base derivatives of the metric test. The zero-output-frequency channel of a finite-mode interaction has no metric residual, including its translation-invariant forced connection correction. A finite-parameter construction also puts genuinely interacting, first-order metric-compatible tangents and their nonlinear connection family on one common regulator. Other output channels remain open. This partial result is not scored as successful full cancellation.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 unused control. No action, density, boundary realization, cap, priority, SOURCE, grade or ledger verdict changes.

```gu-typed-objects
result: quadratic primitive metric source and forced compatibility criterion
carrier: real primary-minus connection one-forms and basic symmetric metric tests LAYER=ambient CHIRALITY=N/A
pairing: original D2 real trace/top-form integral on a fixed product regulator ON=primitive-metric-tests
real_structure: native real coefficient fields; conjugate spectral pairs for real controls
grading: perturbation amplitude and output base frequency, not physical particle labels
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: actual second-order coupled metric compatibility MAP-TYPE=kernel
```

program_target: LB-CLASS; tier: T2; expected_delta: full second-order metric cancellation; actual_delta: UNDETERMINED, exact source and zero-output channel established.

## 1. Registration, scope and reuse

B448 follows completed LC447. [Preregistration](../../lab/process/d2-metric-quadratic-preregistration-2026-12-21.json) was published at `dedf4c4c3` before exact controls: E/R/U=.25/.05/.70, readiness-informed, one attempt. Success requires an actual non-base-independent interacting family satisfying all ten metric rows, not another rank count or stationary control. Outcome UNDETERMINED, Brier .155.

[B446](d2-right-multiplier-2026-12-21.md) proves actual local connection responses and nonlinear connection families. [B442](d2-quadratic-source-2026-12-21.md) gives interacting actual p=0 coupled tangents, but their compatible amplitudes are existential kernels of unevaluated metric moment maps. [B438](d2-clock-feedback-2026-12-21.md) gives six independent homogeneous response moments; [B440](d2-clock-profiles-2026-12-21.md) and [B441](d2-clock-spatial-2026-12-21.md) construct kernels of parameterized moment matrices. None asserts inhomogeneous ten-row surjectivity.

The [older Ward owner](dirac-residual-boundary-2026-12-03.md) already proves highest-temporal cancellation while retaining lower fixed-regulator boundary remainders. Its capped lower constraint classification is not reopened. This run differentiates the original weak action on the new actual solution germs; it does not repeat generic Ward counting.

Fix sufficiently small nonzero h, real Tstar(h), constant basic eta, independent matter/bars zero and epsilon gauge fixed at1. The perturbation parameter below is tau, distinct from that gauge variable. Start with actual analytic p=0 tangents. Shrinking a correction germ after selecting tangent metric moments would not preserve compatibility automatically. Section3a instead constructs the finite-parameter connection family first, fixes a regulator inside its common domain, then selects compatible tangent amplitudes. This is an existence construction on a fixed ordinary local regulator, not extension over any previously prescribed larger region.

## 2. Exact weak quadratic source

Use [primitive blocks](d2-primitive-blocks-2026-12-12.md) equations(9)–(13), with ordered matrix wedges:

    L = tr(Theta [F T+T F+(D_B T T+T D_B T)/2+(2/3)T^3])
        +(kappa/2) tr(T S T),          S=*_G on one-forms.

For a basic metric test a(x), define the actual primitive geometry responses

    b_a=D_g B[a],   Theta_a=D_g Theta[a],   S_a=D_g S[a],
    F_a=D_B b_a,    (D_B T)_a=b_a T+T b_a.

The T coefficients are held in the owner's stated moving real trivialization. These are geometric recipes, not independent adjustable fields. Put T=Tstar+tau v+tau^2 w. The coefficient of tau squared in the weak metric variation is

    H_gT[w;a] + S2[v;a],                                      (1)

where the exact quadratic source is

    S2[v;a] = integral tr{
      Theta_a [(D_B v v+v D_B v)/2
                 +(2/3)(Tstar v v+v Tstar v+v v Tstar)]
      +Theta [b_a v v+2 v b_a v+v v b_a]/2
      +(kappa/2) v S_a v }.                                   (2)

No cyclic simplification or scalar replacement is used. Equation(2) is one half of the repeated connection derivative of the metric variation. For two tangents polarize by S2[v1+v2]-S2[v1]-S2[v2]; at equal arguments this is twice(2).

The terms F_a T+T F_a are linear in T: they contribute to H_gT[w;a], not(2). The reference F terms under Theta_a are also linear. Thus the third-base-derivative F_a response is absent from the quadratic source. D_B Tstar is absent too, while all three Tstar positions in the cubic term survive. The Hodge mass variation survives: a fixed background metric does not mean its variational derivative vanishes.

Allowing a second-order basic metric correction p2, with p1=0, gives the complete rows

    L w+H_Tg p2 = -N(v,v),
    H_gg p2+H_gT w = -S2[v].                                  (3)

The second row is the original fibre-integrated base covector. First-order p/v cross terms vanish because p1=0. H_gg still includes the primitive second-chain terms. No independent fourteen-dimensional metric row is introduced.

## 3. Derivative order and the zero-output channel

At constant basic eta, g enters the zero-matter geometry through Gamma[g] and its derivatives. Theta_a and S_a contain at most one base derivative of a; b_a at most two. All contain at least one. Fibre differentiation of their coefficients does not change that fact. Therefore(2) has the form

    S2[v;a]=integral_X integral_V
        (C^mu_ab[v] partial_mu a_ab
         +C^{mu nu}_ab[v] partial_mu partial_nu a_ab).          (4)

Base integration by parts alone yields

    S2[v]_ab = -partial_mu integral_V C^mu_ab
                +partial_mu partial_nu integral_V C^{mu nu}_ab. (5)

There is no zeroth-order test term or third derivative of a. No fibre integration by parts occurred, so no fibre-face contribution was discarded. This is not a bound on derivatives of v inside C or a uniform-frequency estimate.

For two analytic base characters exp(i k1.x)v1(y), exp(i k2.x)v2(y), the polarized coefficients have output character exp(i q.x), q=k1+k2. Their source multiplier is

    -i q_mu integral_V C^mu -q_mu q_nu integral_V C^{mu nu}.   (6)

It vanishes at q=0, including a conjugate-pair contribution to a real tangent. It need not vanish at nonzero spacelike q, including B442's mixed output.

At q=0 the quadratic connection forcing is base-independent. Choose the B446 auxiliary Cauchy surface to be base-translation invariant: its defining coordinate s depends only on y and has nonnull conormal on the patch (for example the owned local s=-Q11-1 at its reference point). The B446 right-composed linear equation, this surface and its zero auxiliary jets are then all translation-invariant in base coordinates. Local analytic uniqueness makes its auxiliary solution and reconstructed w0 base-independent. Its metric Hessian vanishes by the same base-integration argument in [own-wedge dynamics §2](wedge-shiab-dynamics-2026-11-27.md). Thus the entire zero-output channel of(3) satisfies the metric row with p2=0 on a common fixed V. This is an actual forced-channel statement, not just formal source cancellation. It does not cancel other output frequencies or establish the full coupled family.

## 3a. A common regulator without a circular tangent selection

Use the two33-dimensional complex actual connection-tangent families in B442, with its fixed suitable small h, nearby distinct clocks and isolated nonzero mixed output q. On their phase-stripped complex mode amplitudes at the common initial point, one polarized source component has matrix rank at least30: the owned rank30 seed minor persists for the reconstructed tangents at sufficiently small h and nearby clocks. This is an owned input, not a new rank calculation.

Adjoin conjugate modes and use real and imaginary amplitude coordinates. There are at most132 real parameters. Every resulting basis field is an actual real analytic homogeneous connection tangent. A finite intersection gives one neighborhood for them. Apply B446's nonlinear analytic implicit-function/CK construction jointly in these passive parameters, using one fibre-only nonnull initial surface and zero auxiliary jets. At parameter zero the same invertible highest-normal coefficient applies. Analyticity jointly near the initial point and parameter zero supplies a product of a smaller geometric neighborhood and a parameter neighborhood. On it,

    T(a,b)=Tstar+U1 a+U2 b+conjugate modes+O(|a,b|^2),
    E_T(T(a,b))=0.                                           (7a)

Fix an ordinary compact fibre ball V inside that common geometric neighborhood, with nonempty interior and the initial point in its interior. Fix also a smaller base neighborhood. No regulator depends on a,b. Now define the original first-order metric maps on this V:

    Q1(V),Q2(V): C33 -> Sym²(C4)*.

Each kernel has codimension at most10. Restricting a bilinear matrix to a codimension c subspace can decrease rank by at most c on that side. Hence the rank-at-least30 source component restricted to ker Q1 times ker Q2 has rank at least10. There exist amplitudes in these kernels whose mixed source is nonzero. They need not be explicitly known for this existence proof. Include their conjugates to obtain real tangents; B442's separated output frequencies prevent cancellation of the chosen q component. Rescale the two directions and vary their amplitudes in a sufficiently small neighborhood to remain inside the CK parameter neighborhood.

Thus an actual nonlinear **connection** family exists on one fixed regulator, its first variations satisfy both coupled rows there, and its genuine nonzero-frequency quadratic interaction survives. No tangent constraint is re-used after changing V. This removes the common-domain/first-order-compatibility circularity for this finite family. It does not give explicit amplitudes or integrated moments, any uniform-in-h radius, arbitrary boundary traces, or nonlinear metric stationarity. The nonzero-output residual of(3) remains to be cancelled.

## 4. The remaining cancellation test

Let w_f solve Lw_f=-N(v,v). For corrections (p,z) satisfying Lz+H_Tg p=0 on the same domain, define

    K(p,z)=H_gg p+H_gT z,
    b=S2[v]+H_gT w_f.                                        (7)

Second-order compatibility is exactly -b in image K. Changing the particular w_f by a homogeneous solution changes b by an element of image K, leaving its cokernel class unchanged. In an assembled finite response family the test is rank[K|-b]=rank K, or all left-annihilator conditions. Failure of a finite family does not exclude the full analytic correction class.

B438's six columns control six directions only in their declared generic clock-frequency and common-regulator class. Even there up to four conditions remain before metric responses or further homogeneous solutions are evaluated. Those columns cannot simply be transplanted to B442's spacelike mixed output. No native rank of K at that output, native b value, or nonzero cokernel certificate is supplied by the current inputs. The rank-six countercontrol in the probe deliberately has incompatible forcing; it is not a native no-go.

The older Ward identity retains field-dependent lift and regulator/potential terms. The fixed fibre region is not preserved by every lifted base diffeomorphism. No lower boundary term is set to zero here, and the capped full Omega/chi classification is not dispatched.

**Missing object:** an evaluated common-domain integrated forced response (b,K) for a nonzero interacting output frequency, for the common-domain first-order-compatible family of section3a, with original weak face terms retained. Equation(2) supplies its source; section3a supplies existence on a common regulator. Neither evaluates the integrated response values. Even full second-order compatibility would not establish all-order convergence or full L2 preservation.

## 5. Verification and continuation

The [probe](../../tests/program-focus/d2_metric_quadratic_probe.py) and [certificate](../../lab/process/d2-metric-quadratic-certificates.json) pass27 grouped exact controls: independent ordered differentiation, independent amplitude expansion, polarization, factorial and omission controls, output-frequency factors finite response-image controls and the rank-loss bound used in the common-domain argument. They do not assemble native integrated matrices. Native applicability uses the primitive action; the actual channel statement uses B446 existence/uniqueness. Independent T2 review is recorded in the [review receipt](../../lab/process/hostile-reviews/2026-12-21-d2-metric-quadratic-review.md).

Next: evaluate the nonzero-output response for the common-domain family, starting with explicit compatible amplitudes or a structural characterization of its cokernel class. Repeating rank six, generic covariance or a stationary-only family would not answer it. U03's evaluated common comparison frame remains missing; E1 unspent and not justified by this partial result. Eight full U01 obligations remain open with no top-level addition or closure. Counter448 to449, LB291 to292, bets unchanged; LC451 retains precedence. Full U01/U03 goal active.
