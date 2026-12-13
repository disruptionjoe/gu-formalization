---
title: A joint oscillator witness survives both gauge and second-class reduction
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: BET-JOINT-WITNESS
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Complete one fixed minimal pair with a positive state, current and separate boundary realization on the same reduced oscillator.
actual_delta: ESTABLISHED joint toy realizations in both fixed models; changing one vertex changes the constraint class but not the positive reduced oscillator. Native K95 transfer remains UNDETERMINED.
class_covered: SPECULATIVE finite canonical constrained oscillator pair eta=0,1, with supplied standard oscillator quantization; not a field theory or a K95 reduction.
premises:
- lab/process/lc-joint-witness-preregistration-2026-12-13.json
- explorations/conditional-build/faithful-reduction-2026-12-08.md
source_bridge:
  status: conditional
  reason: No map from native negative derivative covectors or the full D2 canonical constraint/domain system to this finite coefficient pair is supplied.
kill_condition: An incompatible identity defeats the fixed toy joint witness; no alteration of the toy after the test and no native kill inferred.
missing_object: Same-action canonical and readout adapter from K95 negative differentiation directions to a preserved constraint reduction with its domain and boundary current.
---

# A joint witness, with a sharply limited transfer

```yaml
program_target: BET-JOINT-WITNESS
tier: T2
expected_delta: Complete the frozen joint toy benchmark.
actual_delta: ESTABLISHED toy compatibility; native transfer UNDETERMINED.
```

**ESTABLISHED, SPECULATIVE comparator:** both frozen models below reduce to the
same nontrivial positive oscillator. One uses a first-class gauge quotient; the
other uses second-class constraints. Each supports a specified positive cyclic
state, self-adjoint quantum generator, conserved current, and separate
variational endpoint law. This is a known-mechanics calibration, not a new
physical-state rule or a claim of mathematical novelty.

**UNDETERMINED:** transfer to held K95. The negative directions removed here are
canonical coefficient coordinates. The four negative directions of the frozen
GU fermion principal form are **directions of differentiation**. No identification
between these objects has been supplied.

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification: `CONVENTIONAL_COMPARATOR`. This finite constrained-mechanics and canonical
> quantization comparator binds only its stated model. It is not evidence for
> or against Weinstein's source-native mechanism without an explicit typed
> bridge. Read [source-native routing](../../lab/methods/source-native-comparator-routing.md).

```gu-typed-objects
result: joint fixed-pair constraint, state, current and boundary construction
carrier: real canonical R6 with pairs(q,p),(u,v),(lambda,pi_lambda); reduced R2; separate Fock Hilbert completion LAYER=toy BRIDGE=unproved CHIRALITY=N/A
pairing: inherited real quadratic H_eta on R4; reduced Euclidean form; Fock inner product ON=toy_reduced_space
real_structure: real classical variables; ordinary complex conjugation in the supplied quantum representation
grading: oscillator number only, not source chirality or generation grading
action_owner: repository-construction -- two frozen SPECULATIVE toy actions, neither D2 nor W2 nor printed GU
target: reduced canonical readout and separate endpoint traces MAP-TYPE=quotient
```

## 1. Preflight, reuse and criteria

Preregistration and the immutable forecast were published at `f281c2558` before
exact verification. Basis: `4f3a17932`. Counter347 makes LC due; the three active
bets had equal remaining time boxes. The existing reconciliation recommended
this tie choice, subject to readiness. No unfinished Tier1 acceptance was found
in the current continuation/result records. This is one T2 bet run, not a D/E
extension or a new physical choice. No matrix cell or physics-ledger row can
move from this comparator without lane-B rederivation.

[Faithful reduction](faithful-reduction-2026-12-08.md), sections2–6, already owns
the stable positive symplectic control, the moving positive hyperbolic control,
and the incompatibility of using one whole graph for both bulk reduction and
endpoint polarization. Those results are reused. They did not specify the
complete multiplier constraint chains and common represented state/domain plus
separate endpoint realization tested here. The targeted reuse lookup returned
no joint-witness entry; the faithful-reduction and
[wedge-state-quotient](wedge-state-quotient-2026-11-28.md) owners and the bet's
start pointers were read. This is not a whole-corpus novelty claim.

The fixed actions, with `eta` only0 or1, are

    S_eta = integral [p qdot + (v udot-u vdot)/2 - H_eta - lambda c] dt,
    H_eta = (q^2+p^2+u^2-v^2)/2 + eta (u+v)^2/2,
    c = u-v,   s = u+v.

The only change is the `eta s^2/2` vertex. The canonical brackets are
`{q,p}={u,v}={lambda,pi_lambda}=1`. The canonical phase space includes the multiplier
pair, hence dimension6; its primary constraint is `pi_lambda=0`. There are no
higher-derivative variables in this first-order toy. This is not a truncation of
D2's higher-derivative phase space.

Smooth classical histories live on `[0,T]`, `T=pi/2`, with arbitrary supplied
`q(0)=q0`, `q(T)=qT`. Endpoint variations are tangent to the derived constraint
surface. The displayed symmetric ghost potential is fixed before variation.
The state representation in section4 is supplied toy data, not a unique
quantization derived from the action. Two toy action variants, zero GU adopted
choices; no extra D2 realization, density or norm.

**Observer/readout premise:** retain `(q,p)` literally; `(u,v,lambda)` are not
measured outputs of this toy. Reduction must preserve this readout and its
canonical bracket. No demand to retain every ambient mode, no moving readout,
no physical detector claim. The supplied reduced pairing is positive and
conserved. The target requires all obligations together; merely finding a
positive pointwise evaluation state would not pass.

Planning lenses checked complete constraints, endpoint versus bulk roles,
unbounded-operator domains, derivative versus coefficient typing, source
uncertainty and planted omissions. These are correlated planning judgments.
Strongest eligible alternative: positive merge, a different already-registered
completion question. Two-sheet spectral assembly has a larger authentication
and enclosure burden. Neither is consumed by this slot.

## 2. Full constraints, gauge generator and the single-feature change

Starting literally from the first-order Lagrangian, the unreduced Legendre
space has dimension10, with coordinates `(q,p,u,v,lambda)` and their momenta.
The four kinematic primary constraints are
`P_q-p=0, P_p=0, P_u-v/2=0, P_v+u/2=0`. Their Poisson matrix has rank4.
Its Dirac reduction gives exactly the canonical R6 brackets stated above,
leaving the primary `pi_lambda=0`. Thus R6 is the full **canonical** multiplier
phase space after this explicit kinematic reduction, not the unreduced
Legendre space. Counting from R10 below gives the same answers.

Varying `q,p,u,v,lambda` gives

    qdot=p,   pdot=-q,
    udot=-v+eta s-lambda,
    vdot=-u-eta s-lambda,
    c=0.

The total Hamiltonian is `H_eta+lambda c+mu pi_lambda`. Consistency gives

    pi_lambda dot = -c,
    c dot = d = c+2 eta s,
    d dot = c-4 eta lambda.

### eta=0: a first-class chain

There are just two independent constraints, `pi_lambda,c`; all their mutual
brackets vanish and their preservation closes. The gauge generator is

    G[epsilon] = epsilon c + (epsilon dot+epsilon) pi_lambda.

It produces `delta u=delta v=-epsilon`,
`delta lambda=epsilon dot+epsilon`, and leaves `(q,p)` fixed. The ghost equations
transform covariantly, including the multiplier variation. Finite-dimensional
generators are differentiable everywhere; there is no spatial surface term.
Their Abelian bracket closes. No boundary charge survives on the constraint
surface: the endpoint potential evaluated on this gauge displacement is
`epsilon c/2`, which vanishes there. Gauge parameters need not vanish at either
end for the declared endpoint data.

On `c=0`, set `u=v=a`. The pullback of `dq wedge dp+du wedge dv` is `dq wedge dp`,
with null gauge direction `partial_a`. The inherited quadratic form is
`q^2+p^2`, also null along `a`. Quotienting this direction yields `R2_(q,p)`.
Counting the multiplier pair: `6-2*2=2` physical phase dimensions, equivalently
`10-4-2*2=2` from the unreduced Legendre space.

### eta=1: a second-class chain

The independent constraints are

    chi = (pi_lambda, c, d=c+2s, lambda).

The last follows from preservation of `d`; preservation of `lambda` fixes
`mu=0`. Their full Poisson matrix is

    [[ 0, 0, 0,-1],
     [ 0, 0, 4, 0],
     [ 0,-4, 0, 0],
     [ 1, 0, 0, 0]].

Its rank is4. All four are second-class, and the constraint surface is
`u=v=lambda=pi_lambda=0`. The retained variables Poisson-commute with every
`chi`, so their Dirac bracket is exactly `{q,p}_D=1`. The physical dimension is
`6-4=2`, equivalently `10-4-4=2` before the kinematic reduction. There is no gauge quotient in this model; constraint restriction does
the work. The two models are not equated before their constraint chains are
computed.

### Signature and stability in this class

Both bare Hamiltonian Hessians on `(q,p,u,v)` have inertia `(3 positive,1 negative)`.
For eta0 the ghost block is `diag(1,-1)`; for eta1 it is `[[2,1],[1,0]]`, with
determinant`-1`. Both reductions leave `H_red=(q^2+p^2)/2`, inertia`(2,0)`.
One positive and one negative coefficient direction disappear in either case;
the multiplier pair is not counted as an extra energy-bearing pair.

The surviving flow is

    (q(t),p(t))^T = [[cos t,sin t],[-sin t,cos t]] (q(0),p(0))^T.

Its coefficient norm and classical Hamiltonian are conserved and uniformly
control the two retained coordinates. The unreduced eta0 ghost equations have
growing/decaying solutions when treated without the constraint; the constraint
and its gauge quotient remove them in this toy. This is an explicit mechanism,
not an inference from an indefinite sign. It does not remove native John modes.

## 3. Separate, differentiable classical boundary data

The endpoint potential is

    theta = p dq + (v du-u dv)/2.

For eta0, `u=v` and tangent variations `delta u=delta v` make the ghost term zero.
For eta1 both variables and tangent variations vanish. Thus in both cases the
boundary variation is `[p delta q]_0^T`; fixed supplied `q0,qT` kills it.
The reduced bulk is symplectic, not Lagrangian. The two-end fixed-q affine
polarization has dimension2 in the four-dimensional two-end trace space, with
form `-omega_0+omega_T`, and is Lagrangian.

All these endpoint choices are compatible with actual solutions: at `T=pi/2`,

    q(t)=q0 cos t+qT sin t,   p(t)=-q0 sin t+qT cos t.

The classical on-shell action is `-q0 qT`; its differential is
`p(T)dqT-p(0)dq0`, the correct endpoint potential. The actual solution-trace
relation, the graph of the rotation, is also Lagrangian, but it is **a different
object** from the separated fixed-q polarization. Its preservation means that
the evolution carries initial data to this relation; a fixed-time q-line need
not be flow-invariant. Neither a GNS ideal nor the entire reduced bulk is being
called boundary-Lagrangian.

## 4. Positive state, adjoint, generator domain and quantum current

We now use the **same derived oscillator**, with a specified standard
quantization; the quantization and vacuum choice are additional comparator
premises. They are not inferred uniquely from classical constraint counting.
Let `H=ell2(N0)` with orthonormal basis `|n>` and invariant dense algebraic core
`D_fin=span{|n>}`. Define

    a|0>=0,  a|n>=sqrt(n)|n-1>,
    a*|n>=sqrt(n+1)|n+1>,
    Q=(a+a*)/sqrt2,  P=(a-a*)/(i sqrt2),
    K=(Q^2+P^2)/2=N+1/2.

On `D_fin`, the polynomial star algebra generated by `a,a*` represents the CCR
`[a,a*]=1`, with the star realized by adjoints on this common invariant core.
The normalized vacuum functional `omega(A)=<0|A|0>` obeys
`omega(A* A)=||A|0>||^2>=0`. It is cyclic because `(a*)^n|0>` spans `D_fin`.
Its GNS completion is this Fock space: the map `[A] -> A|0>` is isometric with
dense range. This is a positive state on an explicitly represented unbounded
polynomial star algebra; no bounded C*-norm for Q or P is asserted. The GNS
null ideal is not the classical gauge null line or an endpoint polarization.

Define the closed Hamiltonian by

    D(K)={psi: sum (n+1/2)^2 |psi_n|^2 < infinity},
    (K psi)_n=(n+1/2) psi_n.

It is self-adjoint: the coordinate test for the adjoint forces exactly this
weighted-square-summability domain and the same real diagonal action. Finite
sequences are a graph core. The unitary group is explicitly
`(U_t psi)_n=exp(-i(n+1/2)t) psi_n`; it preserves `D(K)` and `D_fin`.
For initial data in `D(K)`, histories are `C1` in H, continuous in the graph norm,
and solve `i psidot=K psi`. Their probability current in this0+1-dimensional
model is `j0=||psi||^2`, with `d_t j0=0`. There is no spatial flux or claimed
four-dimensional energy identity. This quantum norm and the classical energy
are different typed forms, each supplied on the same reduced construction.

For the quantum history action

    S_Q=int [i(<psi,psidot>-<psidot,psi>)/2 - <psi,K psi>] dt,

the actual solution traces obey `psi(T)=U_T psi(0)`. The Green form is
`<psi(T),phi(T)>-<psi(0),phi(0)>` (an overall i does not affect isotropy).
Its restriction to the graph of `U_T` vanishes. If `(x,y)` is Green-orthogonal
to every `(a,U_T a)`, then `x=U_T* y`, hence `y=U_T x`; the graph equals its
orthogonal complement. This proves maximal isotropy, without finite-dimension
counting. Unitarity also cancels the quantum action's endpoint potential for
variations tangent to that graph. On the variational domain use `D(K)` traces;
its H trace completion is the full closed unitary graph. The classical and
quantum boundary spaces are related by the chosen quantization, not identified.

This solution-trace boundary law is a constructive compatibility witness. It
is not an independently derived preparation selector, nor a well-posed
boundary problem selecting one initial state. All oscillator initial states
remain allowed. The vacuum is supplied as one positive state, not selected by
GU or by the endpoint graph.

## 5. Minimal-pair lesson and native first departure

| Obligation | Both toys | Held K95 ownership and transfer |
|---|---|---|
| Complete variational/canonical model | ESTABLISHED finite first-order action and full multiplier phase space | D2 local primitive blocks ESTABLISHED; global canonical/domain realization UNDETERMINED |
| Negative directions | One negative **coefficient** direction in a four-dimensional energy Hessian | Four negative **derivative** directions in the stated frozen fermion principal form; no coefficient adapter |
| Constraints | ESTABLISHED first-class for eta0, second-class for eta1 | Tilt/trace classification UNDETERMINED; mixed-temporal and auxiliary results do not transfer automatically |
| Same positive reduced form | ESTABLISHED inherited oscillator Hessian after quotient/restriction | Same-action physical pairing and reduction UNDETERMINED |
| Positive state/current | ESTABLISHED with declared Fock star/core/domain and cyclic vacuum | Native star/state/domain bridge UNDETERMINED; the literal connection-sharp obstruction retains its class |
| Endpoint law | ESTABLISHED separate classical polarization and quantum unitary trace graph | Internal D2 transmission cancels shared flux; completed exterior/current domain UNDETERMINED |
| Literal readout | ESTABLISHED `(q,p)` survives exactly; ghost variables were excluded explicitly | Native readout compatibility needs its own map; growing modes cannot be discarded by analogy |

The first departure is **before** comparing gauge classes: the toy provides
canonical variables, a primary constraint and a reduction map. There is no
owned identification taking the native differentiation covectors into these
constrained canonical coordinates. That missing adapter is a construction
obligation, not a missing numerical Poisson computation on this toy.

Reuse [physical-state constraints](../../lab/process/work-packets/physical-state-constraints-2026-12-03.md),
[the derivative-direction correction](../../lab/process/elimination-interface-assessment-2026-12-11.md),
[D2 local primitive blocks](d2-primitive-blocks-2026-12-12.md) and
[the native visible-quotient obstruction](wedge-state-quotient-2026-11-28.md).
SC-META-52/53 and LT-SM8/LT-GR6b retain their stated open obligations. No toy
quantization is absorbed into those rows. Requirements(i)–(iii) for GU remain
separate and unclosed. K77 is only an existing control; it is not used here.

**Blocked-packet implication:** the finite logical coexistence benchmark is
supplied. No native D/E or exterior revival trigger is met: no common native
canonical map, domain or current has been constructed. Both first-class and
second-class routes remain conceptually compatible with a positive reduction;
this pair does not rank their likelihood in GU. Further finite oscillator
variants would repeat this answer. A useful successor must introduce a named
owned derivative-bearing constraint/readout bridge, not a fitted toy.

## 6. Verification and postflight

[Exact probe](../../tests/program-focus/lc_joint_witness_probe.py) and
[certificate](../../lab/process/lc-joint-witness-certificates.json):53 grouped
exact controls and6 planted failures detected. Polynomial Poisson derivatives
are cross-checked against gradient-matrix brackets; Euler equations are derived
from the displayed action independently of the consistency-chain formula.
Endpoint solution and generating function are integrated exactly. Fock basis
formulas are checked at symbolic n, with finite-support controls allowing the
support to grow. A finite cutoff is explicitly rejected as an exact CCR model.
The Hilbert-domain and maximality proofs are the arguments in section4, not
inferences from sampled matrices. No Lean formalization or publication-level
independent implementation is claimed.

Specialist acceptance and final process checks are recorded in the
[review](../../lab/process/hostile-reviews/2026-12-13-lc-joint-witness-review.md).
Forecast E/R/U=.80/.05/.15 was a **known-answer replication/construction**
forecast. ESTABLISHED scores0.065; it is not calibration of GU belief. One
attempt, not53 tests counted as independent research attempts. Native scientific
counter347->348; BET-JOINT-WITNESS0->1/24. Matrix, ledger, SOURCE and other bet
results unchanged. Ordinary B selection resumes under the existing rule.

### Plain-English closeout

A positive state, conserved current and boundary law can coexist in a fully
specified control, and gauge reduction is not the only way: the second-class
version reaches the same oscillator. What does the work is the complete
constraint algebra and its compatible readout, not the mere presence of a
negative sign. A positive quantum inner product does not by itself require a positive
classical Hamiltonian; this is joint compatibility, not necessity of the chosen
reduction. This settles the finite joint-witness benchmark but supplies no
K95 reduction: its troublesome directions are derivative directions, and the
canonical bridge is still UNDETERMINED. The most informative next native test
is the same-action derivative-to-canonical constraint bridge, beginning with
the sharp principal structure of the owned D2 primitive blocks under ordinary
B selection; further toy variants do not supply it.
