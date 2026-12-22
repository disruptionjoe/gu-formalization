---
title: Exact observable quotients of the owned fixed-amplitude flow
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: b5c1a48d955abb1e10e8d5c39ea082c4e3c9fb3b
program_target: BET-POSITIVE-MERGE
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Compute the fixed-flow observable quotient required by LC487 on the unchanged owned pair.
actual_delta: ESTABLISHED all-amplitude invisible-kernel classification and exact observable quotient ranks.
class_covered: SPECULATIVE six complex S128 frozen coefficient coordinates, L_lambda=-iN6-lambda C4(T45), every real lambda and original fixed qpm views.
premises:
- explorations/conditional-build/lc-connection-merge-2026-12-17.md
- explorations/conditional-build/lc-observable-cost-2026-12-21.md
- explorations/conditional-build/lc-merge-view-descent-2026-12-21.md
source_bridge:
  status: conditional
  reason: Fixed coefficient comparator and supplied views/costs, not a native on-shell domain or physical current.
kill_condition: An observable quotient rank does not decide positivity or constitute an original bet kill.
---

# A fixed generator has two exceptional nonzero amplitudes

**ESTABLISHED:** for the unchanged frozen six-spinor system, the minimal quotient retaining both original views and predicting them under one fixed generator has complex dimension

| Fixed real amplitude | Permanently invisible dimension | Observable quotient dimension |
|---|---:|---:|
| lambda=0 | 256 | 512 |
| lambda=+2 or -2 | 64 | 704 |
| every other real lambda | 0 | 768 |

The exceptional64 states are stationary: their generator is zero. At zero amplitude the invisible256 states instead form an invariant oscillatory pair. At generic amplitude all six coordinates eventually affect the original views. These are information dimensions, not particle counts or positive-state dimensions.

This closes the **fixed-generator observability prerequisite** explicitly left uncomputed by LC487. It neither solves its covariance feasibility equations nor excludes positive conserved forms. The earlier common-pair rank768 theorem remains correct: a readout required to work simultaneously for N and C cannot use cancellations at an isolated amplitude.

GU-COMPARATOR-ROUTING: Classification: `CONVENTIONAL_COMPARATOR`; [method](../../lab/methods/source-native-comparator-routing.md). SPECULATIVE lane C; K95 held, K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, priority or physical-choice change. No lane-B absorption.

```gu-typed-objects
result: exact fixed-flow invisible kernels and minimal observable quotients
carrier: six complex S128 natural predictive coordinates LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: supplied unit minimum-quotient view costs ON=original-qplus-qminus
real_structure: complex coefficient states, real fixed amplitude, owned rational Clifford convention
grading: observable versus permanently invisible, not physical gauge
action_owner: repository-construction -- frozen N6 and C4(T45) coefficient comparator
target: LC487 fixed-flow observable quotient MAP-TYPE=quotient
```

program_target: BET-POSITIVE-MERGE; tier: T2; expected_delta: fixed-flow quotient classification; actual_delta: ESTABLISHED exact rank table, no positivity conclusion.

## 1. Selection, registration and what is new

LC491 is due; both active bets are17/24. Merge is chosen by readiness: LC487 specifies this exact fixed-flow computation, while the Joint Witness continuation needs a specified stronger quantum domain/current prescription. No new action, norm, view, amplitude fit or covariance family is supplied.

[Preregistration](../../lab/process/lc-fixed-flow-preregistration-2026-12-21.json), published at `3a06290d4`, fixes E/R/U=.80/.02/.18, one readiness-informed attempt and at most40 grouped controls. Hand row elimination and read-only candidate inspection informed the forecast; symbolic controls followed publication. All real amplitudes were fixed as the target before computation, including0 and the candidate exceptional values±2.

LC403 owns the natural six-coordinate matrices and their exact intertwining with E1920. LC463 owns observability under words in both N and C, not powers of a single combination. LC471 owns the large-amplitude moving-cost obstruction, not a classification for every amplitude. LC487 supplies the exact observable-quotient positivity criterion but leaves its actual quotient uncomputed. This run fills that last gap; none of those earlier results is reissued as new scientific credit.

## 2. Fixed objects and the decisive column

Write the natural coordinates as z=(f,a,b,c,d,e), each in S128, and retain

    q+=(f,a+b), q-=(f,a-b), O=(f,a,b),
    L_lambda=-iN-lambda C.

The two q views and O contain exactly the same instantaneous information. Their kernel intersection is ker O. The actual matrices are those in [the connection-merge certificate](../../lab/process/lc-connection-merge-certificates.json); all lower terms in this **declared two-term frozen flow** are retained. This is not the full D2 background lower operator.

The first and fourth coordinate equations are exactly

    f'=-i c-(lambda/2)b,
    c'=-(i/2)f-lambda d.                                (1)

The coefficient of e in the d equation is

    A_lambda=-i I-(lambda/4) G,  G=gamma5 gamma6,
    G²=-4I.                                             (2)

No other coordinate equation contains e. The e equation itself has no e coefficient. These facts are read from and checked against the actual matrices, not inferred from their spectra.

## 3. All permanently invisible states

Let

    N_lambda=intersection_(k=0,...,767) ker(O L_lambda^k).

Cayley-Hamilton identifies this with the initial states whose O output is zero for all real times. The following direct proof supplies a much shorter observation horizon.

If a trajectory has f=a=b=0 identically, equation(1) gives c=0. For lambda!=0 it also gives d=0. The d equation then reduces to A_lambda e=0. Conversely, a state supported only in e with A_lambda e=0 is annihilated by L_lambda, because only the d row can receive e and its coefficient is precisely A_lambda. Thus

    N_lambda={(0,0,0,0,0,e): A_lambda e=0}, lambda!=0.  (3)

For lambda=0 the natural N matrix has the independent last pair d'=-i e, e'=-(i/2)d, with no feedback from this pair to f,a,b,c. Therefore

    N_0={(0,0,0,0,d,e)}.                                (4)

This pair is invisible and invariant, not stationary except at zero state.

The exact product

    (-iI-lambda G/4)(-iI+lambda G/4)
                  =(lambda²/4-1)I                     (5)

shows A_lambda is invertible except at lambda=±2. Its inverse elsewhere is the second factor divided by lambda²/4-1. At lambda=±2 put

    P_hidden=(I+i lambda G/4)/2,
    P_visible=(I-i lambda G/4)/2.

They are complementary idempotents and

    A_lambda=-2i P_visible, ker A_lambda=im P_hidden.

Since gamma5²=2I and gamma5 G=-G gamma5, the invertible gamma5 maps either G eigenspace isomorphically onto the other. G²=-4I has distinct complex roots, so its two eigenspaces each have dimension64 in S128. This proves the table without a numerical rank tolerance or a 768-dimensional eigensolver.

## 4. A short observation jet and exact decoders

Form the six block rows

    T_lambda=(F,Arow,Brow, F L_lambda,
                         F L_lambda²,F L_lambda³),      (6)

where Arow and Brow select a and b. These are available from the original view values and their first three time derivatives. The notation is row composition Q L^k, not L^k Q.

Gaussian elimination of its first five block columns has pivots

    I, I, I, -iI, i lambda I.

For lambda!=0, after normalizing those pivots and eliminating the corresponding columns, the remaining block is i lambda A_lambda. The [certificate](../../lab/process/lc-fixed-flow-certificates.json) supplies the exact rational Clifford left multiplier E_lambda with

    E_lambda T_lambda=diag(I,I,I,I,I,i lambda A_lambda). (7)

Together with(5), it gives a two-sided inverse of T_lambda at every generic amplitude. At±2 the same equation gives rank5*128+64=704 and kernel(3). At zero one does not use an elimination matrix containing1/lambda: the first four rows recover f,a,b,c directly, and the remaining rows have no d,e columns. Their rank is512.

The full original view jets through order2 have no e column. For lambda!=0, at least64 e directions become visible at order3, so a third derivative is necessary to recover the eventual observable quotient. At zero one derivative is necessary and sufficient. The finite-kernel calculation plus invariance in section3 shows no later derivative adds information. Thus this is a minimal predictive quotient, not just the rank of a selected finite jet.

## 5. Quotient maps and the remaining positive-cost test

At zero use pi_0=diag(I,I,I,I,0,0), identifying its range with the four-spinor quotient. At±2 use

    pi_lambda=diag(I,I,I,I,I,P_visible),

identifying its range with the704-dimensional quotient. At other amplitudes use pi=I. In each case the kernel is exactly N_lambda and

    pi L=pi L pi,     q± pi=q±.

The induced generator is pi L restricted to ran pi. These statements require only idempotence and invariance; no orthogonality of pi is presumed. The inclusion of ran pi is a right inverse. Original view surjectivity is retained, since their components f,a,b are unaffected.

LC487 can now be applied without an uncomputed observability assumption. Moving positive conserved forms retaining both supplied unit minimum-quotient costs exist exactly when, on the specified observable quotient, there is Sigma>0 with

    Lbar Sigma+Sigma Lbar†=0,
    qbar± Sigma qbar±†=I256.                            (8)

The dagger and covariance equations use a declared basis of that quotient. A projected matrix on the redundant six-block range should not be tested for strict positivity on all768 coordinates. Conversely, the scalar loss of64 dimensions at±2 supplies no positive solution of(8) by itself.

**UNDETERMINED:** feasibility of(8) at the remaining amplitudes, exact spectrum/Jordan structure, any native solution/current adapter and physical positivity. LC471's large-amplitude exclusion is reused only in its owned regime. No amplitude is chosen as a physical value. A new computation should solve(8) or supply a native bridge, not repeat this rank table or vary view norms.

## 6. Verification and continuation

The [probe](../../tests/program-focus/lc_fixed_flow_probe.py) passes35 exact grouped controls. It authenticates inherited hashes, native intertwiners, the symbolic extension of the Clifford multiplication law, rational row elimination, generic two-sided decoder, exceptional projectors, invariant kernels, unchanged views, and the required derivative order. No numerical solver or spectral sampling is used. Replay passed. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-lc-fixed-flow-review.md) accepts the proof and controls with no scientific corrections. Outcome ESTABLISHED, Brier .0728.

This is a SPECULATIVE finite-coefficient result, not a new action or domain. The original bet remains active. No scientific matrix or ledger absorption occurs. Counter491->492, Merge17->18/24, Joint17/24 and LB324 unchanged. Eight full U01 obligations remain; U03 deferred,E1 unspent/not ready. B492 returns to the native harmonic inverse and nonlinear convergence problem. The next LC favors Joint by remaining time box if nothing else changes.
