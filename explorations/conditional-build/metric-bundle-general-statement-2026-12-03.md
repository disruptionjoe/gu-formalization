---
title: General tautological metric-bundle proposition and signature localization
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Prove all-n declared-family generalization with prior-art ceiling.
actual_delta: ESTABLISHED all-n nondegenerate-family bending, density character and
  signature table; negative-square energy obstruction conditional on symbol. Gauge
  interpretation remains UNDETERMINED.
class_covered: n>=2 Lorentzian base, Levi-Civita(g) lift, horizontal y, constant sigma!=0
  and lambda!=1/n; explicit conditional normalized Clifford symbol.
premises:
- explorations/conditional-build/learning-geometry-universality-2026-12-03.md
- explorations/conditional-build/learning-operator-universality-2026-12-03.md
source_bridge:
  status: conditional
  reason: No new SOURCE identification.
kill_condition: Counterexample under stated lift/operator hypotheses refutes the corresponding
  part; other lifts and physical quotient remain separate.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
---

# A general statement for the declared tautological metric-bundle lift

program_target: LB-CLASS
tier: T1
expected_delta: Replace six-sample geometry/sign table by a proved n/sigma/lambda statement, without generalizing the repair or gauge conclusions.
actual_delta: ESTABLISHED bending, principal obstruction and fixed-base dilation character throughout the declared nondegenerate family; exact negative-space localization includes relative lapse/scale. Novelty not claimed.

**GU-COMPARATOR-ROUTING — scope before inference:** INTERNAL_STRUCTURAL_ONLY; [routing](../../lab/methods/source-native-comparator-routing.md). GU* K95 is one member, K77 a relative-sign control; no source signature selection. `observer_readout_premise`: unrestricted local operator data only for F1; no global observer autonomy demanded. `property_layer`: ambient geometry/principal algebra, not a physical quotient/current.

```gu-typed-objects
result: declared metric-bundle family proposition
carrier: Sym2 metric fibre over Lorentzian n-base plus explicitly conditional Clifford-type operator LAYER=ambient BRIDGE=declared-tautological-lift CHIRALITY=N/A
pairing: K_sigma_lambda and tautological horizontal y ON=tangent_bundle
real_structure: real metric tensors; complex represented operator permitted
grading: base/vertical and trace/tracefree, not gauge or particles
action_owner: repository-construction -- geometry statement, no universal action supplied
target: second fundamental form, density character and principal sign MAP-TYPE=intertwiner
```

## Declared class and success criteria

Let n>=2, m=n(n+1)/2, X a smooth Lorentzian manifold with g of signature(n−1,1). Let Y be its bundle of nondegenerate covariant metrics of that signature. Choose the connection on Y induced by Levi–Civita(g). The section s_g(x)=(x,g_x) is parallel/horizontal. At (x,y), make horizontal and vertical tangent spaces orthogonal and set

    G_y(X^H,Y^H)=y(X,Y),
    K_sigma,lambda(h,k)=sigma[tr(y^-1h y^-1k)
                              −lambda tr(y^-1h)tr(y^-1k)],

with constant real sigma!=0 and lambda!=1/n. This is an explicit connection lift, not any unspecified “compatible” lift. The ambient metric is constructed using the chosen g via its connection; it is not one fixed ambient geometry making every possible section simultaneously horizontal. No density weight depending on y is inserted. Mean curvature H means unnormalized tr_g II. All negative-direction labels below use a chosen g-unit timelike base direction; only the inertia is frame-independent.

For F1 additionally assume a nonzero finite represented carrier and invertible base-time A0, with normalized symbols N_a=A0^-1 A_a obeying N_a²=(1/s_a)I in a diagonal adapted ambient frame, for every spatial/vertical derivative a. This is a conditional operator hypothesis; it is not deduced from the metric alone. Zero-order terms may be arbitrary. No universal action, stationary branch or gauge algebra is assumed. Success is an all-n proof under these premises, not numerical extrapolation; degenerate parameters and product-horizontal counterexamples delimit the class.

## Proposition A — forced bending and trace mean curvature: ESTABLISHED

For vertical h at s_g and tangent X,Y, Koszul gives

    2 K(II(X,Y),h)=−h(X,Y).

Proof: choose a g-normal frame at x; connection coefficients vanish there. Horizontal–vertical metric cross terms vanish. The only symmetric vertical source is minus the vertical derivative of the horizontal y(X,Y). The vertical horizontal-bracket curvature term at y=g vanishes because R^g acts trivially on g. Hence the formula, invariantly at every x.

Put S=sym(g(X,.) tensor g(Y,.)), so tr(g^-1 S g^-1 h)=h(X,Y). Inverting the trace rank-one modification gives

    II(X,Y)=−[S+lambda tr(g^-1 S)g/(1−n lambda)]/(2 sigma),
    H=−g/[2 sigma(1−n lambda)],
    K(g,g)=sigma n(1−n lambda).

The trace inverse follows by splitting h=h0+(tr(g^-1h)/n)g. Nondegeneracy makes inversion legitimate. Since the functional h↦h(X,Y) is nonzero for suitable X,Y, II cannot vanish; indeed H is nonzero everywhere. This does not mean an indefinite contraction is positive. Useful checks are

    (II,II)=[m+lambda n/(1−n lambda)]/(4 sigma),
    (H,H)=n/[4 sigma(1−n lambda)].

Thus forced bending holds for curved as well as flat observed g in this lift. It does not require GU's lower completion. **RULED OUT beyond this premise:** replace horizontal y by the fixed base metric g(x) on a flat product chart with flat connection. The parallel same-metric section then has II=0. “Any metric-bundle observer must bend” is false. Variable sigma/lambda, arbitrary alternative lifts and degenerate lambda=1/n are outside the proposition.

## Proposition B — exact localization and positive-local-energy obstruction: ESTABLISHED

In an adapted frame g=diag(−1,I_(n−1)), write h=[[a,b^T],[b,C]]. Frobenius is a²+tr(C²)−2|b|². Decompose the fibre orthogonally as

    T ⊕ S0 ⊕ R D ⊕ R g,
    T={a=0,C=0}, dim=n−1,
    S0={a=0,b=0,tr C=0}, dim=n(n−1)/2−1,
    D=diag(n−1,1,...,1), tr(g^-1D)=0,
    Q=S0⊕RD, dim q=n(n−1)/2.

T has sign −sigma, Q has sign sigma, and g has sign sigma(1−n lambda). The tracefree sectors do not depend on lambda. In particular D is a **relative lapse/spatial-scale** direction, not a purely spatial traceless tensor. All four sums are direct; the nondegenerate trace line supplies the final dimension.

| sigma | lambda | Negative fibre subspace in adapted frame | Fibre inertia (+,−) |
|---|---|---|---|
|positive|less than1/n|T|(q+1,n−1)|
|positive|greater than1/n|T⊕Rg|(q,n)|
|negative|less than1/n|Q⊕Rg|(n−1,q+1)|
|negative|greater than1/n|Q|(n,q)|

At lambda=1/n the trace is radical and the full ambient metric is degenerate, so no normalized trace symbol is supplied by this construction. Add(n−1,1) for ambient inertia. Every nondegenerate member for n>=2 has negative vertical directions: changing lambda or the overall sign relocates, but cannot eliminate, this principal obstruction.

If a positive Hermitian G0 made such a negative-square N self-adjoint, for v!=0,

    ||Nv||²_G0 = <v,N²v>_G0 = (1/s)||v||²_G0 <0,

impossible. Thus no common pointwise positive Friedrichs symmetrizer exists on unrestricted data, nor a zeroth-order positive quadratic local energy/current whose arbitrary-jet conservation requires that principal symmetry. Variable G0 or lower terms cannot cancel the highest-derivative condition. Higher-derivative/nonlocal energy, constrained states, quotients and boundary energy are not excluded. This is standard principal algebra; see the [prior-art table](metric-bundle-prior-art-2026-12-03.md), not a new PDE theorem.

### H-OBS-SETTINGS localization, without a gauge inference

At n4: Frobenius (sigma1,lambda0) gives ambient(10,4), negatives T; K95 (1,1/2) gives(9,5), negatives T+trace; relative-sign control(−1,1/2) gives(7,7), negatives Q. Q has **five** traceless spatial shapes and **one** relative lapse/spatial-scale direction. Pure h00 is a mixture of trace and D. Thus it is incorrect to identify the trace with lapse or all of Q with purely spatial shapes. A choice of time direction is needed to label T,Q; no observer-independent negative subspace is asserted from inertia alone.

Exactly the sigma>0 cases confine the negative fibre block to T plus possibly trace, within this adapted splitting. For sigma<0 the negative block contains Q (plus trace if lambda<1/n). The interpretation that only sigma>0 can admit a gauge-quotient resolution is **UNDETERMINED**. Signature does not decide first-class constraints. [H-OBS-SETTINGS lineage](../../lab/process/physical-state-wave3-disposition-2026-12-03.md) remains subject to native lapse/tilt classification; no vote, rule or parameter is selected.

## Proposition C — fixed-base density character: ESTABLISHED

Congruence h↦A^T h A on Sym² has determinant (det A)^(n+1); prove for diagonal A by multiplying the factors a_i a_j (i<=j), then extend by the determinant character (or singular-value decomposition). K is invariant under simultaneous congruence of y,h,k. Consequently on the fixed-signature fibre

    dV_vertical = C_sigma,lambda |det y|^(-(n+1)/2) dy,
    dnu_fixed-base = sqrt(|det y|) dV_vertical
                  = C_sigma,lambda |det y|^(-n/2) dy.

C is finite positive for each fixed nondegenerate parameter; the absolute density is used. Orthogonal horizontal/vertical splitting gives this determinant regardless of connection coefficients. A fixed-base congruence multiplies dnu by |det A|. For A_t=diag(e^t,1,...,1), pullback dnu=e^t dnu, while vertical volume is invariant. In the full natural lift the base Jacobian is e^-t, compensating the fibre character. The full density’s base Jacobian compensates this character; this does not establish an isometry or gauge symmetry of the fixed-g connection lift.

In the timelike-coordinate chart

    y=[−r², r w^T; r w, S−w w^T], r>0, S>0,
    det y=−r² det S, |Jac|=2 r^n,
    dnu=2 C (det S)^(-n/2) dr dw dS.

Temporal congruence rescales only r. Any invariant measurable set containing an open witness neighborhood contains full r>0 orbits over a transverse open set; Tonelli then gives infinite measure, since integral_0^infinity dr diverges. An individual orbit need not have positive ambient measure. Since r=e^t, the orbit density is e^t dt, not Haar dt: unchanged dnu cannot factor into a quotient-only density times Haar measure. Contracting the generating vector and restricting to slices r=c(w,S) weights the quotient by c; lapse slice1 and determinant slice(det S)^(-1/2) differ accordingly. Finite transverse pieces can still have finite slice measure.

This is not a proof of gauge behavior, impossibility of renormalization or absence of a suitable physical measure. Pure vertical measure, moving reference and changed weight are different choices. Branch compatibility of those changes is not granted by this theorem. Statement holds for all n>=2 and constant nondegenerate sigma,lambda, not only six samples.

## Scope table, verification and novelty ceiling

| Requested part | Result |
|---|---|
|(a) II forced; H along trace|ESTABLISHED in specified tautological Levi–Civita lift; broader lift-independent claim RULED OUT by product control|
|(b) negative-square positive-local-energy exclusion|ESTABLISHED under stated operator relation; physical admitted positivity UNDETERMINED|
|(c) complete dilation / native disintegrated measure|ESTABLISHED for stated density and open witness; physical quotient/charges UNDETERMINED|
|(d) exact negative directions|ESTABLISHED parameter/sign table; gauge interpretation UNDETERMINED|
|F3 all n/lambda repair separator|UNDETERMINED; six owned coefficient cases only, no extrapolation|
|F4 gauge/constraint chain|UNDETERMINED beyond owned formal subblocks|
|F6 record-kernel algebra|Standard all finite linear maps; native128 remains instance-specific|

Written all-n proofs above; [exact probe](../../tests/program-focus/metric_bundle_general_probe.py) checks symbolic lambda Koszul/trace inverses at n2..5, four sign regimes, degeneracy, determinant/Jacobian controls and spatial-vs-relative-lapse decomposition. [Certificate](../../lab/process/metric-bundle-general-certificates.json), [limited Lean](../../Lean/GUFormalization/MetricBundleGeneral.lean), [review](../../lab/process/hostile-reviews/2026-12-03-metric-bundle-general-review.md). Finite tests corroborate, not prove arbitrary n; Lean certifies only named coefficient lemmas. Generic signature/F1/F6 are established prior art. No exact match for the declared-lift II/measure package was located, but novelty remains UNDETERMINED. No all-observer theorem, physical energy, gauge or SOURCE verdict follows.

`linkage`: tautological metric forces both bending and density character but supplies no state/current/boundary selection. One T1 scientific result, counter242->243/LB137->138; next scheduled LC due, no learning-packet wave used. Prior-art and Factory packaging are process-only. No SOURCE, ledger, pillar, priority or choice-budget change. Exact successor: native residual brackets on a differentiable realization, already unfinished; this theorem does not complete them.
