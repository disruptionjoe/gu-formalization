---
title: Full frozen W2 fermion generators on both h1/12 sheets — trace test inconclusive
status: exploration
doc_type: structural-result
created: '2026-12-13'
program_target: BET-TWO-SHEET-FERMION
tier: T1
expected_delta: Assemble both full frozen generators and test whole-root-box trace certificates of growth
actual_delta: ESTABLISHED full assembly and negative squared-trace enclosures on both boxes; growth comparison UNDETERMINED
class_covered: SPECULATIVE existing W2 SE-minus-one-half frozen Nomizu-frame ODE, full1920 complex carrier, two certified h1/12 root boxes, inherited time covector
premises:
- explorations/conditional-build/source-action-wave2-construction-2026-11-25.md
- explorations/conditional-build/source-action-dynamics-and-continuation-2026-11-25.md
- explorations/conditional-build/returning-sheet-2026-12-11.md
source_bridge:
  status: conditional
  reason: Frozen same-frame W2 diagnostic is not a demonstrated invariant sector of the coupled PDE, and W2 is not SOURCE or D2
kill_condition: Only a certified positive-real eigenvalue throughout each root box closes the frozen background-switch bet; criterion not met here
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# Full assembly completed; the trace certificate does not decide growth

program_target: BET-TWO-SHEET-FERMION

tier: T1

expected_delta: a complete same-frame operator and certified sufficient growth test over both root boxes.

actual_delta: **ESTABLISHED** full generator assembly, authenticated root scaling and squared-trace bounds. **UNDETERMINED** whether either sheet has exponentially growing modes. The bet remains active.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). **SPECULATIVE lane C**: no matrix or physics-ledger absorption without lane-B re-derivation. This is not D2, the printed John generator or a physical-state result.

Basis `b851b69d471cfa2c8d81546a193cf642a7eb8da0`. [Criteria and forecast](../../lab/process/lc-two-sheet-trace-preregistration-2026-12-13.json) published at `386c35056` before assembly or spectral calculation. Counter355 is due LC; this bet had24 remaining versus23 each for joint-witness and positive-merge. No refill or new candidate. One run uses1/24; next ordinary counter356. Higher T1 review depth was preregistered for a possible scoped kill and was completed even though the test is inconclusive.

```gu-typed-objects
result: full same-frame frozen generators and rational whole-root-box trace-moment bounds
carrier: original fourteen covector-spinor slots plus scalar-spinor, full complex128 spin module at each slot LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: original W2 independent dual functional; auxiliary block operator bound is not a physical norm ON=frozen-coefficient-ODE
real_structure: real Clifford coefficients in held K95 rational Nomizu frame; independent bars unchanged
grading: stationary59 coordinates versus fermion1920 carrier, not a family or particle count
action_owner: repository-construction -- existing W2 SE=-1/2 action, not D2 or printed equation
target: two fixed background frozen time generators MAP-TYPE=intertwiner
```

## 1. Fixed objects and authenticated maps

Reuse the complete [W2 operator](source-action-wave2-construction-2026-11-25.md) §§1–2,

    D_rep = [[C d_A, d_A],[-delta_A,-L0/2]],  A=B+T.

The roots are the two fixed-h contraction boxes in [returning-sheet](returning-sheet-2026-12-11.md), not the kappa1 roots or the D2 own-wedge germ. The polynomial bank gives all59 sparse basis one-forms. If y_j is a certified scaled coordinate, the actual basis coefficient is t_j=y_j/s_j; the uncertainty is r/s_j. The dyadic s_j are reconstructed from the bank's native Gram-weight formula and independently compared to the continuation scales. Both fixed-h contraction certificates are freshly replayed exactly. The historical connected-through-fold result is reused; its entire tube chain is not recomputed.

The inherited rational tangent Gram is

    d=(1,1,1,-1,-16,8,24,48,8,8,-8,8,-8,-8).

Use the same Nomizu spin connection B_i and LC coefficients Lambda[i][j][k]. The time covector is the registered metric dual of horizontal axis3: xi3=-1, every other derivative covector zero. No clock, background or frame scan is performed. Freezing coefficients in this anholonomic frame is the bet's definition; it is **not** a proof that constant coefficients form an invariant sector of the curved PDE.

For explicit rational-to-unit-frame transport put s_i=sqrt(abs(d_i)), ehat_i=e_i/s_i, zetahat_i=zeta_i/s_i, gamma_i=s_i Gamma_i. The scalar is unchanged. The corresponding constant component map P has s3=1, so the normalized time generator transforms as P L P^-1. This is not the unequal left/right R,F operator equivalence. We assemble the original variables directly and use no raw R D F^-1 eigenvalues.

## 2. Complete original-variable assembly

Let gamma^j=gamma_j/d_j and slashA=sum_b gamma^b A_b. The15-by-15 blocks, each a complete element of Cl14 acting on complex128, are

    C_aj = delta_aj slashA - gamma^j A_a
             + sum_b gamma^b(-Lambda[b][a][j]+Lambda[a][b][j]),
    C_a,14 = A_a,
    C_14,j = A_j/d_j - sum_a Lambda[a][a][j]/d_a,
    C_14,14 = -slashA/2.                                  (1)

The scalar term in C_14,j multiplies the identity. Gamma multiplication order is retained; T is not assumed Clifford-compatible. Both spin-reference and one-form connections are included. In particular the invariant trace generator has divergence-4; replacing the form divergence by a pointwise transpose would omit a term.

The full time symbol is the owned expression

    A_time(zeta,nu)=(c zeta-xi Gamma zeta+xi nu,
                     i_xi zeta-c nu/2),  c=gamma^a xi_a.

Its inverse is constructed in the original slots: for a≠3, zeta_a=c^-1 r_a; nu=r3/xi3+sum_(j≠3) gamma^j zeta_j; zeta3=(d3/xi3)(s+c nu/2). Exact multiplication verifies both inverse products. Then

    L=-A_time^-1 C.                                       (2)

Each root-center generator has98182 nonzero Clifford coefficients across225 blocks. The [producer](../../tests/program-focus/lc_two_sheet_trace_probe.py) reconstructs the whole matrix from owners; [certificate](../../lab/process/lc-two-sheet-trace-certificates.json) includes its canonical sparse-serialization hash. No1920-by-1920 numerical eigensolver is used.

Every nonempty Clifford blade in the complex irreducible even-dimensional representation is traceless (conjugation by a suitable generator reverses its sign). Consequently

    tr L =128 sum_i scalar(L_ii),
    tr L²=128 sum_(i,j,m) L_ij[m] L_ji[m] scalar(gamma_m²). (3)

This is the full1920 trace, not a reduced spinor trace or a selected sector.

## 3. Whole-box bounds and why the test fails

For an explicit signed Jordan–Wigner representation, a rational upper bound on the operator norm of each gamma_i is ceil(sqrt(abs(d_i))). Multiply these bounds for blades and sum absolute coefficients. Use the induced maximum-of-spinor-block-2-norm for matrices. This auxiliary computational estimate is not a chosen physical norm or energy.

The linear dependence of C and L on T gives an exact rational bound delta on ||L-L_center|| throughout the certified scaled-coordinate box. With M bounding ||L_center|| and n=1920,

    |tr L-tr L_center| <= n delta,
    |tr L²-tr L_center²| <= n(2M delta+delta²).             (4)

No normality, diagonalizability or small eigenvector condition number is assumed. The trace test asks whether

    Re tr L² > (Re tr L)².                                (5)

If all eigenvalue real parts a_i had one sign, sum a_i² <= (sum a_i)², while Re tr L²=sum(a_i²-b_i²) <=sum a_i². Thus (5) certifies at least one growing and one decaying eigenvalue, counted with algebraic multiplicity. Jordan blocks do not invalidate the trace identity. The limited [Lean proof](../../Lean/GUFormalization/TwoSheetTrace.lean) formalizes this scalar finite-sum implication; it does not formalize the operator assembly, root certificates or spectral trace theorem.

| Quantity | First sheet | Returning sheet |
|---|---:|---:|
| Exact center tr L | 0 | 0 |
| Center tr L², decimal orientation only | -4883.014864385479 | -6760.447849195054 |
| Whole-box bound on abs(tr L) | <10^-32 | <10^-32 |
| Whole-box squared-trace error | <10^-29 | <10^-29 |
| Conservative exact whole-box tr L² enclosure | (-4884,-4883) | (-6761,-6760) |
| Criterion(5) | fails throughout box | fails throughout box |
| Actual positive-real eigenvalue count | UNDETERMINED | UNDETERMINED |
| Imaginary-axis eigenvalues and Jordan structure | UNDETERMINED | UNDETERMINED |

Exact rational values and bounds, rather than the rounded decimals, decide every inequality. Exact trace zero is proved at the rational centers; over the boxes the current calculation supplies the trace bounds in(4), **not** an identically-zero-trace theorem.

Negative Re tr L² does establish that the spectrum is not entirely real on either box, since a wholly real spectrum would have nonnegative sum of squares. It does not establish that the spectrum is imaginary. No individual eigenvalue has been enclosed; zero positive eigenvalues certified is **not** a count of zero growing eigenvalues. Complete counts remain uncomputed.

## 4. Countercontrols, review and the exact remaining gap

Two real4-by-4 controls have identical moments tr=0 and tr²=-2:

    stable: diag([[0,1],[-1,0]],0,0),
    growing: diag(1,-1,[[0,2],[-1,0]]).

Their characteristic polynomials are z²(z²+1) and (z²-1)(z²+2). Padding with zeros preserves the example in1920 dimensions. This is an exact reason the first two moments cannot settle the native comparison; it is not a new native sector.

Omission controls materially change the first-sheet center squared trace: approximately-4478.057 without the one-form connection and-4010.739 without the spin reference, versus-4883.015 with both. Those altered operators are rejected controls, not rival completions. The complete T coefficients, SE arrow and original time inverse remain fixed.

[Independent review](../../lab/process/hostile-reviews/2026-12-13-lc-two-sheet-trace-review.md) comprises two specialists and a hostile reviewer. The operator specialist rebuilt the225 constant blocks by anholonomic brackets and divergence, independently of the producer's LC-index route, on a frozen reference-plus-displacement control. The bounds specialist replayed exact certificate inequalities and hashes. The hostile reviewer checked scope, omission controls and center-versus-box wording. All accepted the UNDETERMINED growth outcome. The final producer has188 exact assertions, grouped over the Clifford/frame controls,59 basis rows, root-box replays, full operators, uncertainty bounds and countercontrols. Exact producer replay, native gates and the limited Lean check pass.

**Missing object, named once:** a spectral enclosure or exact invariant-block certificate for these already assembled full generators that separates positive real parts from the imaginary axis over each root box. Do not retry the same trace-moment criterion or choose another frame to make it pass. A complete count and imaginary-axis semisimplicity need stronger spectral information.

The bet remains active at1/24, with zero new action variants and no kill. Outcome UNDETERMINED, forecast E/R/U=.15/.45/.40, Brier .585. Counter355->356; no LB scientific credit or scientific matrix evidence. Physics ledger, grades, SOURCE, caps, priorities and physical choices unchanged. Lane-B reuse would still need the declared coupled PDE/domain/current/backreaction bridge. Ordinary B selection resumes356; this note does not promote the next bet step.

Plain English: both full frozen operators are now assembled on the certified backgrounds, with every required lower term retained. The exact trace test is inconclusive, and a small counterexample shows why negative squared trace cannot settle growth. The next informative object is a stronger spectral certificate on these same matrices; no new background or physical interpretation is needed to pose it.
