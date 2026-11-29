---
title: The native wedge metric row does not remove its imaginary connection sector
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: LB-CLASS
tier: T1
expected_delta: Decide whether the actual primitive metric row eliminates the native frozen growing connection packets.
actual_delta: Coefficient conjugation makes the imaginary connection sector autonomous in the coupled quadratic first action; native lower-matrix frozen growth persists in this sector, so the metric row does not remove all growing packets.
class_covered: Real coefficient-conjugation invariant first own-wedge action on the K95 full primary-minus U carrier, zero matter, unique real analytic large-absolute-kappa native stationary branch, real fixed reference; exact mixed Hessian decoupling and unrestricted frozen Schwartz connection evolution. No full nonlinear or physical-domain claim.
premises:
- lab/sources/source-claim-register.yaml#SC-ACT-01
- lab/sources/source-claim-register.yaml#SC-ACT-04
- lab/sources/source-claim-register.yaml#SC-ACT-05
- explorations/conditional-build/wedge-shiab-action-recheck-2026-11-27.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
- explorations/conditional-build/source-action-coupled-ghost-2026-11-25.md
- explorations/conditional-build/wedge-retained-symbol-2026-11-28.md
- explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md
source_bridge:
  status: conditional
  reason: The own-wedge GU* first action is not source-selected or the printed unit endpoint; the source supplies no physical state/quotient admitting these unrestricted frozen packets. The result tests that declared repair and its actual coupled constraints.
kill_condition: Exclude the assertion that the actual primitive metric row removes every frozen growing connection packet in the Noether-reduced independent system on this real large-kappa branch. No source-GU, all-class-C, kappa1, nonlinear or physical instability exclusion.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
internal_target: OWN-WEDGE-METRIC-REMOVES-ALL-FROZEN-GROWTH
internal_target_verdict: ruled out under the declared real-branch and frozen-state premises
canon_verdict_change: none
---

# The native wedge metric row does not remove its imaginary connection sector

```yaml
program_target: LB-CLASS
tier: T1
expected_delta: Test the actual coupled metric admission of native frozen growing packets.
actual_delta: An exact symmetry removes the mixed metric row in a nonzero invariant connection sector; native frozen growth survives in that sector.
```

## Result and scope

**The metric constraint cannot remove all the growing connection modes already
found in the native wedge repair.** An existing coefficient-conjugation symmetry
makes a whole sector decouple from metric perturbations at linear order. The
actual native connection operator preserves it, including its lower terms,
and the earlier frozen growth proof applies inside it.

This closes the *coupled metric admission* question at the quadratic/frozen
level. It does not prove that these packets propagate in the actual variable
geometry, survive a physical quotient, or represent observed particles. The
nonlinear equations can couple this sector back into the metric. Neither the
large-kappa threshold nor a physical growth timescale is computed.

| State | Finding |
|---|---|
| ESTABLISHED | Exact mixed primitive-metric/imaginary-connection Hessian vanishing on the declared native branch; all connection lower terms preserve that sector. |
| ESTABLISHED | Restricted native frozen growing packets satisfy independent coupled linearized first-action rows after exact Noether reduction, with zero metric and matter perturbations. |
| RULED OUT within scope | Removing every such packet by the ordinary metric constraints in the Noether-reduced system; a fixed finite-loss Sobolev estimate on the unrestricted frozen sector. |
| NOT MODELED / UNDETERMINED | Physical quotient/norm and admitted state space, variable-coefficient propagation, nonlinear closure, kappa1, source selection and observed instability. |

**Weakest unproved physical link:** a source-compatible physical state/quotient
retaining these modes. Variable-coefficient propagation is an additional
analytic burden, not a surrogate for that link. **Source-necessary exclusion:**
absent. **Class-C representativeness:** not established. SOURCE, GU* overall and
the gravity pillar remain INCOMPLETE.

```gu-typed-objects
result: native own-wedge coupled quadratic sector and frozen normal growth
carrier: TstarY tensor full u64_64 with imaginary Clifford grades0,3 mod4 LAYER=ambient BRIDGE=physical_observation_unproved CHIRALITY=N/A
pairing: minus_real_trace_div128 and native K95 form contraction ON=connection_forms
real_structure: primary-minus Lie reality; coefficient conjugation from real Clifford algebra, distinct from spinor reality and Fourier realification
grading: coefficient-conjugation eigenspaces, not physical chirality or generation grading
action_owner: repository-construction existing first own-wedge GUstar action with its own variation and real large-kappa branch
target: actual primitive g(X) mixed Euler row and invariant frozen connection evolution MAP-TYPE=not-a-map
```

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification:
> `INTERNAL_STRUCTURAL_ONLY`; outside the listed particle-comparator families.
> Read [source-native routing](../../lab/methods/source-native-comparator-routing.md).
> K95 is not K77. Full U is not an assumed Sp parent. Primitive g lives on X;
> it is not an independently varied ambient metric on Y. Coefficient conjugation
> is not the emergent quaternionic symmetry, a physical CPT operator, or a
> selected positive inner product. No source2+1, contraction or independent-bar
> convention is replaced.

## 1. Reuse and same-owner premises

**OWNED:** [W2 coupled-ghost §1](source-action-coupled-ghost-2026-11-25.md)
already proves the abstract real/imaginary quadratic decoupling mechanism.
Its W2 coefficients and spectrum do not transfer. Here every applicability
premise is checked for the [own wedge](wedge-shiab-dynamics-2026-11-27.md),
using the complete primitive variation in
[wedge action recheck](wedge-shiab-action-recheck-2026-11-27.md).
This is a new owner transfer, not a new abstract symmetry theorem.

Source custody is inherited from that action audit: draft p44 eq9.4,
pp44–45 eq9.7–9.10 and p57 eq12.4; invariant ingredients pp42–43 eq8.7,
9.2–9.3. They motivate the ingredients, not a source-selected wedge member.
Use the actual corrected first action, normalized by `-ReTr/128`:

    I_w = - integral tr[T(Theta C + C Theta)],
    C = F_B + (1/2) D_B T + (1/3) T^2,
    I_mass = (kappa/2) integral tr(T *_G T).               (1)

The own equation is `kappa T+J+P T+N(T,T)=0`, with real coefficients,
`J=-Einstein_G`, `P=-*^-1{Theta,D_B(.)}` and the owned cubic derivative.
It is not the printed unit endpoint or the W2 operator.

Let sigma conjugate coefficients relative to the **real Clifford algebra**
inside its complexified matrix algebra. This is an algebra involution, defined
independently of a chosen complex matrix presentation; it is not ordinary
entrywise matrix conjugation or a claimed real K95 spinor structure. Clifford
multiplication and normalized trace have real structure constants in this
basis. For primary-minus sharp, a grade-k blade has sharp sign
`(-1)^(k(k+1)/2)`; conjugation of scalar i supplies the other sign. Thus the
real Lie carrier decomposes orthogonally as

    E_plus  = real grades 1,2 mod4,   dimension 8128,
    E_minus = i times grades 0,3 mod4, dimension 8256.    (2)

One-forms multiply these dimensions by14. This is the full U carrier, without
an additional reality/Sp restriction. The real trace/form pairing is
nondegenerate on each sector: mixed terms have zero real trace, and the full
pairing is nondegenerate. Indefinite is not positive.

Native B, its spin-LC variations, Theta, metric/Hodge/frame coefficients and
real reference density are sigma-fixed. No bare i occurs in (1).
Consequently the real action is invariant under sigma acting on the connection
variables (and epsilon when varied). Real primitive metric variations preserve
this property. This remains true for each original local density term,
including terms containing derivatives and boundary variations; it does not
use a fibre integration by parts or a cancellation between chosen moments.

The invariant finite-dimensional branch equation is
`T+h[J+PT+N(T,T)]=0`, `h=1/kappa`. Sigma preserves its invariant space, fixes
the source and commutes with its residual. The owned implicit-function theorem
gives a unique branch through T=0. Sigma(T(h)) is another such branch, hence

    sigma(T_w(h)) = T_w(h)                              (3)

for sufficiently small real |h|. This is a property of the already-built
branch, not an imposed state or extra choice.

## 2. Actual primitive metric and other coupled rows

General reused lemma: if a real C2 action is invariant under a linear
involution sigma and its background is fixed, then its Hessian H obeys
`H(sigma x,sigma y)=H(x,y)`. For x even and y odd this gives
`H(x,y)=-H(x,y)`, so `H(x,y)=0`. This also holds as a bilinear differential
expression; here it is seen directly in the local density by taking the real
trace of one imaginary coefficient and otherwise real factors.

Apply it at (3). A metric variation p=delta g(X) is even. At epsilon=1 and
fixed primitive varpi the actual variation has `delta T=0` and
`delta B=(D_g A0)[p]`; moving Clifford frames, Hodge and reference terms are
real too. Thus every part of the **actual** mixed g/imaginary-T Hessian vanishes,
pointwise before the fixed fibre reference integral. No argument from counting
metric rows, arbitrary ambient G variations, or the flat T=F=0 comparator is
needed. The same vanishing holds against every real connection perturbation.

Set delta g=0, delta T_plus=0 and take a solution in E_minus. The linearized
metric and real-connection rows are zero. Epsilon's Noether row is redundant:
`E_epsilon=D_A E_T`; linearizing at a stationary background gives zero whenever
the connection row does. At zero fermion background, mixed matter/boson
Hessians vanish because the matter action is bilinear in the independent
fermion/bar variables. Setting both matter perturbations zero solves those
rows. This is the declared first action and its zero-matter extension; it is
not a result about arbitrary additional action pieces.

**Freezing convention:** eliminate the redundant epsilon equation by its exact
Noether identity **before** freezing the independent connection, primitive
metric and matter equations. The resulting frozen diagnostic is the
*Noether-reduced coupled system*. Its epsilon row, if displayed, is the
Noether prolongation of that frozen system. We do not claim the same packets
solve a separately frozen, fully expanded higher-order epsilon row: freezing
and differential composition need not commute. For example,
`D(D+a(t))=D²+a(t)D+a'(t)` with a(t)=t at t=0 contains a unit zeroth term,
whereas `D freeze(D+a)=D²` does not. The constant mode separates these tests.
For actual variable-coefficient solutions the exact Noether identity remains
valid; such propagated solutions have not been constructed here. This
qualification changes no native mixed-metric cancellation and adopts no
physical domain or gauge-quotient prescription.

**Important distinction:** mixed-row vanishing is an exact local statement
along this native branch, even with variable coefficients. The growing
solutions below are only solutions of the *frozen* invariant connection
operator. We do not turn that exact decoupling into a native propagation proof.

## 3. Nonzero restricted symbol and actual lower terms

By action invariance, the connection Hessian preserves (2). So do its
principal symbol and native zeroth matrix

    C_minus(zeta)=P_minus(zeta)+C0_minus,
    C0_minus=kappa I+N_Tw|E_minus,
    C0_minus/kappa -> I.                               (4)

The full [retained-symbol theorem](wedge-retained-symbol-2026-11-28.md)
is reused, not recomputed. Complex orthogonal transport preserves every
Clifford grade, hence the complexification of E_minus. Restricting a
semisimple operator to an invariant subspace preserves semisimplicity.
The restricted original pairing is nondegenerate and P is pairing-skew, so
its nonnull kernel and complementary range are nondegenerate as before.
The closed-time algebraic constraint reconstruction in
[kernel-constraint §§1–3](wedge-kernel-constraint-2026-11-28.md) restricts too.

There is nonzero restricted principal rank. The **own-wedge** grade3/4 block
already supplies a transverse four-blade Z and

    U_a = (i/2)[gamma_a,Z],  V=U c(tau),
    P_tau U=-6V,  P_tau V=-6 q(tau) U.                 (5)

These lie in E_minus. Formula (5), not a full census, is enough. The new exact
control also uses zeta=4 tau+5i nu, with both tau and normal nu negative,
Z transverse to both. Then q=9, P²U=324U and

    a=18U-PU !=0,  (18I+P(zeta))a=0.                   (6)

Every sparse wedge connection row vanishes. This mass-plus-principal control
calibrates nonzero growth; it does **not** replace the actual N_Tw by zero in
the theorem.

## 4. Restricting the existing native growth theorem

Let r_minus be the nonnull complex rank on E_minus. It is even and positive.
All larger minors vanish identically; semisimplicity at zero and covariance
under zeta -> sqrt(q)e imply the top determinant coefficient

    [z^r_minus] det(I+zP_minus(s tau+i nu))
        = c_minus (1-s²)^(r_minus/2),  c_minus !=0.      (7)

The rotation e to -e preserves the grade sum, pairing nonzero eigenvalues.
No invariance of the small U,V block under native lower terms is assumed.
Apply precisely the two-limit proof of kernel-constraint §4 to
`A_k=C0_minus/kappa`: first take sufficiently large |kappa| so the top
coefficient remains nonzero on circles |s∓1|=1/4; then at that fixed kappa take
large rho/|kappa| so the full normalized determinant approximates it there.
Rouche retains roots in the positive disk with

    Re(s)>3/4,  growth Re(rho s)>3rho/4.                (8)

The algebraic K row is reconstructible and the R component nonzero. These
solve all frozen connection equations **inside the invariant odd sector**;
section2 therefore supplies the other independent coupled linearized rows with zero
metric/real-connection/matter perturbations.

Reuse kernel-constraint §5's Fourier packet proof. In a real basis `i gamma_I`
of E_minus, Fourier amplitudes are complex coordinates. Conjugate amplitudes
at opposite spatial frequencies produce real Lie-algebra fields. This Fourier
realification is separate from sigma on the complex matrix algebra. Smooth
compact Fourier bumps near rho nu produce Schwartz packets; any fixed finite
initial spatial/time derivative loss costs a polynomial in rho, while (8)
grows exponentially. The unrestricted constant-coefficient R13 test problem
therefore has no fixed finite-loss Sobolev estimate even after these independent
coupled rows. No global native fibre, position-weighted norm or physical norm
is asserted.

## 5. Controls, limits and next discriminator

The exact probe checks all primary-minus grades and dimensions, nonvacuous
own-action mass/linear/quadratic/cubic density parity fixtures, mixed real
trace cancellation, a freeze-versus-composition countercontrol, the full sparse grade3/4 symbol and growing/conjugate
mass-pencil solution. A coupled finite matrix control preserves the odd block;
a symmetry-breaking mixed term activates the metric row, showing why the
hypothesis matters. Existing opposite-sign stable/unstable controls are reused
from kernel-constraint. Lean checks the finite symmetry, invariant-subspace,
branch-uniqueness and algebraic cores. Native differential applicability,
Rouche and packet estimates remain reviewed prose, not Lean-certified PDE.

An even action need not preserve the sector nonlinearly: the simple control
`g²+u²+g u²` has zero mixed Hessian at u=0 but a real g row sourced by u².
The same possibility remains here. Full-U gauge transformations may mix the
chosen coefficient frame; this is an action/frame symmetry result, not proof
of physical cohomology or a positive norm. No physical ghost credit follows.

| Shared object | Co-delivered item | Still missing |
|---|---|---|
| Own wedge action and real branch | Actual metric admission, no new action/reference | Physical gauge/quotient and nonlinear closure |
| Native indefinite normal symbol | Coupled frozen growth, constraint reconstruction | Variable-coefficient and global-domain propagation |
| Same real reference and current owner | No tuning of the fibre weight needed for decoupling | Source-selected state and observable bridge |

The next useful step is a **same-owner physical/state admission discriminator**
(or a controlled variable-coefficient packet transfer if it changes that
admission question). Repeating metric-row removal, the frozen symbol census,
or spatial L2/Schwartz regularity alone adds nothing. A moderate-growth,
tempered or passive class must name the actual representation, time/domain
condition and physical pairing; spatial Schwartz packets already pass mere
spatial temperedness. Nonlinear one-sided completion is not supplied here.

The user's three-lens pool remains a hypothesis pool. **OWNED:** the local
K constraint is algebraic, so a generic DAE-index re-audit does not yet beat the
state gate. **LITERATURE:** Plancherel is a spectral decomposition, not a finite
invariant position-space volume; an actual reference/regularization bridge
would still be needed. **SPECULATION:** automorphic, Arthur, indefinite-theta,
passive-termination or arithmetic-quotient choices are not adopted.

No new action, physical choice family, reference, source-selected prediction,
policy or schedule. Historical10/4/net6/0 remains bookkeeping, not a rigorous
minimal-parameter count. No source, class-C, canon or physics-ledger verdict
changes. No novelty or publication claim.
