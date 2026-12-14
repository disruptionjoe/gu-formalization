---
title: Two native coefficient views admit positive quotient metrics but do not select one
status: exploration
doc_type: structural-result
created: '2026-12-14'
program_target: BET-POSITIVE-MERGE
tier: T2
classification: CONVENTIONAL_COMPARATOR
target_claim: NONE-NOT-A-KILL
expected_delta: Authenticate the native quotient adapter and classify identical pullbacks versus induced minimum norms, including switch invariance.
actual_delta: ESTABLISHED complete auxiliary quotient-metric family, common-pullback rank bound and remaining switch-invariant ambiguity; physical merge UNDETERMINED.
class_covered: SPECULATIVE auxiliary positive forms on the owned complex joint-view quotient; no native physical pairing or dynamics adopted.
premises:
- explorations/conditional-build/joint-view-cover-2026-11-29.md
- explorations/conditional-build/lc-positive-merge-2026-12-13.md
- explorations/conditional-build/boundary-steelmen-2026-12-14.md
source_bridge:
  status: conditional
  reason: Native coefficient maps are authenticated; auxiliary unit forms and minimum-cost interpretation are not a physical state, current or selected observer law.
kill_condition: Fixed exact counterexample defeats the proposed classification; original bet criteria unchanged; no GU or SOURCE kill.
missing_object: Same-construction action-derived physical form/current and admitted domain compatible with the coefficient views.
canon_verdict_change: none
---

# Positive views: same value, minimum cost, and added costs are different operations

program_target: BET-POSITIVE-MERGE

tier: T2

expected_delta: Derive the exact native quotient adapter and classify the full positive family.

actual_delta: ESTABLISHED coefficient classification and nonselection; native physical merge UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `CONVENTIONAL_COMPARATOR`; [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md). **SPECULATIVE** interpretation of auxiliary forms on owned GU* coefficient maps. No SOURCE claim, adopted physical norm, state, boundary law, action variant or datum. Held K95; K77 remains an existing control only.

Basis `e9628d3abfae17a38e43aa27eced401e03c8e7f3`. [Preregistration](../../lab/process/lc-quotient-merge-preregistration-2026-12-14.json) published at `21c3511f9` before computation. Counter363 makes LC due. JOINT-WITNESS and POSITIVE-MERGE each had23 runs remaining; this bet wins the tie because the latest owned q±/switch maps supply a concrete new coefficient adapter, while the other bet's derivative-bearing native adapter remains unprovided. No unfinished Tier1 acceptance found. One T2 run, bet1→2/24 and counter363→364. No matrix cell, intersection or scientific ledger absorption; no priority/cap change or refill.

## 1. Operation and native construction first

```gu-typed-objects
result: coefficient quotient-metric classification and switch symmetry
carrier: owned complex E1920, S128 and Q=E/kerO isomorphic to S cubed LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: supplied unit forms on two S-squared views; unknown auxiliary positive G on Q ON=coefficient-quotient-only
real_structure: ordinary complex conjugation in the same joint-view owner; dagger is auxiliary conjugate transpose
grading: none beyond original coefficient slots; no chiral or generation projection
action_owner: repository-construction -- frozen joint-view task maps, not a physical form derived from D2 or W2
target: two surjective coefficient readouts and their minimum-norm quotients MAP-TYPE=quotient
```

The [joint-view owner](joint-view-cover-2026-11-29.md) supplies

\[
O=(F,A,B):E\longrightarrow S^3,\quad OJ=I,\qquad q_\pm=(F,A\pm B).
\]

Thus O is onto, ker O has complex dimension1536, and Q=E/ker O has dimension384. This is a quotient identification; J supplies a representative but is not needed to define Q or the induced readouts. Set coordinates

\[
z=(f,c,d)=(F,A+B,A-B),\quad q_+z=(f,c),\quad q_-z=(f,d).
\]

The change (f,a,b)→(f,a+b,a−b) has determinant−2 per scalar block, hence is invertible. Any (f,c,d) has an ambient lift J(f,(c+d)/2,(c−d)/2). Each view has complex dimension256; their compatible tuples agree precisely on f. The readouts are surjections, **not embedded subspaces** of E.

We supply the ordinary unit Hermitian norm on each view as comparator input. This is not its physical norm. Three possible meanings of “one shared positive form” must be separated:

1. **Identical pullbacks:** the two views report the same quadratic value for every joint state.
2. **Induced quotient norms:** each view's norm is the minimum joint quadratic cost over all compatible unseen coordinates.
3. **Summed pullbacks:** add the two reported costs.

The first and third do not define the second. Neither minimizing over coefficient representatives nor choosing an auxiliary unit norm is adopted as a physical state law.

## 2. Same quadratic value: only the common F survives

Let H± be arbitrary Hermitian forms on the two views. Suppose

\[
q_+^\dagger H_+q_+=q_-^\dagger H_-q_-.
\]

In independent coordinates(f,c,d), write H+ in (f,c) blocks and H− in(f,d) blocks. The c-c block on the right is zero, hence so is that block of H+; its f-c block is also zero. Similarly H− has zero d-d and f-d blocks. Equality leaves one common f-f block H₀:

\[
H_+=\operatorname{diag}(H_0,0),\quad
H_-=\operatorname{diag}(H_0,0),\quad H_{\rm common}=F^\dagger H_0F.
\]

This classification is **ESTABLISHED** without a positivity assumption. Its maximal complex rank is128, achieved for invertible H₀. If positive semidefinite, its noncommon directions are radical; strict positivity on either full256-dimensional view cannot satisfy this equality. This does **not** rule out positive quotient norms. It instead shows that agreeing on the shared f component is weaker than reporting the same value on every compatible tuple.

## 3. Minimum quotient norm: complete positive family

For any finite surjective q and G>0, put C=G⁻¹. For fixed output y, define

\[
x_* = Cq^\dagger(qCq^\dagger)^{-1}y.
\]

Then qx*=y. Any other lift is x*+v with qv=0, and
v†Gx*=v†q†(qCq†)⁻¹y=0. Therefore

\[
\min_{qx=y}x^\dagger Gx
=y^\dagger(qCq^\dagger)^{-1}y,
\]

with unique minimizer. This is a complete-square proof, not an inferred property of an embedded restriction. It needs strict positivity and finite dimension; singular limits below are excluded.

Both prescribed unit quotient norms are obtained exactly when q±Cq±†=I. In coordinates(f,c,d), these conditions fix every block of C except the c-d cross block K:

\[
C(K)=\begin{pmatrix}I&0&0\\0&I&K\\0&K^\dagger&I\end{pmatrix},\quad
G(K)=C(K)^{-1},\qquad I-K^\dagger K>0.
\]

Triangular congruence of the lower two blocks gives diag(I,I−K†K), so the last condition is equivalent to ||K||<1 in the supplied auxiliary unit forms. Conversely every strict contraction K supplies a valid G. **All** positive quotient metrics with these two unit norms are in this family. This reuses the earlier contraction-ball theorem on the **inverse metric**, now authenticated on the actual quotient readouts. It is not another triangle completion calculation.

For K=0, G=I on Q. Pulling it back to E gives a rank384 semidefinite form with radical ker O, not a positive form on all1920 coefficients. For any K, the same radical holds. No physical admission or quotient is thereby selected.

The view-q+ minimizer has coordinates(f,c,K†c); the view-q− minimizer is(f,Kd,d). Thus even the preferred lift associated with minimum cost varies with K. Local costs alone do not select the joint correlations or an ambient filling.

## 4. The sign-switch reduces but does not remove ambiguity

[Boundary steelmen](boundary-steelmen-2026-12-14.md) supplies an involution with O action(f,a,b)→(f,a,−b). On Q it is precisely

\[
P(f,c,d)=(f,d,c).
\]

It preserves G iff it preserves C (invert the equality), hence

\[
P^\dagger G(K)P=G(K)\quad\Longleftrightarrow\quad K=K^\dagger.
\]

Both K=0 and K=I/2 meet this and are distinct. K=iI/2 is a positive-family member but fails switch invariance. The fixed nonnormal2×2 control K=[[0,1/2],[0,0]] also tests the dagger distinction; it is a strict contraction and fails invariance. Real scalar tests alone would miss this distinction.

At K=I, C is singular. It is a boundary of the covariance family, **not** an allowed G=C⁻¹ or a completed physical quotient. No pseudoinverse or extra relation is substituted to rescue it.

### Consequence for the already-owned response

The joint-view target B/2 is (c−d)/4; call it r to avoid confusing it with coordinate d. Its minimum quotient cost under G(K) is

\[
r^\dagger\left[\frac{2I-K-K^\dagger}{16}\right]^{-1}r.
\]

For switch-invariant K=kI this is 8||r||²/(1−k): **8||r||² at k=0 and16||r||² at k=1/2**, while both original view norms remain unit. This is a direct consequence of the preregistered family on an owned target, not a new physical sensitivity measurement. Compatibility and switch symmetry therefore do not calibrate even this auxiliary joint-response cost.

## 5. Adding the view costs double-counts F

The naive sum is

\[
G_{\rm sum}=q_+^\dagger q_+ +q_-^\dagger q_-
=\operatorname{diag}(2I,I,I)
\]

in(f,c,d) coordinates. It is positive on Q, but induces diag(2I,I) on either view under minimum quotient, not the prescribed unit form. The shared f cost is counted twice. The K=0 family member is the sum **minus** the one duplicated f term in this particular orthogonal coordinate setup. This is an algebraic correction here, not a general subtraction recipe for arbitrary overlapping physical states or a preferred norm law.

## 6. Reuse, current obstruction and what is still missing

| Operation/result | Status and exact scope |
|---|---|
| Identical Hermitian pullbacks | ESTABLISHED common-F factorization, rank≤128 complex |
| Both unit minimum quotient norms | ESTABLISHED full positive family G(K), ||K||<1 on Q |
| Invariance under owned coefficient switch | ESTABLISHED iff K Hermitian; family still nonunique |
| Added pullbacks preserve the prescribed minimum quotient norms | Exact control fails: shared-F coefficient doubles; no failure of positivity itself |
| A native physical positive state/current/domain | UNDETERMINED; auxiliary metric and minimum-cost interpretation are not action-selected |

Targeted reuse included [Nov29 joint views](joint-view-cover-2026-11-29.md), [moving-view current](moving-view-current-2026-11-29.md), [native graph current](native-graph-current-2026-12-01.md), [Dec13 finite merge](lc-positive-merge-2026-12-13.md), and Dec14 switch. Native-graph-current already warns that a shared positive form need not give matching native quotient-view norms; its fixed3×3 countercontrol is not rerun. Dec13 already owns the contraction-ball classification for embedded restrictions. **The new extraction is the inverse-metric quotient adapter, its complete family for the owned q± and its switch/response consequences.** No general mathematical novelty claim follows from keyword counts.

Existing current obstructions are not repaired: moving-view-current §4 already proves that a positive current-real finite cover retaining every coordinate of O cannot satisfy its unchanged insertion convention. Its C4-induced operator has real and imaginary spectral sectors, so no common phase makes it skew-adjoint for a positive form. Our family retains all O. If one asks it to supply that same unchanged current-real structure, that owner's obstruction still applies. This is reuse within the declared coefficient/current class, not a new kill, not a test of D2 backreaction, and not a reason to reject different admitted currents or domains.

**Lane-B route:** first authenticate a physical view, induced form, action-derived current and domain on one same-construction structural subfamily; then rederive this quotient relation and check dynamics/interactions. No LC result moves the matrix or scientific ledger. No D/E or exterior cap revives. Original bet kill/winner/reroute rules unchanged. Do not spend another slot varying K or drawing correlation triangles: the full finite family is now classified.

**Next selection:** ordinary B364 under the standing rules. The incumbent native question is a same-action solution/current/admitted-domain bridge; strongest alternative remains eligible class-level coverage/hosting work. The current result removes an algebraic ambiguity about the operation, not those physical prerequisites. BET-JOINT-WITNESS retains23 runs; POSITIVE-MERGE has22; the empty-set rule does not fire.

## Validation and plain-English closeout

[Probe](../../tests/program-focus/lc_quotient_merge_probe.py), [certificate](../../lab/process/lc-quotient-merge-certificates.json), [specialist review](../../lab/process/hostile-reviews/2026-12-14-lc-quotient-merge-review.md):60 exact checks include four fixed false-implication controls. General proofs above, finite complex/scalar and nonnormal blocks below; no rebuilt1920-matrix or full native dynamics certificate. The one verification forecast E/R/U=.85/.05/.10 resolves ESTABLISHED, Brier .035; not GU odds. Initial JSON output rejected a SymPy BooleanFalse; conversion to ordinary bool repaired serialization only, without changing a test or input.

**Plain English:** Two views can share a positive minimum-cost geometry without reading the same quadratic value. On the owned coefficient maps, all such geometries are now explicit. Their shared symmetry still leaves many choices, and those choices assign different costs to a jointly reconstructed response. This closes a finite algebraic question while showing exactly what it does not select: the physical current, admitted domain and rule that would choose a geometry. The most informative next test must supply one of those native structures, rather than another auxiliary norm.
