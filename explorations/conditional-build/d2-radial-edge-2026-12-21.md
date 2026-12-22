---
title: Exact endpoints and half-integer edges of the native radial weights
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 504703226678586e5da96587902e2d560848ac98
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Type the native radial weights at the boundary of the original fixed regulator.
actual_delta: ESTABLISHED exact endpoints and analytic edge profiles; native inverse remains UNDETERMINED.
class_covered: B485 ordinary independent-entry coordinate ball centered at diag(-1,4,9,16), sufficiently small R<1 inside the native analytic chart, unchanged analytic coefficient densities.
premises:
- explorations/conditional-build/d2-radial-period-2026-12-21.md
- explorations/conditional-build/d2-frequency-connection-2026-12-21.md
- explorations/conditional-build/d2-tensor-lift-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native fixed-regulator geometry and coefficient weights, not a physical domain or quantitative response inverse.
kill_condition: Edge behavior does not ensure a nonzero contracted response determinant.
---

# The native radial weights have two exact edges, with a fixed leading power

**ESTABLISHED:** the original small coordinate ball has radial range

    s_-=(1+R)^(-1/2),   s_+=(1-R)^(-1/2).

There are exactly two critical points of the radial coordinate on its boundary. Each B485 weight has, near either edge, the form delta^(9/2) times a convergent analytic amplitude. Its leading coefficient is given below directly in terms of the original density at that endpoint. The coefficient may vanish; neither a nonzero individual native density nor a noncancelling matrix response is asserted.

This gives concrete native endpoint data for the missing frequency asymptotics. It does not prove bounded moment closure, a sampled inverse estimate or coupled convergence. Eight U01 obligations remain; U03 deferred, E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: native radial support and boundary density profiles
carrier: ten independent metric-fibre coordinates and nine transverse slice coordinates LAYER=ambient CHIRALITY=N/A
pairing: original weak metric-output coefficient densities ON=fixed-coordinate-regulator
real_structure: real analytic Lorentz metric chart; complex coefficients handled componentwise
grading: radial endpoint order, not particles or physical constraints
action_owner: repository-construction -- unchanged zero-matter D2 Sw response
target: exact weights of the B485 radial-period representation MAP-TYPE=pushforward
```

program_target: LB-CLASS; tier: T2; expected_delta: native radial edges; actual_delta: ESTABLISHED endpoint profile.

## 1. Registration and scope

[Preregistration](../../lab/process/d2-radial-edge-preregistration-2026-12-21.json) published at `321286244`, E/R/U=.80/.02/.18, readiness-informed, one attempt, at most40 grouped controls. B485 owns the exact radial disintegration but leaves its weights and endpoint behavior uncomputed. B486 closes the nonlinear-data lift. Targeted inspection found no previous native edge formula in that lineage; no exhaustive novelty claim.

No new region is chosen. The theorem applies to each already-permitted sufficiently small ordinary ball in the B482/B485 local class, with the original independent-entry Euclidean coordinate norm. R<1 is an additional explicit sufficient geometric bound, compatible with arbitrarily small radii used there, not certification of an unspecified larger fixed regulator. The ball must also remain in the owned analytic coefficient chart. In particular, this does not switch to a Frobenius-weighted coordinate ball.

## 2. Only two boundary critical points

Write y=[[a,b^T],[b,C]], with center y*=diag(-1,4,9,16), C*=diag(4,9,16). The ball is

    (a+1)^2+|b|²+|C-C*|_ind² <= R².                    (1)

Here |.|_ind counts each independent symmetric entry once. Since the Frobenius norm of C-C* is at most sqrt(2)R<2R,

    C >= (4-2R)I >0.

Put d=-a+b^T C^-1 b and s=d^(-1/2), as in B485. Throughout the ball, d>=1-R>0. Its ambient derivative with respect to a is -1, so it has no interior critical point.

At a boundary critical point of d, use the multiplier convention

    grad d=mu (a+1,b,C-C*).

If b is nonzero, the b equation gives 2C^-1 b=mu b, hence

    0<mu<=2/(4-2R).

But |grad d|>=1 and the radius is R, so |mu|>=1/R. For0<R<1,

    2/(4-2R)<1/R,

a contradiction. Therefore b=0. All C derivatives of d then vanish, while mu is nonzero, forcing C=C*. Equation(1) gives a=-1±R. These are the only boundary critical points; s is a strictly monotone function of d, so it has the same critical points.

The compact ball's extrema must occur there. They are

    y_- =diag(-1-R,4,9,16),  s(y_-)=s_-,
    y_+ =diag(-1+R,4,9,16),  s(y_+)=s_+.

There are no other critical slice values. This is exact on the stated radius range, not a first-order approximation to the ball.

## 3. Quadratic slice geometry and the full density

In B485's exact coordinates z=(b,C-C*) in R9,

    a=b^T C^-1b-s^-2,
    F(s,z)=(1-s^-2+b^T C^-1b)^2+|z|²-R²,
    V_s={z:F(s,z)<=0}.

The unchanged weight of any original analytic density A(y) is

    w_A(s)=integral_(V_s) 2s^-3 A(y(s,z)) dz.            (2)

A includes the actual native volume and all algebraic coefficient factors assigned to that radial term. Multiplying by a separately chosen cutoff, fitting a weight or discarding weak-output terms is not allowed.

At z=0 the first transverse derivatives vanish. The quadratic coefficient matrix (half the Hessian) at each edge is

    B_- = diag(1-2R/4,1-2R/9,1-2R/16,I6),
    B_+ = diag(1+2R/4,1+2R/9,1+2R/16,I6).             (3)

Both are positive definite for0<R<1. The six spatial-C coordinates have coefficient1, including the off-diagonal independent entries. Set

    Delta(s)=R²-(1-s^-2)^2.

At an edge, with inward distance delta=s-s_- or delta=s_+-s, respectively,

    Delta(s)=4R s_edge^-3 delta+O(delta²).              (4)

All slices sufficiently close to an edge lie in a neighborhood of its unique critical point: otherwise compactness would give a second point at the extremal value. Thus no additional component is omitted by the next local calculation.

## 4. Convergent edge expansion and normalization

The analytic Morse lemma with parameter s puts

    F(s,z)=-Delta(s)+|v|²

in analytic local coordinates v, with positive Jacobian magnitude at the edge equal to(det B_edge)^(-1/2). Explicitly, Taylor integration gives F(s,z)-F(s,0)=z^T H(s,z)z with H analytic and positive near the edge. The map v=H(s,z)^(1/2)z is an analytic local diffeomorphism; at the edge H=B_edge. The transformed density in(2) is analytic in(s,v).

Integrate its convergent Taylor series over |v|²<=Delta(s). Odd monomials integrate to zero; every even total degree adds an integer power of Delta. Uniform convergence on a smaller fixed neighborhood justifies termwise integration. Therefore

    w_A(s_edge inward delta)=delta^(9/2) g_edge(delta), (5)

where g_edge is analytic at0. The exponent is half the transverse dimension9, not half the full fibre dimension10. With

    vol(B9)=32 pi^4/945,

its exact leading coefficient is

    g_edge(0)=2 s_edge^-3 A(y_edge) vol(B9)
              (4R s_edge^-3)^(9/2) / sqrt(det B_edge). (6)

If A(y_edge)=0 this coefficient is zero. The first nonzero term, if any, has exponent9/2+k for an integer k>=0; signed or complex contractions may vanish identically near an edge. Formula(6) does not authenticate the endpoint values of every native A or the rank of their combined output.

These weights vanish at both endpoints, and their first four radial derivatives also vanish there. The fifth derivative may behave as delta^-1/2 and need not extend continuously. For the first Euler transfer in B485, [s w_A(s)Y(lambda s)] at the two edges is consequently zero at each fixed nonzero lambda where the intermediate fundamental matrix is defined. This is now justified for these actual weights, rather than assumed because the regulator is fixed. It does not delete the original action's boundary contributions: those were retained inside A. Repeated transfer must still use the distributional weight and retain singular edge behavior; zero first boundary value does not justify dropping all later terms. The external Psi(lambda)^-1 remains untouched.

## 5. What remains for the actual inverse

The edge calculation supplies the integration geometry, not the spectral contractions of the native matrix kernel. One still needs the actual K0,K1,K2 asymptotics and the contractions of the A(y_edge) with the relevant modes. The ten-row determinant can cancel even if some scalar coefficients are nonzero. The native kernel is not replaced by exp(lambda s).

For comparison only, a scalar exponential kernel with nonzero right-edge coefficient in(5) has the familiar leading Laplace factor exp(lambda s_+) Gamma(11/2) g_+(0) lambda^(-11/2) on the positive real ray. This follows by the substitution delta=u/lambda and localization at that endpoint. It explains why the edge power matters, but is not a native high-frequency result, nor a lower bound on imaginary harmonic samples.

The edge profile alone also does not eliminate B485's general warning about integration: an analytic factor such as exp(-s²) could multiply a half-integer edge profile in a comparator. No inference turns the present local edge information into bounded normalized differential coefficients. Native weights have additional algebraic-period structure, whose full frequency closure remains to be proved.

## 6. Validation and continuation

The [probe](../../tests/program-focus/d2_radial_edge_probe.py) and [certificate](../../lab/process/d2-radial-edge-certificates.json) pass31 exact grouped controls on first execution and replay. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-radial-edge-review.md) accepts the endpoint theorem. Outcome ESTABLISHED, Brier .0728. Controls target the native Schur chart, radius inequality, both Hessians, Jacobian, nine-dimensional volume, edge leading factors and dropped-factor/dimension countercontrols. They do not compute the full native endpoint contraction or a response inverse.

Counter488->489,LB321->322 ; Joint17/Merge17 unchanged. Eight full U01 obligations unchanged, zero additions/closures. U03 deferred,E1 unspent/not ready. Next: actual endpoint spectral contractions or a finite radial moment closure with coefficient control, followed by the quantitative inverse and nonlinear argument. No further generic growth inference is licensed.
