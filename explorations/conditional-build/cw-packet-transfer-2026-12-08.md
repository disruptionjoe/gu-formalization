---
title: Finite-horizon CW packet transfer and its normalization cost
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS
expected_delta: Transfer a local coefficient readout from an ideal shell to spatial-L2 connection packets through the full completed base PDE and bound the cost of spectral narrowing.
tier: T2
actual_delta: Local finite-horizon readout survives strict-CW spatial-L2 packets in the held completed base PDE; narrowing at fixed amplitude costs squared coefficient norm h^-13.
class_covered: Constant positive-Clifford base principal matrices with bounded smooth lower multipliers and a smooth linear shell-packet family; specialization to full completed K95 E1920 over observed R3 and linear all19 CW connection packets over spatial R13.
premises:
- explorations/conditional-build/eve-causal-fg-2026-12-03.md
- explorations/conditional-build/cw-driven-fermion-2026-11-29.md
- explorations/conditional-build/cw-finite-window-2026-12-08.md
- explorations/conditional-build/bet-mass-gap-observed-threshold-2026-11-28.md
source_bridge:
  status: conditional
  reason: Frozen completed base fermion evolution and printed linear connection shell are held constructions; no joint nonlinear ambient domain, physical state, current or detector is supplied.
kill_condition: Failure of base Clifford symmetrization, smooth admitted shell extension or local coefficient error bound stops this transfer in its stated class, not a SOURCE or physical-state verdict.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# A finite observation need not use an infinite plane wave

program_target: LB-CLASS
tier: T2
expected_delta: Controlled spatial packet transfer, with normalization cost explicit.
actual_delta: ESTABLISHED at the held completed-base coefficient scope; physical transfer remains UNDETERMINED.

The previous readout survives replacement of the generalized connection plane
wave by a smooth, spatially square-integrable CW packet, **for a fixed finite
observation interval**. Fermion initial data can also be compactly supported on
the observed base. This uses the full spatially varying E1920 equation, not a
fixed-momentum O8 approximation. It does not produce a solution of the full
coupled ambient fermion/connection system.

There is a cost: in the declared approximation family, holding the local
connection amplitude fixed while narrowing bandwidth h makes its squared
coefficient L2 norm grow as h^-13. Finite normalization at every h is not a
uniform normalization bound as h approaches zero.

```gu-typed-objects
result: local readout transfer through a completed base PDE
carrier: full completed E1920 on observed R3, linear connection packets on spatial R13, coefficient S128 readout LAYER=ambient BRIDGE=held-section-normal-jet-completion CHIRALITY=S-FULL-DIRAC
pairing: derived auxiliary base symmetrizer and coefficient Fourier L2 norms ON=completed_base_PDE_not_full_ambient_states
real_structure: primary-minus real connection quadratures; complex fermion coefficients, K95
grading: base versus normal derivatives, not physical chirality
action_owner: repository-construction -- printed linear connection and completed fermion owners remain distinct
target: packet data to completed PDE solution to local F readout MAP-TYPE=homomorphism
```

For each fixed packet coefficient, the solution/readout map in the typed block
is linear in **fermion initial data**. Its joint dependence on connection and
fermion data is not linear. Auxiliary positivity in this proof is not a physical
bar or conserved current.

## 1. Selection, criteria and reuse

Basis4c558592b, preregistration9f6d51dc3. Regular counter296, no LC due. The
class-level localization theorem below applies to every finite-dimensional
positive-Clifford base system with the stated multiplier/shell hypotheses;
the native checks are a specialization, not a guessed action or automatic
absorption of LC evidence into class C. One run advances296→297 and LB177→178;
bets and scientific matrix cells remain unchanged.

[Fixed criteria](../../lab/process/work-packets/cw-packet-transfer-2026-12-08.md)
precede computation: full E1920, output ball B1, T<=the prior T*, fixed smooth
unit-integral bump, fixed initial cutoff plateau/support, both propagation
signs and all eight baseline-cluster inputs. Forecasts: packet transfer
E/R/U=.75/.05/.20; divergent narrowing cost .90/.02/.08. Two complementary
questions in one run, first named attempts; historical total unknown.

The curated reuse query found no literal match, not proof of novelty. Targeted
reading supplied the base finite-propagation owner, smooth A1 polarization
owner, full shell vertex and joint receiver, and finite-window bound. The
**new step** is their local PDE transfer with a quantitative error condition
and normalization ceiling. No novelty claim is made for symmetric-hyperbolic
estimates, Fourier concentration or Cauchy–Schwarz.

The leading physical boundary/current tasks remain input-gated. A common
variational metric/dual/detector map and interacting ambient normal-jet domain
are not replaced by this coefficient theorem. No exhausted packet is reset.
No stationary seed, physical state rule, ruler variant or boundary choice is
adopted. **Readout premise:** local coefficient F, not an autonomous view or
physical detector. **Property layer:** completed base evolution and local
output, not ambient positive energy or probability.

## 2. Full-carrier base evolution is the correct comparison space

Use the held equation on x in R3:

    dt u + sum_(i=1)^3 Ni di u = [L + epsilon V[a](t,x)]u.       (1)

All1920 coefficients, the owned shape lower L and the full spinor-only vertex
are retained. This is the globally frozen flat, constant-section coefficient
model on R3/R13 used by the packet owner. Freezing only one point or requiring
only a zero first jet of a varying section would not justify this Fourier model. Normal jets are represented by the **held completion**; they are
not evolved by a new ambient equation. Restricting the connection coefficient
to y=0 does not prove compatibility of that completion with interacting normal
derivatives.

The fresh exact calculation verifies on E1920:

    Ni²=I, NiNj+NjNi=0 (i!=j, i,j=1,2,3).

For the faithful auxiliary Clifford adjoint, let NS be the ordered product for
a subset S of {1,2,3}, and define

    G=(1/8) sum_S NS† NS.

The identity summand gives G>=I/8. Multiplication by any Ni permutes the eight
products up to signs, so Ni†GNi=G and Ni†G=GNi. The probe verifies the whole
225-block G and all three identities exactly. This is a derived analytical
symmetrizer, not a fitted physical inner product.

For unit n, N(n)²=I and N(n) is G-self-adjoint. Hence its flux is bounded by
u†Gu and propagation speed is at most1. Bounded multiplication by
B=L+epsilon V[a] gives an L2_G solution on every finite interval: the free
Fourier propagator is G-unitary, and the Duhamel/Picard series converges with
terms bounded by (C t)^j/j!. Smooth bounded coefficients propagate smooth
initial data. The local energy identity and shrinking-cone integration give
the speed-one domain of dependence. With C>=sup||B||_G,

    ||u(t)||_(L2_G) <= exp(Ct)||u(0)||_(L2_G).                    (2)

This permits growth. Fresh checks retain L†G+GL!=0, N10²=-I/2 and
N13²=-I/4. Neither a conserved energy nor a full ambient positive symmetrizer
has been obtained.

## 3. A genuine CW packet near the owned shell

Use orthonormal K95 covector coordinates and eta in R13, with

    N(eta)=sum_(a=1)^13 D_a eta_a²,
    eta0=(10001/400) e4, omega(eta)=sqrt(N(eta)-1/4),
    xi(eta)=omega(eta)e0+eta, kappa=1.

On the closed Euclidean ball K of radius1/100 around eta0,

    N(eta) >= 99939977/160000 > 1/4.

The exact all19 shell inequalities N+1/(4f)>0 hold there for every owned
factor f. Thus omega is real, smooth and bounded away from zero. This is the
chosen-time **linear connection** admission core, not fermion admission.

Use the owned smooth A1 extension

    h_xi(theta_i)=theta_i-D_i xi_i xi/q, q=1/4,
    eta_form=h_xi(theta4) wedge h_xi(theta5),
    beta_a=sum_b D_b (eta_form)_ab gamma_b,
    v(eta)=(1-P(i xi)) beta.

The transverse A1/covariance identity P(i xi)² beta=beta gives
(1+P(i xi))v=0 throughout K. This general identity is reused from the
[smooth-polarization argument](bet-mass-gap-observed-threshold-2026-11-28.md#4-smooth-full-dimensional-packets-not-only-characters)
and the full-domain owner; it is **not inferred from two sampled frequencies**.
Fresh exact controls check the full native symbol and primary-minus real
quadratures at the center and at the preregistered rational rotation toward
base axis2. The latter is within K and genuinely has tangential spatial
variation. No O8 closure is imposed on the perturbed spatial equation.

Fix any nonnegative b in C_c^infinity(B1), integral b=1, once and for all.
For0<h<1/100, set b_h(eta)=h^-13 b((eta-eta0)/h) and

    a_h(t,z)=Re integral b_h(eta) v(eta)
                         exp[i(omega(eta)t+eta.z)] d eta.       (3)

Every a_h is a primary-minus real solution of the printed frozen linear
connection equation, with strict all19 support. At each finite t it is
Schwartz on spatial R13, hence L2. Its conjugate sheet is included by Re.
This is a **linear** connection solution; nonlinear product closure is not
asserted. The limit a0=Re(v(eta0)exp[i(omega0 t+eta0.z)]) is the old generalized
mode.

For bounded |t|<=T and |z|<=S, smoothness on K and
|exp(i alpha)-exp(i beta)|<=|alpha-beta| yield

    sup ||a_h-a0|| <= h [Lv+Vbar(T Lomega+S)].                  (4)

Lv, Vbar and Lomega are the finite suprema of the polarization derivative,
polarization norm and frequency derivative on K. Equation(4) is a local
uniform bound, not global L2 convergence to a plane wave. The native frame
adapter/vertex is a fixed finite linear map. Therefore for its G-operator
norm there is a finite Cp(T,S), independent of h, such that

    sup_(slab) ||V[a_h]-V[a0]||_G <= Cp(T,S) h.                 (5)

The global suprema of V[a_h] are also uniformly bounded, because integral
b_h=1 and v is bounded on K. All constants are computable from the fixed
finite matrices/compact patch; this run proves finiteness and gives(4), not
a sharp numerical h threshold. The printed-shell measure here is the fixed
coefficient Fourier measure, not an inferred physical measure.

## 4. Cut off fermions, then transfer their local response

Let 0<T<=T* from the [finite-window result](cw-finite-window-2026-12-08.md),
R=1. Choose a fixed smooth0<=chi<=1 equal to1 on B_(R+T), supported in
B_(R+T+1). Let X_k:C8→O8 be the owned exact baseline growing graph for k=±1 and J the
owned right inverse of O8. For k=±1 and c in C8, take

    u_init(x)=chi(x) exp(ik x1) J X_k c.                           (6)

This is smooth and compactly supported on the base. It is not asserted to be
jointly physically admitted. With the homogeneous coefficient a0, finite
propagation makes its solution u0 agree on [0,T]×B_R with the full lifted
plane-wave solution. The owned O8 intertwining for L,N1,VR,VI gives exactly
the previously bounded F response there. With ell=1/2500,

    ||F u0(t)||_(L2(B_R))
       >= sqrt(|B_R|) |epsilon| t/(2 ell sqrt8) ||c||2.          (7)

No O8 intertwining for arbitrary spatial packets is required: uh is evolved
on **full E1920** with coefficient a_h. Both solutions have support within
B_(R+2T+1). Here F means F_full=F8 O8 on E1920, and the full
reference solution evolves from J X_k c; it is not assumed to stay in im J.
Let S=R+2T+1, fG=||F_full G^-1/2||2 and
CX=max_(k=±1)||G^1/2 JX_k||2. These fixed finite constants are independent
of h, c and the chosen k sign.
Let C uniformly bound the G-norm of both lower multipliers for
|epsilon|<=1 and0<h<1/100. Applying Duhamel to uh-u0 and(2) gives

    ||F(uh-u0)(t)||_(L2(B_R))
       <= fG |epsilon| Cp(T,S) h t exp(Ct)
                      CX sqrt(|B_(R+T+1)|) ||c||2.             (8)

The source is supported where u0 is, so the **local** coefficient bound(5)
is sufficient; there is no implicit global plane-wave approximation.
Choose h small enough that

    fG Cp(T,S) h exp(CT) CX sqrt(|B_(R+T+1)|)
       <= sqrt(|B_R|)/(4 ell sqrt8).                           (9)

This threshold is positive and independent of c, k sign and epsilon. Then

    ||F uh(t)||_(L2(B_R))
       >= sqrt(|B_R|) |epsilon| t/(4 ell sqrt8) ||c||2,

    integral_0^T ||F uh(t)||²_(L2(B_R)) dt
       >= |B_R| epsilon² T³/(384 ell²) ||c||2².                 (10)

Thus every nonzero cluster input has nonzero local coefficient response for
0<|epsilon|<=1 under sufficiently narrow genuine CW packets. The carrier and
interaction used for the estimate are the same throughout. The inherited
T*≈8.32e-14 coefficient-time bound is conservative and very short. This is
not persistent exponential growth, a useful detection horizon or a statement
in physical time units. No h->0 limit at fixed total norm is claimed.

## 5. Normalization cost is real, and not physical energy

Use the unitary spatial Fourier transform on R13. The positive and conjugate
packet supports are disjoint. Parseval gives exactly

    ||a_h(t)||2² = ((2pi)^13/2) h^-13
                  integral b(q)² ||v(eta0+h q)||2² d q.        (11)

Here /2 is the scalar factor from the two real quadratures, **not** an
exponent13/2 on2pi. The norm is the Euclidean coefficient norm in the stated
orthonormal frame. Since v(eta0)!=0 and v is smooth,

    h^13 ||a_h||2² -> ((2pi)^13/2) ||b||2² ||v(eta0)||2² >0.

Consequently ||a_h||2 grows as h^(-13/2). This is not a defect of the chosen
bump alone. For any coefficient function with Fourier support in a set E_h
of volume O(h^13), Cauchy–Schwarz implies

    ||a_h(t,z)|| <= (2pi)^(-13/2) sqrt(|E_h|) ||a_h(t)||2.       (12)

Maintaining a nonzero local amplitude while shrinking that support therefore
requires diverging coefficient L2 norm. Conversely a uniform L2 budget forces
its pointwise amplitude to vanish at least as O(h^(13/2)). This statement
uses the declared shrinking support class; it does not rule out a broader
packet or a different physical preparation at fixed norm.

No physical energy functional is supplied. The word normalization here refers
only to coefficient L2. The theorem establishes existence at finite norm for
each chosen h, not a uniformly inexpensive preparation or a physical instability.

## 6. Results, verification and continuation

| State | Finding |
|---|---|
| ESTABLISHED | Full E1920 base Clifford algebra, derived auxiliary G>=I/8 and finite-propagation estimate; the lower term remains nonconservative. |
| ESTABLISHED | Smooth strict-CW connection packets are spatial L2 and transfer the nonzero local finite-window readout through the full held completed base PDE. |
| ESTABLISHED | The declared narrowing costs squared coefficient norm proportional to h^-13; a fixed norm budget cannot keep fixed local amplitude in shrinking spectral support. |
| UNDETERMINED | Joint ambient normal-jet/coupled admission, nonlinear connection completion, physical detector/current/energy, long-time packet growth and practical normalization. |

[Exact certificate](../../lab/process/cw-packet-transfer-certificates.json):47
checks. These include full principal/auxiliary G identities, nonconservative
lower and negative normal controls, full shell and frame checks, a transverse
packet direction, strict-core margin, scalar transport and Fourier scaling
controls. The continuum localization and normalization statements are proved
above; finite samples do not certify a continuum by themselves. Inherited
spectral/finite-window certificates are reused with hashes, not freshly
recomputed. [Specialist review](../../lab/process/hostile-reviews/cw-packet-transfer-2026-12-08.md).

The next decision-relevant question for this route is **fixed-budget packet
response**: can a broad, genuinely normalizable preparation produce a useful
finite-time signal with a stated uniform coefficient norm, before making any
physical detector claim? This is distinct from repeatedly narrowing toward a
plane wave. A common variational detector/current and full coupled domain remain
the main physical prerequisites. No SOURCE verdict, ledger grade, pillar,
class-C member, physical choice or priority is changed.

Forecast closeout: both questions ESTABLISHED at scope; Brier .105 and .0168.
First named attempts, two complementary questions in one run; historical total
unknown. Norm/physical-state claims do not follow from these process scores.
