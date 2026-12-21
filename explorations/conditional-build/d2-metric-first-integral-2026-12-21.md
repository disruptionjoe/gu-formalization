---
title: The original homogeneous metric row is an exact derivative with explicit endpoint data
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: af97eb0b3bf831b655637080950e5126dd44aa69
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Extract the full native metric first integral and endpoint terms without dropping weak terms.
actual_delta: ESTABLISHED exact integrated primitive and endpoint identity; actual coupled realization of its constant level remains UNDETERMINED.
class_covered: Native D2 zero-matter constant basic eta, spatially homogeneous analytic connection fields, fixed ordinary fibre regulator, unchanged original weak action.
premises:
- explorations/conditional-build/d2-primitive-blocks-2026-12-12.md
- explorations/conditional-build/d2-metric-quadratic-2026-12-21.md
- explorations/conditional-build/d2-higher-compatibility-2026-12-21.md
source_bridge:
  status: conditional
  reason: Exact reconstructed-action row on a local regulated domain, not SOURCE, physical energy or a completed boundary law.
kill_condition: No native existence or conservation-from-connection claim, and no capped Ward/Legendre classification.
---

# What the full metric equation requires to remain constant

**ESTABLISHED:** in the declared spatially homogeneous zero-matter class, the original ten-component basic metric equation is exactly

    E_g(T)=partial_t J(T),
    J=-A1+partial_t A2-partial_t² A3.                    (1)

The A_r below are fibre integrals of explicitly identified coefficients of the full weak action variation. Thus, on a connected time interval, an actual connection solution is also metric-stationary exactly when J is constant in time. This is an equivalent all-time condition, not a new condition imposed at one instant.

The leading third-time-derivative part of this metric row is linear in T; the nonlinear metric terms contain at most two time derivatives. J itself contains at most two time derivatives. No closed evolution equation or noncharacteristic coefficient for J is inferred.

**UNDETERMINED:** an actual nonstationary coupled solution realizing this condition, full L1/L2, physical admission/current/endpoint law and exterior readiness. The connection equation alone does not conserve J: the actual B462 counterfamilies show otherwise. Eight full U01 obligations remain, E1 unspent, U03 follow-ups deferred.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: exact homogeneous integrated metric primitive and temporal endpoint terms
carrier: real primary-minus connection one-forms at fixed basic eta, zero matter LAYER=ambient CHIRALITY=N/A
pairing: original real trace/top-form weak metric variation integrated over fixed V ON=basic-metric-tests
real_structure: original real coefficient equations, complexification only for harmonic comparison
grading: metric-test derivative order, not Hamiltonian constraint or physical charge count
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: original metric covector and its integrated primitive MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: original metric first integral; actual_delta: ESTABLISHED exact identity, coupled realization open.

## 1. Selection and reuse

B464 resumes native L1/L2 after LC463. [Preregistration](../../lab/process/d2-metric-first-integral-preregistration-2026-12-21.json), published at `c2d4d324c`, fixes the full weak variation, signs and endpoint test before controls. E/R/U=.85/.01/.14, readiness-informed, one attempt, at most50 grouped controls.

[B448](d2-metric-quadratic-2026-12-21.md) owns the quadratic weak metric source; [B452](d2-higher-compatibility-2026-12-21.md) owns positive-order base-test dependence and zero-output cancellation; [B458](d2-quantitative-harmonics-2026-12-21.md) owns the exact zero mean of the periodic residual. These are reused. Targeted search of the dated D2 owners for metric primitive/charge/first-integral found no complete A1/A2/A3 plus temporal endpoint extraction. The new contribution is that explicit full-field identity, including linear curvature-variation terms, rather than another zero-mode or finite-order compatibility claim. No corpus-wide novelty claim.

No new Ward identity or canonical constraint classification is attempted. The fixed regulator and original metric variation are unchanged; this is integration by parts in base time only.

## 2. Extract the three metric-test coefficients

Fix a metric component alpha in the same ten-row ordering. At constant eta, the primitive geometry depends on the basic metric through Gamma[g] and its derivatives. The owned recipes therefore give, for a spatially homogeneous test a_alpha(t),

    Theta_a=Theta1_alpha a_alpha',   S_a=S1_alpha a_alpha',
    b_a=B1_alpha a_alpha'+B2_alpha a_alpha'',
    F_a=F1_alpha a_alpha'+F2_alpha a_alpha''+F3_alpha a_alpha'''. (2)

Every coefficient is determined by the original primitive geometry and fibre point. They are independent of t at this constant background. S1 is a linear map on one-forms; it is not multiplication by an adjustable matrix. F_r are the coefficients of D_B b_a, including derivatives of B_r, all connection terms and the time coframe. No coefficient in(2) is chosen independently. Some may vanish; these are upper derivative orders.

For general compactly supported spatial tests, spatial integration by parts gives zero because T and the geometric coefficients are base-spatially constant. Thus the extracted temporal row is the full original metric equation on this field class, not only a subset of metric tests. The fibre regulator V is fixed in all base coordinates.

Write Y=D_B T and define ordered wedge expressions

    K(T)=FT+TF+(YT+TY)/2+(2/3)T³,
    B_r(T)=(B_r T²+2 T B_r T+T² B_r)/2.                  (3)

The symbol B_r(T) in(3) is an abbreviation for the displayed ordered expression, not a new connection. Then the full weak variation has coefficients

    A1_alpha(T)=integral_V tr[Theta1_alpha K(T)
       +Theta(F1_alpha T+T F1_alpha+B_1(T))
       +(kappa/2) T S1_alpha(T)],
    A2_alpha(T)=integral_V tr[Theta(F2_alpha T+T F2_alpha+B_2(T))],
    A3_alpha(T)=integral_V tr[Theta(F3_alpha T+T F3_alpha)].    (4)

All products are the owner's ordered matrix wedges, and the integrals denote its original coordinate top-form coefficients and real-trace convention. No density replacement, normalization by volume or fibre integration by parts is performed.

Derivation: vary Theta K plus kappa T S(T)/2 at fixed primitive T. The connection derivative gives delta Y=b_a T+T b_a, producing all four ordered positions in(3). Curvature variation gives F_a T+T F_a, which is linear in T and was absent only from B448's quadratic source, not the full equation. Hodge variation supplies the displayed mass term. Equations(2)-(4) exhaust the original first metric variation.

A1 has field degree at most3 and contains at most first derivatives of T through Y. A2 has degree at most2 and no field derivatives before its subsequent time derivative. A3 is linear in T. Consequently J has at most second time derivatives, and E_g has at most third; its third-time-derivative part comes only from the linear A3 term. These are derivative/degree bounds, not a proof that the corresponding top coefficient is nonzero or invertible. Fibre derivatives inside Y remain.

## 3. Interior equation and exact endpoint term

For one component, the weak expression on [t0,t1] is

    integral (a' A1+a'' A2+a''' A3) dt.

Ordinary integration by parts yields

    integral a(-A1'+A2''-A3''') dt
      +[a(A1-A2'+A3'')+a'(A2-A3')+a'' A3]_(t0)^(t1). (5)

Define J by(1). The interior coefficient is J', while the endpoint expression is

    [-a J+a'(A2-A3')+a'' A3]_(t0)^(t1).                 (6)

This is the metric part of the original temporal variational endpoint term in this representation. A constant J does not remove the a' and a'' terms. It is not a complete joint connection/metric boundary potential, a positive energy, a differentiable-generator theorem or an adopted endpoint law. Compact support in time removes(6) for deriving the bulk equation; it does not show it vanishes for arbitrary endpoint variations.

On any connected interval where the fields have the required derivatives, J'=0 iff J(t)=c for a time-independent ten-component vector c. Its value is determined by T. This does not prove all c can be realized, that the ten entries are independent conserved charges, or that ten new datum choices are required. Adding a fixed T-independent constant to the chosen primitive changes no interior equation; formula(4) fixes our representative.

## 4. Actual nonlinear solution map and harmonic normalization

Apply(4) to the existing actual connection map S(b) of B457/B458, reserving a fixed extra Cauchy shrink for its finite derivatives. The resulting J(S(b)) is analytic in b and t on that smaller common domain. Equation(1) is exact there; it is not an amplitude truncation.

For a nonzero character exp(lambda t), base-translation covariance implies the linearized J response is the linearized E_g response divided by lambda. In the B454 normalized field bank with coordinate volume v_R,

    D J[H_j]=exp(lambda t) v_R Q(lambda)/lambda.         (7)

The factor h in the boundary-to-field lift is unchanged. The determinant of the primitive response is v_R^10 det Q(lambda)/lambda^10. In B454's point-density normalization, its full limiting matrix B0(lambda) has determinant of degree22 with leading coefficient 2652950875/262144; lower coefficients were not set to zero. Each row has at least one lambda factor by the original positive-order metric-test dependence. Therefore det(B0(lambda)/lambda) is a polynomial of degree12 with that same leading coefficient, possibly with lower terms. This is a fixed-frequency small-h point-limit statement, not an equality of the native determinant to one monomial or an all-frequency asymptotic. It does not improve the existing high-frequency inverse problem beyond a polynomial factor.

On the periodic proof class, define P0 f=f-mean(f). Then

    E_g(S(b))=0 iff P0 J(S(b))=0.                       (8)

The constant mode of J is not required to vanish and is not inverted. Equation(8) supplies an equivalent nonlinear target, not a solved implicit-function theorem. Multiplication or division by j omega changes the inherited exp(Cj log(j+1)) inverse estimate only by a polynomial factor; it does not establish convergence of the formal coupled branch.

## 5. Preservation and the next missing object

B462's actual connection fields can have E_g and any finite list of its initial derivatives zero while the next derivative is nonzero. Through(1), those fields have corresponding initial derivatives of J zero but J is not constant. This rules out treating the new primitive as an automatically conserved quantity of the connection-only system.

The native continuation is therefore precise: establish an actual solution family in the level set P0 J(S(b))=0, or solve the fully evolving-metric equations with a domain that preserves their constraints. The first route still needs a controlled nonlinear right inverse or another actual-existence mechanism. The second needs its own coupled noncharacteristic/domain analysis. Repeating finite initial matching or changing the name of G to J supplies neither.

Eight U01 obligations remain open, zero added or closed. E1 remains unspent/not ready. U03 follow-ups stay deferred. This extraction fixes what must be conserved and what endpoint information accompanies it; it does not claim convergence.

## 6. Verification

[Probe](../../tests/program-focus/d2_metric_first_integral_probe.py), [certificate](../../lab/process/d2-metric-first-integral-certificates.json):28 exact controls, independent ordered weak differentiation, degree ceilings, missing-term/sign detectors, symbolic endpoint identity, ten polynomial endpoint checks and harmonic normalization/zero-mode controls. These support the written native recipe extraction; they are not a new large native coefficient assembly. [T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-metric-first-integral-review.md) checks scope and transfer. No Lean certification claimed.

Outcome ESTABLISHED for the identity extraction, Brier .0422; actual coupled realization remains UNDETERMINED. Counter464 to465; LB303 to304; both bets remain14/24. LC467 retains precedence. The full U01/U03 goal remains active.
