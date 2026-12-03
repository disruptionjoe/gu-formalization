---
title: Doubled-history initial-dual current — coefficient-level comparator
status: exploration
doc_type: conditional-comparator
created: '2026-12-01'
basis_revision: 50bc4e22a3be24bb5caf3fc4b9831e9eb55a44e2
program_target: LB-CLASS
tier: T3
expected_delta: Preserve the read-only doubled-history assessment with finite verification and a named follow-up.
actual_delta: A plus-branch variation reproduces the initial-dual insertion current; coefficient-level causality and formal variational origin survive, while physical reality and positivity remain incomplete.
class_covered: Invertible coefficient propagators with a common composition domain, fixed initial row and column, and the owned MJ=I graph chart where P_t is invertible. No constructed ambient or coupled CW domain, physical adjoint or quantum state.
premises:
- explorations/conditional-build/native-boundary-current-2026-12-01.md
- explorations/conditional-build/native-boundary-causality-2026-12-01.md
- explorations/conditional-build/native-graph-preservation-2026-12-01.md
source_bridge:
  status: conditional
  reason: The independent-bar source grammar permits separate row and column variables, but does not select doubled histories, their gluing, a physical bar or the required domain.
kill_condition: Failure of the branch variation, common-domain composition or causal insertion identity closes this comparator at that scope; no SOURCE verdict follows.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: None; documentation of a read-only assessment, no scientific credit or priority change.
---

# Doubled histories reproduce the initial-dual insertion

program_target: LB-CLASS
tier: T3
expected_delta: Preserve the read-only doubled-history assessment with finite verification and a named follow-up.
actual_delta: A plus-branch variation reproduces the initial-dual insertion current; coefficient-level causality and formal variational origin survive, while physical reality and positivity remain incomplete.

Classification: `INTERNAL_STRUCTURAL_ONLY`. Routing:
[source-native comparator method](../../lab/methods/source-native-comparator-routing.md).

**GU* comparator; checked against `50bc4e22a`.** This records a read-only
assessment, not adoption of a boundary law or a quantum completion.
The algebra below is signature-independent; its proposed application inherits
the owned K95 completed base-space member and its domain limitations.

> **GU-COMPARATOR-ROUTING — scope before inference.** This is an internal structural comparator. A coefficient-level doubled functional is not a source-selected quantum action, physical current or positive state prescription.

```gu-typed-objects
result: initial-dual current from doubled coefficient histories
carrier: owned E=S128 tensor (oneform14 plus scalar), V=S128^12 LAYER=observed BRIDGE=declared-K95-completed-base-space-equation CHIRALITY=S-FULL-DIRAC
pairing: independent row-column duality ON=common-coefficient-propagator-domain
real_structure: independent bars; physical adjoint and reality unselected
grading: oneform/scalar; not particle generations
action_owner: repository-construction -- formal doubled first-order comparator, not a selected GU action
target: variational insertion MAP-TYPE=restriction
```

| Requirement | Three-state assessment | Remaining burden |
|---|---|---|
| Causal insertion | **SURVIVES conditionally**, at coefficient level. | Fixed past and initial data; actual coupled CW-admitted interventions and spacetime causality are not established. |
| Variational origin | **SURVIVES as a formal comparator.** | Doubled independent-bar histories and terminal gluing are added comparator structure, not source selection. |
| Real / positive physical realization | **INCOMPLETE / UNDETERMINED.** | Physical adjoint, positive state/norm and an interaction-preserved admitted sector. |
| All three jointly | **INCOMPLETE.** | No physical current or observer rule is adopted. |

## 1. Branch variation

Let U_+(t,s), U_-(t,s) solve u'=G_+(t)u and u'=G_-(t)u with
invertible propagators on a common domain. Hold initial a,b fixed and MJ=I.
Define the scalar comparator

    Z[A+,A-] = b M U_-(T,0)^(-1) U_+(T,0) J a.             (1)

Vary the plus branch **before** identifying histories. Duhamel's formula and
propagator composition give

    delta_+ Z |diagonal
      = integral_0^T b M U(0,t) delta G(t) U(t,0) J a dt.   (2)

The row p(t)=b M U(0,t) and column u(t)=U(t,0)J a depend only on the
coefficient history through t. For a local fixed insertion C(t), future
coefficient changes leave p(t) C(t) u(t) unchanged. This is temporal
future-insensitivity at fixed past, not a constructed physical intervention
class or a relativistic no-signalling result.

In the owned chart,

    P_t=M U(t,0) J,       ell_t=U(t,0) J P_t^(-1),
    E_t^[0]=P_t M U(0,t), v=P_t a, lambda=b P_t^(-1).

Consequently lambda E_t^[0] C ell_t v is exactly the insertion in (2).
P_t invertibility is needed for this chart identity, not for (1) itself.

## 2. Formal variational grammar and its cost

A doubled version of the existing independent-row/column first-order grammar is

    I = integral_0^T [p_+(u_+'-G_+u_+) - p_-(u_-'-G_-u_-)]dt
        - p_-(0)u_-(0).                                  (3)

Fix u_+(0)=Ja and p_-(0)=bM, and glue u_+(T)=u_-(T), p_+(T)=p_-(T).
The terminal values are shared, not independently fixed. Terminal variation
cancels; the initial remainder is
-p_+(0)delta u_+(0)-delta p_-(0)u_-(0), which vanishes under the stated data.
The bulk Euler equations are u_±'=G_±u_± and p_±'=-p_±G_±.
On shell I=-Z, so the plus insertion is -delta_+ I.

**Cost:** terminal gluing replaces the fixed literal terminal-bar law.
The owned nonzero M C_R H incompatibility between universal initial-dual and
fixed terminal-literal prescriptions stands. Independent barred/unbarred
fields are not already CTP branches: (3) doubles that grammar again.

Although Z[A,A]=ba, its branch derivative need not vanish. Varying after
restricting to the diagonal would discard the desired response. The earlier
single-history symmetric-Hessian result is unchanged; different branch
derivatives are a different variational object.

## 3. Inverse is not a physical adjoint

Equation (1) uses U_-^(-1), available from invertible evolution. Physical
quantum closed-time-path constructions use adjoint backward evolution and
an initial state/density operator. Identifying that construction with (1)
requires the missing physical pairing, adjoint and state. No path integral,
positive measure or physical bar follows from the formal doubling.

A real insertion current, a positive state/norm and energy bounded below are
distinct requirements; a general current need not be nonnegative. A proposed
spectral sector must be defined and preserved by the actual interactions.
A projector chosen using future history may itself destroy future-insensitivity.
Neither a conformal clock nor a new norm is selected here.

## 4. Finite verification and follow-up

Run `python tests/program-focus/ctp_initial_dual_probe.py`. With
P=[[1,x],[0,1]], Q=[[1,0],[y,1]], C=[[0,0],[1,0]], M=(1,0), J=M^T,
take U_-=QP and U_+=Q(I+zC)P. Five exact symbolic checks verify:

1. the plus derivative equals M P^(-1) C P J = -x;
2. its derivative with respect to the future parameter y is zero;
3. Z at z=0 equals1;
4. E ell=1 for E=M P^(-1), ell=PJ;
5. E C ell equals the plus derivative.

These finite controls do not certify an unbounded operator domain or positivity.

**Planned follow-up, not executed or reprioritized:** use the actual John
coefficient histories and the owned common short-time base-space domain;
justify both propagators, inverse, branch differentiation and terminal gluing
on that same domain. Test equality with E^[0] and future-insensitivity before
testing action-derived reality on an interaction-preserved sector. Failure
of any domain or boundary step defeats that extension, not the finite identity.

Linkage: the same M,J,U connect initial-dual readout and formal variational
causality (**SURVIVES conditionally**). Physical positivity, records, clock
selection and the source boundary law remain **INCOMPLETE**. No choice family
is adopted; adopting doubled histories/gluing as physics would require a
choice-budget entry and independent consequences. No new rule-layer row passes
the physical current/commit gate here.

## References and scope

- Haehl, Loganayagam, Rangamani, *Schwinger–Keldysh formalism I: BRST symmetries and superspace*, [arXiv:1610.01940](https://arxiv.org/abs/1610.01940). Comparator for doubled histories and causal in-in response; not a GU construction.
- Jensen, Marjieh, Pinzani-Fokeeva, Yarom, *A panoply of Schwinger–Keldysh transport*, [arXiv:1804.04654](https://arxiv.org/abs/1804.04654). Physical positivity imposes additional constraints; doubling is insufficient.

Observer/readout premise: shared moving graph and independent rows, with no
global positive observer or autonomous-view assumption. Property layer:
coefficient current/shared chart; physical output remains unbuilt. This note
records prior reasoning with T3 finite verification, not a new scientific run,
SOURCE finding, ledger change or priority instruction.

[Read-only specialist review](../../lab/process/hostile-reviews/2026-12-01-assessment-notes-review.md): ACCEPT at note/probe scope; no physical or SOURCE promotion.

[Null-cone comparator follow-up (2026-12-02)](null-cone-hypotheses-and-probes-2026-12-02.md): conditional common-domain application and finite cross-history positivity controls. A transported norm for each history does not by itself define one positive preparation kernel; physical adjoint and current remain incomplete.

[Native John-kernel follow-up](native-john-preparation-kernel-2026-12-02.md): full source variation with smooth packets excludes a fixed positive constant coefficient-local preparation pairing for the unchanged inverse kernel. Causal coefficient response remains conditional; a physical adjoint or changed functional remains open.
