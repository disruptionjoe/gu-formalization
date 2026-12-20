---
title: Actual local D2 tangent solutions from an affine clock-mode reduction
status: exploration
doc_type: structural-result
created: '2026-12-20'
basis_revision: 299813092335ef463584ad4da00f4eb315556308
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Realize nonzero actual variable-coefficient local tangent solutions in an exactly invariant sector.
actual_delta: ESTABLISHED analytic clock-mode tangent germs with reconstructed traces in the declared symmetry sector; general L1/L2 and exterior UNDETERMINED.
class_covered: Native D2 real zero-matter homogeneous small-h branch, imaginary connection tangent sector, local timelike dt locus, clock-preserving affine invariance and fixed time eigenvalue; fibre-normal rho collar.
premises:
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/wedge-coupled-sector-2026-11-28.md
- explorations/conditional-build/d2-kernel-lower-2026-12-16.md
- explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md
source_bridge:
  status: conditional
  reason: Actual local linear tangent solutions of the declared D2 reconstruction, not physical admission or SOURCE identification.
kill_condition: Failure of the exact symmetry reduction, nonnull normal, invertible algebraic row or coupled-sector transfer invalidates this construction only.
---

# A restricted actual solution family, beyond formal normal jets

**ESTABLISHED:** the unchanged D2 background admits nonzero local analytic tangent solutions in its imaginary connection sector, with all coefficients varying as prescribed by the native geometry. Fixing an auxiliary affine clock and one time eigenvalue reduces the full equation in an exact symmetry sector to an analytic ODE in the clock's metric norm. Compatible value traces on a fibre-normal face extend uniquely **within that sector**.

**UNDETERMINED:** arbitrary base-clock initial data, a general actual coupled domain (L1/L2), nonlinear continuation, physical positivity, boundary admission, and the exterior bound. This does not close L1 as a whole. The normal used here is a fibre covector, not the base normal in the earlier mixed-factor calculation. No failed factorization is repaired by relabeling it.

K95 held; K77 unused control. No SOURCE, grade, matrix-cell/intersection, ledger verdict, cap, bet, priority or physical-choice change. The clock and symmetry class are analytical test choices, not a selected observer or physical rule. No new boundary realization is adopted.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. Only the geometric part of the older W2 homogeneous owner is reused; the equation below is D2's own wedge equation.

program_target: LB-CLASS; tier: T2; expected_delta: actual restricted tangent extension; actual_delta: ESTABLISHED in the stated symmetry class, general domain UNDETERMINED.

```gu-typed-objects
result: analytic symmetry-reduced actual local tangent solution germs and their value traces
carrier: full imaginary primary-minus connection one-forms on native Y14, restricted by local affine equivariance LAYER=ambient CHIRALITY=N/A
pairing: inherited indefinite trace/form pairing; auxiliary finite norms only for ODE estimates ON=connection-fields
real_structure: i times real Clifford grades0,3 mod4; real time eigenvalue and real coefficient amplitudes
grading: coefficient conjugation and normal kernel/image, not physical gauge reduction
action_owner: repository-construction -- unchanged D2 own-wedge zero-matter small-h stationary branch
target: local fibre-normal trace extension MAP-TYPE=intertwiner
```

## 1. Selection and exact reuse

B425/LB274 follows [B424 response closure](d2-response-closure-2026-12-20.md). More principal ranks do not turn formal series into actual fields. The new discriminator uses the **owned actual affine homogeneity**, rather than promoting a finite principal module to a lower-term-invariant PDE sector.

[Preregistration](../../lab/process/d2-clock-mode-preregistration-2026-12-20.json) published at `ebf5cb091` before computation: E/R/U=.65/.05/.30. One reduction, at most40 exact controls, no second ansatz. The test uses26 controls and the invariant proof below. Tier1/LC precedence is unchanged; nextLC427. No physical matrix cell can move from this restricted tangent construction alone.

At constant base metric g0, [homogeneous geometry §§A1–A3](source-action-homogeneous-analytic-vacuum-2026-11-25.md) gives the native metric

    G = y(dx,dx) + tr(y^-1 dy y^-1 dy) - (1/2)(tr(y^-1 dy))²,

and affine action (x,y) -> (Ax+b, A^-T y A^-1). The [own-wedge owner §2](wedge-shiab-dynamics-2026-11-27.md) transfers naturality to D2 and supplies its actual invariant stationary branch Tstar(h), for sufficiently small nonzero h=1/kappa. It also verifies the primitive fibre-integrated metric equation on the fixed compact product-regulator class. This is not either W2 stationary sheet.

The [imaginary-sector owner](wedge-coupled-sector-2026-11-28.md) supplies exact decoupling from the primitive metric and real connection rows, pointwise before fibre integration; independent matter/bar tangents vanish at zero matter. Epsilon is eliminated through the exact Noether identity before reduction. Thus a solution of the actual imaginary connection row, with the other tangent fields zero, solves the independent coupled **linearized interior** equations under these premises. Boundary variational conditions are not inferred.

## 2. A two-coordinate quotient of the actual geometry

Fix local affine t=x0 and ell=dt. Work on the open set where ell is timelike for y, and set

    rho = -y^-1(ell,ell) > 0.

Let G0 consist of connected orientation-preserving affine transformations with ell A=ell and ell b=0. In block coordinates A=[[1,0],[a,B]], det B>0; b=(0,d). This15-dimensional group fixes t and rho. Its orbits have dimension12. On each level(t,rho) the stabilizer is SO(3), and the action is transitive locally.

To see transitivity, write the inverse fibre metric as

    y^-1 = [[-rho, b^T],[b,C]].

Lorentz signature and rho>0 imply H=C+b b^T/rho is positive definite. Choose B with B H B^T=I and det B>0, and set a=B b/rho. Then A y^-1 A^T=diag(-rho,I). A spatial translation sends x to (t,0) without changing its first coordinate. The stabilizer there has a=0, B in SO(3), and the appropriate zero spatial translation. This is an orbit proof, not a rank inference alone.

Time translations normalize G0: conjugating a shear by a time translation only changes its spatial translation. On G0-invariant sections, time translation therefore gives a well-defined additional action. Choose orbit representatives (x=(t,0), y=diag(-1/rho,1,1,1)) and frames independent of t. A fixed time eigenvalue lambda imposes

    a(t,rho) = exp(lambda t) a_lambda(rho).                (1)

For real lambda this stays in the native real imaginary-coefficient sector. Lambda denotes a time eigenvalue, not necessarily an oscillatory physical frequency. No clock norm is identified with the canonical fibre trace or with the exterior radial coordinate.

## 3. Analyticity and a noncharacteristic fibre normal

The metric and its inverse are rational analytic on each nondegenerate fibre chart. Local oriented pseudo-orthonormal frames, the compatible spin-LC coefficients, Hodge and Clifford maps can be chosen analytic on a sufficiently small chart. Tstar(h) is homogeneous transport of a finite invariant tensor by the analytic affine action. Hence for each permitted fixed h it is analytic in these coordinates, not just analytic as a series in h. This uses the actual homogeneous construction; analyticity in coupling alone would not suffice.

The same statement applies to the finite bundle E(rho) of SO(3)-invariant imaginary connection values at the representatives. Every such value defines a unique local G0-invariant section, and conversely. Its dimension is finite and constant; no numerical dimension or small prior module is assumed. Analytic equivariant operators preserve these invariant sections because their full residual is invariant. Orbit derivatives generally contribute nonzero algebraic representation terms; they are retained below.

The dual norm of d rho for the trace-reversed fibre metric is

    G^-1(d rho,d rho) = rho²/2 > 0.                       (2)

Indeed write v=y^-1 ell and the covector d rho(h)=h(v,v), represented by C=v v^T. The inverse fibre metric raises C to y C y -(1/2)tr(y C)y, whose pairing with C is rho²/2. Horizontal and vertical blocks are orthogonal at constant base connection, so d rho is also orthogonal to ell in Y. Thus this **fibre** normal is nonnull spacelike. Its kernel/image projector is well defined, but this is not a causal-time claim about rho.

P(d rho) and its projectors preserve E(rho), since rho is G0-invariant. Ambient normal semisimplicity restricts to E: the projectors are equivariant polynomials in the normal symbol. Kernel/image ranks are locally constant: the analytic dilation identifying the rho>0 representatives intertwines their SO(3) actions and normalized normal symbols. Their spectral kernel/image projectors are therefore conjugate on those invariant spaces.

The image in E is nonzero. The scalar imaginary one-form i ell I is invariant under the stabilizer. In an adapted orthonormal frame choose normalized d rho=e1 (positive), normalized ell=e0 (negative). The native sparse symbol sends i e0 I under P1 to12 nonzero grade3 components of magnitude2, one in each remaining form slot. By equivariance this image is SO(3)-invariant. The [certificate](../../lab/process/d2-clock-mode-certificates.json) retains those Clifford coordinates. Thus there are genuinely nonzero free image initial values; the construction is not the zero solution disguised as a reduction.

## 4. Exact variable-coefficient ODE, including geometric terms

Use analytic frames for the kernel and image of P(d rho)|E and write a_lambda=K q+R r. Here K,R are frames in the native imaginary-valued real bundle E, so they already include the scalar i. Applying the **actual** native operator gives

    C_h(rho) q + D(rho,lambda,h) r = 0,
    A(rho) r' + B(rho,lambda,h) q
                    + E0(rho,lambda,h) r = 0.             (3)

Here A=P(d rho)|image is invertible. D,B,E0 are order-zero finite matrices, analytic in rho, affine in lambda, retaining all orbit transport, frame/projector derivatives, background multiplication and connection coefficients. This follows by applying the first-order operator to invariant sections and substituting (1), not by freezing it or restricting its action before variation.

The kernel row contains no q' and no r': Pi P(d rho)=0. It contains no tangential derivatives of kernel amplitudes, by the owned all-covector Pi P_xi Pi=0 identity. Consequently its lambda term on q vanishes as well. The remaining kernel matrix is exactly the restriction of

    C_h = kappa I + G_n + V00(h),

in the [actual kernel-lower owner](d2-kernel-lower-2026-12-16.md), with moving-normal and frame contributions retained and V00=O(h). Normal normalization changes the explicit frame formula, not the mass-dominant invertibility. On a fixed compact rho collar, h C_h tends uniformly to I. It is therefore invertible for sufficiently small nonzero |h|. This threshold is not a numerical claim at h=1/12 or h=1, and no whole-fibre uniform bound follows.

Restricting the full inverse to the invariant kernel is legitimate here: C_h is equivariant and preserves E, unlike the unproved lower-term invariance of the19D principal module in B424. For fixed lambda equations(3) are equivalent to

    q = -C_h^-1 D r,
    r' = F(rho,lambda,h) r,
    F = -A^-1(E0 - B C_h^-1 D).                           (4)

All coefficients vary with rho. No derivatives of C_h^-1 are silently removed: reconstruction determines q as a function, and differentiating it uses the ordinary product rule. The original rows in(3) do not differentiate q because their normal symbol annihilates the kernel. The dependent Noether row can differentiate the full residual, which vanishes identically for the actual solution.

## 5. Actual solution and trace theorem

Fix rho0>0, sufficiently small nonzero h, real lambda, and any real image value r0 at rho0. The finite analytic matrix F in(4) gives one analytic local solution with r(rho0)=r0. For completeness, on a small complex disk where F is analytic and bounded by M, Picard iteration for the integral equation along the straight path has its j-th iterated term bounded by ||r0|| M^j |rho-rho0|^j/j!. The series converges uniformly on a smaller disk and solves the ODE; the same integral bound proves uniqueness. Real coefficients give a real solution on the real collar. Reconstruction and analytic orbit transport then yield an actual analytic field on a full local Y neighborhood.

If r0 is nonzero the field is nonzero. The independent connection row is zero everywhere in the neighborhood because the residual is equivariant and zero on every representative. The other coupled tangent rows vanish by the exact imaginary-sector argument in §1. This is a solution of the actual variable-coefficient linearized interior equations, not a finite jet or frozen solution.

Within this declared sector the value traces on rho=rho0 are exactly

    {exp(lambda t)(K q0+R r0) extended by G0 transport:
      r0 arbitrary, q0=-C_h(rho0)^-1 D(rho0,lambda,h)r0}.    (5)

A compatible trace extends uniquely within the same fixed-lambda symmetry sector. Finite sums of such modes are also linearized solutions. This does not assert uniqueness among unrestricted fields, classify arbitrary traces on a base-time face, or prove a domain preserved by physical evolution. Choosing lambda>0 makes the coordinate factor exponential, but without a prescribed admissible domain and estimates on comparable global data it is not a physical instability certificate.

The generic local bound ||r(rho)||<=exp(M|rho-rho0|)||r0|| retains M's dependence on h, lambda and the collar. No frequency-uniform estimate, unrestricted superposition, nonlinear convergence or exterior control is claimed. The rho face is an analytical trace surface, not a second adopted boundary realization.

## 6. Controls, checkpoint effect and continuation

[Probe](../../tests/program-focus/d2_clock_mode_probe.py):26 exact grouped controls cover clock-preserving affine congruence, Schur reduction, positive dual normal norm, the native nonzero image witness, exact variable-coefficient descriptor reconstruction and planted frozen-inverse/inconsistent-trace/omitted-inverse-derivative errors. The small descriptor is a control only; the native theorem is the invariant proof above, using all coefficient terms symbolically. No assembled native reduced matrix or numeric existence radius is claimed.

The novelty is actual local realization in a restricted, varying-coefficient native sector. Earlier affine stationary216-space uniqueness is not contradicted: these fields are invariant under a smaller group and may depend on t and rho. Earlier base-normal formal jets, the null-factor obstruction and response ranks are unchanged.

L1 has a concrete restricted-sector foothold; unrestricted L1 and full L2 stay UNDETERMINED. The known open-obligation count remains8. E1 remains unspent: these interior germs provide neither the full real-metric response nor exterior continuation and uniform radial-current bounds. U03 stays deferred. No cap or priority changes.

The next useful discriminator is whether these native reduced solutions and their reconstructed traces admit a controlled extension or a bounded-frequency synthesis on a common collar, with actual coefficient bounds. That would still be a restricted-sector step; full basic-metric coupling and physical boundary admission must not be inferred. Do not repeat the orbit or symbol witness as another construction result.

Acceptance: [T2 specialist reviews](../../lab/process/hostile-reviews/2026-12-20-d2-clock-mode-review.md), exact replay and native process gates. Internal review and exact controls are not full Lean or external certification. Outcome ESTABLISHED for this local class; Brier .215. Counter425→426, LB274→275. Bets remain9/24, nextLC427. Scientific matrix cells and intersections unchanged.
