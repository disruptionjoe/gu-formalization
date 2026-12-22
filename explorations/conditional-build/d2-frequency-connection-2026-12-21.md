---
title: Full dilation gives a rational native frequency connection and a holonomic integrated response
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 743a50af97492e73a90c1a7c7dcf0922de4acc59
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Extract actual finite-order frequency control beyond the generic entire-type bound.
actual_delta: ESTABLISHED exact rational scaled-frequency connection and holonomic original ball-integrated response; quantitative inverse remains UNDETERMINED.
class_covered: Native zero-matter constant-eta small-h D2 branch, B482 W196 family, fixed ordinary coordinate-ball regulator and original weak metric output.
premises:
- explorations/conditional-build/d2-tensor-response-2026-12-21.md
- explorations/conditional-build/d2-clock-source-2026-12-21.md
- explorations/conditional-build/d2-clock-analytic-2026-12-20.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: Native reconstructed-action linear response only; no nonlinear domain, SOURCE or physical state transfer.
kill_condition: No lower inverse estimate follows merely from a differential equation or bounded zero multiplicity.
---

# The native response is more restricted than an arbitrary entire function

**ESTABLISHED:** full affine clock-dilation covariance, including the actual lower terms, places the B482 W196 connection family in a rational differential system in `z=lambda sqrt(rho)`. Its original ten-row response, integrated over the fixed ordinary coordinate ball, is holonomic in lambda: each entry and its determinant satisfies some nonzero finite-order linear differential equation with polynomial coefficients.

For the nonzero determinant this gives a finite global bound on **exact zero multiplicity**. In particular, B458's abstract entire function with unbounded zero multiplicities cannot be this new native determinant. The scalar annihilator, its order and its coefficients have not been assembled; the bound is an existence statement, not a numerical certificate.

**UNDETERMINED:** zero separation, small-value bounds at integer harmonics, a uniform inverse at nonstationary backgrounds, nonlinear convergence and full L1/L2. B482's response is not the old auxiliary-bank Q, so no statement about the old bank's exact zeros is inferred. Eight full U01 obligations remain open.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). K95 held, K77 control. No scientific matrix cell/intersection, ledger verdict, SOURCE, grade, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: native rational scaled-frequency connection and differential constraints on integrated response
carrier: B482 real connection family Hom_SO3(W196,E_real), complexified for frequency LAYER=ambient CHIRALITY=N/A
pairing: original integrated weak basic metric variation ON=held-basic-metric-tests
real_structure: native real Clifford coefficients and tensor labels
grading: algebraic normal kernel/image and principal flag, not a physical projection
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: exact frequency dependence of Q_ODE MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: native inverse prerequisite; actual_delta: rational frequency connection and holonomic integrated output, not inverse control.

## 1. Selection and registration

B484 follows due LC483. The live count is484 and LB318. [Preregistration](../../lab/process/d2-frequency-connection-preregistration-2026-12-21.json) was published at `0cea3f8a5`: E/R/U=.55/.05/.40, one verification-informed attempt, at most45 grouped controls. Hand covariance reasoning and a read-only owner audit informed the forecast; no new exact controls preceded publication.

Targeted reading of B425/433/436/482 and the d2-owner/reuse search found no rational scaled-frequency or holonomic integrated-response result. The principal flag and entire-type bound are reused. The new step uses **full** affine naturality and keeps the original fixed integral; a generic entire-function improvement would not meet this target.

## 2. Full lower terms become constant blocks in transported frames

At Gamma=0 the ambient affine map `x0->a x0`, spatial x fixed, acts on fibre metrics by inverse congruence. It sends `(t,rho)` to `(a t,a²rho)`. B425 and the own-wedge owner authenticate the full connection residual and stationary background under this action. B436 authenticates the dependence on the primitive basic metric only through Gamma in this zero-matter equation. Thus changing the value of the constant basic metric under dilation does not change this connection equation. This is not an assertion about the metric row or its regulator.

The action is an ambient isometry. The scalar coupling h stays fixed; this is not the earlier joint kappa rescaling. Transport the native carrier, W* label representation, kernel/image and Hodge-raised residual together from rho=1 using a=sqrt(rho). Time translations give frames independent of t. In these frames the quotient derivative fields

    rho partial_rho,   sqrt(rho) partial_t

are invariant under dilation. The full order-zero coefficients are constant in rho: the stationary tensor, geometric connection, orbit representation and frame-generator contributions are all transported by the same action. In particular the derivative of W* and of the moving native frame is retained, not declared zero. The normal frame derivative enters the constant lower blocks.

The exact descriptor therefore has constant matrices (depending on the fixed h)

    C q+(D0+mu D1)r=0,
    A rho r_rho+(B0+mu B1)q+(E0+mu E1)r=0,
    mu=lambda sqrt(rho).                                (1)

C is the full mass-dominant kernel block, invertible in the B482 small-h range; A is the normalized normal-image symbol. All matrices include label/orbit/frame terms. Elimination gives

    rho r_rho=(A0+mu A1+mu² A2)r,                       (2)
    A0=-A^-1(E0-B0 C^-1 D0),
    A1=-A^-1(E1-B1 C^-1 D0-B0 C^-1 D1),
    A2=A^-1 B1 C^-1 D1.

No matrix has been replaced by its leading h coefficient. The inherited principal flag is constant in the same dilation-transported frame. In an algebraic complement write

    A0=[[H11,H12],[H21,H22]],
    A1=[[L11,L12],[0,L22]], A2=[[0,N12],[0,0]].            (3)

The zero blocks follow from B433/B482's full-lower-term flag argument. H21 is arbitrary and can be nonzero.

## 3. A rational differential system in the scaled frequency

For lambda!=0 put z=lambda sqrt(rho). Then rho partial_rho=(z/2)partial_z. Setting r=S_z w with S_z=diag(z I_flag,I_complement) gives exactly

    w_z=(K0+K1/z+K2/z²)w,                               (4)
    K0=[[2L11,2N12],[2H21,2L22]],
    K1=[[2H11-I,2L12],[0,2H22]],
    K2=[[0,2H12],[0,0]].

The `-I/z` term is from `-S_z^-1 S_z'`. The lower-left `2H21` retains the actual lower mixing. This is an exact rational system, not a frequency-dependent eigenvalue approximation. Zero-dimensional flag/complement cases reduce by deleting their empty blocks.

Let Psi solve(4) on a simply connected punctured z sector. The original image propagator, with initial point rho=1, is

    U(lambda;rho,1)=S_(lambda sqrt(rho))
       Psi(lambda sqrt(rho)) Psi(lambda)^-1 S_lambda^-1.  (5)

Both endpoints move with lambda. The inverse fundamental matrix satisfies the rational right-system `(Psi^-1)'=-Psi^-1(K0+K1/z+K2/z²)`. This matters: arbitrary reciprocals of holonomic scalar functions need not be holonomic. Here no such unsupported reciprocal closure is used.

At lambda=0 use(2) directly, not the singular gauge S_z. B482 already proves entire dependence of the actual normalized propagator/output on lambda. Any auxiliary branch or apparent singularity of(5) cancels in that original normalization.

## 4. The fixed original integral remains holonomic

A univariate rational matrix system makes all entries of its fundamental matrix and inverse holonomic: finitely many component derivatives span a finite vector space over rational functions. Products, derivatives and algebraic substitutions preserve holonomicity; definite integration does too, with endpoint terms retained. These closure facts and the treatment of inhomogeneous endpoint terms are the literature input: C. Koutschan, [Creative Telescoping for Holonomic Functions](https://www.ricam.oeaw.ac.at/files/reports/13/rep13-09.pdf), Theorems1–2 and §4. They do not assert that integration boundaries vanish.

Here the closure hypotheses are native, not arbitrary analytic-coefficient assumptions:

- At Gamma=0 the metric, inverse metric and trace-reversed fibre metric are rational in the fibre coordinates. On the fixed nondegenerate local chart, an oriented pseudo-orthonormal frame can be chosen algebraic by local Gram–Schmidt with fixed square-root branches.
- Hodge factors, frame derivatives, spin-connection coefficients and Clifford multiplication are algebraic there. Spin transport on End(S) is by conjugation; Chevalley identification reduces it to finite tensor transport, with no spin-sign ambiguity in the output.
- The orbit map is explicitly algebraic, not just analytic: write y^-1=[[-rho,b^T],[b,C]], set H=C+bb^T/rho>0, and choose B by local positive Cholesky factors so B H B^T=I. With a=Bb/rho, the block matrix [[1,0],[a,B]] sends y^-1 to diag(-rho,I), exactly as in [B425](d2-clock-mode-2026-12-20.md) §2. Cholesky uses rational operations and fixed positive square roots on this chart. Dilation then relates that representative to rho=1.
- The homogeneous stationary tensor has fixed finite coefficients at the representative and this algebraic affine transport. At fixed h those coefficients are constants; no algebraicity in h is required or claimed here.
- Kernel/image/flag frames transported from rho=1 and the W196 labels have algebraic transition matrices in y. Formula(5) is evaluated at the algebraic argument lambda sqrt(rho(y)). Fixed labels are evaluated after transport; they are not assumed invariant individually.
- The original weak metric expression is a finite differential expression in those fields and algebraic geometric coefficients, with polynomial lambda factors from base derivatives. Base-only integration by parts and every face-sensitive contribution are retained exactly as in B482.

For clarity, the starting univariate rational-system solutions are holonomic. Their algebraic pullbacks and products give the multivariable holonomic objects used here; no blanket equivalence between arbitrary multivariable D-finiteness and holonomicity is being assumed. Thus each point-density entry is jointly holonomic in lambda and y on this chart. Fix the same sufficiently small ordinary coordinate ball V used for the rank-ten construction, with closure inside the chart and the common analytic collar. Iterated Cartesian integration describes this ball using algebraic square-root endpoints. Definite-integration closure, or a compact semialgebraic-domain direct image, applies to the **actual** integral. Endpoint contributions are part of that operation; it is not a replacement by an orbit-invariant regulator, a point value, or a boundary-free telescoper.

Consequently every entry of Q_ODE(lambda,h,V), and hence

    f(lambda)=det Q_ODE(lambda,h,V),

is holonomic in lambda. Constants may depend on the fixed h and ball. This is not a claim for an arbitrary smooth regulator, arbitrary analytic coefficient replacements or a nonstationary background. It asserts existence of a nonzero scalar equation

    sum_(j=0)^d p_j(lambda) f^(j)(lambda)=0,  p_d!=0,     (6)

with polynomial coefficients over the fixed constant field. No practical order bound or assembled annihilator is supplied. The B482 generic-frequency/small-h/small-ball choice ensures f is not identically zero. The local relation extends to the entire f by analytic identity.

## 5. What this adds to the inverse question

At a point with p_d(lambda)!=0, ordinary linear-ODE uniqueness implies a nonzero solution cannot have all derivatives0..d-1 vanish. Every zero there has multiplicity at most d-1. There are only finitely many roots of p_d; f is entire and nonzero, so its orders of vanishing at those exceptional points are finite too. Therefore f has a finite global maximum zero multiplicity, although its value is not computed here.

This removes one actual possibility: B458's entire-type countercontrol has zero multiplicities growing without bound and therefore cannot be the new Q_ODE determinant. That countercontrol remains valid as a warning about the weaker hypotheses and says nothing by itself about the old auxiliary response.

It does **not** give a lower bound at the sampled frequencies i j omega. Bounded multiplicity alone does not bound how close samples get to simple zeros, how different zero families cluster, or the prefactors in large-frequency asymptotics. Holonomic functions need not be exponential polynomials or rational transfer functions. A better inverse still requires actual information from(4) and the fixed output, such as leading matrices and boundary/oscillatory asymptotics or a computed annihilator with quantitative control.

Nor does this identify the new finite-family response with B457's restricted auxiliary-jet parameterization. Any nonlinear use must authenticate that data bridge or construct its own nonlinear compatible parameterization. Even an exponential linear inverse would need an analytic-scale nonlinear argument. No full L1/L2 or exterior conclusion follows.

## 6. Verification and next test

Exact controls check dilation weights, full descriptor elimination, retained label/frame connection, rational flag gauge, moving-endpoint normalization, rational inverse-system identity, algebraic ball endpoints, boundary terms in a nontrivial integral control and scalar-ODE multiplicity reasoning. They do not assemble the large native matrices or certify a lower singular value by sampling.

[Exact probe](../../tests/program-focus/d2_frequency_connection_probe.py) and [certificate](../../lab/process/d2-frequency-connection-certificates.json):37 grouped exact controls passed and replayed. [Independent T2 reviews](../../lab/process/hostile-reviews/2026-12-21-d2-frequency-connection-review.md) accept the native covariance and holonomic-output proof; the requested algebraic orbit construction and holonomicity clarification are included above. No Lean formalization, numerical native coefficient census or external-expert certification claimed. Outcome ESTABLISHED, Brier .365. Counter484->485, LB318->319; bets unchanged. Eight full U01 obligations unchanged; U03 deferred, E1 unspent/not ready. Next: use the actual constant frequency connection and original output for a quantitative lower estimate; no further generic entire-type variants.
