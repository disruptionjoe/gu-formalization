---
title: Nonnegative leading D2 residual on the full split-preserving metric class
status: exploration
doc_type: structural-result
created: '2026-12-17'
basis_revision: 3c775c528ad29582e619fa46ec5d081e3c7fed64
program_target: LB-CLASS
tier: T1
expected_delta: Decide full-A coefficient sign by stationary-feasibility closure.
actual_delta: ESTABLISHED ell-star>=0 on every metric in the declared split-preserving class A.
class_covered: Same leading reconstructed D2 coefficient at eta; real symmetric y with y00<0 and positive-definite spatial block; no regulator selected.
premises:
- explorations/conditional-build/d2-regulator-class-2026-12-16.md
- explorations/conditional-build/d2-copositivity-2026-12-16.md
- explorations/conditional-build/d2-face-sign-2026-12-17.md
source_bridge:
  status: conditional
  reason: Leading D2 coefficient only, not finite-coupling energy, a positive quantum state, or SOURCE.
kill_condition: An exact negative metric in A would refute universal nonnegativity; no such witness is asserted.
missing_object: Physical regulator, coupled domain and finite-coupling interpretation remain separate.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# The full split-preserving coefficient sign closes

**ESTABLISHED:** for every real symmetric metric y with y00<0 and a positive-definite spatial block, the owned leading reconstructed D2 residual satisfies ell-star(F(y))>=0. Nonnegative does not mean strictly positive; inherited zero families remain. This resolves the full-A sign question left UNDETERMINED by the preceding exact reductions.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 unused control. No SOURCE, grade, matrix-cell/intersection status, ledger verdict, cap, priority or physical choice changes.

program_target: LB-CLASS; tier: T1; expected_delta: universal coefficient sign; actual_delta: ESTABLISHED. observer_readout_premise: not applicable to this coefficient calculation.

```gu-typed-objects
result: nonnegative leading D2 residual on split-preserving metrics
carrier: real metric-fibre coefficient polynomial LAYER=ambient CHIRALITY=N/A
pairing: inherited real leading curvature-coefficient functional ON=coefficient-space
real_structure: real symmetric Lorentzian fibre metrics
grading: not used
action_owner: repository-construction -- existing D2 leading coefficient
target: universal coefficient inequality MAP-TYPE=not-a-map
```

The token `LAYER=ambient` locates this coefficient test on the metric fibre, not the observed four-dimensional system; it does not promote D2 to the source theory. No spinor pairing is changed.

## Selection, reuse and criteria

Ordinary B400 follows LC399. No unfinished Tier1 item was identified and LC is not due. Packet and class-cell hosting prerequisites are unchanged. The preceding comparison selected the ready [stationary-feasibility problem](d2-face-sign-2026-12-17.md); the LC resolvent result concerns another construction and changes none of its inputs. The new proof route is connectedness plus the already classified equality locus. The incumbent LB-CLASS task therefore remains selected. This result constrains the common-domain/regulator obligation; it does not supply the hosting bridge needed to move a matrix cell.

[Preregistration](../../lab/process/d2-sign-closure-preregistration-2026-12-17.json) was published at bc1e1aa66; its forecast index was completed at `9c404b375`, both before computation. An indexing-script variable error caused the two commits; the registered probabilities never changed. E/R/U=.80/.02/.18 are proof-informed: the connectedness argument had been identified but not verified. One exact proof wave, no parameter census, new action or regulator.

## 1. Precisely what is inherited

The [split-sign owner](d2-split-sign-2026-12-16.md) covers every y in A by a spatial rotation, retaining all shifts:

    y=[[-a,v1,v2,v3],[v1,b,0,0],[v2,0,c,0],[v3,0,0,d]], a,b,c,d>0,
    s=(V,W,Z)=(v1²,v2²,v3²),
    ell(y)=(2/5) P(s)/Delta², Delta=abcd+cdV+bdW+bcZ>0.

The [copositivity owner](d2-copositivity-2026-12-16.md) proves orthant coercivity of P and reduces full-A nonnegativity to one two-shift face Z=0 over **all** positive a,b,c,d. It handles repeated spatial eigenvalues, singular face Hessians and boundary minima using [aligned-shift positivity](d2-regulator-class-2026-12-16.md), Theorem4.

On this face write P=C+l^T s+s^T Hs, with s=(V,W), and

    D=det H, t=-adj(H)l=(t1,t2),
    N=det [[C,l^T/2],[l/2,H]].

H has strictly positive diagonal entries. When D>0 its unrestricted stationary point is t/(2D), with value N/D. The [face-sign owner](d2-face-sign-2026-12-17.md) proves N<=0 wherever D>0, and proves that equality requires {b,c}={a,d}. It also proves that every point satisfying D>0,t1>0,t2>0 would have N<0. Thus full-A nonnegativity is equivalent to absence of those feasible stationary points. These are explicit proof dependencies; the present calculation does not independently reconstruct the native tensor-to-polynomial map.

## 2. The D-positive parameter region has two convex components

Put r_minus=15-8sqrt(3), r_plus=15+8sqrt(3). Exact factorization gives

    D=-(b-c)² * (a+b+c-r_minus*d)*(a+b+c-r_plus*d)/4.

Consequently, for positive a,b,c,d, D>0 is precisely

    r_minus*d < a+b+c < r_plus*d,    b!=c.

Separate U_plus by b>c and U_minus by b<c. Each is a nonempty intersection of strict linear half-spaces, hence convex and connected. The irrational constants are fixed real numbers; this is not an approximate root bound. The two sets cover D>0. No spatial ordering relative to d is imposed.

## 3. No nonnegative stationary boundary is possible

Suppose p lies in either component, t1,t2>=0, and at least one t coordinate is zero. Its stationary point t/(2D) is on a nonnegative coordinate axis (possibly the origin). The inherited aligned-shift theorem gives P(t/(2D))>=0, hence N>=0. But the face-sign theorem gives N<=0. Therefore N=0, and {b,c}={a,d}.

The exact equality-family identities sharpen the previous zero-coordinate observation:

    a=b, c=d:   t2=0, t1=-2(b-d)² D;
    a=c, b=d:   t1=0, t2=-2(c-d)² D.

D>0 forces the squared difference in the applicable formula to be nonzero. Thus the other coordinate is strictly negative, contradicting t>=0. This also rules out t1=t2=0. The nonnegative stationary boundary is empty.

## 4. Connectedness excludes every strictly feasible stationary point

In either component U define

    S={p in U:t1(p)>0 and t2(p)>0}.

S is open in U by continuity. It is also relatively closed: any convergent sequence in S with limit in U has t1,t2>=0; section3 rules out a zero coordinate, so its limit is again in S. This argument is only for limits inside U; it does not assume anything at D=0, infinity or a zero parameter.

A connected U therefore has S empty or S=U. The exact controls distinguish them:

| (a,b,c,d) | D | t1 | t2 |
|---|---:|---:|---:|
| (11,10,1,1) in U_plus | 11583/4 | -665820 | 47628 |
| (11,1,10,1) in U_minus | 11583/4 | 47628 | -665820 |

Neither control is in S. Hence S is empty in both components. **There is no positive parameter tuple with D>0,t1>0,t2>0.** The predecessor's equivalence now gives P>=0 throughout the squared-shift orthant, and the positive denominator gives ell-star(F(y))>=0 on all A. QED.

The controls are not samples offered as evidence for a universal inequality. They select the empty alternative in a proved open-and-closed dichotomy. Removing the boundary lemma would invalidate that use of the controls.

## 5. Acceptance and consequences

[Probe](../../tests/program-focus/d2_sign_closure_probe.py), [certificate](../../lab/process/d2-sign-closure-certificates.json):21 exact checks, including strip factorization, both equality-family identities, spatial swaps, exact component controls, stationary equations/value and two planted errors. Replay `python3 tests/program-focus/d2_sign_closure_probe.py --verify` with SymPy. [Lean](../../Lean/GUFormalization/D2SignClosure.lean) checks seven arithmetic facts only; it does not formalize connectedness, the inherited inequality or the full D2 theorem. [T1 review](../../lab/process/hostile-reviews/2026-12-17-d2-sign-closure-review.md) records two specialist and one hostile assessment.

Native process gates pass. The broad typed-carrier audit retains the same81 pre-existing defects as the basis; this artifact introduces none, so this is not a claim of whole-repository audit success.

Primary E, Brier .0728. B400->401, LB-CLASS255->256; bets unchanged. Previous UNDETERMINED forecasts remain scored as originally completed; this new theorem supersedes their open sign obligation without rewriting their history.

**What closes:** the leading coefficient's pointwise nonnegativity on the specific split-preserving A. **What does not:** positivity of the complete D2 action, physical energy or a state; finite-coupling control; an integrable regulator; the coupled domain; any SOURCE claim. A is observer-relative, not boost-stable. The inherited negative examples outside A and zero families inside it remain valid. No strict positivity or new zero-set classification is claimed.

Shared-object linkage: this coefficient-sign obligation is now ESTABLISHED; its transfer to an adopted regulator, physical pairing/current or a matrix hosting result remains UNDETERMINED. No physical datum is adopted and no native packet reopens automatically.

**Next useful question:** characterize the zero set of ell-star on A and compare it with the zero set of the full coefficient F. For nonnegative measures on A with integrable residual, zero residual integral requires concentration on {ell-star composed with F=0}. This alone does not imply cancellation of the full coefficient F; comparing the two zero sets tests that separate question. It needs its own selection and preregistration; no regulator is selected here.

**Plain English.** The sign question is settled in the declared class: the leading D2 residual cannot be negative while the metric preserves the chosen time/space split. The proof combines exact algebra with connectedness, rather than a larger search. This is a real coefficient theorem, but the physical state and domain questions remain open.
