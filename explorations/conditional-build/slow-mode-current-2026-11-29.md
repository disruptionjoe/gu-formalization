---
title: Slow CW inputs and calibrated local-state constraints
status: exploration
doc_type: structural-result
created: '2026-11-29'
program_target: LB-CLASS slow-mode-current; secondary X-P1-P2
tier: T1
expected_delta: Test the uncovered slow-input CW corner and the background-independent positive-state
  premise without repeating prior anomaly or module calculations.
actual_delta: A full-dimensional local L2 bound clears the forced off-band slow-input modal constituent;
  native generalized data expose an unresolved stronger kernel. Local-phase form locality and a calibrated
  three-control PSD exclusion are proved, with single-control and proper-subspace survivors.
class_covered: Selected frozen printed low-Phi K95 kappa12 packet classes; separately the completed K95
  fermion carrier with a fixed closed positive form and specified local connection controls.
premises:
- explorations/conditional-build/cubic-global-check-2026-11-28.md
- explorations/conditional-build/cw-state-lifting-2026-11-28.md
- explorations/conditional-build/compact-invariant-state-2026-11-29.md
- explorations/conditional-build/source-layer-state-closure-2026-11-28.md
- explorations/conditional-build/observer-rule-compatibility-2026-11-28.md
source_bridge:
  status: conditional
  reason: SC-ACT-02 p45 eq9.8 supplies the printed equation, not this nonlocal completion. The completed
    fermion operator, fixed positive form and physical admission of all normal spin-frame profiles are
    not selected by source independent barred fields or SC-FER-06.
kill_condition: Only a full native nonadmissible boundary output would exclude the tested CW completion.
  The three-control PSD exclusion closes a fixed-background form class, not a source-required physical
  rule.
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# Result

Classification: `BRIDGE_OR_SEMANTIC_BOUNDARY`

program_target: LB-CLASS slow-mode-current; secondary X-P1-P2
tier: T1
expected_delta: Test actual slow CW input and calibrated fixed local state forms.
actual_delta: Modal component bound, regular-data seam, local phase locality and conditional control exclusion.

**ESTABLISHED:** a bounded slow signed-modal constituent; a genuine native
generalized-data seam; local-phase form locality; and a three-control fixed-PSD
exclusion with explicit survivor controls. **RULED OUT:** a nonzero full-carrier
fixed form under those three controls. **NOT MODELED / UNDETERMINED:** the full
regular-data cubic norm, nonlinear completion and source physical rule.

Three separate tests: a slow
third input in the printed-system future-boundary construction; locality of
closed state forms under local phases; and a calibrated three-control
positive-form obstruction. Their operators and domains are not identified.

No source, ledger, scientific matrix-cell or pillar verdict changes. SOURCE
and GU* remain INCOMPLETE. No physical rule, action or choice family is adopted.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

```gu-typed-objects
result: slow-input boundary analysis and fixed-form spin-frame calibration
carrier: frozen printed bosonic T*Y tensor End(S128); separate completed (T*Y tensor S128) plus S128 fermion carrier LAYER=ambient BRIDGE=conditional-printed-completion CHIRALITY=S-FULL-DIRAC
pairing: coefficient L2 and closed nonnegative forms, not selected physical Krein quotient ON=declared_completed_carriers
real_structure: K95 fixed conventions; no transfer to K77
grading: bosonic spectral clusters; auxiliary fermion operator grade is not source physical chirality
action_owner: source-print for selected bosonic endpoint; repository-construction for completed fermion test; no new action
target: state-domain and current compatibility MAP-TYPE=intertwiner
```

## 1. Why these tests, and what is reused

Basis `f626e4813e4523624cfca8881b83ad90231c7f61`. The previous cubic
calculation requires a third trace-mode frequency bounded away from zero.
Its canceled inner pole remains canceled. The present slow branch is a=-1,
not the trace a=-12 branch. The completed compact-module classification,
actual Jordan chains and horizontal Dirac quotient are reused, not regraded.
The ordinary local/RS and ordinary-spin anomaly classes are already owned;
a new physical group/symbol/ghost/quotient tuple is needed for another test.

A fixed local positive form is a useful testable rule class. It is not a
necessary property of every source-compatible physical prescription. In
particular, source off-shell connection variations do not entail physical
admission of arbitrary background profiles with one unchanging norm.

## 2. Slow CW boundary corner

### 2.1. Exact scalar kernel and four-invariant integrability

Use positive rates lambda=sqrt(delta_inner), mu=sqrt(delta_out), and third modal frequency omega=+/-sqrt(epsilon), epsilon>=0. The correctly retained inner decay gives

    K(lambda,mu,omega,nu)
      =1/[(lambda-i nu)(mu-i(omega+nu))(mu+lambda-i omega)].

The owned selected-completion cubic identity includes the g0 and g1 forcing terms; this is its potentially dangerous q coefficient. With a=lambda+mu,

    integral_R |K|^2 dnu
      = pi a/[lambda mu (a^2+omega^2)^2].                 (1)

This follows from the elementary convolution identity
`integral [(nu^2+lambda^2)((nu+omega)^2+mu^2)]^-1 dnu
 =pi(lambda+mu)/(lambda mu[(lambda+mu)^2+omega^2])`
and the remaining factor `a^2+omega^2`. It holds for lambda,mu>0. Either sign of omega gives the same result.

The actual invariant measure is

    ddelta_inner ddelta_out depsilon dnu
      =8 lambda mu |omega| dlambda dmu d|omega| dnu.

For 0<lambda<L, 0<mu<M, 0<|omega|<W, (1) therefore yields

    integral |K|^2 ddelta_inner ddelta_out depsilon dnu
      =8pi integral_0^L integral_0^M integral_0^W
          omega (lambda+mu)/[(lambda+mu)^2+omega^2]^2
             domega dmu dlambda
      <=4pi integral_0^L integral_0^M 1/(lambda+mu) dmu dlambda
      =4pi[(L+M)log(L+M)-Llog L-Mlog M] < infinity.       (2)

Use 0log0=0 for endpoint limits. Integrating only at fixed mu can produce a divergent upper bound as mu->0; (2) shows why that does not imply operator failure. Threshold faces have measure zero; kernel truncations converge in this L2 norm by dominated convergence. If all three rates are bounded by R, the square of the bound is O(R), hence this simultaneous-corner kernel tail has norm O(R^(1/2)).

### 2.2. Concrete actual geometry and the fixed-p pushforward

In the (+,+,-) spatial plane at kappa12, put

    p0=(28/3,0,3), q0=(-28/3,0,3), r0=(6,3,3).

The first two inputs are opposite-sign trace a=-12 modes with frequencies +26/3 and -26/3. Their spatial squares are 703/9>36. The third a=-1 branch has Q(r0)=36 and omega3=0. Write S=p+q, J=p+q+r. At the center S0=(0,0,6), J0=(6,3,9), and Q(S0)=Q(J0)=-36: both inner and outer a1 thresholds occur.

For fixed p, use the actual nonlinear map of q,r

    (q,r) -> (delta_i=-Q(p+q)-36,
              nu=omega_1(p)+omega_2(q),
              epsilon=Q(r)-36,
              delta_o=-Q(p+q+r)-36).

In the active q coordinates (e1,eta), the first two rows at the center are

    [[0,12],[14/13,9/26]], determinant -168/13.

In the active r coordinates (e1,eta), the last two rows are

    [[12,-6],[-12,18]], determinant 144.

The full four-by-four minor is block triangular and equals -24192/13. The omega3 square root is **not differentiated**: epsilon, a smooth quadratic function, is the invariant coordinate. The first two frequencies stay nonzero, so nu is smooth.

Shrink convex active patches and all bounded spectator/parameter patches so the derivative stays uniformly close to this invertible matrix. The same segment/inverse argument as the owned quadratic proof gives injectivity in the four active coordinates and one lower Jacobian bound. All 22 remaining q,r spectator coordinates have bounded volume. Thus uniformly in p on its held patch,

    integral_(q,r patches) Phi(delta_i,delta_o,epsilon,nu) dq dr
      <=C_push integral_R4 Phi(d_i,d_o,e,v) dd_i dd_o de dv   (3)

for every nonnegative Phi. The stable third side epsilon>0 is retained; extending domains is only an upper bound after imposing this side. This is an ordinary full-dimensional input-patch statement, not a delta-supported planar model. Small full13D neighborhoods preserve the minor and spectator bounds.

### 2.3. Direct trilinear L2 theorem

Let f1,f2,f3 be arbitrary scalar or finite-vector signed-modal amplitudes in ordinary coefficient L2 on those fixed compact patches. Let the actual matrix numerator n be bounded on the regular descriptor/polarization frames. Define the isolated off-band inner12 and outer-offband constituent

    T(f1,f2,f3)(J)=integral n(p,q,r)K f1(p)f2(q)f3(r) dp dq,
    r=J-p-q,

with 0<delta_i<L^2, 0<delta_o<M^2 and 0<epsilon<W^2. Then

    ||T||_2 <= ||n||_infinity sqrt(C_push) ||K||_(L2 invariants)
                  ||f1||_2||f2||_2||f3||_2.             (4)

Proof: dualize against h(J), take absolute values, and apply Cauchy--Schwarz on the full (p,q,r) space to

    |f1(p)| |K|,
    |f2(q)| |f3(r)| |h(p+q+r)|.

The first squared integral is bounded by (3) times ||f1||_2^2||K||_2^2. In the second, change p to J at fixed q,r; determinant one gives exactly ||f2||_2^2||f3||_2^2||h||_2^2. Apply (2). Bounded finite matrix numerators and polarizations contribute only a constant. Increasing absolute-kernel truncations and monotone convergence establish an actual L2 majorant, then density gives the unique extension. No amplitude derivatives or principal-value prescription are used.

Both signs of the third frequency are covered separately and their finite sum has the corresponding sum of bounds. This is an ordinary L2 signed-modal amplitude result all the way toward omega3=0. It does not equate the sum of modal amplitude norms with the regular center-block Cauchy norm at that edge.

The other q/p terms already present in the owned formula are easier on this off-band modal constituent: multiplying K by s=mu-iomega is bounded on compact patches, while g0/(s-i nu) and the retained inner-decay terms 1/(s+lambda), lambda/(s+lambda) have locally integrable squared kernels under the corresponding actual measures. In particular arbitrary independent off-band pair decay d(S) with modal third input has a bilinear L2 bound: at fixed S the r->(delta_o,epsilon) two-minor is nonzero, and
`integral ddelta_o depsilon /[(mu+lambda)^2+omega^2]`
is uniformly finite for lambda>=0 on compact collars. This is still modal-third input.

### 2.4. Actual slow mode and generalized datum

Use the rational spatial Lorentz map in the probe sending 6sigma1 to K3.
Transport each of the66 transverse A1 two-form seeds beta. The exact native
symbol gives

    v0=beta-P(iK3)beta/12, g=-P(tau)beta/12,
    C3 v0=0, C3 g+P(tau)v0=0.

All66 chains are replayed. For the transported seed indexed[2,10], the actual
polarized quadratic vertex B(u,v)=Phi(u wedge v+v wedge u) and outer null row give

    ell_out B(v0,UF12)=2088960/13,
    ell_out B(g,UF12)=43828992 i/65.

These are nonzero **constituents**, not a claim that the total cubic response
cannot cancel or is unbounded. UF12 is the retained inner residue from the
prior native calculation. The row and residue are transported with the metric,
not fitted to these coefficients. The full Clifford operator is used.

Nearby actual a=-1 signed modal frames are bounded: project transverse seed
directions against xi using the fixed nonzero shell norm36. A convenient even
path is K(omega)=sqrt(1+omega²/36)K3; v±=v_even±iomega g. The regular datum g
has evolution v_even sin(omega t)/omega+g cos(omega t), tending to g+t v0.
Hence bounded signed-modal amplitudes are not uniformly equivalent to general
regular initial data as omega tends to zero.

### 2.5. Exact regular-third-data kernels: a different unresolved theorem

At the third center edge, the regular companion evolution is

    U3(t)=Pi3 cos(omega t)+N3 sin(omega t)/omega,
    N3^2=-omega^2 Pi3.

For regular initial datum y3, the second term depends on N3 y3, which need not vanish at omega0. Put a=lambda+mu and b=mu-i nu. Pairing this evolution with the off-band12 history replaces K by

    K_even=[K(omega)+K(-omega)]/2
      =(ab-omega^2)/[(lambda-i nu)(b^2+omega^2)(a^2+omega^2)],

    K_odd=[K(omega)-K(-omega)]/(2i omega)
      =(a+b)/[(lambda-i nu)(b^2+omega^2)(a^2+omega^2)].      (5)

K_even is covered by the sum of the two modal estimates. K_odd is degree -4 under simultaneous scaling of lambda,mu,omega,nu. Its numerator does not generically vanish. The raw four-invariant squared-kernel test is not finite at the isotropic corner (weighted homogeneous dimension7, squared degree8). This is **not an L2 operator counterexample**: that Cauchy--Schwarz allocation is only sufficient.

A sufficient stronger third-input topology for the proved off-band theorem is

    ||Pi3 y3||_2 + ||N3 y3/omega||_2 < infinity,

since the signed coefficients are `(Pi3 y3 +/- N3 y3/(i omega))/2`. This is a modal/gap weight, not ordinary regular Cauchy L2, and is not selected by the source. Merely saying "smooth polarization" does not remove this distinction.

### 2.6. Inner-center histories must remain in the problem

For delta_i=-rho^2, the regular inner equations are

    q'=p-g0 exp(i nu t),  p'=-rho^2 q-g1 exp(i nu t),
    A0=g1+i nu g0, q(0)=d, p(0)=e.

With s=mu-iomega, their exact transforms are

    Lap(q)=(s d+e-g0)/(s^2+rho^2)
                   -A0/[(s-i nu)(s^2+rho^2)],
    Lap(p)=s Lap(q)-d+g0/(s-i nu).                       (6)

The forced modal kernel factors as

    -1/[(mu-i(omega+nu))(mu-i(omega-rho))(mu-i(omega+rho))].

At rho>0, mu0, omega=rho, nu=-rho, two divisors resonate simultaneously. The basic full squared-kernel integral has a logarithmic divergence near this locus. Again that is failure of one sufficient estimate, not a proved trilinear failure; the structured fibre charts above suggest further room.

For regular third generalized data, the odd kernel of the forced term in (6) is exactly

    -(3mu^2-omega^2+rho^2-2i mu nu)
      /[D(mu-iomega)D(mu+iomega)],
    D(s)=(s-i nu)(s^2+rho^2).

It has degree -4 at the simultaneous zero. Free center e terms similarly produce

    [1/((mu-iomega)^2+rho^2)-1/((mu+iomega)^2+rho^2)]/(2iomega)
      =2mu/[((mu^2-omega^2+rho^2)^2+4mu^2omega^2)].

None of the retained d,e data may be discarded to claim a full completion bound. The off-band signed-modal result (4) clears one genuine previously uncovered constituent; it does not close these regular-center/generalized-data seams.


**Scope of the CW result:** the off-band12/outer-off-band signed-modal
constituent and its independently retained inner decays have the proved local
L2 bound. This clears a previously uncovered actual slow-input edge. It does
not prove a whole cubic completion theorem. Pair13 and23 forcing/center gaps
are checked (required shells -133 and91 are absent from the19-factor set),
but center-side12 histories and arbitrary generalized third data still need
their own full estimate. All algebraic H0/H1 offsets remain part of the full
problem. Nothing here authorizes dropping them or selecting free data away.

A crude isotropic singularity test is inconclusive: scalar square-integrability
fails for K_odd, while the factorized input/output geometry has additional
transversality. A multiscale norm estimate or actual normalized packet sequence,
including all retained histories, is the next mathematical discriminator.


## 3. Local phase invariance determines the form's locality

Let H=L2(R^d,C^n), and let b be a nonnegative Hermitian form closed in
`||u||_H^2+b(u,u)`, with domain D. K=closure_H D may be proper. Suppose every
real smooth compactly supported f and every real s satisfy

    U_sf D=D,  b(U_sf u,U_sf v)=b(u,v), U_sf=exp(i s f(x)).

Then K is a measurable subbundle range E(x), and b is multiplication by a
finite-a.e. PSD matrix G(x) on E(x), with precisely the weighted-integrability
form domain. G need not be bounded, positive definite or uniformly equivalent
to the coefficient norm.

Proof: K reduces all U_sf. The closed-form representative A on K has bounded
resolvent R=(I+A)^-1 P_K on H. Both R and P_K commute with U_sf. Norm
differentiation in s gives commutation with f, then bounded strong
approximation gives every scalar L-infinity multiplier. The finite-multiplicity
commutant consists of measurable matrix multipliers (prove first on finite
cubes, then glue). R has no kernel on K, so its finite-dimensional restriction
to E(x) is positive definite almost everywhere. G=R^-1-I on E recovers the
unique closed form and its maximal domain. This is a position-space use of
the resolvent argument already owned for translations; it is not a novelty
claim or a statement that position and Fourier multipliers are the same.

A sufficient infinitesimal route requires M_f(D) subset D and a skew form
identity on a form core. The closed graph theorem makes M_f bounded for the
form norm; extend the identity and integrate its exponential. A formal identity
on an arbitrary core alone is insufficient. Constant phases are insufficient.
The normalized temporal ifI vertex is owned for the completed operator;
`observer-rule-compatibility` §2 does not identify it with every literal
source eq9.16 convention.

For a **dense full-carrier** form (K=H), fixed-domain exp(tC) form invariance under a constant finite
matrix control C gives C†G(x)+G(x)C=0 a.e. Localization is justified using
bounded sections on finite-measure sets where G and its conjugates are
bounded; no differentiation of an arbitrary unbounded G is needed. Section4
then rules out a nonzero such form admitting all three specified controls.
This corollary does not classify arbitrary proper admitted subbundles,
connection-dependent families or changed currents.

### Two controls against overclaiming

A pointwise Jordan block alone does not exclude a local positive form. For
J=[[0,1],[0,0]], evolution `psi_t=-psi_x+J psi` conserves the closed positive
weighted norm with

    G(x)=exp(-x J†)exp(-x J)=[[1,-x],[-x,1+x²]].

Indeed exp(tJ†)G(y+t)exp(tJ)=G(y). The norm admits all local scalar phases,
and temporal central potentials cancel. Its spatial gradient compensates J.
Thus the old frozen-frequency Jordan argument cannot simply be applied to
G(x). No native K95 survivor is inferred from this comparator.

A gauge-covariant family is also different from fixed-form invariance:

    b_A(u)=||u||²+||(partial+iA)u||²,
    b_(A-df)(exp(if)u)=b_A(u).

For real smooth bounded A this is the usual closed Sobolev form. It changes
when f changes while A is held fixed. A moving physical form may escape the
fixed-rule theorem; its A-dependence then contributes to a varied current.
Source independent bars do not choose this family or a Riesz graph.

## 4. Three actual controls, with calibration

On the completed frozen K95 carrier E=(V* tensor S) plus S, dim1920, the
actual fixed-form vertices C4(T45), C0(T46), C0(T56), where
Tab=gamma_a gamma_b/4 for a,b in {4,5,6}, admit no nonzero common PSD form.
No free M, lower L, frequency, homogeneity or module irreducibility is needed.
The physical necessity of this simultaneous fixed-form requirement remains
UNDETERMINED. The ordinary Dirac control below also fails it.

### Exact reduction to 15 scalar slots

Use the invertible spinor-valued diagonal map

```
D = diag(gamma_0,...,gamma_13,I),    zeta_a=gamma_a u_a.
```

For the exact owned raw symbol A_j, put tau=sum_(a=0)^13 u_a. Direct Clifford calculation gives

```
D^-1 A_j D = B_j ⊗ gamma^j,
(B_j u)_j = nu,
(B_j u)_a = tau-u_a-u_j                 (a≠j),
(B_j u)_nu = u_j-(11/12)nu.
```

This holds for all 14 raised covectors, including the temporal sign. The probe extracts the actual `qraw` and `qinv` AST functions from `tests/program-focus/compact_invariant_state_probe.py` and verifies all fourteen identities over exact rational Clifford blades; it does not run the expensive original module.

Let S_ab be the 15-slot diagonal matrix with -1 in slots a,b and +1 elsewhere. Then

```
D^-1 C D = P⊗H,
P = B0^-1 B4 S45,
H = gamma0 gamma5/4,
H†=H,    H²=I/8;
D^-1 C0(Tab) D = S_ab⊗Tab.
```

Positivity and conservation transport by the congruence `Gtilde=D†GD`. The transpose/congruence is essential; D is not unitary.

### Short radical proof

Let K=rad Gtilde. For a PSD form, `v†Gtilde v=0` implies `Gtilde v=0`. If an X is Gtilde-skew then K is X-invariant.

If `C²v=(1/8)v`, skewness gives

```
0 <= (Cv)†Gtilde(Cv) = -v†Gtilde C²v = -(1/8)v†Gtilde v <= 0.
```

Therefore v∈K. Define `J={1,2,3,6,7,8,9,10,11,12,13}`. Exact scalar arithmetic gives

```
P(e_a-e_b)=e_a-e_b           for every a,b∈J.
```

It follows that `(e_a-e_b)⊗S ⊂ K`. Apply S46⊗T46 to `(e6-e1)⊗S`. Since T46 is invertible and S46 flips slot6 but leaves slot1 fixed, linear combinations isolate `e6⊗S` and `e1⊗S`. All difference seeds then imply `e_a⊗S⊂K` for every a∈J.

Apply P⊗H to `e1⊗S` and discard those eleven already-radical slots. H is invertible, so K contains

```
r⊗S,    r=(11/12)e0+(11/12)e4-(1/12)e5+e_nu.
```

S46⊗T46 separates the e4 component of r. S56⊗T56 separates its e5 component. Therefore slots4 and5 are radical. The exact column identity

```
P e4 = -e0
```

then forces slot0 into K; the remaining r relation forces slot nu. Every one of fifteen full spinor slots is radical: Gtilde=G=0.

The constants are certified exactly; no modular rank, finite-difference null, approximate eigensolve or 1920-square solve is involved.

### Positive and hostile controls

1. **A single C4(T45) does not force zero.** Its scalar P has

   `(x-1)^11 (x²+1)(x²+(11/6)x+1)`

   as characteristic polynomial. The ten difference directions and a five-dimensional block certify this. Define

   `E=(3/11)(P-I)²(P²+(11/6)P+I)`.

   The exact probe proves E²=E, rank E=2, EP=PE, im E=span(e0,e4), and for K0=E^T E, `P^T K0+K0P=0`. Because H†=H, `K0⊗I128` is a nonzero rank-256 PSD form for P⊗H. Transport back by D^-† and D^-1. Thus it is the common temporal/normal rule that fails; the isolated vertex has a survivor.

2. **Horizontal F quotient survives.** The accepted Nov29 result gives `F=3Gamma_H zeta_H−5nu`, `FNj=gamma0 gamma_j F`, `FT_hat=TF`, and `FL=0`. Hence F†F remains a positive horizontal compact-current control. This result does not replace literal q with F or assign physical meaning to that quotient.

3. **Proper admitted subbundles are not covered by the full-carrier no-go.**
   In D coordinates span(e0,e4) tensor S is invariant under all three controls;
   P restricts to [[0,-1],[1,0]], and each temporal compact restriction is
   coefficient anti-Hermitian. The restricted identity is positive definite
   on256 dimensions. Its zero extension to the full carrier need not be
   conserved: the complement is not reducing. The probe also checks that
   the horizontal N1 symbol leaks out of this subspace, so this control is
   not a complete free/interacting physical-state survivor.

4. **Central and restricted compact cases remain separate.** C0(iI)=iI is coefficient-skew. The all-compact no-go does not extrapolate to a single central control or a restricted subgroup/profile lacking the three named vertices. The single-C positive control explicitly detects that overclaim. Existing subgroup/free controls are untouched.

5. **Ordinary Dirac calibration also fails this fixed-coframe normal-spin requirement.** The ordinary normalized raw spin-connection vertex is

   `(gamma0 gamma4/2) T45 = gamma0 gamma5/4 = H`,

   with H†=H and H²=I/8. Its conserved PSD form must therefore vanish. Compactness of the spin-frame generator does not make the normalized normal vertex skew. This is a decisive false-positive control against interpreting the criterion as a general physical inconsistency test. Ordinary internal gauge generators commuting with Clifford multiplication and an ordinary single-time spatial characteristic are different operators; their normalized vertices can be coefficient-skew.

### Source/domain and interpretation boundary

The source-prescription custody note (Nov13, section1) reads the primitive translation module as all `Omega1(Y,ad P_H)` at held g and epsilon. That authenticates off-shell coefficient variations; it does **not** prove that every coefficient profile preserves one fixed physical state/domain/form.

The rendered section9 extraction records p46 eq9.16–20, four distinct barred/unbarred fields, and candidate operator grammar. Independent bars do not supply a positive Riesz graph. The Nov29 note, “Mathematical adjoint graph versus a physical source bar law,” explicitly keeps `ell=psi†G A_time^-1` as a selected mathematical graph, with fixed density and coefficients; it is not the printed source bar prescription.

The normal connection is a spin-frame primitive acting on spinor coefficients with fixed form slots and held Clifford data. A coframe/Clifford transformation, geometric form-index compensation, density change, constrained connection, profile-dependent/moving G, nonlocal form, changed physical domain, or a coupled on-shell construction is a different rule and remains to be tested on its own terms. This result gives an exact burden: a viable positive physical prescription cannot simply declare the three controls to be simultaneous isometries of one full-carrier PSD form.

A local position-dependent multiplication form G(x) under arbitrary smooth coefficient profiles satisfies these finite vertex equations almost everywhere only if the profile-localization/common-core argument is proved. Under that additional argument, G(x)=0 a.e. follows immediately. No such analytic/source bridge is claimed by the finite certificate.


## 5. Source custody, linkage and remaining discriminator

SC-ACT-02 (ASSERTS, draft2021 p45 eq9.8) supplies the printed bosonic endpoint.
The low-Phi K95 freeze, kappa12 and future completion remain declared test
choices. This result does not supply a CW/wedge/fermion intertwiner.
SC-FER-06 (ASSERTS, p51, extraction lines115ff) preserves the source ambient
chirality/form-label collision. The normal-control theorem uses the completed
full-Dirac carrier, not a claim that those labels have been resolved.

The primitive current audit authenticates held-g, held-epsilon, held-Clifford
variation, with independent barred fields. This proves availability of an
off-shell vertex, not that arbitrary profiles act as isometries of one physical
norm. Joint coframe/Clifford motion, constrained/on-shell connections,
profile-dependent forms and nonlocal physical domains require their own
common-domain and current derivation. They are NOT MODELED / UNDETERMINED here,
not ruled out. The source positivity question and entire class C remain open.

Shared objects: retained CW decay and native polynomial descriptor on the
bosonic side; actual normalized vertices and one fixed form on the fermionic
side. No object has been shown to do both jobs. The historical choice budget
10/4/net6/0 retains its original candidate scope; tested witnesses are not
adopted choices. No prediction selected.

## 6. Verification and claim ceiling

The portable exact probe and finite Lean cores check the stated algebra;
closed-form domains and coarea estimates are reviewed mathematics, not fully
formalized. Physical-source necessity remains conditional and unproved. Internal acceptance and exact
hashes are recorded in `lab/process/slow-mode-current.json`. No outside-review
wait, publication, world-novelty claim or source verdict is attached.
