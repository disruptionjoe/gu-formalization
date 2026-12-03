---
title: Ambient normal Green terms do not repair the direct form bar at the owned split reference
status: exploration
doc_type: structural-result
created: '2026-12-03'
basis_revision: a41c6669a1558fd49c57ea5b14adee437e4aeccc
program_target: LB-CLASS
tier: T1
expected_delta: Determine whether restoring normal derivatives and the owned density jet cancels the direct-bar lower Green witness.
actual_delta: The coherent ambient divergence cancels against the owned density gradient at the section; the torsion insertion retains the nonzero -gamma_(2,4,11)/4 defect. Ambient restoration alone fails for the direct tensor bar at this reference.
class_covered: K95 primary-minus full E1920 completed operator, unit channel weights, metric-spin split reference F=U=0 with B_n=0 and density first jet df=H, constant direct scalar relative weight; local ambient compact-support formal identity. Not a global closed-domain or physical-current classification.
premises:
- explorations/conditional-build/native-john-real-form-2026-12-03.md
- explorations/conditional-build/bet-2plus1-unitary-dual-closure-2026-11-27.md
- explorations/conditional-build/local-dual-closure-second-fundamental-form-2026-11-24.md
- explorations/conditional-build/bet-2plus1-evolution-complement-2026-11-27.md
source_bridge:
  status: conditional
  reason: Held K95 completed reconstruction and split reference; no source-selected physical bar or ambient boundary law. Source K77 is not identified with this class.
kill_condition: A nonzero ambient local formal defect at the section excludes formal selfadjointness on a neighborhood admitting arbitrary compactly supported full fields with this bar and reference.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Evidence and scientific counter205 to206 only; no SOURCE, cell, ledger, pillar or choice-budget change.
---

program_target: LB-CLASS
tier: T1
expected_delta: Determine whether restoring normal derivatives and the owned density jet cancels the direct-bar lower Green witness.
actual_delta: The coherent ambient divergence cancels against the owned density gradient at the section; the torsion insertion retains the nonzero -gamma_(2,4,11)/4 defect. Ambient restoration alone fails for the direct tensor bar at this reference.

# Restore the ambient derivatives before taking the Green identity

**FALSIFIED in class:** restoring the normal Green terms does not make the held completed operator formally selfadjoint for its direct diagonal spinor/form bar. **SURVIVES conditionally:** the coherent metric-spin differential part passes the formal identity at the section with the owned density first jet. **INCOMPLETE:** a physical barred-field/current prescription and common admitted domain. This result neither classifies all bars nor tests SOURCE GU as printed.

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). A formal indefinite Green identity is not a positive probability law, a selected physical action, or a selfadjoint closed operator on a Hilbert space.

```gu-typed-objects
result: ambient first-jet Green identity at the held split reference
carrier: E1920=(T*Y tensor S128) plus S128 LAYER=ambient BRIDGE=held-K95-completed-exterior-operator CHIRALITY=S-FULL-DIRAC
pairing: B_lambda=diag(H/s_0,...,H/s_13,lambda H), primary-minus H ON=full-E1920
real_structure: coefficient sharp with gamma_a sharp=-gamma_a; blade sign (-1)^[r(r+1)/2]
grading: scalar/oneform slots and Clifford grade, not a particle grading
action_owner: repository-construction -- same completed operator; no physical bar or action adopted
target: local ambient formal-adjoint defect MAP-TYPE=not-a-map
```

## 1. What is restored, and what is held

This continues [the base Green test](native-john-real-form-2026-12-03.md) §5. That test expressly left ambient dualization open. It is invalid simply to restrict an ambient formal adjoint by deleting normal derivatives. Here all14 derivative directions, the metric connection and the weighted volume divergence are retained **before** evaluation at the section.

The reference is the existing flat observed metric and same-metric section, whose second fundamental form II is nonzero. Use the owned metric-spin split connection

    nabla^B = nabla^LC+B,
    B_X Y=-II(X,Y), B_X n=S_n X, B_n=0.

The spin connection is its lift; the one-form connection is induced by the same metric connection. Unit channel weights are held constant. The raw symbol A is assembled solely from the metric, Clifford multiplication, wedge, contraction and the constant scalar coefficient -11/12. It is therefore parallel for this induced connection in **every direction**, not just tangentially. At a point choose a nabla^B-parallel frame; its coefficients and the direct tensor pairing are covariantly constant. This is a calculation frame, not an assumption that the ambient geometry is flat.

The full ambient identities E1–E6 of [source exterior connection](source-exterior-connection-2026-11-13.md), transported to the held K95 southwest convention in [local complement](bet-2plus1-local-complement-2026-11-27.md), underlie the exterior/coherent identity in [local dual closure §3](local-dual-closure-second-fundamental-form-2026-11-24.md), with its same-operator identification in [unitary dual closure §4](bet-2plus1-unitary-dual-closure-2026-11-27.md), is

    D = A composed nabla^B + V_B,
    V_B(z,nu)=(Phi[z composed T_B], z(w_B+grad f)).          (1)

Here rho=exp(f), w_B=-H, df=H-flat at the section, and T_B(X,n)=S_n X. Thus the scalar return correction vanishes on all fields. The remaining V_B is precisely the previously assembled C, not a new lower term. Since B_n=0, the normal connection values agree with the held LC-normal jets. No higher normal extension of f or B enters this first-order formal identity at that point. Smooth compatible extensions suffice for the local obstruction; their global existence and operator domains are not asserted.

`observer_readout_premise`: the formal identity is tested on arbitrary full E1920 compact-support fields in an ambient neighborhood. It does not demand a global positive observer or autonomous partial views. A physical domain excluding some test fields is a surviving alternative requiring specification. `property_layer`: ambient local differential identity, not shared record positivity. `close_match`: metric connections with torsion and weighted Green identities. Reuse: the base witness and reference are owned; the new delta is the ambient derivative/divergence calculation.

## 2. The normal divergence and density cancel

Define the torsion trace one-form with an explicit ordering:

    tau(X)=tr[Y -> T_B(X,Y)].

Then tau(h)=0 and tau(n)=-tr_H S_n=-<H,n>. For any metric connection nabla^B,

    div_(rho vol) X = div_B X + (tau+df)(X).              (2)

Indeed the trace of B_Y X is -tau(X), so div_B=div_LC-tau. This fixes the sometimes ambiguous torsion-trace sign.

At the selected point, a nabla^B-parallel normal frame vector obeys

    nabla^LC_h e_n=-S_n h,
    div_LC(e_n)=-tr_H S_n,
    e_n f=tr_H S_n.

Tangential divergences and tangential df vanish in that frame. Consequently every weighted frame divergence vanishes at the section. In the raw basis the only nonzero mean-curvature coordinate is H^13=1/2. For n13=g, S_g=-I/2, so tr S_g=-2, div_LC e13=+2 and e13 f=-2. The cancellation is exact, including the negative normal weight s13=-4.

All14 principal matrices satisfy A^a sharp=-A^a for B_-1. More generally the scalar-to-form principal entries force lambda=-1, as already proved in the base test. Integration by parts therefore gives

    D_formal - D = A(tau+df) + C sharp - C
                = C sharp - C                         (3)

at the section. The normal derivative terms themselves match; their adjoint divergence correction cancels as in (2). This does not assert that arbitrary normal boundary flux vanishes. Compact support removes the external boundary integral while retaining all local normal derivatives.

## 3. An uncanceled exact coefficient

The native raw metric weights are

    (-1,1,1,1, 2,2,2,2,6,12,-2,-2,-2,-4).

The probe reconstructs S_n=-g^-1 n/2 and C independently from the shape formula, then checks C=-A^0 L against the existing completed generator. For block(output4,input0), blade gamma2 gamma4 gamma11,

    C_(4,0)[2068]=+1/4,
    C_(0,4)=0,
    (C sharp-C)_(4,0)[2068]=-1/4.                       (4)

The coefficient is nonzero in the faithful full complex Clifford representation. Each of the14 raw A^a has zero at this same block/blade. This last fact is a control against an omitted scalar divergence correction; it does not authorize changing the density-dependent operator or claim to classify arbitrary matrix-valued pairings.

The written differential identity and exact coefficient together exclude formal equality in any ambient neighborhood containing this section point, for every smooth extension with the held first jets. A local nonzero coefficient cannot be repaired by an external boundary condition while retaining arbitrary compact-support test fields. A restricted solution/state domain, cross-slot bar, intertwining multiplier, moving/nonlocal bar, changed completion or other reference is **not** excluded.

The zero-shape case removes this torsion witness and is the geometric countercontrol already owned by local dual closure. Dropping C by hand at the current nonzero-II section would change the operator; it is not a repair by restoring normal flux.

## 4. Results, verification and linkage

| Test | Three-state result | Scope |
|---|---|---|
| All14 principal coefficients with direct tensor bar | **SURVIVES**, lambda=-1 | Indefinite formal pairing only |
| Coherent weighted ambient part | **SURVIVES** at the section | F=U=0, df=H |
| Ambient restoration repairs direct-bar defect | **FALSIFIED in class** | Same nonzero coefficient -1/4 |
| Physical current / positive preparation / common domain | **INCOMPLETE** | No selected bar/domain or multiplier map |

[Probe](../../tests/program-focus/native_ambient_green_probe.py) and [certificate](../../lab/process/native-ambient-green-certificates.json): 57 exact checks. These include all14 principal adjoints,10 shape-trace/divergence cancellations, independent lower reconstruction and the nonzero coefficient. No numerical rank or spectral tolerance is used. [Lean](../../Lean/GUFormalization/NativeAmbientGreen.lean) checks the finite arithmetic implication only; it does not formalize the native geometry or differential operator. Internal reviews and their scope are recorded in the [review](../../lab/process/hostile-reviews/2026-12-03-native-ambient-green-review.md).

`linkage`: the same split connection, shape operators and b=H density that close the scalar return also determine the ambient Green correction. They do not supply a real physical current for the direct bar. The owned John connection real-form survivor is unchanged; no connection-reality failure is inferred. No SOURCE, matrix-cell, ledger, pillar or choice-budget change. K95-specific coefficient certificate; the abstract torsion/divergence identity is signature-general.

The decision-relevant successor is to test a specified **equation-level bar intertwiner**, D_formal R=Q D, rather than imposing the stronger R=Q=I identity again. It must retain the actual operator and declared domain; an arbitrary positive norm or symmetrized replacement equation would answer a different question. Existing degenerate quotient currents and their native-interaction limitations remain prior evidence. Counter205 to206; no separate credit for rechecking the base coefficient.

## Positivity-gate continuation (2026-12-03)

The [positivity gate](positivity-gate-2026-12-03.md) confirms forced bending, then excludes the full fixed-bar/density native unitary spinor-connection repair image by an exact separating functional. Arbitrary lower symmetrization exists but its canonical member changes the graph. Positive local full-carrier energy has a separate principal obstruction; actual twistor/physical domains remain INCOMPLETE. This supersedes open-ended bar-intertwiner exploration with named input requirements and a stop on unselected ruler variants.
