---
title: 'OA2 wave1: growing-state visibility across owned records'
status: exploration
doc_type: structural-probe
created: '2026-12-04'
program_target: LB-CLASS
tier: T2
expected_delta: Locate growing sectors in fixed/moving coefficient readouts and separate
  Kalman detectability from physical visibility.
actual_delta: "ESTABLISHED full completed-free coefficient observability from M or\
  \ Oall plus one time derivative at k=\xB11. Principal-only growing data have residual\
  \ blind spaces; no physical interface readout identified in the named inventory."
class_covered: Owned K95 completed free generator and O8 clusters, principal normal13
  Fourier control, owned record maps and separately labeled compact/John insertion
  tasks.
premises:
- explorations/conditional-build/dirac-threshold-memory-2026-11-29.md
- explorations/conditional-build/random-data-feasibility-2026-12-04.md
- explorations/conditional-build/joint-view-cover-2026-11-29.md
- explorations/conditional-build/john-view-transfer-2026-11-30.md
- explorations/conditional-build/axiom-agreement-2026-12-04.md
source_bridge:
  status: conditional
  reason: Coefficient task maps are not physical detectors; no common coupled CW/record
    instrument or selected adjoint.
kill_condition: A failed exact readout/dynamics map stops that transfer; absence of
  a physical detector or causal update is UNDETERMINED, not evidence that no such
  object exists.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Scientific count/evidence only; no scientific cell, SOURCE
  or ledger change.
---

# Fixed D1 visibility test

program_target: LB-CLASS
tier: T2
expected_delta: Full owned coefficient readout visibility, with explicit quantifiers.
actual_delta: ESTABLISHED full completed-free coefficient observability from M or Oall plus one time derivative at k=±1. Principal-only growing data have residual blind spaces; no physical interface readout identified in the named inventory.

GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY. Kalman detectability and independent-record reconciliation are comparators, not source observer laws. [Routing](../../lab/methods/source-native-comparator-routing.md).

```gu-typed-objects
result: growing-coefficient visibility and record typing
carrier: E1920, O8=C1024, shared M=C1536, q±/O/Oall records LAYER=ambient BRIDGE=owned-coefficient-readouts CHIRALITY=S-FULL-DIRAC
pairing: no physical positive energy; exact rank and inherited spectral controls ON=coefficient_carrier
real_structure: complex K95 coefficients; principal quadrature doubling explicitly complex
grading: algebraic unstable invariant clusters, not physical particle/gauge grades
action_owner: repository-construction -- completed fermion operator with separately typed insertion controls
target: linear coefficient readouts (vector-space homomorphisms, not autonomous dynamics intertwiners) MAP-TYPE=homomorphism
```

## Preflight and declared diagnostic

Counter260, no dueLC; OA2 newattempt2, max4waves. OA1 closed separately as directed, no packetreset. F:E1920→S128; O=(F,FN4,FN5); q±=(F,FN4±FN5); Oall=(F,FN4,...,FN13); M=(Oall,nu); J=J_M:S1536→E1920 is a lift, **not a readout**. JM is a coefficient projection with the same information as M. O8 is the exact computational eight-spinor record, not O or M. Distinguish all names before comparing.

For fixed readout R and generator A, unobservable data satisfy R A^j v=0 for every j. Strict continuous-time Kalman detectability requires strictly negative real parts on that unobservable invariant space. The narrower question here first asks whether growing modes (positive real part) are visible; full observability implies strict detectability. Immediate nonzero Rv is weaker than full detectability; bounded output is not identical to zero output. At moving R(t)=R U(t)^−1, the record is Rv0 and time samples add no information beyond that initial map. No blanket inference of all-mode detectability from one nonzero witness.

Targets: (1) inherited free O8 growing cluster at k=±1; (2) principal normal13 exp(t/2) growing quadrature space, separate from the completed operator; (3) finite-rate ~.735 clusters, which overlap(1) at zero insertion. Insertion regimes are labeled: frozen C4(T45) is off shell; actual leading/quadratic John coefficient tasks are not silently substituted for a stationary on-shell background. All-owned-readout means the named fixed maps, their owned co-transport laws and already declared task responses, not an unknown physical observer family.

Exact rank calculations may use a reduction of rational Clifford matrices to a finite field: a nonzero minor gives a characteristic-zero **lower** rank bound; a modular zero is never an upper bound. Upper bounds need exact factorization or kernel witnesses. Free visibility and controlled-task recovery are separate. Reuse interval clusters only with hash custody, no fresh spectral claim.

## Exact free-generator result

Let A=L−ikN1, k=±1, on the full complex E1920. All lower operators are retained. Let H(z1,z2,z3) have zeta_j=zj for j=1,2,3, zeta0=−gamma0 sum(gammaj zj), and all normal slots and nu zero. Let Wv have nu=v, zeta0=(5/3)gamma0 v and zeta_a=−gamma_a v/12. The exact probe proves:

- M J=I, I−JM=H ex, ex H=I384; hence ker M=im H exactly.
- Oall Jall=I, I−Jall Oall=[H,W] ex4, ex4[H,W]=I512.
- rank(M A H)=384 and rank(Oall A[H,W])=512 for both k signs.

The last ranks are full-column ranks, certified by nonzero minors modulo97 of exact algebraic matrices, with i=22, sqrt2=14, sqrt3=10, sqrt6=43=14·10. Denominators are invertible in that field. These are characteristic-zero lower bounds reaching their column upper bounds. Consequently **rank[M;MA]=rank[Oall;Oall A]=1920**. Fixed M or Oall and its first time derivative determine every initial coefficient, so every free unstable mode is observable there. This is finite frozen-frequency coefficient observability, not an infinite-dimensional observability estimate, robustness bound, physical detector or common coupled CW theorem.

F A=D F with D=−ik gamma0 gamma1 and D²=−I. Thus the certified growing/decaying clusters from [threshold-memory](dirac-threshold-memory-2026-11-29.md) are F-invisible at zero insertion, while the larger records see them. The old exact O8 closure and interval clusters are reused with hash custody. O8 free growth and the finite-rate Re≈.73493 cluster are overlapping descriptions, not two independent discoveries.

## Principal-only control: some blind directions remain

Here N=N13, N²=−I/4 and G=[[0,N],[-N,0]] on **complex Fourier quadratures** E⊕E. Its +1/2 eigenspace is {(a,−2Na)} and has complex dimension1920. These are the growing histories previously admitted by literal OA. For a readout R on both quadratures, its rank there equals rank[R;RN]. This is not the completed lower operator.

| Fixed map | Proven rank on growing quadrature space | Visibility | Blind growing dimension |
|---|---:|---|---:|
| F |256 exact|Visible to some; not detectable for all|1664|
| q+ |at least384, at most512|Visible to some; full classification not computed|at least1408|
| q− |at least384, at most512|Visible to some; full classification not computed|at least1408|
| O |at least512, at most768|Visible to some; not all|at least1152|
| Oall |1408 exact|Visible to some; not all|512|
| M, or JM |1664 exact|Visible to some; not all|256|

Upper witnesses: Oall N[H,W]=0 exactly. M N H has only the nu output row and exact rank128. Therefore time samples cannot remove these blind subspaces for G: every state in this growing eigenspace has the same rate. A modular zero alone was not used as an upper bound.

## Visibility across regimes and moving views

| Readout | Free completed O8 / .735 clusters, k=±1 | Frozen off-shell C4 insertion | Principal-only growing control |
|---|---|---|---|
| F |Invisible throughout time|Tested clusters visible for 0<abs(epsilon)≤1e−9; whole O8 observable at .01 and1, inherited|Partial, rank256|
| q+, q− individually|UNDETERMINED individually on certified zero-coupling clusters|Each contains F, so inherits its scoped observability|Partial as above|
| q± jointly / O |Visible to some on each tested cluster; full cluster detectability not asserted|Contains F|Partial as above|
| Oall |All full-E modes observable by first jet|Contains F; full inserted E1920 classification UNDETERMINED|Partial, rank1408|
| M / JM |All full-E modes observable by first jet|Contains F; full inserted E1920 classification UNDETERMINED|Partial, rank1664|
| J alone |Not a readout: injection from record to E|Same typing|Same typing|
| Co-moving R(t)=R U(t)^−1 |Record is Rv0, constant; no extra information from time samples|Same identity when U is the specified propagator|Same initial partial ranks; growth canceled in output|
| Other positive moving-view constructions |Transfer to these generators UNDETERMINED|No silent transplant|UNDETERMINED|

The O visibility assertion uses the already owned exact F V=−FN5/2 and the certified nonzero receiver FV X0. That receiver bound is not a rank4 certificate for FV X0. Since FN5 is in O and reconstructible from both q signs, a nonzero receiver implies nonzero joint record on the cluster. Individual q signs are not inferred. Co-moving M does not inherit the fixed-M first-jet recovery theorem: its kernel may hide combinations even though every single free unstable eigenmode has nonzero initial M. Bounded moving output is not invisibility or a Lyapunov bound on the state.

[Actual John response tasks](john-view-transfer-2026-11-30.md), owner ffb3262e, give a separate conclusion: the combined bank consisting of M and three named quadratic responses is injective on E1920. Thus no nonzero principal growing vector is invisible to that entire bank when these tasks are available. This is recovery across supplied controlled tasks, **not** a new Kalman theorem for a single on-shell evolving John history. Off-shell C4 and actual John tasks are kept distinct.

## A: interface classification (definition audit)

| Owned object | Type | Definition-based reason |
|---|---|---|
| F |Interior-coefficient task map|Algebraic horizontal Clifford contraction and scalar coefficient; no spatial boundary trace|
| q± |Interior-coefficient partial maps|F and linear combinations FN4±FN5 at the same carrier point|
| O |Interior-coefficient joint record|Stacks F,FN4,FN5; shared F equality is algebraic overlap, not causal-region overlap|
| Oall |Interior-coefficient collective record|Stacks all normal contractions; no boundary integration/domain restriction|
| M |Interior-coefficient augmented record|Oall plus nu; “shared” names information retained, not physical interface localization|
| J / JM |Lift / coefficient projection|Right inverse and projection, not a boundary charge or detector|
| Co-moving maps |Transported coefficient maps|Uses full propagator; supplies neither independent local write nor boundary trace|
| John response bank |Coefficient interaction tasks|Native coefficient response maps, no regional interface instrument|

**ESTABLISHED inventory finding:** none of these named D1 maps is defined as a causal-region interface or boundary-charge readout. The positive-existence inventory forecast is RULED OUT in this inventory only. The owned bosonic boundary potential and connection surface charge component are separate objects; no map from these growing fermion coefficients to a full conserved boundary charge is owned. Visibility of **every tested sector to genuine interface/boundary readouts is UNDETERMINED**, not invisible. H-INTERFACE remains UNDETERMINED and its visibility kill is not triggered. Algebraic shared-record compatibility is not reclassified as a spatial interface observable.

## Postflight

D1 = **ESTABLISHED visible to some owned coefficient readout**. Full-free M/Oall detectability is stronger and proved at stated frequencies; principal-only blind spaces remain. No sector is classified as gauge or as a physical failure. Wave3 follows the visible/Lyapunov branch. OA2 causal updates remain the next type gate. K95-specific matrices; rank argument itself is signature-independent linear algebra.

Verification: exact kernel/complement and symbol checks plus prime-field rank certificates; inherited interval spectral claims are reused, not rerun. [Probe](../../tests/program-focus/oa2_detectability_probe.py), [certificate](../../lab/process/oa2-detectability-certificates.json), [specialist review](../../lab/process/hostile-reviews/oa2-detectability-2026-12-04.md). No Lean claim or new SOURCE/physical no-go. Forecast attempt2: D1 E score .38; interface inventory R score .62. No posterior about physical GU. Counter260→261; LB150→151. Choice-budget delta0.

Reproduce with Python3 and NumPy, SymPy, SciPy, mpmath: `OPENBLAS_NUM_THREADS=1 python3 tests/program-focus/oa2_detectability_probe.py --verify`. Single serialized job.
