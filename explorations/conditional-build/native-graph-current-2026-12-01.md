---
title: The moving primal graph does not determine its bare dual current
status: exploration
doc_type: structural-result
created: '2026-12-01'
program_target: LB-CLASS
tier: T1
expected_delta: Test current descent and compatible local and joint positivity on the same surviving native graph.
actual_delta: Primal injectivity removes the old state ambiguity, but the actual first John insertion fails dual-current descent on the natural cotangent quotient already at the initial graph. History-dependent positive norms have compatible subspace restrictions; they do not select a physical bar or repair that ambiguity.
class_covered: GUstar K95 transported imJ graph of native-graph-preservation, natural dual quotient by the graph annihilator, unchanged completed native John insertion. One existing seed graph, not every moving domain or physical bar law.
premises:
- explorations/conditional-build/native-graph-preservation-2026-12-01.md
- explorations/conditional-build/moving-view-current-2026-11-29.md
source_bridge:
  status: conditional
  reason: Source p46 eq9.16-20 uses independent bars; identifying them with the dual of a restricted state domain or with a positive Riesz map is additional structure, not supplied by the source.
kill_condition: An annihilator of the admitted primal graph detecting its John insertion excludes unchanged current descent through the natural restricted dual.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Conditional-build coverage only; no source, ledger, pillar or choice-budget verdict change.
---

program_target: LB-CLASS
tier: T1
expected_delta: Test current descent and compatible local and joint positivity on the same surviving native graph.
actual_delta: Primal injectivity removes the old state ambiguity, but the actual first John insertion fails dual-current descent on the natural cotangent quotient already at the initial graph. History-dependent positive norms have compatible subspace restrictions; they do not select a physical bar or repair that ambiguity.

# Restricting states and restricting their currents are different tasks

**ESTABLISHED:** the same uniformly bounded moving graph admits well-defined primal reconstruction and transported positive coefficient norms, with compatible restrictions to specified embedded subspaces. **RULED OUT in this class:** its bare John insertion current as a function only of the admitted state and the barred functional restricted to that domain. **UNDETERMINED:** the physical bar/current law, positive physical probability, native joint CW domain and a common action-compatible selection. This is a dual-current obstruction, not a new state-growth claim.

> **GU-COMPARATOR-ROUTING — scope before inference.** Classification: `INTERNAL_STRUCTURAL_ONLY`. `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Cotangent restriction, a chosen extension of a covector, and a physical Hermitian current are distinct. No Gupta–Bleuler, BRST, collapse or measurement identification is made.

```gu-typed-objects
result: current descent on a transported injective graph
carrier: completed K95 E1920 base-space member LAYER=observed BRIDGE=owned-adapted-frame-vertex CHIRALITY=S-FULL-DIRAC
pairing: canonical independent covector-state evaluation; auxiliary positive H0 ON=coefficient-task
real_structure: independent bars; physical Riesz law unselected
grading: scalar/oneform and Clifford grade
action_owner: repository-construction with source independent-bar grammar
target: dual-current descent and positive transport MAP-TYPE=quotient
```

## 1. Preflight

Priority3 follows [native preservation](native-graph-preservation-2026-12-01.md), same M,J,H,X,U and actual first/quadratic John histories. No new seed or background. Reuse [moving current](moving-view-current-2026-11-29.md) for the distinction between transporting a norm and varying an action. The new test is on the restricted primal graph, not the old full-carrier quotient. Outcomes in advance: insertion tangency permits intrinsic dual descent; a nonzero annihilator witness kills it in this class; a selected extension/current law stays open. T1, one wave.

`observer_readout_premise`: no positive global observer or autonomous single view required; all admitted shared states and their restricted independent covectors retained. `property_layer`: current on the shared restricted cotangent space; auxiliary positivity shared and restricted locally. `close_match`: cotangent restriction and transported metrics, with their exact missing source map stated below.

## 2. Exact descent criterion

Let D=im L_t, where ML_t=I. A restricted barred functional is an equivalence class [p] in E*/ann(D). The unchanged normalized primitive insertion is

    j_C([p],u)=p C u, u in D.                        (1)

With normalized p=bar(chi) A0, the source response insertion is Csrc=A0^-1 deltaB=-V(T). Using C=V(T) below changes only a global sign, which leaves descent unchanged. It descends iff C D is contained in D: necessity follows because every annihilator must vanish on C D; sufficiency is immediate. In this closed complemented Hilbert domain, continuous annihilators separate the quotient. At t=0, D=im J and ann(D) includes every row ell X. Using (1) of the preservation note, tangency is equivalent to

    X C J=0.                                        (2)

This criterion concerns the insertion itself, not invariance under the total time generator; moving D can follow the total generator without being tangent to each separately varied insertion.

For C equal to the actual first John real quadrature V(T), the exact native Clifford computation gives X C J !=0. The certificate supplies block(0,1), blade mask210, coefficient1/48. Therefore choose ell and v with ell X C J v !=0. The barred representatives p=0 and p=ell X agree on every admitted state but give different(1). A faithful complex128-spinor representation of the even-dimensional Clifford algebra detects the nonzero block; tensoring the witness with a base wavepacket localizes it. The real quadrature is a coefficient task of the owned announced history, not an off-shell standalone C4 control. Any family required to handle that actual insertion contains this witness. Consequently unchanged descent fails already at the initial instant and cannot hold throughout the surviving graph interval.

Primal injectivity nevertheless does remove the old ambiguity between two admitted *states* with the same M. This negative is entirely on the independent barred side. It does not exclude a law selecting barred extensions, a changed insertion, a different domain, extra barred records, or a joint construction where the relevant variation has compensating terms.

## 3. Positive norms survive; a current needs a bar-extension law

Let P=M U J be the invertible chart and choose any bounded positive definite H0 on the initial V, with a bounded inverse. Then

    H_t=P^-dagger H0 P^-1                            (3)

is positive and uniformly equivalent to the coefficient norm on the finite interval proved in the companion. Along v(t)=P(t)a, v†H_t v=a†H0 a. For specified injective embeddings iota_i:V_i -> V and commuting embeddings of their overlaps, the forms iota_i† H_t iota_i agree on those overlaps. These are subspace restrictions, not a theorem about the original noninjective local summary/quotient views or their prescribed norms. Compatibility for those native quotients remains UNDETERMINED. No exclusivity between local and shared positivity is assumed. This construction has an open infinite-dimensional family of H0 choices on base L2 (1536^2 real parameters for an unrestricted positive Hermitian form on one coefficient fibre), not a derived physical norm.

A selected covector extension can be constructed as

    E_t=P M U^-1,       E_t L_t=I,
    p=lambda E_t,      lambda=b P^-1.                (4)

For constant initial b, p=b M U^-1 follows the adjoint equation; (4) selects representatives rather than proving(1) descends independently of them. It defines a dressed coefficient current lambda E_t C L_t v. A Riesz choice lambda=v†H_t supplies an auxiliary adjoint graph. For the previously declared physical current j_phys=i p C u (placing the i in the current, not in(1)), physical reality would still require i H_t E_t C L_t Hermitian for every admitted insertion. Neither(3) nor canonical transport implies that condition. Varying the connection also varies U,P,E_t,H_t; those variations are additional terms when comparing with the independent-bar action. They cannot be silently dropped.

The probe includes positive transported-norm controls, a Dirac-type insertion passing the i-Hermiticity test, an insertion failing it despite a positive conserved norm, and a tangent insertion passing dual descent. A positive3x3 form with off-diagonals a=1/4,b=1/3 gives quotient norms on(x,y) and(y,z) whose restrictions to the named y coordinate are1-b² and1-a²: shared positivity alone does not establish the required quotient-view agreement. These controls are mathematical comparators, not additional GU spectra. No search over a new bar family is credited as selection.

## 4. Combined classification at the available objects

| Requirement on this same candidate | Finding |
|---|---|
| Retain every old shared coordinate and decode all three primal responses | ESTABLISHED by injectivity, conditional domain |
| Preserve a moving graph under actual prescribed interactions | ESTABLISHED on a uniform short base-space interval |
| Positive shared coefficient norm, compatible embedded-subspace restrictions | ESTABLISHED as an unselected history-dependent family; native quotient-view compatibility UNDETERMINED |
| Unchanged current on the natural restricted dual | RULED OUT by actual first John insertion |
| Source-selected physical current, bar, norm, joint ambient CW rule | NOT MODELED / UNDETERMINED |
| Physical record/commit, observer activation, Einstein scale | No new result |

Thus the conjunction with unchanged restricted-dual current has no member starting from this J control, even though its primal graph evolves. This is not a classification of every graph or every R1–R8 rule. A fully specified common physical system needed for a Cartan/Spencer or BRST analysis is still missing; no formal integrability theorem is inferred from these finite blocks.

The graph removes384 independent complex coefficient directions while retaining1536 record coordinates, but arbitrary Q0 has384×1536 complex entries per fibre (and can be a nonlocal operator), and H0/dual-extension laws add freedom. These are candidate-class dimensions, not adopted physical parameters or the128-coordinate information cost. No predictive compression follows; the10/4/net6/0 budget remains unchanged. There is no held-out physical observable because the physical current is not yet specified.

**Linkage:** one M/J/H/X/U construction serves information, evolution and auxiliary positivity; its actual John insertion exposes the remaining barred-current requirement. It supplies none of K1 commit, K3 scale or K4 physical norm. The narrow next test is an action-derived simultaneous primal/bar/current law on the actual interacting domain; no new stationary seed and no further norm-only ansatz. The ambient common-background/normal-jet bridge is a named prerequisite, not a verdict of absence.

**Postflight:** dual descent fails while auxiliary compatible positivity survives; this completes the requested preservation/current sequence to its next physical-object gate. No source, ledger or pillar change. Finite closed reversible dynamics still do not supply a finality arrow; no continuum experiment was run or claimed.
