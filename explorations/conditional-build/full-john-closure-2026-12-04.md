---
title: 'Full-lower John graph: exact existence and uniqueness'
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: LB-CLASS
tier: T2
expected_delta: Test the declared full-lower John graph, stability and owned-order
  continuation without a fitted state selection.
actual_delta: ESTABLISHED unique full-lower forced graph in each prescribed harmonic;
  output reachability is all1920. Physical selection remains UNDETERMINED.
class_covered: Fixed K95 E1920 coefficient system, all lower terms retained, prescribed
  actual linearized A1 plus/minus harmonics; no coupled source solution.
premises:
- explorations/conditional-build/boundary-admission-wave-2026-12-04.md
- lab/process/work-packets/full-john-packet-2026-12-04.md
source_bridge:
  status: conditional
  reason: Distinct own-wedge boundary and prescribed printed-connection/completed-fermion
    constructions; no common coupled source background or physical selection.
kill_condition: Only the fixed harmonic/all-input claim is tested; no physical or
  SOURCE kill.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Full-lower John graph: exact existence and uniqueness

program_target: LB-CLASS
tier: T2
expected_delta: Full-lower fixed-harmonic graph and its separate stability obligations.
actual_delta: ESTABLISHED unique full-lower forced graph in each prescribed harmonic; output reachability is all1920. Physical selection remains UNDETERMINED.

**GU-COMPARATOR-ROUTING — scope before inference:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). GU* K95; no SOURCE or physical-state transfer. `observer_readout_premise`: coefficient task maps, not physical detectors. `property_layer`: full ambient coefficient system at fixed frequencies.

```gu-typed-objects
result: full-john-packet
carrier: E1920 complex frozen completed coefficient carrier LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: no physical positive form ON=E1920
real_structure: faithful complex Clifford representation; paired primary-minus John harmonics
grading: Clifford and form degree, not particle content
action_owner: repository-construction -- prescribed printed A1 connection and completed fermion operator; no common variational model asserted
target: full-lower forced graph and stability MAP-TYPE=intertwiner
```

## Fixed problem and result

Preregistered in f49f39cfa, before computation. With k4=-6,k10=5 and p0=p1=1,p4=6 in the owned orthonormal convention, retain the complete native lower L:

    A=-iN(k)+L, B_s=-iN(k+s p_sp)+L, nu=s=+1 or-1,
    S_s(H)=i nu H+H A-B_s H=V_s.

V_s is the same actual linearized John A1 vertex as the predecessor, not the off-shell C4(T45) control. **ESTABLISHED:** S_s is invertible on End(C1920). Hence each H_s exists uniquely in this fixed monochromatic ansatz. This does not assert a unique moving domain, boundary preparation or physical state space.

The exact solution is represented implicitly by

    vec(H_s)=adj(K_s) vec(V_s)/det(K_s),
    K_s=A^T tensor I-I tensor(B_s-i nu I).

The certificate proves det(K_s) is nonzero; it does not materialize the millions of exact H entries. Numerical Sylvester solutions are scouts only. An explicit compact Clifford formula and exact F H entries remain UNDETERMINED.

## Exact closure and certificate

The joint exact support of A,B_+,B_- has two invariant coordinate blocks of960. The actual vertices couple all four input/output block pairs. Over a good prime p=1000033, each vertex has rank1792; this is a characteristic-zero lower bound only. More decisively, [V_s,B_s V_s] has full row rank1920 modulo p. A nonzero maximal minor lifts to characteristic zero. Thus the smallest B_s-invariant output subspace containing im(V_s) is the full1920 carrier. Coordinate support and invariant linear reachability are distinguished.

The coefficient ring is a localization of Z[i,sqrt2,sqrt3]. Its finite denominators remain invertible at p; explicit roots for i,sqrt2,sqrt3 specify reduction modulo a prime. This is not an embedding of Q in a finite field. For each of the two input and two output blocks, compute monic characteristic polynomials of A and B_s-i nu I. All eight polynomial gcds are1. A zero characteristic-zero resultant would reduce to zero at every good prime; these nonzero modular resultants therefore prove all eight Sylvester blocks invertible in characteristic zero.

The implementation uses exact modular Hessenberg similarity followed by the leading-principal characteristic-polynomial recurrence. All int64 sums are bounded below2^63. Independent small-dimensional SymPy characteristic-polynomial controls and independent SymPy Bezout identities check the polynomial arithmetic. The stored Bezout pairs certify coprimality, not the separately reproduced matrix-to-polynomial step. The faithful spin representation and input operators are regenerated from owned Clifford data.

| Question | Three-state result |
|---|---|
| Unique forced full-lower H_+,H_- at fixed harmonics | ESTABLISHED |
| Full reachable output closure | ESTABLISHED1920 for each harmonic |
| Exact rank(V_s)=1792 in characteristic zero | UNDETERMINED; lower bound1792 only |
| Uniform bounded graph evolution / preparation | UNDETERMINED here; wave2 |
| Physical pairing/current, common coupled action, boundary law | UNDETERMINED |

## Robustness and verification

K95-specific operator values; no K77 rerun or generic-signature inference. No large-|kappa| stationary branch or fibre regulator is used: kappa12 fixes the prescribed linearized John coefficient. All slots and lower terms remain. This finite fixed-frequency test detects a singular Sylvester map through a zero resultant; a zero modular resultant alone would have been inconclusive, not a characteristic-zero obstruction. One good prime is enough for the positive result.

The numerical eigenbases were ill-conditioned; Schur inverse majorants were too loose to certify explicit H. Neither failed numerical route is a scientific no-go. Computational coordinate balancing was auxiliary and did not introduce a physical norm. Exact modular arithmetic resolves existence independently.

Reproduce: `python tests/program-focus/full_john_packet_probe.py --stage closure --verify` with repository scientific dependencies and one BLAS thread. [Certificate](../../lab/process/full-john-packet-certificates.json). [Review](../../lab/process/hostile-reviews/full-john-packet-2026-12-04.md). Forecast E/R/U=.60/.15/.25 resolves ESTABLISHED, Brier .245; named attempt1, historical aggregate unknown. No SOURCE/ledger/pillar/priority/choice change. The next wave tests stability separately.
