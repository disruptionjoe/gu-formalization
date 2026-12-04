---
title: Closed spatial base leaves the fibre regulator gate
status: exploration
doc_type: structural-result
created: '2026-12-03'
program_target: LB-CLASS
tier: T1
expected_delta: Separate base-boundary effects from the native lower constraint and
  fibre-boundary obligations.
actual_delta: Periodic-base lower constraint formula and exact connected fibre-box
  natural-lift stabilizer; full classification remains open.
class_covered: GU* K95 own-wedge stationary large-|kappa| branch; base R times T3,
  constant background, native volume on fixed independent-coordinate compact fibre
  boxes in the owned nonnull witness neighborhood; formal bulk brackets, no chosen
  trace domain.
premises:
- explorations/conditional-build/dirac-residual-boundary-2026-12-03.md
- explorations/conditional-build/dirac-integrated-chain-2026-12-03.md
source_bridge:
  status: conditional
  reason: Own-wedge construction is not the printed/completed-fermion system; SC-META-52
    does not supply a boundary prescription.
kill_condition: Counterexample to independent-face tangency classification or lower
  canonical elimination invalidates the corresponding statement; no gauge inference
  from Xi=0.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: No scientific cell, source, ledger or pillar verdict; zero
  adopted physical choices.
---

# Closed spatial base leaves the fibre regulator gate

program_target: LB-CLASS
tier: T1
expected_delta: Isolate the base/fibre boundary and sharpen the native lower constraint formula.
actual_delta: Closed-base lower formula and connected box-lift stabilizer, no gauge classification.

**ESTABLISHED at scope:** periodic base-spatial directions remove spatial face terms but leave the native fibre flux and lower-operator computation. The complete connected natural-lift stabilizer of an independent-coordinate fibre box has zero Jacobian: only constant base translations survive (dimension4 before time endpoints; spatial translations dimension3 if endpoint fixation is required). These are candidate rigid symmetries, not proved gauge generators. **UNDETERMINED:** native Omega/chi rank and further chain, lapse/tilt first-/second-class classification, integrable charges and HKT comparison. **RULED OUT in this class:** periodicizing the base alone restoring the unrestricted local lapse/shift boundary symmetry.

```gu-typed-objects
result: periodic-base canonical reduction and fibre-box lift stabilizer
carrier: base metric temporal jets plus retained displacement, K95 own-wedge branch LAYER=ambient BRIDGE=own-wedge-canonical-variation CHIRALITY=N/A
pairing: native real trace/form pairing and finite fibre volume ON=bosonic_canonical_fields
real_structure: primary-minus real coefficients
grading: temporal jets and regulator faces, not physical modes
action_owner: repository-construction -- normalized own-wedge first action
target: formal constraint and boundary tangency conditions MAP-TYPE=intertwiner
```

**GU-COMPARATOR-ROUTING — scope before inference.** INTERNAL_STRUCTURAL_ONLY; [routing](../../lab/methods/source-native-comparator-routing.md). ADM/HKT and Regge–Teitelboim are comparators. No global positive observer or autonomous readout is imposed; properties live on the formal bosonic phase space. No printed/fermion or physical-state transfer.

## Frozen criteria and reuse

Boundary packet wave1/3, scientific count225 before work; no LC due. Source basis b10916f6f. The base control is R_t × T^(n−1), n=3 toy and n=4 full. The native constant-g geometry and base-translation-invariant stationary branch descend. Only bosonic fields are used; no fermion spin-structure choice is being inferred. Keep all C, B_r, A_rs and the native fibre integral. Frequencies are discrete, not bounded automatically: the owned large-kappa estimate still applies only on a fixed bounded spatial-frequency set. Time-endpoint variations are compactly supported for bulk identities. No massless control substituted.

## B0: actual lower formula on the closed base

Write Veff after the owned K elimination and canonical shift as

    Veff = (1/2)<z,Kz> + <Q2_s,L_s z>
           +(1/2)<Q2_s,D_ss Q2_s> + <theta,L_theta z>,
    z=(w,Q0,Q1),   ell=L_theta z.

Here K is the FULL Hessian of Veff at Q2=0, including C,B0,B1,A00,A01,A11 and the C_KK Schur terms. L_s retains the full mixed blocks. The owned Ward identity D L1=0 gives D_s,theta=D_theta,theta=0 (Xi=0 alone would not suffice). Eliminating the six spatial pairs gives

    r_s=p1_s−L_s z,
    H0=p0·Q1−(1/2)<z,Kz>+(1/2)<r_s,D_ss^-1 r_s>,
    H=H0+theta·psi,   psi=p1_theta−L_theta z.          (1)

Since Rm L1=0 and D2 L1=0, the temporal rows simplify further:

    ell_a = (B2_R e_a)† w + (A20 Q0)_a+(A21 Q1)_a,
    U_a=B2_R e_a,     J_w=P_R^-1,
    Omega_ab=(A21)_ba−(A21)_ab+U_a† J_w U_b.          (2)

In operator notation E=A21 restricted to temporal rows/columns and Omega=E†−E+U†P_R^-1 U. For differential entries the first two terms mean the appropriate transpose **and spatial formal adjoint**, not coefficient transpose. Equation(2) is an evaluation of which native blocks enter Omega, not their unevaluated geometric values. B0/B1 and the other lower rows remain in chi through H0; no order is discarded. All U adjoints include the fibre integral.

With ell linear and momentum-independent,

    chi_a=−delta_H0/delta_Q1_a
          −(L_theta,w J_w delta_H0/delta_w)_a
          −(L_theta,0 Q1)_a
          −(L_theta,1s D_ss^-1 r_s)_a.                (3)

Then preservation is chi+Omega theta=0, exactly as owned. The six-pair Dirac elimination leaves the bracket of the remaining functions unchanged. The finite probe checks (1)–(3) against direct Poisson brackets with nonzero lower blocks and nontrivial spatial elimination; it does not pretend those test matrices are GU coefficients.

On a torus, every spatial IBP boundary integral cancels by periodicity. Normal fibre Green terms do not. In particular xi=f(t) partial_0 is periodic in every spatial coordinate, yet Z(y00)=−2 f'(t)y00. At y00=−b this is2bf'(t). Closing space does not remove that face displacement.

**B0 accounting:** the remaining obstruction to unrestricted boundary symmetry is fibre-regulator, not base-spatial. A second, independent obligation is the actual native evaluation of A21/B2 and the lower K,L_s in (1)–(3); it is algebra/analysis still to do, not a missing source formula or a boundary condition alone. Omega/chi are not numerical matrices until the regulator and coefficient integrals are specified. No full lapse/tilt rank, HKT bracket or physical DOF count follows; both classifications remain UNDETERMINED. The existing six-pair bracket rank12 is only a subblock. Trace remains split between lapse and spatial components.

## B1: all connected box-compatible natural lifts

Declare V to be a product of independent intervals in y_ij, with positive widths and nonzero diagonal faces, contained in the same Lorentzian nonnull witness neighborhood. Let A(x)=partial xi(x). The native vertical lift is Z_y=−A^T y−yA. Tangency on the i-th diagonal face requires

    0=Z(y_ii)=−2 sum_k A_ki y_ki.                    (4)

The off-diagonal y_ki vary independently over open intervals on that face. Hence every A_ki=0 for k≠i. Its diagonal value is nonzero, so A_ii=0. Repeat for every i: **A=0**. Off-diagonal faces impose no further condition. Conversely A=0 gives zero vertical lift. This analytic polynomial argument works for n=3 and n=4 and is checked by an exact coefficient-rank solve: n² independent restrictions on n² Jacobian entries, rank9/16 respectively.

On a connected base xi is constant. The connected group is R × T3 on R × T3, Abelian dimension4 (toy R × T2, dimension3). If initial/final base-time faces must be fixed setwise (their time coordinate fixed), constant xi0 is also forbidden, leaving T3. If all transformations must have compact time support, the constant family is zero. Local rotations, boosts, temporal reparametrizations and spatially varying shifts do not preserve this fixed coordinate box. Discrete permutations/reflections depend on box widths/centers and torus lattice; not classified. Do not conflate pointwise Lorentz frame rotations with natural base lifts.

These four rigid generators are **not four local gauge functions**. Without a boundary phase space and degeneracy test they are not first-class. Transformations moving V are not vector fields on its fixed phase space, so they have no automatically defined physical charge there. Their domain-transport flux is

    delta_domain S = integral_(I×T3×partial V) i_(Z_y) L,

a variation/flux expression, not an integrable Hamiltonian charge. The conditional charge variation is i_(Rxi)Omega_phase once a trace domain makes it defined; no value or vanishing charge is claimed. The standard Regge–Teitelboim distinction requires differentiability first ([original paper](https://doi.org/10.1016/0003-4916(74)90404-7)). B3 will retain this obligation.

## Consequence and verification ceiling

Periodic base helps isolate, but does not solve, the gate. B2 must test whether enlarging the regulator symmetry preserves the finite native-volume and witness assumptions. The strongest surviving alternative is a covariantly transported regulator/edge description, which would add boundary variables and a domain law rather than follow from tangency.

Exact toy/full coefficient ranks and full-lower canonical algebra; limited Lean identities; two specialist and one hostile review required for final acceptance. No functional action or HKT theorem is machine-proved. Natural-lift/box argument is signature-independent on an open metric chart; the branch, witness and lower canonical inverses remain K95-specific. Linkage: the same regulator controls covariance and Hamiltonian domain; no positivity, record or Einstein-scale object co-delivered. Choices adopted0; SOURCE, ledger and pillars unchanged.
