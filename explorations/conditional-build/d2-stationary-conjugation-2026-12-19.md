---
title: Native stationary Clifford-conjugation preservation beyond first order
status: exploration
doc_type: structural-result
created: '2026-12-19'
basis_revision: 9e42f6b2a753f576c7b815333693087353497098
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide c(Tstar)=-Tstar beyond T1 on the native D2 germ.
actual_delta: ESTABLISHED all-order native germ parity and fixed-metric connection-row
  preservation; full coupled domain UNDETERMINED.
class_covered: D2 own-wedge homogeneous small-h zero-matter stationary germ on E216;
  W2 real59 is a separate control, not a native stationary solution.
premises:
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/d2-background-conjugation-2026-12-19.md
- explorations/conditional-build/d2-conjugation-transport-2026-12-19.md
source_bridge:
  status: conditional
  reason: Action-owned local coefficient identity; no SOURCE identification or completed
    physical solution domain.
kill_condition: An opposite-parity term in the actual native recurrence would defeat
  this preservation claim, not the whole construction.
---

# The native stationary germ preserves the envelope at every order

**ESTABLISHED:** the actual D2 own-wedge homogeneous germ satisfies `c(T_w(h))=-T_w(h)` throughout its owned local analytic interval. Its full fixed-metric connection linearization therefore commutes with c, including reference transport and the complete background multiplier. **UNDETERMINED:** an evolution-preserved boundary/solution domain and positive coupled realization. This result removes an algebraic uncertainty; it does not remove negative differentiation directions.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.


Held K95; K77 control only. Classification: `INTERNAL_STRUCTURAL_ONLY`. No new action, datum, state, norm, boundary realization, cap, grade, SOURCE, verdict or priority change.

```gu-typed-objects
result: all-order native stationary conjugation and fixed-metric connection-row preservation
carrier: primary-minus connection one-forms in faithful Clifford complexification LAYER=ambient CHIRALITY=N/A
pairing: native indefinite trace/Hodge pairing ON=connection-coefficients
real_structure: complex-linear Clifford conjugation c, not physical sharp or coefficient complex conjugation
grading: c-negative Clifford grades, not spinor chirality
action_owner: repository-construction -- D2 own-wedge zero-matter stationary row
target: stationary parity and its connection-row consequence MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: native stationary parity; actual_delta: ESTABLISHED reused native theorem and explicit envelope bridge.

## Selection, criteria and construction correction

B414/LB-CLASS follows the named continuation in [transport](d2-conjugation-transport-2026-12-19.md). No unfinished Tier1 identified; LC follows at415. No new matrix-cell/intersection status or shrinkage estimate is warranted: this supplies a local same-action bridge for U01/ROR-42. Observer/readout premise: no observer or physical state selected.

[Criteria/forecast](../../lab/process/d2-stationary-conjugation-preregistration-2026-12-19.json) published at `b64b8b55f`; **before any new computation**, correction `48c0105f3` explicitly separates the native D2 germ from W2's59 family. The forecast remains E/R/U=.95/.01/.04, verification-informed by owner/formula inspection, not blind physics odds. Outcome E, Brier .0042.

The initial candidate description risked treating the W2 sheets as D2 stationary backgrounds. Owner inspection rejected that transfer before execution. W2 and D2 have different Euler maps. The proof below uses D2's own recurrence; the59-bank check is only an additional W2 control. No certified native continuation to the W2 fold or held coupling follows.

## Already-owned theorem and the explicit bridge

[Native coupled-sector §§1–2](wedge-coupled-sector-2026-11-28.md), at the same basis revision, already proves coefficient-conjugation reality `sigma(T_w)=T_w`, preservation by all connection lower terms, and exact mixed metric/imaginary-connection Hessian vanishing. These are not new results. On the primary-minus real Lie carrier, `sharp=sigma c` and `sharp(T)=-T`, hence **sigma=-c**. Its even real sector is precisely the negative-c envelope. The present extraction connects that existing native theorem to the newly owned projector/transport formulas; the graded proof and controls below independently check the identification.

## Native proof: graded reversal and analytic uniqueness

All owner references below are read at basis `9e42f6b2a`. [Own-wedge dynamics §2](wedge-shiab-dynamics-2026-11-27.md) supplies the actual finite-dimensional full-residual equation on the homogeneous invariant E216:

    F(h,T)=T+h[J+P T+N(T,T)]=0,
    J=W^-1[-(Theta F_B+F_B Theta)],
    P T=W^-1[-(Theta D_B T+D_B T Theta)],
    N(T,T)=-(2/3) W^-1(Theta T²+T²Theta-TThetaT).

It proves a unique analytic germ through (h,T)=(0,0), with derivative in T equal to Id. This is a local germ theorem, not a numerical radius or arbitrary PDE uniqueness statement.

Define c on grade k by `(-1)^[k(k+1)/2]`, complex-linearly. It reverses exterior products with the Koszul sign: `c(alpha beta)=(-1)^(pq)c(beta)c(alpha)`. Here Theta has exterior degree11 and c parity+, F_B has degree2 and c parity− (spin curvature is bivector-valued); W acts only on exterior coefficients. Actual D_B commutes with c by [reference transport](d2-conjugation-transport-2026-12-19.md). Consequently

    cJ=-J,       cP=Pc,
    cN(T,T)=-N(cT,cT).

For the quadratic term the sign is minus because reversing degrees11,1,1 produces `(-1)^23=-1`; the three words reverse into the same three-word polynomial. No assumption of a grade-one T is used.

The real-linear involution tau=-c on the primary-minus connection carrier preserves E216 and satisfies

    F(h,tau T)=tau F(h,T).

It preserves the real carrier because c commutes with the coefficient conjugation entering sharp. It preserves isotropy-invariant sections because Clifford conjugation is natural under spin transport. Uniqueness then gives tau T_w=T_w. Equivalently, induction in the exact recurrence proves every Taylor coefficient c-odd, and convergence gives the germ result. This is not a proof for other stationary branches, unbounded h, or a nonzero-matter background.

## Full connection-row consequence

[Kernel-lower §3](d2-kernel-lower-2026-12-16.md) owns

    L_T v=sum_i P^i nabla_i v+kappa v+V_T(v),
    V_T=-(2/3) W^-1[
      Theta T v+Theta v T+T v Theta+v T Theta-v Theta T-T Theta v].

The [six-word identity](d2-background-conjugation-2026-12-19.md) was already universal conditional on cT=−T. The present native proof discharges that premise for T_w, without truncating V at hV1. Actual reference derivative, principal symbols, moving nonnull normal projectors and their transport terms already commute with c. Thus

    [L_Tw,c]=0,       Pi_plus L_Tw Pi_minus=0.

This is an identity of local differential expressions. It does not establish a closed operator with an invariant boundary domain. The lower kernel block likewise commutes with c; any inverse, where separately known to exist on a specified block/domain, inherits commutation. No new inverse or finite-coupling bound is claimed.

The loose negative-c envelope remains8128 Clifford coefficients, or113792 one-form coefficients. These are not positive directions, constraints or physical mode counts. The native coupled-sector owner already makes metric forcing real and decouples the imaginary connection sector at quadratic order. Thus metric forcing into the negative-c envelope is owned too. What is not supplied is an actual reduced, constraint-propagating solution domain with its compatible current and boundary conditions. This algebraic symmetry does not establish that analytic realization. The W2 [coupled-ghost](source-action-coupled-ghost-2026-11-25.md) owner is historical precedent, not needed to transfer native claims.

## Separate W2 control and reproducibility

[W2 dynamics §§1–2](source-action-dynamics-and-continuation-2026-11-25.md) already proves real-coefficient closure and uniqueness of its germ. Real primary-minus H-skew blades have degrees1,2 modulo4, exactly the negative-c grades. Its separate reflection-fixed59 family therefore has cT=−T at **every coefficient point**, including both certified returning-sheet solutions. This is only a parity statement; no equality of W2 and D2 stationary solutions is asserted.

The [probe](../../tests/program-focus/d2_stationary_conjugation_probe.py) makes155 exact assertions: free-word native source/quadratic/linearized identities,15 grade-by-grade sharp/sigma/c bridge controls and planted sign/parity errors; every59 basis vector and its rational source/K/N receivers; eight W2 Taylor coefficients. The basis dimensions by grade are1:3,2:3,5:13,6:16,9:13,10:7,13:3,14:1. The all-order native statement follows from the proof, not extrapolation of those eight W2 coefficients. The original complete coefficient-bank replay is reused; this run does not regenerate its full W2 K/N tensors.

[Certificate](../../lab/process/d2-stationary-conjugation-certificates.json) pins all reused owners and bank bytes by SHA256. Replay: `python tests/program-focus/d2_stationary_conjugation_probe.py --verify`. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-19-d2-stationary-conjugation-review.md) checks construction separation and the strongest overclaim. Internal mathematical review is not outside or Lean certification.

## Next obligation and closeout

The next native predicate is closure of an actual coupled solution/constraint domain and compatible current/boundary trace relation inside this envelope. Metric-forcing parity is already owned; do not spend another test on it. Do not rerun the already discharged recurrence/transport tests. The due LC common-positive-form test remains a separate frozen coefficient control and cannot fill that native gap.

Accounting: counter414→415, LB266→267. No cells, intersections, shrinkage estimates, caps or bet results changed here.

Plain English: the native stationary branch passes the preservation test at every order in its actual local analytic germ. The larger algebraic sector survives the full background term, not just its first approximation. Whether that sector supports the complete coupled dynamics and a physical positive state remains open.
