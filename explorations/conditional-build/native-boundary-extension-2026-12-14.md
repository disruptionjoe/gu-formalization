---
status: exploration
doc_type: structural-result
created: 2026-12-14
program_target: LB-CLASS
tier: T2
expected_delta: Type the actual local solution trace image on one action-owned subsystem, beyond abstract gluing.
actual_delta: ESTABLISHED local analytic D2 matter trace-image and normal-jet compatibility extraction; full coupled exterior remains UNDETERMINED.
class_covered: Fixed analytic bosonic backgrounds of the D2 fermion functional, independent columns and density-dual rows, invertible time coefficient, local analytic germs only.
premises:
  - "[D2 declared fermion functional](d2-common-functional-2026-12-08.md), bosonic coefficients fixed and analytic."
  - "[E2 independent density-dual equations](e2-action-adjoint-2026-12-08.md), native time coefficient invertible."
  - "[Analytic Cauchy theorem and noncharacteristic category](native-onshell-current-2026-11-28.md), local analytic germs only."
source_bridge:
  status: conditional
  reason: Declared GU* K95 completion, fixed-background matter subsystem only; no SOURCE equation identification.
kill_condition: A fixed exact control contradicts the claimed trace recurrence or native noncharacteristic input.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# Which boundary data extend to D2 matter solutions?

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md).

## Result and scope

**ESTABLISHED:** on a noncharacteristic face, every analytic full matter value trace has a unique local analytic extension under the declared action-derived equations. This existence theorem is **already owned**, not a new discovery. What is extracted here is the resulting boundary-image classification: normal derivatives are forced, and data prescribed on an additional crossing face must equal the trace of that same extension. Agreement only at the intersection is insufficient. Equal full traces on an internal face do glue local analytic solutions of the same system.

**UNDETERMINED:** the corresponding trace image for the **full coupled D2** equations. The missing object remains a coupled solution/trace domain, including metric and connection equations and the exterior's integrability obligations. This result does not complete it or reopen its cap.

Preflight: `program_target: LB-CLASS`; `tier: T2`; `expected_delta: native local solution-to-trace extraction`; `kill_condition: failed trace recurrence or native noncharacteristic authentication`. Postflight: `actual_delta: ESTABLISHED local analytic subsystem trace classification, coupled transfer UNDETERMINED`. B364->365; one prerequisite contribution, no matrix-cell or ledger change.

Basis `c9281032f9645c9a885175a4cd856bfdd4e1b310`; [criteria and forecast](../../lab/process/native-boundary-extension-preregistration-2026-12-14.json) published at `786c110f6` before calculation. [Exact probe](../../tests/program-focus/native_boundary_extension_probe.py), [certificate](../../lab/process/native-boundary-extension-certificates.json), [review](../../lab/process/hostile-reviews/2026-12-14-native-boundary-extension-review.md).

```gu-typed-objects
result: local analytic solution trace image and normal-jet compatibility
carrier: complex E1920 columns and independent dual rows over a noncharacteristic chart of K95 Y14 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: Re of w barChi D Chi, independent row-column contraction; signed Green current ON=local-analytic-matter-germs
real_structure: real analytic K95 bosonic background, independent complex matter coefficients, no Hermitian bar graph
grading: field blocks and normal Taylor order, not physical chirality/generation count
action_owner: repository-construction -- D2 SF with bosonic coefficients fixed, not the complete coupled Euler system
target: actual solution restriction to one or two faces MAP-TYPE=intertwiner
```

## 1. Dispatch and reuse: one declared action-owned system

Use exactly the fermion functional in [D2 §1](d2-common-functional-2026-12-08.md), with fixed real analytic bosonic fields in its declared K95 chart, nonzero analytic native density w, and all geometry-dependent coefficients retained:

    SF = Re integral w barChi D Chi,
    D = A0(t,x) partial_t + sum_j Aj(t,x) partial_j + C(t,x).

There are thirteen tangential coordinates x. Vary Chi and its independent complex dual barChi; do not vary the fixed bosons in this subsystem. This is not the printed kappa12 equation, a positive Hermitian state law, or a claim that arbitrary fixed bosons solve their D2 equations. No coupling value or one of the two W2 stationary roots is selected: the theorem is conditional on the stated local coefficients and applies to either background only if those hypotheses and the D2 identification are supplied. W2-to-D2 transfer is not assumed.

[E2 §§1–2](e2-action-adjoint-2026-12-08.md) authenticates these Euler rows and the native time symbol. [Native on-shell current §2](native-onshell-current-2026-11-28.md) already proves analytic Cauchy existence with arbitrary independent matter/dual data for this source-shaped symbol category; its noncharacteristic proof covers nonnull covectors under its stated coefficient conditions. The probe rechecks the held full E1920 time inverse in both orders, without a modal truncation. Continuity keeps an invertible coefficient invertible on a sufficiently small analytic chart. This run asserts no result for a characteristic face. In the prior scalar-symbol notation, D2 has a=e=g=1, c0=-1, s0=-11/12 and F=a+13c0=-12: the factor c0=-1 follows from Gamma C(xi wedge zeta)=2(i_xi zeta-c_xi Gamma zeta) in Phi0=C-(1/2)J Gamma C. Hence a e g F is nonzero. This is the algebraic bridge to the prior nonnull-symbol proof; the held A0 inverse is an exact control, not the only transfer argument.

This distinction matters: [E2's finite homogeneous cotangent control](e2-action-adjoint-2026-12-08.md) explicitly was not a PDE domain. Here tangential derivatives stay in the equations. [Boundary steelmen](boundary-steelmen-2026-12-14.md) supplied only a finite image/kernel gluing criterion; the present map is restriction of actual local PDE solutions.

## 2. Normalize the actual independent-dual equations

Set

    u = Chi,  p = w barChi A0,
    Bj = (A0)^(-1) Aj,  V = (A0)^(-1) C.

The Euler equations are exactly

    u_t = L(t)u = -sum_j Bj partial_j u - V u,
    p_t = R(t)p = -sum_j partial_j(p Bj) + p V.             (1)

Indeed the raw dual equation is `-partial_t(w barChi A0) - sum_j partial_j(w barChi Aj) + w barChi C = 0`. Thus (1) includes all time derivatives of w and A0 through p and includes the tangential derivatives of Bj. Dropping either changes the equation. Bars are recovered by `barChi = p (A0)^(-1)/w`; this is an analytic bijective change of variables, not a positivity choice.

For any solutions, locally

    partial_t(pu) + sum_j partial_j(p Bj u) = 0.           (2)

Equation (2) is the complex bilinear Green identity; its real and imaginary parts are separately conserved locally. It is not positive energy. An integrated conserved pairing needs lateral flux and integrability hypotheses, which are not added here. In particular the PDE dual is a formal differential transpose with tangential divergences, not pointwise matrix inverse transport.

## 3. Complete local analytic trace-image criterion

Let H={t=0}. Let Sol_an be germs at a point of analytic pairs solving (1), with coefficients fixed. Restriction gives a bijection

    tr_H: Sol_an -> A(H,E) x A(H,E*),
    (u,p) -> (f,g).                                      (3)

Existence and uniqueness in (3) are the already-owned analytic Cauchy theorem. Complex equations can equivalently be realified. Analytic extension crosses H on both sides after shrinking the neighborhood. There is no common positive collar width promised for all analytic data, no extension to a prescribed remote face, and no Sobolev well-posedness claim.

Here is the explicit compatibility operator. Write Taylor coefficients with factorials absorbed: `u_n = partial_t^n u|H/n!`, `L_k = partial_t^k L|H/k!`, and similarly p,R. Then

    (n+1) u_(n+1) = sum_(k=0)^n L_k u_(n-k),
    (n+1) p_(n+1) = sum_(k=0)^n R_k p_(n-k).              (4)

Each L_k and R_k is the actual tangential differential operator, including derivatives of coefficient products. Thus prescribed analytic full normal jets through any finite order m extend **iff** they obey (4) through n=m-1. Necessity follows by differentiating (1); sufficiency follows by extending (f,g) through (3) and applying the recursion inductively. The independent data are the value traces, not all normal derivatives. Finite checks do not certify arbitrary infinite formal series; for actual analytic f,g, the theorem supplies convergence of the recursively generated solution.

For a transverse second face S={x1=0}, through the same point, let E_H(f,g) denote the unique germ from (3). The exact joint image is

    { ((f,g), tr_S E_H(f,g)) : (f,g) analytic on H }.      (5)

This is a graph of solution restriction, not an arbitrary product of boundary spaces. A proposed pair (a,b) on S extends jointly iff, for every n, its t-Taylor coefficients equal `(u_n,p_n)|x1=0` computed by (4). Equality of all coefficients is sufficient because both sides are analytic germs. Equation (4) makes (5) an explicit differential-jet compatibility criterion, rather than just naming an unknown extension map. There is no fixed finite-order decision procedure for arbitrary analytic input; discrepancies can begin at any order.

**Native incompatible data with perfect corner agreement.** On H prescribe u=p=0. On S prescribe u=t v, p=0, for any nonzero constant coefficient column v in an analytic trivialization. Both traces vanish on H intersect S. Nevertheless (4) forces u_1=0 from the zero H data, while the S trace requires u_1=v. No local solution of this native system has both traces. This argument uses homogeneity, the actual invertible A0 and analytic solution uniqueness; it does not rely on the 2x2 controls or assume a frozen lower term. It supplies a rejected boundary datum, not a no-go for gluing generally.

## 4. What local transmission now does and does not establish

Suppose two analytic solution germs of the **same fixed-background system**, on opposite sides of H, have analytic extension to H and equal full (u,p) values there. Analytic Cauchy uniqueness identifies their germs. Consequently they form one analytic solution near H. Identical coefficients/density and opposite orientations also cancel their internal Green flux. If coefficients, bars or trivializations differ, an authenticated transmission adapter is needed; raw equality of components is not sufficient.

This supplies local existence/uniqueness for same-system matter transmission, stronger than off-shell flux cancellation. It does not show that every proposed collection of other boundary values belongs to (5). Nor does it supply the full coupled bosonic traces, an outer condition, a positive form, or maximal isotropy in a completed infinite-dimensional boundary space. The same-realization [D2 transmission owner](d2-boundary-realization-2026-12-11.md) remains conditional on those additional objects. A boundary polarization and an evolution-invariant physical domain are still different objects.

## 5. Outcomes, verification and continuation

| Question | Outcome | Exact scope |
|---|---|---|
| Which full analytic values extend from one noncharacteristic face? | ESTABLISHED | All independent u,p germs; prior existence theorem reused |
| Which finite normal jets extend? | ESTABLISHED | Exactly (4), with analytic value data |
| Which crossing-face data extend jointly? | ESTABLISHED | Exactly (5), equivalently all analytic Taylor compatibility conditions |
| Does corner value agreement suffice? | ESTABLISHED | It does not; the explicit incompatible data above prove the distinction |
| Do identical full internal traces glue? | ESTABLISHED | Local analytic same-system matter germs |
| Full coupled D2/exterior trace image and physical admission? | UNDETERMINED | Coupled solution/trace domain not supplied by this subsystem |

The certificate contains 24 exact checks: native A0 inversion on all E1920; third-order variable-coefficient column/dual recursion; off-shell and on-jet Green identities; crossing-face jets; planted missing-density and missing-divergence failures. The 2x2 controls check general formulas, **not** native numerical solutions. No native spectrum or full E1920 solution was numerically integrated. General statements (3)–(5) use the written proof and prior analytic theorem, not extrapolation from finite tests. Dependency hashes and the preregistration are recorded. Forecast E/R/U .85/.05/.10 resolves ESTABLISHED, Brier .035, a verification forecast only.

Independent T2 review accepted the mathematics after adding the actual native symbol implementation to the certificate dependency hashes. All24 checks then replayed. Affected frontmatter, routing, focus, kill-target, public-path hygiene, conditional-evidence, roadmap links, canon-frontmatter, currency and forecast checks pass; the new typed block has zero defects. Protected semantic diff and local links pass. The previously recorded full typed-audit baseline of28 unrelated defects is not claimed repaired.

The first execution could not import an optional numerical dependency through the large native fixture loader. The probe instead reuses the same existing exact native fixture functions via their established AST extraction path, avoiding unrelated NumPy/SciPy imports. No mathematical input or criterion changed.

**Next condition:** the next substantive native boundary test must specify a proposed physical trace restriction and ask whether it intersects (5), or supply a full coupled D2 solution/trace class. This run does not adopt such a restriction. Do not repeat one-face CK or infer global exterior completion from local analyticity. Requirements (i)–(iii), SOURCE, packet caps, priorities, all scientific matrix cells and physical choices are unchanged.

**Plain-English closeout.** For D2's action-derived matter equations on a fixed analytic background, arbitrary analytic values on one suitable face really do extend locally. Extra normal derivatives and a second face are not freely selectable: the equation fixes their compatibility, and we exhibited data that match perfectly at the corner but cannot belong to one solution. This turns the abstract gluing question into an actual native trace test in a limited class. The next informative step is a specified physical trace restriction or the coupled solution domain; local matter gluing does not yet provide either.
