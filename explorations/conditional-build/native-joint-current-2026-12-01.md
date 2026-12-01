---
title: Native current balance, moving-domain covariance and section pushability
status: exploration
doc_type: structural-result
created: '2026-12-01'
program_target: LB-CLASS
tier: T1
expected_delta: Separate held-data current conservation from joint covariance and identify the missing physical section-response tuple.
actual_delta: All45 normal tensor-frame generators preserve the base principal operator and initial shared graph, but none commutes with the held lower completion. The evolving graph loses24 directions at first order and its remaining21 at second order. Simultaneous coefficient conjugation restores covariance as a comparator; its native geometry realization and a physical bar, energy or section actuator remain unbuilt.
class_covered: K95 completed base-space member on the owned E1920 carrier and imJ graph; constant normal Spin(6,4) tensor-frame action, fixed lower geometry and zero interaction for the exclusion. Independent barred rows on a common smooth core. No full joint gauge-orbit, physical charge or source symmetry classification.
premises:
- explorations/conditional-build/native-graph-preservation-2026-12-01.md
- explorations/conditional-build/native-boundary-current-2026-12-01.md
- explorations/conditional-build/fermion-instability-origin-2026-11-29.md
- explorations/k77-wave2-action-current-riesz-superig-ward-rendezvous-2026-08-04.md
- explorations/conditional-build/k1092-k1091-ward-insufficiency-2026-10-04.md
- lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md
source_bridge:
  status: conditional
  reason: SC-OP-04/05 and source p46 eq9.16-20 support independent fields and a joint Euler grammar. They do not select this K95 completion, its physical bar, full geometry/gauge-domain map or a controllable section excitation. SOURCE K77 remains distinct.
kill_condition: A full-rank commutator map excludes a nonzero conserved constant normal-frame charge for every independent state/row with geometry held fixed; a jointly injective first/second graph-defect map excludes fixed-frame invariance of this moving graph. Neither excludes simultaneous geometry transformations, other domains or full gauge covariance.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Conditional evidence only; source, cell, ledger, pillar and choice-budget verdicts unchanged.
---

# Normal-frame current balance needs the lower-coefficient response

program_target: LB-CLASS
tier: T1
expected_delta: Decide the held-data covariance/domain test and type the section-response gap.
actual_delta: Principal covariance survives the correct tensor action; held lower geometry and evolving graph have exact nonzero defects. Full joint covariance and physical drive remain open.

**GU*; K95(9,5), not source-selected.** The exclusions below concern a
constant normal-frame action while the lower coefficients are held fixed.
They are **not a gauge anomaly, a loss of local Lorentz invariance, or a
falsification of GU**. A frame change and a physical metric deformation are
different operations.

> **GU-COMPARATOR-ROUTING — scope before inference.** This is an internal structural current/domain test. It does not adjudicate a conventional Higgs, generation, chirality or vector-mass mechanism or Weinstein's distinct source claims. Read `lab/methods/source-native-comparator-routing.md` before transport.

```gu-typed-objects
result: fixed-data current and moving-domain covariance discriminator
carrier: E=S128 tensor (oneform14 plus scalar), shared V=S128^12 LAYER=observed BRIDGE=declared-K95-completed-base-space-equation CHIRALITY=S-FULL-DIRAC
pairing: independent row-column duality with fixed base density ON=common-smooth-core
real_structure: rational real Clifford coefficients; physical barred-field reality unselected
grading: oneform/scalar and Clifford grade, not generations
action_owner: repository-construction -- existing first-order independent-bar structural class; no new specific action
target: current balance and shared graph MAP-TYPE=restriction
```

## 1. Outcome and reuse

| Object | Result | Limit |
|---|---|---|
| Correct normal tensor-frame action on derivative coefficients | **ESTABLISHED:** all45 commute with all three base principal matrices. | Spin-only action would falsely suggest a principal defect; it omits the one-form index. |
| Same constant action on held lower geometry | **RULED OUT:** no nonzero generator in that45-dimensional span commutes with L. | Simultaneous coefficient conjugation restores covariance; realization by native geometry variation is unbuilt. |
| Fixed-frame invariance of the evolving imJ graph | **RULED OUT:**24 directions fail at first order; the remaining21 fail at second order. | Graphs transformed together with coefficients survive; no exclusion of moving/partial physical views. |
| Conserved scalar independent-bar pairing | **ESTABLISHED:** the identity insertion has local balance and zero bulk source. | This is neither positive probability nor physical energy. |
| Joint source current/domain law; positively drivable section mode | **NOT MODELED / UNDETERMINED.** | Named tuple in sections5–6; no numerical stiffness, coupling or bound claimed. |

The old K77 even-Ward report already requires the moving compensator response,
and K1092 already proves Ward annihilation insufficient for physical descent.
Those generic lessons are **reused**, not new theorems here. New evidence is
the K95 correct tensor-action comparison, exact45/24/21 ranks and associated
moving-graph compatibility condition. Old mixed-endpoint currents are not
replaced by another endpoint or norm choice.

## 2. The balance identity, before asking for positivity

On the existing base-space smooth core write

    u_t = -sum_j N_j partial_j u + W u,
    p_t = -sum_j (partial_j p) N_j - p W,                  (1)

where W=L+C_A, N_j are the owned constant matrices, and p is an independent
row field. The second equation is the differential dual, not a Hermitian or
physical adjoint. Compact spatial support, or the corresponding zero-flux
boundary/domain condition, is needed for integrated conservation.
For any constant insertion Q the product rule gives

    partial_t(p Q u) + sum_j partial_j(p N_j Q u)
       = sum_j p [N_j,Q] partial_j u + p [Q,W] u.          (2)

Independent odd coefficients keep the displayed order; the variation and Q
are even. This is a coefficientwise identity. On the analytic base-space
interval it holds on the common smooth/H1 core; it asserts no ambient14D
closed realization. A constant Q yields zero RHS for **every independent
row/state jet** iff it commutes with all N_j and W. Special states, rows,
restricted domains and boundary conditions can give zero without that
operator identity.

Q=I passes even for the actual prescribed John coefficients. The conserved
bilinear p u coexists with growing u and decaying dual p. It does not turn
independent bars into conjugate fields or select a positive energy. This
identity is not automatically the source's ad-valued connection current.

## 3. Correct frame action and exact held-data classification

Use the raw Clifford basis gamma_a with gamma_a²=s_a,

    s=(-1,1,1,1,2,2,2,2,6,12,-2,-2,-2,-4).

For 4<=a<b<=13 set q_ab=gamma_a gamma_b/2. Q_ab applies q_ab on
all15 spinor slots. Its tensor-frame extension R_ab also acts on the
one-form slots:

    (R_ab)_ab = s_a I,   (R_ab)_ba = -s_b I,              (3)

in addition to Q_ab. The scalar slot14 has only its spin action.
This normalization is checked by the normal gamma contraction
Gamma R_ab=q_ab Gamma, Gamma zeta=sum_(4..13) gamma_a zeta_a/s_a.
It is a change of normal frame of the scalar/one-form spinor carrier; it is
not a proved source internal-gauge or physical SM transformation.

The exact sparse Clifford computation gives:

    rank {Q -> [Q,N_1]} =45                   (spin-only comparator)
    [R_ab,N_j]=0 for every ab, j=1,2,3        (correct tensor action)
    rank {R -> [R,L]} =45.                                (4)

The final map has1702 scalar Clifford coordinates and45 columns. The
certificate records an explicit nonzero45x45 rational minor. Thus there is
no nonzero constant R in this normal-frame span with an identically conserved
charge (2) at zero interaction and fixed L. This is a stabilizer calculation
for **held coefficients**, not a statement that GU lacks Spin covariance.
L contains the owned section-induced lower completion; it cannot be omitted
or treated as invariant merely because the principal symbol is covariant.
No assumption about the action of R on all source fields is being made.

## 4. Domain compatibility is a separate test

Retain MJ=I, XJ=0, XH=I and I-JM=HX. Every R_ab initially preserves imJ:
XR_ab J=0. For the homogeneous coefficient control U(t)=exp(tL), its evolved
subspace D_t=U(t)imJ is invariant under a *fixed* R exactly when

    X U(t)^(-1) R U(t) J=0.                              (5)

The Taylor coefficients after the initial zero are

    A1(R)=X[R,L]J,   A2(R)=X[[R,L],L]J.                  (6)

The map A1 has rank24. Its kernel is exactly the21-dimensional span of pairs
from {4,5,6,7,8,9,13}; the independent-column minor certifies exhaustiveness,
not only21 examples. Restricted to that kernel, A2 has rank21. Therefore
no nonzero fixed R in the45-dimensional space preserves this evolving graph
for every t in a neighborhood of zero. This does not say each R fails at
every individual t, nor that no time-dependent transported action exists.

Two entire-block witnesses are

    A1(R_4,10)[0,0] = (11/72) gamma_4,
    A2(R_4,5)[0,0] = (gamma_0,2,3,5,12 + gamma_0,2,3,4,11)/288
                     -(5/144)gamma_0,5,11 +(5/144)gamma_0,4,12. (7)

The second coefficient enters (5) with t²/2. Constant spatial modes are not
claimed to belong to global spatial L2. The frozen symbols exp(t(L-iN.k))
are analytic in finite k. A nonzero coefficient at k=0 remains nonzero on
an open neighborhood for some sufficiently small t; smooth compact Fourier
packets then witness failure on the inherited base-L2 domain. This argument
uses finite-symbol continuity, not an operator-norm Taylor series of an
unbounded PDE generator.

**Covariant survivor.** If coefficients and initial graph are transformed
by simultaneous matrix conjugation, G -> S G S^-1, U -> S U S^-1, S=exp(epsilon R), initial
imJ is preserved. In the owned chart ell=U J (M U J)^-1,

    delta ell = R ell - ell (M R ell).                   (8)

Thus the transformed graph is well defined. In (2), the variation
 delta N_j=[R,N_j], delta W=[R,W] cancels the fixed-data bulk change in the
first-order functional. This proves covariance of that simultaneous
conjugation comparator, **not** the full inhomogeneous local gauge law,
source joint Euler identity, or admissibility of a physical intervention.
A background response is precisely what the held-data calculation omitted.

## 5. What joint Euler consistency does and does not supply

For a genuinely gauge-invariant joint action with an invariant common
domain, the integrated off-shell Noether relation (after integration by parts
for admitted compactly supported gauge parameters) is the sum of *all* Euler covectors
contracted with their gauge variations, including geometry/section,
connection, compensator and independent fermion variables. On all equations
it vanishes. Omitting the geometry terms can leave exactly an exchange term
of the form (2); demanding that it vanish separately imposes extra physics.

The source extraction p46 eq9.18–20 supplies a joint residual grammar, not
this complete domain/action/gauge map. The older source audit specifically
separates Xi=D_omega Upsilon from an off-shell Noether identity. The K77
architecture is a provenance-bearing comparator, not a K95 completion.
Consequently this run does **not** declare the current covariantly conserved
by the full GU field equations, nor infer a fermionic CW admission rule.

The missing tuple is now explicit:

    common joint background and actual Euler derivative;
    variation of section, lower geometry, Shiab/reference and connection;
    full gauge generator and common domain/boundary preserved by it;
    physical bar/current and positive-energy interpretation;
    map from admissible physical interventions to those variations.       (9)

Current conservation alone does not select this tuple. The conserved I
control and the old K1092 example make that inference invalid. No new action,
endpoint law, norm or stationary seed has been adopted.

## 6. Is the section pushable?

Joe's note asks about a physical, accessible, SM-coupled, positive-energy
fibre excitation. These are four separate requirements on **one** mode or
response channel. The fact that Y contains metric directions settles none
of them. A section is a metric choice; calling it an observer does not make
its variation an actuator or a new particle.

For a scalar ambient field phi and a section variation h,

    delta(g*phi)=g*(delta phi + h^A partial_A phi).         (10)

For differential forms, use the Lie derivative along a local extension of h;
spinor/tensor identifications additionally require their frame/connection
transport. With the actual contraction M_g there is also (delta M_g)g*Phi.
A coordinated change of fields and section can leave the readout unchanged.
This is a kinematic countercontrol, **not** proof that every h is gauge or an
admissible solution variation. Gauge directions must come from the full
joint symmetry and equations.

| Requirement | Present finding | Exact missing input |
|---|---|---|
| (a) physical rather than a setting | **UNDETERMINED** for an additional section/fibre channel. | Admitted linearized joint solutions modulo actual gauge, and a nonzero gauge-invariant detector response. |
| (b) accessible stiffness/energy scale | **UNDETERMINED.** | Canonically normalized physical Hessian/propagator with dimensional scale and boundary/domain. Fibre DeWitt signature is not a stiffness matrix; a dimensionless growth rate is not an excitation energy. |
| (c) non-negligible SM coupling | **UNDETERMINED.** | Same-action matter input and detector maps, their physical normalization and pole residue. A nonzero native Clifford insertion is not a measured SM coupling. |
| (d) positive-energy drive | **UNDETERMINED.** | Physical Hamiltonian or spectral weight on the admitted quotient and an allowed energy-supplying source. Independent-bar balance and auxiliary transported positivity do not provide it. |

A structural test, once these objects exist, is the gauge-reduced retarded
response chi=R (H_phys)^(-1)_ret B: physical joint Hessian H_phys, admitted
matter drive B and invariant detector R. A pole/continuum feature counts only
with its units, nonzero input/output residue and physical energy sign. This
is a requirement on an existing future completion, not a new chosen action.
The same tuple tests fifth-force, propagation, equivalence and particle
constraints once their observable channel is specified; no numerical bound
or engineering reach follows today. The owned wedge failures remain at
leading-reduction/ordinary-matter scope; they are not bounds on every active
section perturbation.

The negative conformal fibre direction and trace-free (6,3) complement are
kinematic facts. The owned absence of a pure local Weyl identity blocks
calling conformal motion gauge by assertion; it does not prove a healthy
scalar excitation. Likewise the missing Einstein scale cannot be assigned
from this direction's norm. This run establishes no new controllable
engineering channel; it does not establish that GU could have no engineering
consequences through ordinary gravity or other derived sectors.

## 7. Postflight, linkage and next discriminator

- **Verification:** exact rational/Clifford ranks and full blocks, positive
  tensor-covariance control, bilinear/conjugation/section controls; finite
  Lean algebra only. T1 specialist and hostile acceptance is recorded in the
  linked review. No full PDE, action or physical-energy proof is machine checked.
- **Linkage:** same N,L,M,J,H,X explain current exchange and moving-domain
  response (**ESTABLISHED**); no physical K1/K3/K4 closure. The source bar,
  joint geometry equation and drive/readout are **UNDETERMINED**.
- **Close match:** coefficient-frame covariance versus a background held
  fixed; Noether identities versus physical descent. Standard comparator
  structure, not new physics. No imported selection principle.
- **Choices:** no new physical choice family;10/4/net6/0 unchanged.
- **Priority:** one linked LB-CLASS scientific unit202->203; LC is due next.
  Do not extend the held-frame census to chosen new norms/endpoints.
  The source-relevant successor is the variation of the **existing dependent
  lower geometry with the metric section**, with the same current and common
  domain, compared against the full ambient normal-jet bridge. This is also
  the first prerequisite of pushability; adding an actuator cannot substitute
  for it. A specified joint Euler map revives coupled admission. Absent that
  map, use the due discovery bet rather than assert missing means impossible.

## Tilt-block clarification

The [tilt-block annotation](tilt-block-annotation-2026-12-01.md) identifies the first kernel as so(6,1) fixing the three time-space metric directions, with exact equal-negative-weight controls checked against `50bc4e22a`. It does not select a trace-only physical mode or classify discrete stabilizers. The coupled-response hint is conditional future guidance, not a priority, gauge or physical-mode verdict.
