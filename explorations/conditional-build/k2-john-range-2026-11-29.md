---
title: A John transform lifts to the frozen native equation but exact John range excludes its global L2 states
status: exploration
doc_type: structural-result
created: '2026-11-29'
program_target: LB-CLASS
tier: T1
expected_delta: Test an actual John-range representation and its native polarization, mass and CW-domain compatibility, rather than identify signatures or half-ranks.
actual_delta: An injective Schwartz-source John transform lifts to nonzero smooth native A1 solutions using a spectator character. No nonzero full native solution satisfying the same componentwise John equation lies in global spatial L2. CW-to-view identification remains unbuilt.
class_covered: Frozen constant-coefficient selected complex low-Phi K95 printed operator with nonzero kappa on R14; exact componentwise John/Q22 equation on fixed axes0,1,2,10; distributional local solutions versus continuous-time global spatial L2 on R13.
premises:
- explorations/conditional-build/cw-fullsystem-domain-2026-11-27.md
- explorations/conditional-build/cw-state-lifting-2026-11-28.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
source_bridge:
  status: conditional
  reason: SC-ACT-02 draft p45 eq9.8 does not select this low-Phi real form, fixed affine incidence, Fourier spectator, physical state domain or observation transform. Section contraction is not line integration.
kill_condition: Failure of the native scalarizer, exact Q22 identification, A1 polarization or global L2 premise invalidates the corresponding statement. Only the named exact-John class is excluded.
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: INTERNAL_TARGET
canon_verdict_change: none
matrix_or_ledger_effect: Scoped LB-CLASS representation and domain boundary; no source, physics ledger, matrix-cell or pillar verdict change.
---

program_target: LB-CLASS
tier: T1
expected_delta: See declared frontmatter.
actual_delta: See declared frontmatter and three-state return below.

# Tomographic representation is possible; the physical bridge is not supplied

**ESTABLISHED, GU* frozen class:** an explicit John transform of lower-dimensional
Schwartz data can be lifted to nonzero solutions of the full held native linear
operator, with a nonzero spectator Fourier frequency. The transform retains the
encoded scalar source information.

**RULED OUT, scoped:** a nonzero full native solution that simultaneously obeys
this exact componentwise John range equation and belongs to the current global
spatial L2 state space. This holds even with arbitrary spectator dependence.

**NOT MODELED / UNDETERMINED:** a transform whose range is the actual CW state
space; an intertwiner to physical section readout or partial positive views;
curved/interacting, massive-range or changed-domain transforms. No claim about
all tomography, all GU, or the nonexistence of observers follows.

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`; [routing](../../lab/methods/source-native-comparator-routing.md).
> A line integral is a mathematical comparator, not GU's section contraction.
> K95 is not K77; signature agreement is not operator or observable agreement.

```gu-typed-objects
result: John-range native lift and global-L2 incompatibility
carrier: frozen K95 complex TstarY tensor End(S128) LAYER=ambient BRIDGE=declared-John-and-A1-lift CHIRALITY=S-FULL-DIRAC
pairing: auxiliary global spatial L2 norm only; no physical positive/conserved form ON=declared-Cauchy-domain
real_structure: K95 (9,5), fixed orthonormal frame, complex field then real quadratures
grading: Clifford degree for injectivity; no physical generation or chirality grading
action_owner: repository-construction -- held printed low-Phi linearization
target: transform image versus native equation and Cauchy domain MAP-TYPE=intertwiner
```

## 1. Preflight, reused owners and declared outcomes

Base b9a0e526aa208452877af563474775eb4f3602ff. Due discovery slot completed
separately; this is the directed LB-CLASS test at counter176. One bounded wave,
with two specialists, hostile review and finite Lean cores. The strongest
alternative is the physical current/readout bridge for partial moving views.
Both address K2/K4 but only this test has a cheap fully specified transform.

OWNED: the full low-Phi scalarizer, A1 polarization block, CW Cauchy domain,
constant half-rank and prior partial-view information results. LITERATURE:
John's transform and range equations. SPECULATION: their identification with
GU's observers or the origin of extra negative directions. No self-sufficiency
of individual views, global positive observer, conserved positive norm or
unchanged literal readout is assumed by the mathematics below.

Outcomes in advance: a native lift earns only a representation result; an
admissible range plus actual readout intertwiner earns the K2 bridge; a domain
mismatch excludes its stated class; missing maps stay UNDETERMINED. Source
physical admission and observation identification are the weakest links.
This is a fixed frozen realization, not a representative-width theorem for C.

## 2. The calibrated transform and native coordinate identification

For f in Schwartz(R3), set

    Rf(u,v,a,b)=integral_R f(u+a r,v+b r,r) dr,
    J=partial_u partial_b - partial_v partial_a.

Differentiation gives J Rf=integral r(f_XY-f_YX)dr=0. A fixed parameter weight
w(r) also gives this identity whenever the derivatives/integrals converge.
With u=x+t, b=x-t, v=y+s, a=y-s,

    Q22=-partial_t²+partial_x²+partial_s²-partial_y² = 4J.        (1)

Take native axes(t,x,s,y)=(0,1,2,10). These are four actual orthonormal axes of
the held K95 (9,5) symbol. They are **not** four source-selected observer
coordinates. The Gaussian control is

    R exp(-X²-Y²-r²)
      =sqrt(pi/(1+a²+b²)) exp[-u²-v²+(au+bv)²/(1+a²+b²)].

The exact probe checks (1), the Gaussian and native sparse lifts. Fourier
transformation in u,v gives

    Fourier_uv(Rf)(xi,eta,a,b)=Fourier_f(xi,eta,-a xi-b eta).

For (xi,eta) !=(0,0) the last argument takes every real value; continuity fills
the missing axis. Thus R is injective on Schwartz sources. This does not say
its image is all ker J: range/decay conditions and geometry still matter.
The theorem is standard integral geometry; see
[Krishnan et al., range characterization](https://arxiv.org/abs/1909.07682).
We use the explicit proof, not a claimed transfer of their full range theorem.

## 3. Direct unshifted range cannot solve the massive native equation

Write the frozen native operator as L_k= k+P and reuse the owned two-sided
scalarizer

    L_k B_k = B_k L_k = d_k(Box) I,
    d_k(q)=k² product_(a in A)(k²-4a q),
    A={1,12,22,30,36,40,42,-1,-2,...,-12}.

In particular d_k(0)=k^40 !=0. If L_k T=0 and Box T=0, then
k^40 T=0, so T=0, also for distributions. This excludes the direct
spectator-independent John output and constant-coefficient differential
polarizations that preserve its full Box=0 property. It is not a principal-
symbol obstruction: dropping the nonzero zeroth-order k loses the argument.

## 4. A nonzero full native lift survives with spectator momentum

At k=12 choose positive spectator leg4 and seed

    b=theta6 gamma7-theta7 gamma6,
    psi=exp(i6 z4) Rf(t,x,s,y).

The seed is in the owned transverse A1 block for every covector supported on
legs0,1,2,10,4. The exact block identities give P²(b psi)=-4 Box(b psi).
They hold on the dense nonnull covectors and extend polynomially to null ones.
Since Box psi=-36 psi, define

    T=(12-P)(b psi),        (12+P)T=0.                          (2)

P maps this seed's Clifford degree1 to degree2. The degree1 part of T is
12 b psi, so (2) is nonzero when Rf is nonzero and retains its injectivity.
This is a genuine full-operator solution construction, not merely a scalar
solution or a signature coincidence. The wrong spectator frequency5 gives
residual44 b psi; it is an exact negative control. The certificate tests three
actual polarizations, including a negative-normal active covector, against
both the nested native Phi and compact-symbol implementations.

No spectator compactification, physical domain or state rule is adopted.
Real quadratures can be taken because the held equation has real coefficients.

## 5. Exact John range and global spatial L2 are incompatible

**Theorem.** Let k !=0, and let T be a distributional solution of L_k T=0 on
an open time interval times R13, with T continuous into spatial L2. If
Q22 T=0 componentwise for the fixed splitting above, then T=0.

**Proof.** Write Box=Q22+Box_perp. The spectator operator involves only the
remaining ten spatial-Cauchy variables (some have negative K95 signs); it
commutes with Q22. The scalarizer gives d_k(Box_perp)T=0. Taking the partial
Fourier transform in those ten variables, the support lies in

    union_(a in A){ eta : r_perp²(eta)=-k²/(4a) }.              (3)

Each is a nonzero level set of a nonconstant nondegenerate quadratic
polynomial, hence has Lebesgue measure zero. The finite union also has measure
zero. An L2 Fourier function supported there vanishes almost everywhere.
The distributional equation in time gives this for almost every time, and
continuity supplies every time. QED.

This also excludes smearing only along a fixed spectator shell as an L2 repair.
The explicit character in (2) has precisely this singular Fourier support.
The argument does not assert that its active John data are L2; none is needed.
The domain is crucial: local smooth fields, distributions, compactified
spectators, or a transform with a **massive/variable** range equation are outside
this theorem. Such changes would require their own source/domain justification.
The current ordinary CW modal Sobolev spaces are L2-based, so they inherit this
intersection result. We have not excluded all nonlocal CW-to-view maps.

## 6. Half-rank and the two different constraints

The owned half-rank uses the descriptor algebra **and the native kernel
multiplicity argument** in cw-state-lifting §3. On a cluster of rank2r,
N²=delta I and trace N=0 give two dimension-r eigenspaces away from threshold.
At threshold the additional owned rank calculation gives ker N=im N with
size2 Jordan blocks; square-zero and trace-zero alone would not prove that.
The compatible-state map has rank r throughout. A2-by2 exact control and Lean
finite identities illustrate this; no new dimension census is credited.

That is a per-frequency compatibility rank in the full native carrier.
John's range is a function space with an incidence relation. A numerical
half-rank agreement would not identify these objects. In (2), the scalar source
has been encoded, but18 other native factors and variable spectator momenta
have not been represented. No equality between transform range and CW domain
is established. Craig–Weinstein itself distinguishes bulk well-posedness from
higher-codimension determination; see [the paper](https://arxiv.org/html/0812.0210v3).

## 7. Priority return and linkage

| Proposed identification | Disposition after this test |
|---|---|
| Extra negative directions can occur in transform consistency equations | ESTABLISHED in the comparator; (2) gives a selected native formal lift. |
| CW is this John's range condition | RULED OUT as equality on the declared global L2 exact-John class; general identification UNDETERMINED. |
| GU fields are all observers' projections of one lower-dimensional object | NOT MODELED by an owned physical map. |
| ADM constraints or a superspace/WKB branch provide that map | UNDETERMINED; needs a typed canonical/quantum map, not matching names. |

Shared objects: printed P, native A1 block, CW domain and half-rank. K2 obtains
a formal representation with an exact domain boundary. K1 causal records,
K3 Einstein reference and K4 physical pairing/current are not co-delivered.
No new choice, action, prediction, source-selected law or physical observer is
credited. Historical10/4/net6/0 grouping is unchanged in its original scope.

This exhausts the cheap exact-John test. **Priority stays with physical
current/readout on admitted partial views.** A future K2 promotion needs a
concrete massive-range or spectral transform on the owned Cauchy space **and**
a source-section/readout intertwiner. Do not repeat signature or half-rank
matches, or widen transform families without one of those discriminators.
The ADM/WKB framings remain comparison notes; no priority promotion from them.
Counter176→177, LB-CLASS89→90. No ledger, source or pillar verdict changes.

## Verification ceiling

29 exact symbolic/native controls; finite Lean algebra in JohnRange.lean;
reviewed transform, distribution and L2 arguments. Lean does not formalize the
integral transform, full native Clifford decomposition, measure-zero theorem,
function spaces or source applicability. Internal agent review is not external
expert certification. This is a scoped class result, not a novelty claim.
