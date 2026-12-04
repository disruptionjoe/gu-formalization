---
title: Full-lower John stability and preparation
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: LB-CLASS
tier: T2
expected_delta: Test the declared full-lower John graph, stability and owned-order
  continuation without a fitted state selection.
actual_delta: ESTABLISHED growing and decaying input/output spectra and an unbounded
  initial-zero output for some input. Particular graph-output boundedness remains
  UNDETERMINED.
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

# Full-lower John stability and preparation

program_target: LB-CLASS
tier: T2
expected_delta: Full-lower fixed-harmonic graph and its separate stability obligations.
actual_delta: ESTABLISHED growing and decaying input/output spectra and an unbounded initial-zero output for some input. Particular graph-output boundedness remains UNDETERMINED.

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

## Result, separated by object

| Object / statement | Three-state result |
|---|---|
| A, B_+, B_- have growing and decaying eigenvalues | ESTABLISHED by exact trace certificates |
| The joint graph state (x,exp(i nu t)H_s x) is bounded for every input | RULED OUT in this fixed coefficient class; its input projection already grows |
| Initially zero full output remains bounded for every input | RULED OUT in this fixed first-order coefficient class |
| The particular output exp(i nu t)H_s exp(At)x0 alone is bounded for every input | UNDETERMINED; growing-input visibility through H_s not certified |
| Exact rates, complete Jordan census, F/M/J physical detection | UNDETERMINED |
| Selected physical preparation / positive current / fixed-strength long-time limit | UNDETERMINED |

This is a quantitative diagnostic within the surviving algebraic construction. No admission route, SOURCE claim, matrix cell or physical theory is killed. Full frozen lower structure is retained. No initial condition or physical norm is adopted.

## Exact spectral proof, without eigenvectors

Define m_j=(-1)^j tr(A^(2j)). Exact Clifford scalar traces give

    m0=1920, m1=20960, m2=98863487/432,
    m3=19438435609/7776, m4=979092682272473/35831808.
    det [m_(i+j)]_(i,j=0..2)=-80911483322392313/80621568<0.
    tr A=0.

If every eigenvalue were i omega_l with real omega_l, these moments would be sums of omega_l^(2j), with algebraic multiplicities. The Hankel matrix would be a Gram matrix of vectors(1,omega_l²,omega_l⁴), hence positive semidefinite. Its negative determinant excludes that possibility, even for defective matrices. Some eigenvalue has nonzero real part. Zero real trace forces eigenvalues with both positive and negative real parts.

The plus output has tr B_+=0 and tr(B_+²)=46240>0, likewise incompatible with an entirely imaginary spectrum. The minus output has zero trace and a negative two-by-two moment determinant. The certificate records its exact rational value. These statements require neither diagonalization nor a physical inner product. They do not determine every multiplicity, eigenvalue or Jordan block.

Independent paths: the exploratory exact routine computed all powers through A^8; the retained routine computes only through A^4 and contracts equal Clifford blades to obtain traces of squared powers. The moment residues also agree with Newton identities on the independently produced modular characteristic polynomials. Numeric spectra were only scouts and are not used as exact growth rates.

## Preparation: initial-zero output has unavoidable examples of growth

For a fixed harmonic, let C=A+i nu I. The exact first-order causal response is

    y1(t)=[H_s exp(Ct)-exp(B_s t)H_s]x0.

Wave1 proves spec(C) and spec(B_s) are disjoint and [V_s,B_s V_s] has full row rank. Choose a left eigenvector wB_s=lambda w with Re lambda>0. Full reachability implies wV_s!=0: otherwise both wV_s and wB_s V_s vanish. The Sylvester identity yields

    wH_s=wV_s(C-lambda I)^(-1)!=0.

Choose x0 with wH_s x0!=0. The Laplace transform of w y1 has a nonzero pole at lambda; its H_s exp(Ct) term is analytic there because lambda is outside spec(C). A bounded function has a holomorphic Laplace transform in Re z>0, so this output cannot be bounded. This proves existence of unbounded full coefficient response with initial output zero, not detection by the physical observer.

For arbitrary output preparation y0, the response is

    y(t)=H_s exp(Ct)x0+exp(B_s t)(y0-H_s x0).

Suppressing output-homogeneous growing modes requires their spectral component of y0-H_s x0 to vanish; stable additions remain possible. Bounded particular preparation additionally requires H_s exp(Ct)x0 bounded. The wave does not prove that all growing input eigenvectors survive H_s. The attempted two-step input observability matrix [V_s;V_s A] has modular rank1792, not1920. A deficient modular rank is neither an exact upper bound nor a proof of a128-dimensional invariant blind sector. Further input-kernel/visibility analysis is needed. No future-boundary or binding state selection is inferred.

## Forecast and robustness

The registered operational statement was “full-lower first-order graph response is bounded for all input polarizations.” “Graph response” can mean output alone; it will not be retrospectively retyped as the joint state. Therefore the forecast is scored **UNDETERMINED**, not RULED OUT: [.20,.60,.20] gives Brier1.04. Named attempt1; historical aggregate unknown. The separate exact joint-state and initial-zero-output results remain ESTABLISHED diagnostics.

The fixed K95 frequency pair and full lower completion are essential to these numerical rational identities. They do not establish a uniform bound over momentum space, continuum leakage, irreversible records or fixed nonzero-coupling asymptotics. No stationary branch, regulator or large-|kappa| approximation is used. The Hankel test can certify departure from the imaginary axis but is not a complete imaginary-spectrum test; a nonnegative determinant would have been inconclusive. The failed input-rank test has not silently become a no-go.

Reproduce: `python tests/program-focus/full_john_packet_probe.py --stage stability --verify`. [Certificate](../../lab/process/full-john-packet-certificates.json), [review](../../lab/process/hostile-reviews/full-john-packet-2026-12-04.md). Algebraic graphs survive and remain eligible for the next owned-order test. LC at counter279 is interleaved first. Requirements(i)–(iii), source custody, priorities and choice budget remain unchanged.
