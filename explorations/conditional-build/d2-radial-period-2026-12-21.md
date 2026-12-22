---
title: The original metric response reduces to radial periods, but bounded frequency coefficients do not follow from holonomicity
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 275b67c93d6e3a55a0f8f2fd5245f5098c2ce8ab
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Authenticate bounded-at-infinity differential control of the actual integrated response.
actual_delta: UNDETERMINED native bounded realization; exact radial-period reduction and an abstract inheritance countercontrol established.
class_covered: B482/B484 native zero-matter constant-eta small-h W196 family, original weak metric output and fixed ordinary coordinate ball.
premises:
- explorations/conditional-build/d2-frequency-connection-2026-12-21.md
- explorations/conditional-build/d2-tensor-response-2026-12-21.md
source_bridge:
  status: conditional
  reason: Reconstructed-action linear response only; no native inverse, nonlinear convergence or physical-state transfer.
kill_condition: An abstract period counterexample is not a native exclusion; radial disintegration alone is not a bounded-coefficient realization.
---

# The missing bound is a radial-period problem

**UNDETERMINED:** B485 does not establish the desired bounded-at-infinity differential realization or exponential sampled inverse for the native response. It does establish an exact reduction of the original ten-dimensional fibre integral to finitely many one-dimensional radial periods with frequency-independent algebraic-period weights. The fixed ball, all lower terms and both moving frequency endpoints remain present.

An exact countercontrol proves that **entire finite exponential type plus holonomicity does not imply a scalar differential equation with bounded normalized rational coefficients at infinity**. Even integration of a frequency system with bounded coefficients can lose that property. Its Gaussian weight is independently supplied and has no authenticated identification with any native weight, so this is an inference limitation, not a native no-go.

The remaining discriminator is now specific: finite moment/period closure, with coefficient-degree control, for these actual radial weights. Eight full U01 obligations remain open; U03 stays deferred and E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). K95 held, K77 control. No scientific matrix cell/intersection, ledger verdict, SOURCE, grade, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: original-output radial disintegration and bounded-realization inference test
carrier: B482 Hom_SO3(W196,E_real), complexified in frequency LAYER=ambient CHIRALITY=N/A
pairing: original integrated weak basic metric variation ON=held-basic-metric-tests
real_structure: native real tensor labels and Clifford coefficients
grading: inherited normal kernel/image and flag only
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: actual integrated response Q_ODE MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: bounded output realization; actual_delta: UNDETERMINED, with exact radial reduction and a scoped countercontrol.

## 1. Registration and reuse

[Preregistration](../../lab/process/d2-radial-period-preregistration-2026-12-21.json), published at `5535c1079`, fixes E/R/U=.25/.05/.70, one readiness-informed attempt and at most40 grouped controls. Hand coordinate and countercontrol reasoning informed the forecast; exact probes followed publication. B485 is ordinary B at counter485/LB319. The previous read-only readiness check established that an asymptotic result excluding Stokes strips cannot simply be applied to samples on the imaginary ray.

B482 owns the full finite tensor-family response. B484 owns its rational precursor and holonomic fixed-ball output. Neither owns a bounded normalized scalar equation for the integrated determinant. A targeted search of these owners and the reuse index found no radial-output or bounded-index result. This run does not repeat the old generic entire-type upper estimate or finite-cutoff argument.

## 2. Exact radial coordinates preserve the original regulator

Write a fibre metric near the held point as

    y=[[a,b^T],[b,C]],  C positive definite,
    rho=-(y^-1)_00>0,  s=sqrt(rho).

The Schur complement gives, exactly,

    a=b^T C^-1 b-s^-2,       da/ds=2s^-3.              (1)

The nine independent entries xi=(b,C) and s form a nonsingular local coordinate system. The radial range of the fixed sufficiently small closed coordinate ball V is a compact subset of s>0. Incorporate any constant coordinate-volume normalization into the density. For an original density A(y) dy the transformed density is

    2s^-3 A(y(s,xi)) ds dxi.

This is an ordinary change of variables, not a new fibre measure or regulator. In particular the ball becomes the exact semialgebraic set

    V_s={xi : y(s,xi) belongs to V}.                    (2)

For standard independent-entry Euclidean coordinates centered at the B482 point, its inequality includes `(b^T C^-1 b-s^-2+1)^2` and the nine transverse squared displacements. It is not a product interval times a fixed transverse ball. The native volume density remains in A.

## 3. All frequency dependence separates from the transverse integral

Reuse B484's full connection

    Psi'(z)=R(z)Psi(z), R(z)=K0+K1/z+K2/z²,
    U(lambda;rho,1)=S_(lambda s) Psi(lambda s)
                    Psi(lambda)^-1 S_lambda^-1.         (3)

This statement includes the lower-left mixing and moving-frame derivative. Fix a nonzero-frequency sector for the intermediate fundamental matrices; s is positive on V. The actual output remains entire at lambda=0 by the original normalization, not by treating the individual singular factors as entire.

Every original weak-output entry is linear in the solution and finitely many of its derivatives. Replace derivatives of Psi by(3). The kernel reconstruction, geometric factors, tensor labels, frames, original density and coordinate change are algebraic in y on the held chart; their fixed-h coefficients are constants. Frequency powers form a finite Laurent list after(3). Thus each output entry is a finite sum of terms of the form

    lambda^m [Psi(lambda)^-1]_ab
        integral w(s) [Psi(lambda s)]_cd ds,             (4)

with constant contractions and external S factors absorbed into the finite list. No equality with the older auxiliary-bank response is asserted. The weights are explicitly defined by

    w(s)=integral_(V_s) 2s^-3 A(y(s,xi)) dxi.            (5)

There can be several such weights and index contractions. Equation(5) determines them from the existing native algebraic coefficients; no numerical coefficient census or scalar annihilator has been assembled here. They are frequency-independent periods of algebraic densities over the exact semialgebraic slices. Definite-integration closure used in B484 makes them piecewise holonomic on a finite subdivision away from critical parameter values; no bounded-at-infinity coefficient condition follows from that closure alone. Algebraic periods need not themselves be algebraic functions.

Equations(1)–(5) are the native reduction: the frequency problem can be studied using a finite collection of radial weights and the known rational precursor, without replacing the ten-dimensional integral by a point evaluation. All original face-sensitive weak-output contributions are included among the A's. Boundary terms generated by subsequently manipulating(4) must also be retained.

## 4. The exact moment hierarchy and its missing closure

Let Y(z) be a vectorized column of Psi, and absorb the corresponding constant tensor factors into K0,K1,K2. For any one scalar radial weight define

    I_n(lambda)=integral s^n w(s)Y(lambda s) ds.

Because the support stays away from s=0, every fixed integer n is admissible. Direct differentiation gives

    I_n'=K0 I_(n+1)+(K1/lambda)I_n
                       +(K2/lambda²)I_(n-1).           (6)

Each displayed coefficient matrix of this infinite hierarchy is bounded as frequency grows; no norm bound on an infinite sequence space is asserted. That does not make it a finite bounded-coefficient realization. A finite closure must account for the actual relations among these weights and their derivatives, including endpoint terms; a chosen moment cutoff is not such a relation.

There is also an exact Euler-transfer identity. Extend w by zero outside its radial support and regard it as a compactly supported distribution. Then

    lambda d/dlambda <w,Y(lambda s)>
       = -<(s w)',Y(lambda s)>.                         (7)

Distributional differentiation retains endpoint contributions. On a smooth interval [a,b], the same formula reads

    lambda I_0'=[s w(s)Y(lambda s)]_a^b
                         -integral (s w)'Y(lambda s)ds.

One cannot drop the endpoint term merely because the original regulator is fixed. For weights vanishing at particular endpoints it may vanish there, but that requires the actual weight. Distributional form(7) avoids assuming unproved endpoint regularity at critical slices.

The output's external `Psi(lambda)^-1` also differentiates. Its contribution is the right-system `-Psi(lambda)^-1 R(lambda)`. Ignoring this moving initial endpoint changes the output equation. No finite closure with bounded normalized rational coefficients for(4) is established by(6) or(7).

## 5. Exact countercontrol: compact integration can hide a higher-growth solution

This section concerns a scalar auxiliary integral, **not native D2**:

    F(lambda)=integral_0^1 exp(lambda s-s²) ds.           (8)

It is entire and satisfies `|F(lambda)|<=exp(|lambda|)`; differentiation under a fixed compact integral is legitimate. Its integrand solves `partial_lambda H=s H`, a frequency system with bounded coefficients for every s in[0,1]. Retaining the two endpoints gives

    (2D-lambda)F=1-exp(lambda-1), D=d/dlambda.            (9)

Consequently the order-three polynomial operator

    L=D(D-1)(2D-lambda)
     =2D³-(lambda+2)D²+(lambda-2)D+1                    (10)

annihilates F. This proves holonomicity, but the normalized coefficients grow at infinity.

### Minimality, not just one inconvenient equation

The functions F,1,Z=exp(lambda-1) are linearly independent over C(lambda). Otherwise F=A+B Z for rational A,B (the independence of1,Z handles the case of zero F coefficient). Equation(9) would require

    2A'-lambda A=1.

A rational A cannot have a finite pole: its derivative has a strictly higher pole order, which the other term cannot cancel. Thus A would be a polynomial. For every nonzero polynomial A, the left side has degree deg(A)+1; A=0 also fails. No such rational A exists.

The coefficient matrix expressing (F,F',F'') in the independent basis(F,1,Z) is

    [[1,0,0],
     [lambda/2,1/2,-1/2],
     [1/2+lambda²/4,lambda/4,-lambda/4-1/2]],

whose determinant is -1/4. Therefore no rational differential operator of order below3 annihilates F, and(10) is its minimal scalar operator up to normalization.

But `g(lambda)=exp(lambda²/4)` also satisfies Lg=0. By right division in C(lambda)[D], every scalar annihilator of F is a left multiple of its minimal operator, and therefore also annihilates g. If F had any monic finite-order scalar equation with rational coefficients bounded at infinity, the same equation would hold for g. Its first-order companion system would have bounded coefficients on the large positive real axis, so Gronwall's inequality would bound every solution jet by `C exp(C lambda)`. This contradicts g's quadratic exponential growth.

Thus F has **no** scalar annihilator with bounded normalized rational coefficients at infinity. The example rules out the generic implication from entire exponential type and holonomicity, and automatic preservation of the property under compact integration. It does not disprove an exponential sampled lower bound for F itself.

The Gaussian weight in(8) was supplied for this control. No identification with any native algebraic-period weight(5) has been supplied. No inference says that the same obstruction occurs natively, or that all native weights can realize this Gaussian. The native weight structure is precisely the additional information that a successful closure proof must exploit.

## 6. What the bounded-index theorem would require

Shah and Wiener, [Distributional and Entire Solutions of Ordinary Differential and Functional Differential Equations](https://www.maths.tcd.ie/EMIS/journals/HOA/IJMMS/Volume6_2/386850.pdf), pp251–252, Theorem2.17, report the Roy–Shah result: an entire vector solution of a monic finite-order system with rational coefficient matrices bounded at infinity and bounded-index entire forcing has bounded-index components. This supplies a conditional route for the actual output; an arbitrary vector bound alone does not supply the component conclusion. Neither the original precursor nor holonomicity authenticates the theorem's hypothesis for(4). A sampled lower estimate would still require its own quantitative zero-neighborhood/avoidance argument.

The next native step is to assemble or analytically close the radial algebraic-period moment system in(4)–(7), controlling normalized coefficient degrees and all boundary pieces. If closure succeeds, test the determinant and harmonic avoidance on that realization. If it fails, identify the actual native obstructing term. Do not promote the auxiliary Gaussian into a native obstruction or repeat another generic entire-function estimate.

Even a successful stationary linear bound would leave the B457 nonlinear parameterization bridge and nonstationary inverse/convergence obligations. No full L1/L2 or exterior conclusion follows here.

## 7. Verification and accounting

[Probe](../../tests/program-focus/d2_radial_period_probe.py) and [certificate](../../lab/process/d2-radial-period-certificates.json):37 exact controls check mixed Schur coordinates, Jacobian normalization, transformed-ball coupling, density substitution, noncommuting scaled connections, both moving endpoints, Euler integration by parts, Gaussian identities and cyclic determinant, and algebraic-weight comparison. The pole/degree argument, minimal-operator division and Gronwall contradiction are written proofs; finite checks do not formalize them. The native radial reduction rests on the authenticated B482/B484 coefficient types. No actual native period system or lower singular value has been numerically assembled.

The first scratch fundamental-matrix control used an upper entry proportional to z, giving an unbounded connection and correctly failing its boundedness assertion. Replacing that auxiliary entry by1/z supplies the intended rational bounded connection. No native formula or forecast was changed.

Independent T2 review is recorded in the [review](../../lab/process/hostile-reviews/2026-12-21-d2-radial-period-review.md). Outcome UNDETERMINED, forecast Brier .155. Counter485->486, LB319->320; Joint17/Merge16 unchanged. Eight U01 obligations unchanged, zero additions or closures; U03 deferred, E1 unspent/not ready.
