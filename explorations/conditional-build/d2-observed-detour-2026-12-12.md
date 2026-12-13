---
title: Literal observed D2 connection obstructs Yang-Mills detour closure on its stationary germ
status: exploration
doc_type: structural-result
created: '2026-12-12'
program_target: LB-CLASS literal observed D2 detour compatibility
tier: T1
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
expected_delta: Test a known detour-complex requirement against one existing action-owned connection without importing a twistor identification.
actual_delta: RULED OUT generic detour closure for the literal induced D2 connection on its punctured small-h own-wedge stationary germ; nonzero cubic current certified. Full twistor adapter remains UNDETERMINED.
class_covered: GU* K95 D2, constant observed Lorentz metric, epsilon=1, zero matter, translation-invariant native own-wedge analytic stationary germ; literal pullback of AF on S128.
premises:
- lab/process/d2-observed-detour-preregistration-2026-12-12.json
- explorations/conditional-build/d2-common-functional-2026-12-08.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: D2 is the declared reconstructed functional, not a source-selected theory; the generic detour diagnostic is not an identified GU physical operator.
target_claim: NONE-NOT-A-KILL
kill_condition: A nonzero observed Yang-Mills composition current excludes the generic detour made from this literal connection only.
---

# Result

program_target: LB-CLASS literal observed D2 detour compatibility

tier: T1

expected_delta: Test generic detour closure using the existing observed D2 connection.

actual_delta: RULED OUT literal detour closure on the punctured own-wedge germ; full twistor adapter UNDETERMINED.

**RULED OUT — literal-connection route, declared germ only.** On the existing D2 zero-matter own-wedge stationary germ, the observed connection has

\[
(\delta_DF_D)_\nu=-\frac{27783}{16}h^3\gamma_\nu+O(h^4),\qquad h=1/\kappa.
\]

It therefore does not give the generic Yang–Mills detour complex for any sufficiently small nonzero real h. This is a failure of one precisely specified identification, not a failure of twistor theory, D2 stationarity, every possible twistor bridge, or GU.

**UNDETERMINED:** a bundle/jet adapter from the full D2 fermion operator and independent-bar variables to an observed twistor/normal complex, with compatible connection, pairing and domain. This test supplies a constraint on that adapter: it cannot use that unchanged connection to close the generic GSS detour on the full pulled-back spinor bundle.

**GU-COMPARATOR-ROUTING.** Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`; [routing method](../../lab/methods/source-native-comparator-routing.md). The literature complex is a comparison target, not imported GU physics. K95 is held; the historical K77 owner supplies the general detour theorem reference only, with no port of its ambient Clifford or embedding data.

```gu-typed-objects
result: nonzero cubic detour-composition current for the literal observed D2 connection
carrier: V=sigma_g0* S128 over local observed Lorentz X4, inherited from held K95 LAYER=observed BRIDGE=literal-connection-pullback CHIRALITY=S-FULL-DIRAC
pairing: natural V-dual evaluation and observed Lorentz form; formal dual, not positive physical adjoint ON=compactly-supported-local-sections
real_structure: real h and existing primary-minus-compatible D2 connection; no new reality condition
grading: Clifford degree and h Taylor order distinct; S128 is not the rank4 spin-tractor bundle
action_owner: repository-construction -- existing D2 S_w+S_F with independent bars; zero-matter own-wedge stationary germ, not W2 or source-print
target: M_D d_D on test sections, measured by multiplication with J=delta_D F_D MAP-TYPE=homomorphism
```

## 1. Backward requirement, forward object, preregistration

Backward from a known complex: **LITERATURE**, Gover–Somberg–Souček, *Yang–Mills detour complexes and conformal geometry*, [Lemma 3.1 and Theorem 3.2](https://arxiv.org/html/math/0606401v2#S3.SS1), v2 (2008-03-25). For a bundle connection D on a pseudo-Riemannian manifold, define M_D=delta_D d_D−F_D acting by contraction. Then M_D d_D=epsilon(delta_D F_D); the detour is a complex exactly when delta_D F_D=0. Formal self-adjointness additionally needs a compatible bundle form; ellipticity is asserted only in Riemannian signature. We use only the local composition condition, with the formal dual and the observed Lorentz metric. No positive physical current follows.

Forward from an existing object: [D2 §1, §5](d2-common-functional-2026-12-08.md), the connection AF=spin(nabla_split)+varpi and its zero-matter own-wedge germ. This is an End(S128)-valued connection; it need not be the normal spin-tractor connection. The [old detour owner §2–§4](selected-k77-local-twistor-bach-detour-composition-gate-2026-08-14.md) already separates the first-order GU operator from the third-order twistor detour. That mismatch is reused, not retested.

[Criteria and forecast](../../lab/process/d2-observed-detour-preregistration-2026-12-12.json) were published at `5c130883c` before computing the current. E/R/U=.05/.80/.15: an informed algebraic expectation, not a blind forecast. ESTABLISHED required all-order closure; a vanishing leading term alone would have been UNDETERMINED. One attempt, scored RULED OUT with Brier score0.065. Stop on a nonzero coefficient, no repair or higher-order search. No new action, state, density, norm or boundary realization, and no D/E/exterior wave reopening.

## 2. Authenticate the pulled-back connection

Fix a constant downstairs Lorentz metric g0, its constant section sigma_g0 and epsilon=1. The native metric in the corresponding coordinates is

\[
G=y_{\mu\nu}dx^\mu dx^\nu+K_y(dy,dy).
\]

The horizontal and vertical blocks are orthogonal, all coefficients are x-independent, and horizontal–vertical mixed coefficients vanish. In an x-independent adapted orthonormal frame, Koszul gives

- the horizontal–horizontal derivative of the ambient Levi–Civita connection purely vertical;
- the horizontal–vertical derivative purely horizontal.

For example, the horizontal component of nabla_X Y with X,Y horizontal vanishes because all horizontal derivatives of the horizontal metric vanish. For horizontal X and vertical U,V, the vertical component of nabla_X U vanishes because X K_y(U,V)=0 and the relevant brackets have no horizontal dependence. The nonzero mixed terms are the owned second fundamental form and shape operator; the ambient Levi–Civita connection is **not** zero.

D2 defines nabla_split=P_H nabla_LC P_H+P_N nabla_LC P_N. The diagonal projection removes precisely those mixed terms along horizontal X. Thus, in this local frame,

\[
\sigma^*\operatorname{spin}(\nabla_{\rm split})=0,
\qquad D=d+A(h),\quad A(h)=\sigma^*T_w(h).
\]

This does not replace AF by AB=A0+T. The geometric offset spin(B_split) matters: it cancels the ambient mixed connection before pullback. The argument uses [source-chimeric trace §3, §6](source-chimeric-trace-compatibility-2026-11-13.md) and the native geometry in [homogeneous vacuum §A](source-action-homogeneous-analytic-vacuum-2026-11-25.md); it imports no W2 branch coefficient beyond the independently authenticated shared leading Einstein source.

The **own-wedge** branch exists by the analytic argument in [wedge dynamics §2–§3](wedge-shiab-dynamics-2026-11-27.md). Translation invariance makes A(h) constant in x at every h. D2 §5 inherits this local zero-matter stationary branch under the fixed-product-regulator/compact-interior-variation premises. This is not an exterior completion or a nonzero-matter backreaction solution.

## 3. Exact obstruction

Use eta=diag(−1,1,1,1), gamma_mu gamma_nu+gamma_nu gamma_mu=2 eta_mu,nu I. The owned leading displacement is

\[
A_\mu(h)=a h\gamma_\mu+O(h^2),\qquad a=21/4.
\]

Since partial_x A=0, curvature and formal divergence are exactly

\[
F_{\mu\nu}=[A_\mu,A_\nu],\qquad
J_\nu=(\delta_DF)_\nu=-\sum_{\mu=0}^3\eta_{\mu\mu}
 [A_\mu,[A_\mu,A_\nu]].
\]

For mu=nu the double commutator vanishes. For mu different from nu it is

\[
[\gamma_\mu,[\gamma_\mu,\gamma_\nu]]=4\eta_{\mu\mu}\gamma_\nu.
\]

Index raising contributes a second eta_mu,mu, so each of the three other directions contributes the **same** sign. Consequently

\[
J_\nu(h)=-12a^3h^3\gamma_\nu+O(h^4)
=-\frac{27783}{16}h^3\gamma_\nu+O(h^4).
\]

The nonzero result is not a numerical instability, rank estimate or normalization fit. Changing an overall codifferential convention changes its sign but not its nonvanishing. The first coefficient is invertible since gamma_nu²=eta_nu,nu I. Analyticity and cubic dependence on A imply h^−3 J_nu extends continuously to that invertible matrix at zero. Hence J_nu stays nonzero (indeed invertible) on some punctured neighborhood. No numerical neighborhood is claimed; in particular **nothing here establishes the result at kappa=12**.

This is already a local operator obstruction: choose a compactly supported section whose value at an interior point is a nonzero v. The invertible current component gives J_nu v nonzero there, hence M_D d_D is not the zero operator. No completed exterior or global evolution domain is needed to witness this local failure.

The leading F is order h² while the composition obstruction starts at h³. Agreement through lower orders would therefore have missed this test. Higher coefficients of the existing germ cannot cancel its leading nonzero term. At h=0 the flat connection is a valid zero-current control, not the conclusion for nonzero h.

## 4. What this changes, and what it does not

| Question | Outcome and scope |
|---|---|
| Does the literal D2 connection yield the generic observed detour? | **RULED OUT** on the punctured small-h own-wedge germ by the cubic coefficient. |
| Is D2 stationarity itself contradicted? | No. D2 is not the pure observed Yang–Mills action; its stationarity does not assert J=0. |
| Does flat observed geometry suffice? | **RULED OUT** as a sufficient condition for this coupled bundle detour. Flat base curvature does not remove the displacement's noncommuting bundle curvature. |
| Is a different prolonged or curvature-corrected twistor connection possible? | **UNDETERMINED**; the specified full bundle/jet adapter is not supplied. No replacement is chosen here. |
| Does this decide a positive state, physical energy/current, or a global domain? | **UNDETERMINED**; the diagnostic is not any of these objects. |
| Is this the W2 59-family or either certified kappa12 root? | No. Those are different constructions; no branch transfer is asserted. |

The backward/forward method has produced a concrete restriction: any proposed adapter through this generic detour that retains this full observed bundle and connection must address the nonzero composition current. Merely renaming it a twistor connection or changing frame cannot do so, since curvature divergence transforms by conjugation. A quotient, prolongation or changed connection would need its own explicit bridge and authority; this result licenses none.

**Most informative next test within this comparison:** first authenticate a proposed bundle/jet map from the existing D2 variables to the prolonged twistor variables, then test its intertwining identity. Without that map, another current calculation on a differently chosen connection would test a new choice. The ordinary atlas U01 primitive metric/connection-block work and existing research selection continue unchanged; this note adds no priority.

Observer/readout premise: fixed constant section; all local compactly supported V-valued test sections retained, no quotient or positive view selected, no autonomous evolution assumed. J is an operator-composition diagnostic, not a detector. Linkage: D2 split connection and own-wedge germ constrain this detour route only; requirements (i)–(iii), LT-SM8 and SOURCE remain UNDETERMINED under their existing owners. No matrix cell or intersection changes. This supplies a new route discriminator, not a common realization or class-C coverage theorem.

## 5. Reproduction, provenance and acceptance

Run `python3 tests/program-focus/d2_observed_detour_probe.py --verify`. The [certificate](../../lab/process/d2-observed-detour-certificates.json) records 290 exact rational checks, dependency hashes, Clifford relations, two multiplication implementations, all four currents, invertibility, zero/commuting controls and four mutation detections. It does not prove the geometric pullback or analytic-germ premise; those are the written proof above, checked independently. [Limited Lean checks](../../Lean/GUFormalization/D2ObservedDetour.lean) cover the stated algebraic fragment only. [Review record](../../lab/process/hostile-reviews/2026-12-12-d2-observed-detour-review.md) records two specialists and a hostile reviewer; acceptance requires those checks. Internal review is not external-expert certification.

Pinned owners (last change at registration; certificate also pins bytes):

| Owner | Commit |
|---|---|
| D2 common functional | `845e780f0d64da2368bbdc4f7afdb904af24a6e7` |
| Own-wedge dynamics | `74b90248a96a0a46ff3445aa4e20fb90557bba19` |
| Split/trace geometry | `52a41f1099e39e2a8e0862ef43fd02e99febf108` |
| Homogeneous geometry and analytic method | `3d4e2df2add89661d7c063f30862b2602ac8532d` |
| General detour reference and earlier direct mismatch | `d80f505c4ea1ff11877dfc3e1d645b1758b16fa3` |

**Plain-English closeout.** Working backward from the known detour identity gave a sharp demand, and the existing D2 connection failed it by an exact cubic term. This rules out the simplest literal identification on one local stationary branch. It does not rule out a more elaborate twistor bridge or solve positivity. The missing step is now explicit: a map of the actual bundles and operators that changes or accounts for this obstruction, rather than a shared geometric name.
