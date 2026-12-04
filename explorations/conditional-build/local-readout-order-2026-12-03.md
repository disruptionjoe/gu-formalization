---
status: exploration
doc_type: structural-result
created: '2026-12-03'
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
source_bridge:
  status: conditional
  reason: Held completed K95 equation and selected printed John coefficient are repo constructions. Source supplies no common physical state, adjoint, boundary or norm selection.
canon_verdict_change: none
matrix_or_ledger_effect: No SOURCE, scientific cell, ledger, pillar or physical choice change.
title: Finite normal jets cannot close an unrestricted section readout
program_target: BET-2PLUS1
expected_delta: Every finite normal-jet linear readout with autonomous finite base evolution is zero on unrestricted analytic completed data in the declared noncharacteristic class. Moving coefficients do not close the normal-jet hierarchy.
actual_delta: Every finite normal-jet linear readout with autonomous finite base evolution is zero on unrestricted analytic completed data in the declared noncharacteristic class. Moving coefficients do not close the normal-jet hierarchy.
class_covered: Fixed observed section; analytic first-order system solved for base time; arbitrary initial normal/tangential jets; finite differential readout; finite first-order-in-time base evolution; noncharacteristic normal symbol on an open cone. Native K95 and toy9 premises checked.
premises:
- explorations/conditional-build/source-action-slice-completion-2026-11-25.md
- explorations/conditional-build/eve-causal-fg-2026-12-03.md
- explorations/conditional-build/learning-operator-universality-2026-12-03.md
kill_condition: Exact identity or native counterexample excludes only the declared class; missing map or domain remains UNDETERMINED.
---

# Finite normal jets cannot close an unrestricted section readout

**GU-COMPARATOR-ROUTING — scope before inference.** Classification:
`INTERNAL_STRUCTURAL_ONLY`; follow [routing](../../lab/methods/source-native-comparator-routing.md).
No conventional family count, particle content or physical norm is inferred.

```gu-typed-objects
result: physical descent of the completed symbol
carrier: E1920=(S128)^15 K95; toy9 completed coefficient algebra LAYER=ambient BRIDGE=declared-completed-symbol CHIRALITY=S-FULL-DIRAC
pairing: none in exclusions; auxiliary Euclidean adjoint in spectral control ON=full-held-coefficient-carrier
real_structure: complex full even14 Clifford representation; John primary-minus; no physical adjoint adopted
grading: Clifford grade, not physical chirality
action_owner: repository-construction -- completed fermion operator and selected printed connection
target: linear readout or admitted coefficient domain MAP-TYPE=intertwiner
```

## Preflight and result

`program_target: BET-2PLUS1`; `tier: T1`;
`expected_delta:` classify the fixed readout/domain class;
`actual_delta:` Every finite normal-jet linear readout with autonomous finite base evolution is zero on unrestricted analytic completed data in the declared noncharacteristic class. Moving coefficients do not close the normal-jet hierarchy.

Due LC BET-2PLUS1, counter235, most remaining budget (10); one run consumed.
No guessed action or bet-wide/family-count verdict. **Observer premise:** a
finite record required to evolve autonomously for *every unrestricted ambient
history*. Partial views with continuing information inputs are survivors;
individual autonomy is a tested hypothesis, not required by the program.
**Property layer:** section readout dynamics, no positivity assumption.
Pass/fail fixed before computation: a nonzero finite closed readout survives;
vanishing highest symbol and induction exclude that class. Lower terms retained
as arbitrary analytic matrices, including the owned shape and actual John terms.

| Three-state result | Finding |
|---|---|
|ESTABLISHED|The native normal symbol is invertible off its quadratic null cone; all spatial cross anticommutators vanish exactly.|
|RULED OUT in class|Nonzero finite-normal-jet autonomous section readout of all unrestricted analytic solutions, even with time-dependent readout coefficients.|
|UNDETERMINED|Closure on a derived constrained domain, or physical selection of a nonlocal/history-dependent record.|

## The outbound finite-jet theorem

Write in coordinates adapted to the held section y=0:

    u_t + sum_i A_i u_(x_i) + sum_a N_a u_(y_a) = L u.

All matrices may depend analytically on (t,x,y). Assume that
N_perp(zeta)=sum N_a zeta_a is invertible on some open set of real normal
covectors at each section point. Admit arbitrary analytic initial data at base
time t0 (Cauchy–Kowalevski applies since the time coefficient is invertible).
Consider a finite linear readout

    r = sum_(alpha,beta) R_(alpha,beta)(t,x)
                         partial_x^alpha partial_y^beta u |_(y=0),
    r_t = B(t,x,partial_x) r,

where B is any finite-order tangential differential operator and the equality
is required for every admitted solution. Then the readout operator is zero
on the unrestricted initial-jet space.

**Proof.** Let m be the largest normal derivative order in R. In r_t, the
normal degree m+1 can only come from applying R to −N_a u_(y_a). The target
Br and R_t have normal degree at most m. Within normal degree m+1, take the
largest tangential degree k of the remaining R coefficients. Derivatives of
N_a lower either normal degree or tangential degree. Thus its polynomial symbol
satisfies

    R_(m,k)(eta,zeta) N_perp(zeta) = 0.

Arbitrary analytic initial jets justify equating these coefficients, even
though unrestricted Sobolev evolution is ill-posed. Invertibility on an open
zeta set gives R_(m,k)=0 there for every eta; the polynomial identity theorem
gives R_(m,k)=0 identically. Descend tangential degree, then normal degree.
Every coefficient vanishes. This includes m=0, smooth moving readout
coefficients on the fixed section, and arbitrary finite enlargement of the
record. Time derivatives in a readout can first be eliminated by the source
equation; multiples of that equation are zero on solutions and are not
nonzero counterexamples. □

**Native premise.** N_j=A0^−1 A_j and

    N(zeta)^2 = [sum_normal zeta_a^2/s_a] I.

This displayed scalar-square relation is the held frozen/orthogonal premise.
On a varying metric patch the theorem only needs a noncharacteristic normal
covector: invertibility follows from the owned Clifford principal factorization
and invertibility of the temporal coefficient. It does not require all normal
cross terms with time to vanish. The exact harness checks every square and cross anticommutator in both toy9
and full K95. Nonzero q_perp is an open dense set, and N_perp^−1=N_perp/q_perp.
F and M are nonzero and already depend on the next normal jet (exact checks
for indices10 and13). J is the owned *injection*, with MJ=I, not a third
independent readout. No identification of coordinate directions with an
unobservable state subspace is made.

## What is new and what is standard

OWNED reuse: `source-action-slice-completion` already proves arbitrary analytic
literal histories extend upstairs and excludes finite local **lifts into**
ambient dynamics. This result generalizes the **outbound readout** question to
all finite jet orders and moving coefficients. It is a straightforward symbol/
jet argument, not a claim that this general PDE lemma is new mathematics.
The need for additional normal information is not specific to negative signs:
a positive noncharacteristic normal derivative also prevents this autonomous
finite-jet closure. The sign matters for the next, positive-descent theorem.

Survivors: ongoing information from other views, memory/nonlocal or infinite-jet
readouts, a source-derived restricted state/domain, singularly supported data,
or changed principal dynamics. A moving *embedding* requires checking the
transformed noncharacteristic hypothesis; it is not silently covered by moving
matrix coefficients. Native analytic solution germs, not a global function
space or future boundary, are the proof domain.

**Linkage:** finite record and normal principal symbol → record autonomy RULED
OUT in this class; no new shared agreement, commit law or physical norm.

## Verification and custody

Shared exact harness: `tests/program-focus/physical_descent_probe.py`; finite
certificates: `lab/process/physical-descent-certificates.json`. Limited Lean:
`Lean/GUFormalization/PhysicalDescent.lean`. These certify the stated finite
algebra only; the arbitrary-order jet, principal-symbol and analytic arguments
are written proofs, **not Lean-verified PDE theorems**. Scoped T1 acceptance uses the
read-only two-specialist/hostile review recorded in
`lab/process/hostile-reviews/2026-12-03-physical-descent-review.md`.

No physical rule is selected; choice-budget delta0. Full native Omega/chi,
boundary realization, physical current and SOURCE transfer stay UNDETERMINED.
