---
title: A certified simple fold on the connected W2 stationary branch
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS
tier: T2
expected_delta: Separate the prior failed enclosure from a certified stationary event and connect it to the germ
actual_delta: Connected simple fold certified near h=0.1264210409214484; Taylor radius capped below0.126422; first-event ordering remains UNDETERMINED
class_covered: Existing W2 K95 homogeneous stationary symmetry59 germ inside invariant216, unchanged polynomial and dyadic coordinate scaling; real analytic curve, no physical boundary or state realization
premises:
- explorations/conditional-build/stationary-continuation-2026-12-11.md
- explorations/conditional-build/source-action-dynamics-and-continuation-2026-11-25.md
- lab/process/source-action-deep-coefficients.json
source_bridge:
  status: conditional
  reason: Fixed reconstructed W2 action; printed-endpoint mismatch persists and neither action selection nor physical state is source-authenticated
kill_condition: None; a stationary fold is not a physical, SOURCE or class-C exclusion, and does not forbid curve continuation
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# The numerical stop was near a real stationary fold

program_target: LB-CLASS
tier: T2
expected_delta: A certified event connected to the existing stationary germ.
actual_delta: Connected simple fold and a rigorous Taylor-radius cap; first-event ordering remains UNDETERMINED.

**ESTABLISHED in the stated class:** the W2 stationary branch continued from h=0 reaches a simple fold near **h=0.1264210409214484**. This is an exact/interval certificate, not a fit to the older numerical turn near0.1317056. The old turn is not promoted or identified with this event.

**UNDETERMINED:** whether this is the first stationary59 Jacobian event on the short connecting arc. All earlier fixed-h certified segments are regular, but the interval curvature bounds on the final arc still include zero. Full216 Jacobian regularity, full canonical constraint classification and a physical pairing/current are not tested.

**ESTABLISHED — Taylor-radius bracket:** with the existing lower majorant certificate,

    1500000000000 / 6424691913533598319 <= R <= H < 63211/500000 = 0.126422,

where H is the exact rational whole-path bound recorded in the certificate (approximately0.1264216242513133). This does **not** assert R=h_fold or locate the nearest complex singularity. It does not obstruct continuation using another curve parameter.

## Authority, reuse and decision

Basis `c73a8f02a0a76c7540851c1c5c5395f89fd82684`. Joe's Go authorizes the next bounded step after the prior dispatch/fallback result. [Criteria and forecast](../../lab/process/stationary-event-preregistration.json) were published at `dd4cc44f3` before computation. The prior comparison remains: tilt/trace generators need the named boundary realization; the stationary polynomial is already owned. The changed fact is a connected regular path through1/12 with a precisely located failed enclosure. This calculation addresses that enclosure; it does not repeat generator dispatch or adopt boundary data.

The target is LB-CLASS, T2 numerical certification of one existing conditional candidate. No ledger cell, SOURCE verdict, grade, physical choice or packet cap changes. Counter330 was not an LC slot. One scientific wave advances330->331 and LB203->204; the next ordinary run is the scheduled LC slot.

```gu-typed-objects
result: connected simple fold and Taylor-radius enclosure for one stationary polynomial germ
carrier: existing real59 symmetry-fixed W2 displacements inside invariant216 LAYER=ambient CHIRALITY=N/A
pairing: unchanged dyadic coordinate sup norm used only for rigorous numerical bounds ON=stationary_displacement_coefficients
real_structure: existing real/reflection-fixed family; real path and its complex Taylor germ
grading: owned Clifford grades and polynomial orders, not physical particle or constraint counts
action_owner: repository-construction -- unchanged W2 K95 fullU stationary action and declared product variations
target: stationary59 Jacobian and solution curve MAP-TYPE=not-a-map
```

## 1. Exact augmented root

Reuse the complete exported system F(h,y)=0 in the prior dyadic coordinates, with

    F = y+h(S+Ky+N(y,y)),  J = D_y F.

The numerical singular-vector scout chooses pivot18 by the preregistered largest-absolute-component rule. No other pivot, action, field family or physical subspace is scanned. Solve the119-dimensional polynomial system

    P(y,h,v) = (F(h,y), J(h,y)v, v_18-1) = 0.

An exact rational center has

    h_center = 1264210409214484101581675413965114454331 / 10^40.

The root lies in a sup ball of radius approximately1.975841446612172e-40; the exact radius is in the [certificate](../../lab/process/stationary-event-certificates.json). The preconditioned derivative bound on that ball is below2.508e-34. Thus this is an actual zero with an invertible augmented derivative, not merely a small coefficient residual.

For reproducibility, the checker forms the exact rational inverse R_P of D P at the center. If e=||R_P P||, and L bounds the preconditioned Hessian on radius r, it checks

    e+(L/2)r^2 <= r,  Lr < 1.

P is cubic, so its Hessian is affine. Sparse native coefficients bound it on the whole box; no finite differences enter the proof. The scalar fold control F=x+h(1+x^2) and independent rational differentiation check the augmented construction.

### Why this proves a simple fold

At the certified zero, Jv=0 and v_18=1. Invertibility of D P implies:

1. ker J has dimension1: otherwise a nonzero kernel variation of v with component18 zero survives in ker D P.
2. For a left-null row u of J, u F_h is nonzero: otherwise the first59 rows of D P are dependent.
3. u F_yy[v,v] is nonzero: otherwise solve J delta_v=-F_yy[v,v], adjusting delta_v by v to set its component18 to zero; together with delta_y=v and delta_h=0 this contradicts invertibility of D P.

These are the simple-fold conditions for this stationary polynomial. They do not count physical degrees of freedom, classify tilt/trace generators or decide a canonical constraint bracket.

## 2. The event is on the same germ

The preceding owner certified149 tubes from0 to16570257/131072000. The new endpoint is refined by exact rational Newton corrections; its tiny certified root ball is contained in the old endpoint ball. This is an explicit identity bridge, not proximity.

Eleven new fixed-h tubes then reach a regular anchor below the certified fold interval. A single chart uses lambda=y_18 as curve parameter and solves F=0 for the other58 y coordinates and h. Its uniform contraction constant is below0.284. All variables remain in the equation; changing the curve parameter is not a quotient or a field restriction.

Both the anchor's and the augmented root's **entire uncertainty balls** are contained in this chart, including their uncertain lambda values. The proof bounds the shift of the affine chart predictor across those parameter intervals. A center-only overlap would be insufficient. Uniqueness then identifies the chart with the germ at the anchor and with the fold at the event.

## 3. First-event ordering: the bounded failed test

In this invertible chart, J is singular exactly when h'(lambda)=0. A strictly signed h'' on the connecting chart would exclude another zero before the certified fold.

The first full-chart Arb bound includes zero. The same chart was subdivided into2,4,8 and16 pieces, with no pivot or norm change. All30 child contractions and whole-tube containments in the parent chart passed. Their curvature enclosures still include zero (the first16-piece bound is approximately +/-24.8). Therefore **first-event ordering remains UNDETERMINED**. The missing certificate is a signed actual-curve curvature bound, or another exclusion of intervening stationary-Jacobian zeros on this already-owned chart. It is an uncomputed estimate, not an unowned action.

These failed bounds are retained. No narrower physical domain or selected stable subspace is introduced to force a result. The bounded native producer took about280 seconds, below its2000-second ceiling. Numerical endpoint refinement used the declared40-decimal stage; the70-decimal fallback was unnecessary.

## 4. A radius cap even without first-event ordering

The whole connected real path has |h|<=H, where

    H = max(|h_chart_left|, |h_chart_right|) + chart_radius

also exceeds the preceding fixed-h segment maxima. This is a rational upper enclosure of the actual curve's h coordinate, not an estimate of the nearest singularity.

Suppose the original Taylor series had radius R>H. Compose its analytic solution y_Taylor(h) with the chart's real analytic h(lambda). This agrees with the certified chart on an open regular overlap at the anchor; the real analytic identity theorem extends equality throughout the connected chart. At the certified fold, differentiating F(h,y_Taylor(h))=0 would give

    J y_Taylor'(h_fold) + F_h = 0,

contradicting u F_h nonzero. Hence **R<=H**. The [older exact lower bound](stationary-radius-2026-12-11.md) supplies the other side of the displayed bracket. Since first-event ordering was not proved, this argument deliberately uses H, not h_fold.

Real continuation through1/12 stays ESTABLISHED; whether1/12 is inside the original Taylor disk remains UNDETERMINED. Since R<0.126422<1, h=1 is ESTABLISHED to lie outside that Taylor disk. Real or curve-parameter continuation to either certified kappa1 root remains UNDETERMINED. The forced John pole at1/12 and the stationary59 fold are different objects. The printed endpoint receiver183h^3/8+O(h^4) remains a separate failed transfer diagnostic.

## 5. Constraint and physical limits

Both existing isolated normalized spin7 constraint factors remain positive in the connecting fixed-h tubes and the chart: the chart enclosures have lower endpoints greater than0.57916 and0.45809. Their rank statements are not the full M_N. The stationary59 fold is not a proof of canonical constraint rank loss.

No physical reduced signature, positive state, conserved physical current or interface law is obtained. The D2 boundary realization named in [dispatch](../../lab/process/tilt-trace-dispatch-2026-12-11.md) remains required for the separate generator task. K95 stays held; no new K77 computation or transfer is made. Requirements(i)-(iii) remain separate.

## Validation, forecast and next condition

The [probe](../../tests/program-focus/stationary_event_probe.py) produces all stages; `--verify` replays the augmented root, endpoint containment, fixed-h tubes, chart, child patches, curvature outcomes and source hashes. Numerical scouts are not accepted evidence. [Internal T2 review](../../lab/process/hostile-reviews/stationary-event-2026-12-11.md) checks the weakest connection and scope steps; this is not external or Lean certification.

Attempt2 for stationary-real-continuation: E/R/U=.45/0/.55, actual **ESTABLISHED** under the fixed connected-event criterion; multiclass Brier0.605. First-event ordering is separately UNDETERMINED, as preregistered, and is not relabeled to improve the score. Forecasts are process records, not evidence about GU.

**Plain-English closeout:** the live mathematical branch now has a certified turn connected to its small-h origin, and its Taylor convergence radius has a finite rigorous upper bound. This does not make the branch a physical state or repair the printed/action mismatch. The single next scientific discriminator on this arc is an enclosure that excludes earlier Jacobian zeros on the short connecting curve; it needs a stronger estimate, not another scan of tiny fixed-h steps. The next ordinary run is LC by the unchanged cadence, before any such extension.
