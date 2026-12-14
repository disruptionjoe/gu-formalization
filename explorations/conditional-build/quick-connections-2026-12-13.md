---
title: Three exact connection tests and two native dispatch boundaries
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: LB-CLASS
tier: T1
expected_delta: Classify cancellation sensitivity, shared-field Schur defect and conservative positive merging
actual_delta: ESTABLISHED shape and dynamic-merge criteria; RULED OUT universal independent/shared elimination equality; two native applications UNDETERMINED
class_covered: Existing D2 leading fixed-clock moment family plus explicitly finite algebraic Schur and positive-view controls
premises:
- explorations/conditional-build/d2-moment-realization-2026-12-13.md
- explorations/conditional-build/d2-field-coordinate-2026-12-13.md
- explorations/conditional-build/lc-positive-merge-2026-12-13.md
source_bridge:
  status: conditional
  reason: Only shape test transfers to the existing D2 leading coefficient; finite controls do not supply physical domains, sources or readouts
kill_condition: Technical universal equality and fixed-form controls only; no GU or SOURCE kill
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# One bounded wave: what the five proposed connections actually deliver

program_target: LB-CLASS

tier: T1

expected_delta: finish every ready exact test in the five-item assessment, without replacing unbuilt native inputs by toys.

actual_delta: ESTABLISHED local codimension and boundary-stationarity criteria; RULED OUT universal equality after hidden-field restriction; ESTABLISHED conservative-merge classification in two fixed controls. Native quadratic growing-pair response and physical spectral visibility remain UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Sections2–3 are explicitly finite mathematical controls, not physical laws or a source-native mechanism. Held K95 and K77 control discipline unchanged.

Basis `30e41b2f7f0a5dd2a4fb4d050c9e100c0f238bcc`. Joe directly requested one wave of the ready low-difficulty/high-impact tests. [Criteria and three forecasts](../../lab/process/quick-connections-preregistration-2026-12-13.json) published at `f39f98c52` before computation. These are verification forecasts after elementary strategies were reasoned, not GU odds or blind-discovery calibration. One B361→362/LB226→227 credit for the entire wave. LC363 precedence, packet caps and bet budgets unchanged.

## Disposition and reuse

| Proposed connection | Disposition | New extraction versus existing work |
|---|---|---|
| Boundary sensitivity of matrix cancellation | ADOPT; exact test completed | Previous owner proves existence/full-rank IFT; extract local codimension and first-order shape conditions. Generic survival was already owned. |
| Fibre averaging versus elimination | ADAPT; exact test completed | Correct the chat wording: replacing independent fibre fields by one common variable is a restriction, not merely reversing exact integration and elimination. |
| Dynamics selecting positive correlations | ADAPT; exact test completed in finite class | Add explicitly supplied global generators to the existing static completion family; no native dynamics or new bet. |
| Quadratic response of odd growing packets | DEFER native evaluation | Bosonic cubic vertex is uncomputed from owned expressions; exact same-background full-lower growing inputs are not assembled. Scalar-square and parity warnings already owned. |
| Visibility of certified two-sheet growth | DEFER native certification | W2 literal readout exists, but its frozen-frame/projector bridge is uncomputed. Physical source/readout admission is a further obligation. |

No general mathematical novelty claim: targeted reuse checks covered the cited owner chains and exact phrase near hits. The contribution is their scoped combination, correction and explicit test. Nothing here establishes a physical rule.

## 1. Cancelling regions have locally constrained shapes — ESTABLISHED

```gu-typed-objects
result: local moment-zero geometry and first-order boundary sensitivity
carrier: existing D2 full Lorentz fibre U in R10, spatial Sym3 coefficient matrix at xi=e0 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: native f(y)=8|det y|^-2 vec(B_y,e0); auxiliary region volumes only ON=leading-local-coefficient
real_structure: existing epsilon1 real D2 construction
grading: leading h and base derivative order4, no mode count
action_owner: repository-construction -- same D2 Sw+SF, no regulator or boundary realization adopted
target: zero moment in the existing finite-ball proof family MAP-TYPE=intertwiner
```

The [moment-realization proof](d2-moment-realization-2026-12-13.md) supplies distinct centers y_i, positive weights a_i, and the normalized moment

```
F(epsilon,a)=sum_i a_i integral_B1 f(y_i+epsilon a_i^(1/n) z) dz.
```

At epsilon=0, m selected weight columns have nonzero determinant; m=21,n=10 natively. Along the existing IFT branch the same minor stays nonzero for sufficiently small positive epsilon by continuity. Fix such epsilon and all centers. The raw moment is epsilon^n F, so its full N-weight derivative has rank m. The submersion theorem gives a local smooth zero locus of dimension N−m and codimension m in the positive weight coordinates. N was not fixed numerically by the predecessor.

**Native consequence:** these constructed zero moments lie locally on a codimension21 locus in that auxiliary finite-ball volume family. Nearby volume changes can make the whole matrix moment nonzero. This is not a statement that there are exactly21 physical choices, independent bits, minimal joint data, or a codimension21 locus in every possible regulator space. Fixing total volume or a different geometric class changes the tangent problem; the rank result is for unrestricted positive ball volumes.

### Boundary stationarity

For any fixed smooth vector integrand f and smooth compactly bounded region V, let V_t be its deformation by a smooth vector field X, with outward normal speed v=X·n. Change of variables and the divergence theorem give, componentwise,

```
d/dt integral_Vt f |t=0
 = integral_V [Df·X+f div X]
 = integral_boundary(V) f v dS.                         (1)
```

Thus stationarity for **every** smooth normal speed is equivalent to f vanishing on the entire boundary. Necessity follows by testing each component with arbitrary boundary bumps; sufficiency follows from(1). This fixes f; a physical transport changing f as well has extra terms and is not covered.

If only total volume is preserved to first order, admissible v satisfy integral_boundary v=0. Stationarity is then equivalent to f being one constant vector over the **entire** boundary, even if it is disconnected. For each scalar component subtract its boundary mean and test with that difference; its squared integral must vanish. If each component's volume is separately preserved, the constants can differ by component. Neither criterion implies invariance under finite deformations: higher variations can matter.

The IFT regions above cannot be stationary under all shape variations, because their radius variations already give a rank21 moment derivative. This does not classify every exceptional cancelling region. Generic noncancellation from [fibre-moment](d2-fibre-moment-2026-12-13.md) survives unchanged.

## 2. Averaging away hidden fluctuations changes the effective block — RULED OUT universal equality

```gu-typed-objects
result: exact Schur defect under shared-hidden-field restriction
carrier: finite real p and t_i of fixed dimensions; one common hidden dimension LAYER=toy CHIRALITY=N/A
pairing: real symmetric invertible K_i; positive blocks only in the separately named inequality ON=finite-algebraic-control
real_structure: real transpose, not native physical adjoint
grading: algebraic block elimination, not differential order or spectrum
action_owner: comparator -- quadratic block identity, not a proposed physical action
target: independent hidden responses versus imposed shared response MAP-TYPE=intertwiner
```

Let a quadratic form have base block M, hidden blocks K_i=K_i^T invertible, and mixed terms t_i^T L_i p. Assume K=sum_i K_i is also invertible. Independent stationary elimination gives

```
S_ind=M−sum_i L_i^T K_i^-1 L_i.
```

If one instead first restricts **every** t_i to a common t, the result is

```
S_shared=M−L^T K^-1 L,   L=sum_i L_i.
```

Write X_i=K_i^-1 L_i and Xbar=K^-1 L. Expansion, using sum_i K_i X_i=K Xbar, proves the exact matrix identity

```
S_shared−S_ind
 = sum_i (X_i−Xbar)^T K_i (X_i−Xbar).                  (2)
```

The common hidden vector space and its identification across blocks are supplied in this finite problem. A corresponding native fibre averaging/trivialization map is not thereby established. No commutation of matrices is assumed. For positive-definite K_i this defect is positive semidefinite, and it is zero iff every X_i=Xbar: test every base vector in the sum of nonnegative squared K_i norms. For indefinite K_i, equation(2) still holds but neither the sign nor that equality criterion survives.

Fixed exact controls:

- Scalar K1=K2=1, L1=1,L2=−1,M=3: S_ind=1 and S_shared=3. The restriction removes a response even though the averaged mixed term is zero.
- A 2×2 matrix control specified in the probe (mixed K/L factors need not commute) give defect diag(0,17/5), rank1. The initial check incorrectly expected a positive-definite defect, then incorrectly placed its positive entry in the first coordinate; exact inspection corrected both assertions without changing any input. One base direction has identical hidden responses, so its zero defect is expected.
- With K1=K2=diag(1,−1), X1=(1,1), X2=−X1, the defect is zero despite different responses. With (0,1) in place of (1,1), it is negative. Native indefinite pairing therefore licenses no Jensen-type ordering.

**Correction to the original proposal:** this is not a failure of exact integration and elimination to commute when all fields and valid domain hypotheses are retained. A faithful rewrite using the average **and** residual fluctuations changes nothing; discarding the fluctuations changes the problem. The two operations being compared were not equivalent to begin with.

[D2's coordinate bridge](d2-field-coordinate-2026-12-13.md) already makes beta* include fibre integration. Its formal leading mass is indefinite; its full connection inverse is differential and domain-dependent. Equation(2) is a diagnostic for a future reduction, not a native D2 numerical defect or a finite-h inverse. This run does not freeze independent ambient fields into a common field as a physical choice.

## 3. Conservative dynamics can remove static merge freedom — ESTABLISHED in the fixed controls

```gu-typed-objects
result: static positive completion intersected with supplied conservative global evolution
carrier: existing three-dimensional real free-merge control and finite quotient F/N LAYER=toy CHIRALITY=N/A
pairing: time-independent positive semidefinite G preserving fixed local restrictions ON=finite-comparator-only
real_structure: ordinary real transpose
grading: no physical spinor grading
action_owner: comparator -- no action or native dynamic law adopted
target: G>=0, local restriction equations, GN=0 and L^T G+GL=0 MAP-TYPE=intertwiner
```

For dot z=Lz, differentiation gives conservation of z^T Gz for all solutions iff

```
L^T G+GL=0.                                           (3)
```

For quotient F/N, also require LN subset N and GN=0. The former makes evolution independent of representatives; the latter makes the pairing descend. Strict positive quotient requires ker G=N, as the [merge owner](lc-positive-merge-2026-12-13.md) already proves. Under(3), ker G is automatically invariant: G Ln=−L^T Gn=0. Hence **when ker G=N, the invariance requirement follows**. With N merely a proper subspace of the radical, it must still be checked. The probe supplies a conserved semidefinite form with such a noninvariant N.

Reuse the existing static two-plane family

```
G(x)=[[1,0,x],[0,1,0],[x,0,1]],   −1<=x<=1.
```

The two generators below were fixed in the preregistration, not fitted after seeing outcomes.

| Supplied global generator | Conservation defect | Outcome |
|---|---|---|
| L_R=[[0,0,−1],[0,0,0],[1,0,0]] | diag(2x,0,−2x) | ESTABLISHED unique conserved positive completion x=0. |
| L_H=diag(1,0,−1) | diag(2,0,−2), independent of x | RULED OUT a conserved time-independent completion with these fixed local restrictions. |

The rotation mixes the first and third coordinates and does **not** preserve each input plane separately. It is a global evolution supplied on the free merge, not an evolution derived from two autonomous observers. The hyperbolic control preserves the planes but not their supplied local forms. Neither generator is asserted to describe GU.

A moving form diag(exp(−2t),1,exp(2t)) satisfies dot G+L_H^T G+G L_H=0 and is positive at finite t. It changes the fixed local restrictions and is not uniformly coercive for all time. This preserves the already-owned distinction between moving positivity and stability; the static exclusion is not a universal positivity no-go.

The new extraction is how a supplied global evolution cuts the existing completion set. The finite classification does not build the native view maps, relation kernel or current. It consumes no discovery-bet credit and does not reopen a completed correlation-triangle test.

## 4. Native tests stopped at their actual dispatch gaps

### Odd growing packets and quadratic metric response — UNDETERMINED

The [odd-sector owner](wedge-coupled-sector-2026-11-28.md) proves linear symmetry decoupling; [moment feedback](wedge-moment-feedback-2026-12-13.md) explains quadratic zero-frequency production. Those warnings are already owned and are not rerun for credit.

The desired same-action object is D_g D_T² S_w[p;tau_plus,tau_minus]. [D2 primitive blocks §3](d2-primitive-blocks-2026-12-12.md) supply the Hessian and first metric responses from which it can be derived: **uncomputed from owned expressions**, not a missing physical law. Its evaluated fermion J2 in §4 is instead barChi V Chi; it is not this connection self-source. The sparse kappa18 mass-plus-principal control in the odd-sector owner is not the actual full-lower growing amplitude. Its full-lower theorem gives existence and reconstruction, not an exported exact pair in the chosen background.

**Single next object:** the native odd-odd-to-metric cubic vertex contracted with an authenticated same-background full-lower opposite-band pair, retaining the integration/test domain. That assembly exceeds the cheap already-assembled controls in this wave. No statement that the response vanishes or is nonzero is made.

### Two-sheet source/readout visibility — UNDETERMINED

Correct the possible premise that no W2 readout is owned: [source-action dynamics §4.1](source-action-dynamics-and-continuation-2026-11-25.md) gives literal q chi=(zeta_H,nu)|section with output640 on E1920. The [two-sheet spectral result](lc-two-sheet-spectrum-2026-12-13.md) certifies growing clusters in a particular frozen Nomizu frame/time convention, but supplies neither a readout-to-projector enclosure nor physical input J. Its stored certificate gives aggregate residual/inverse/disk bounds, not qP_cluster or RP_cluster J.

**Single next coefficient object:** authenticate q in that frozen frame and certify its restriction to the growing spectral subspace. This needs a new native projector/observability enclosure, not a deduction from positive eigenvalue rectangles. Physical source/admission/current maps remain an additional requirement. A coefficient task map would not become a physical detector. No large spectral assembly or extra bet run is performed here.

## 5. Acceptance, consequences and closeout

[Probe](../../tests/program-focus/quick_connections_probe.py), [certificate](../../lab/process/quick-connections-certificates.json), [limited Lean](../../Lean/GUFormalization/QuickConnections.lean), [reviews](../../lab/process/hostile-reviews/2026-12-13-quick-connections-review.md).28 exact checks and fresh replay. Limited Lean verifies scalar algebra and implications only; shape calculus, IFT, native geometry and full matrix theorems remain prose proofs plus internal specialist review, not complete Lean formalization. Two specialists and one hostile reviewer assess final scope.

| Attempt | Preregistered E/R/U | Outcome | Brier |
|---|---|---|---:|
| Shape criteria | .85/.05/.10 | ESTABLISHED | .035 |
| Universal elimination equality | .05/.90/.05 | RULED OUT in the independent/shared finite class | .015 |
| Dynamic-merge criteria | .85/.05/.10 | ESTABLISHED | .035 |

The two native dispatch checks are documentary, not scored computations or additional attempts. Shared-object linkage: the regulator moment constrains derivative-order arguments; elimination typing constrains the effective-operator bridge; dynamic merge constrains future view/current descent. P1/P2/P3 hosting and requirements(i)–(iii) remain UNDETERMINED; no cell/intersection, ledger verdict, SOURCE, grade, action class, packet cap, bet, priority or physical-choice change. Historical owners are not rewritten; this owner and current/reuse pointers carry the new extraction.

**Next action:** return to ordinary B362 selection, comparing ready class-level questions with the simultaneous all-clock leading-symbol moment. The native cubic source and readout-projector assembly are now exact possible successors, not authorized replacements of capped work. LC363 remains due. No additional toy family or repeated gap census follows from this wave.

**Plain English.** Three cheap tests now have exact answers. The constructed cancelling regions require locally coordinated shape choices; averaging away independent fibre responses can change the reduced equation; and a supplied evolution can uniquely fix—or exclude—a static positive merge. None supplies GU's physical rule. The more physical quadratic-backreaction and spectral-visibility questions need named native assemblies, so they remain UNDETERMINED rather than being answered with substitute toys. The one-wave request is complete at this scope.
