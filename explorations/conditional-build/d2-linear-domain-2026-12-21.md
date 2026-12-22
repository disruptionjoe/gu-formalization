---
title: Actual infinite-harmonic coupled linear solutions on one native local domain
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 66759208b3ae9e54f727aacaee63290522918619
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Complete the finite-harmonic native coupled correction on an infinite-frequency function space and check its boundary source.
actual_delta: ESTABLISHED continuous analytic-scale construction of actual coupled linear solutions for arbitrary zero-mean ultrarapid metric profiles; linearized boundary source vanishes. Nonlinear realization UNDETERMINED.
class_covered: Same native zero-matter constant-eta small-positive-h stationary background, one real clock and ordinary fixed local fibre regulator; spatially homogeneous zero-mean Gaussian-Fourier-scale perturbations.
premises:
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
- explorations/conditional-build/d2-common-harmonics-2026-12-21.md
- explorations/conditional-build/d2-quantitative-harmonics-2026-12-21.md
- explorations/conditional-build/d2-regulator-balance-2026-12-21.md
source_bridge:
  status: conditional
  reason: Actual local linearized reconstructed-action solutions, not nonlinear integrability, physical admission or SOURCE identification.
kill_condition: No nonlinear, global, physical-state or held-h exclusion is requested.
---

# The finite-mode correction now extends to actual infinite-mode linear solutions

**ESTABLISHED:** on one sufficiently-small-h native system, one fixed ordinary fibre regulator and one real clock, every zero-mean ultrarapid periodic basic metric perturbation has an actual analytic connection compensator satisfying both full linearized native equations. Infinitely many homogeneous coupled connection solutions also exist. The construction is continuous on a scale of Gaussian Fourier spaces and on their Fréchet intersection; it retains the original integrated metric row, including its fibre-face content.

All ten linearized metric residuals vanish, and hence so does the **linearized** B478 boundary source. This supplies a controlled space of complete local linear solution histories. It does **not** establish a nonlinear zero-source boundary domain, nonlinear integrability of these tangents, arbitrary-data evolution, physical admission, or a finite-coupling exterior estimate. Eight full U01 obligations remain open; U03 follow-ups deferred and E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, priority or physical-choice change.

```gu-typed-objects
result: infinite-harmonic native coupled linear solution and trace construction
carrier: ten real basic metric perturbations and full real primary-minus connection one-forms, zero matter LAYER=ambient CHIRALITY=N/A
pairing: original base-only-IBP integrated weak metric row ON=native-linearized-equations
real_structure: conjugate Fourier pairs on one real oscillatory clock
grading: analytic Fourier regularity and auxiliary Cauchy jets, not physical modes
action_owner: repository-construction -- unchanged native D2 Sw at zero matter
target: analytic data to actual coupled linearized solutions and boundary traces MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: actual infinite-harmonic completion; actual_delta: ESTABLISHED at linearized local scope only.

## 1. Registration and the specific open seam

[B456](d2-common-harmonics-2026-12-21.md) explicitly stops at finite Fourier sums and disclaims completion. [B458](d2-quantitative-harmonics-2026-12-21.md) later proves the inverse bound exp(C j log(j+1)), but uses it for formal nonlinear coefficients rather than a completed linear solution space. [B478](d2-regulator-balance-2026-12-21.md) identifies the boundary-source condition; it does not construct a solution domain. This run completes the linear correction and applies that identity, without repeating finite rank or claiming the nonlinear problem solved. Targeted lineage review found no prior completion; no exhaustive corpus novelty claim.

[Preregistration](../../lab/process/d2-linear-domain-preregistration-2026-12-21.json), published at `01f3f6166` before computation: E/R/U=.70/.01/.29, readiness-informed; one attempt, cap50 grouped controls. No new action, regulator shape, norm law or boundary realization is chosen. The Fourier spaces below are proof domains, not adopted physical data.

## 2. One full native system and one common neighborhood

Use the stationary zero-matter background at g=eta. Denote the full Hodge-raised connection linearization by L, the owned order34 right multiplier by M, and A=L M. Reserve the symbol H_Tg for the full primitive metric derivative of that connection equation, including its frame, Hodge, reference and geometric responses. Denote the original integrated metric linearization by

    E_g^(1)(p,w)=H_gg p+H_gT w.                           (1)

Only base integration by parts defines this row. No fibre integration by parts or discarded face is introduced. These are the same blocks as the primitive owner, with its declared variable placement, not frozen principal replacements.

Intersect the output neighborhoods required for homogeneous and forced linear CK, their finite derivatives, and the B457/B458 construction **before** selecting h and V. The fixed finite seed minor remains nontrivial for arbitrarily small ordinary V inside this intersection by B454. Choose small h and V as in B458, with both det Q(lambda) and its eleven-image evaluation minor g(lambda) nonzero entire functions. Hold h and V fixed thereafter.

B458 supplies almost every real clock omega in a compact positive interval with

    ||[v Q(i j omega)]^-1|| <= C exp(C |j| log(|j|+1)),   j!=0, (2)

where v=Vol(V)>0. Exclude additionally every zero of g(i j omega), for every nonzero integer j. For each j this is a discrete real set, since g is nonzero entire; the union is measure zero. This strengthens the one-harmonic nontriviality condition without changing h, V or the seeds. The parameter choices are existential, not numerical certification at h=1/12.

## 3. Uniform forward maps for arbitrary data and forced metric profiles

Let F be the Banach space of bounded holomorphic auxiliary jet33 fibre data on a fixed initial polydisc; all other auxiliary normal Cauchy jets0..32 are zero. Inputs are independent of the three basic spatial coordinates. On mode exp(i j omega t), let K_j b_j denote the actual homogeneous connection field obtained from this datum through M. Here K_j includes the mode's fibre profile; time dependence is written separately below. B456's normalized linear CK proof applies to arbitrary b_j in F, not just the ten seeds. On a common smaller domain with every fixed finite derivative needed in (1) reserved,

    ||K_j|| + ||R_j|| <= C exp(C |j|),
    R_j b_j = H_gT(K_j b_j).                             (3)

For R_j the output is the ten-component coefficient of the original integrated row. Derivatives are bounded by fixed nested analytic margins; integration over compact V is continuous. The constants may depend on those margins, h and V.

For a basic metric mode p_j in C10, solve the **forced** regularized equation

    A a_p=-H_Tg[exp(i j omega t)p_j],
    partial_s^k a_p|0=0, k=0,...,33,
    w_p=M a_p.                                          (4)

[B446](d2-right-multiplier-2026-12-21.md) owns this ordered right-composition construction. It gives L w_p=-H_Tg[p] exactly; no injectivity of M or left-regularization shortcut is used. All coefficients are time-independent and the forcing has finite differential order, so its analytic norm has only a fixed polynomial frequency factor times exp(C|j|). The same normalized **forced** linear CK argument bounds (4) on the already-reserved common patch. Thus, writing W_j p_j for its field coefficient and F_j p_j for its full original metric residual,

    ||W_j||+||F_j|| <= C exp(C|j|),
    F_j p_j=H_gg p_j+H_gT W_j p_j.                       (5)

This includes the metric self-block. It is not a response computed while omitting geometric second variations. Frequencies are in data/forcing, not parameters that change the patch.

Set p_0=b_0=0. Linear translation invariance preserves each character and produces no zero harmonic. No assertion about a constant-metric perturbation is needed.

## 4. The exact correction and projection on each mode

Let B:C10→F insert the ten fixed auxiliary fibre seeds. The owned normalized homogeneous response uses H_l=h K_j b_l, so

    R_j(h B)=v Q_j,
    J_j=h B(v Q_j)^-1,
    R_j J_j=I10.                                        (6)

Both h and the regulator-volume factor are essential. Define

    P_j=I_F-J_j R_j,
    b_j^c=P_j b_j-J_j F_j p_j,
    w_j=W_j p_j+K_j b_j^c.                              (7)

Then L w_j+H_Tg p_j=0 and H_gg p_j+H_gT w_j=0. Also

    P_j²=P_j, R_j P_j=0, P_j J_j=0.                     (8)

The pair map Pi_j(p_j,b_j)=(p_j,b_j^c) is idempotent and fixes exactly those pairs satisfying F_j p_j+R_j b_j=0. It leaves the prescribed metric unchanged. This is an auxiliary-data parameterization, not uniqueness among all physical solutions; M and K may lose auxiliary information.

Combining (2),(3),(5) gives, after increasing C,

    ||J_j||+||P_j||+||Pi_j|| <= C exp(C[|j|log(|j|+1)+|j|]). (9)

The same type of bound holds for the completed field coefficients w_j in terms of p_j,b_j. It is not a polynomial or same-analytic-strip inverse estimate.

## 5. Completion with a proved loss, not an invented same-space bound

For a>0 and coefficients c_j in F or a finite-dimensional metric/residual space, use

    ||c||_a=sum_(j!=0) exp(a j²)||c_j||,
    E_infinity=intersection_(a>0) E_a.                   (10)

It suffices to use positive integer a for the Fréchet topology. This intersection is complete, contains all finite Fourier sums and, for example, normalized sequences decaying as exp(-|j|³), and is dense in each E_a in its natural finite-truncation sense. For real fields impose c_-j=conjugate(c_j).

For any a>b>0 put delta=a-b. Since log(x+1)<=sqrt(x) for x>=0,

    C[j log(j+1)+j] <= delta j² + K_delta,
    K_delta=27 C^4/(32 delta^3)+C²/(2 delta).             (11)

The first term follows by maximizing C j^(3/2)-delta j²/2; the second is the elementary quadratic Young bound. The probe checks the exact nonnegative polynomial remainder. Consequently each map in (9), and the corresponding field map, is bounded E_a→E_b with constant at most a fixed factor times exp(K_delta). Every seminorm on E_infinity is therefore controlled by a stronger input seminorm. Pi is a continuous idempotent on that Fréchet space, with closed range ker(Fp+Rb). No bounded projection on a single E_a is claimed.

The Fourier fields and all finitely many derivatives in the equations converge normally on the fixed smaller complex domain. Indeed their additional exponential and polynomial frequency factors are absorbed by any positive Gaussian margin. The same argument on further fixed nested fibre patches gives any prescribed finite derivative bound. Thus differentiation and the original compact-fibre integral commute with summation. The limits solve the **actual linearized** equations, not just their formal Fourier identities.

The boundary fields and required finite jets are restrictions of these same analytic fields to the fixed finite regulator faces. They are controlled traces of actual linear solutions; this does not classify all extendible boundary data or show maximality, a Lagrangian condition, or physical admission.

Real time translation multiplies coefficient j by exp(i j omega tau), preserves every input norm and commutes with (7). Dominated convergence makes the translation group strongly continuous in the Fréchet topology. Conjugation commutes with the real native construction. Therefore the real solution-history class is translation invariant. These statements do not reconstruct a whole history from a finite slice jet or imply autonomous slice evolution.

## 6. Nontrivial physical histories and the boundary source

For p=0, at each j the eleven actual homogeneous fields detected by g(i j omega)!=0 are independent, whereas their metric response has ten rows. A nonzero combination therefore has all ten metric rows zero and remains nonzero as a physical linear field. Its auxiliary datum is fixed by P_j. Normalize one such datum in F at every positive j and multiply it by exp(-j³), then add conjugates. This lies in E_infinity. Its nonzero distinct Fourier modes cannot cancel identically. Thus the completed class contains genuine infinite-harmonic physical linear solutions, not merely an infinite auxiliary kernel. Finite selections at distinct harmonics also prove infinite-dimensionality.

Arbitrary p in the zero-mean metric E_infinity has a compensator by taking b=0 in (7). This supplies all ten basic metric components in this narrowly declared linear analytic class. It does not classify the tilts/trace as gauge or prove nonlinear integrability of those variations.

Linearizing B478 at the coupled stationary background gives, for coordinate-slot temporal metric residuals q,

    delta B=(2 partial_t q00,-partial_t q01,
             -partial_t q02,-partial_t q03).             (12)

Background E_g=0 removes terms proportional to p times background residuals. Our completed solutions have all ten metric rows zero, so delta B=0. The implication uses the **actual original face functional** through B478, not a redefined boundary source. It is only linearized vanishing. In general zero source alone permits constant temporal residuals; our zero-mean class and all-ten-row correction avoid that ambiguity.

## 7. What remains nonlinear

This closes the explicitly open infinite-frequency **linear** completion seam under L1/L2. It does not close either full obligation. An actual nonlinear solution curve tangent to one of these fields is not established.

The Gaussian Fréchet choice cannot supply that step by itself. Even the analytic scalar map z↦z/(1-z), applied to z=tau exp(i omega t), produces coefficients tau^j, which belong to no positive Gaussian-weight space when 0<|tau|<1. Its derivative at zero is the identity. Thus an analytic solution map on ordinary strips plus a controlled linear correction does not imply nonlinear preservation of E_infinity. The example is an inference control, not a native divergence result. Real nonlinear products can also create the excluded zero harmonic, whose separate native cancellation would have to be retained.

The next substantive task remains an actual nonlinear coupled existence/preservation argument with compatible function-space estimates, or a genuinely action-derived admissible trace condition. Do not spend follow-ups varying Gaussian weights: the linear scale construction is complete. No exterior cap is reopened and E1 is not made ready by this local tangent class.

## 8. Verification and accounting

[Probe](../../tests/program-focus/d2_linear_domain_probe.py), [certificate](../../lab/process/d2-linear-domain-certificates.json):25 exact grouped controls reuse the owned rank-ten certificate and check projection identities, full metric-forced correction, both normalization factors, ordered forced composition, Gaussian-loss inequalities, reality/translation and boundary-source conventions. The proof of native analytic completion is in sections2–6, using the cited owners; the finite controls are not a new numerical native response calculation. An initial structural-expression comparison in the Gaussian control was repaired by expanding both sides; no criterion or mathematical input changed. [T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-linear-domain-review.md) is internal, not external or Lean certification.

Outcome ESTABLISHED for the stated linear completion; Brier .1742. Counter480→481, LB315→316; both bets16/24 unchanged. Eight U01 obligations remain, zero additions or full closures. U03 deferred; E1 unspent/not ready. B481 resumes the nonlinear/domain seam, with LC483 precedence retained.
