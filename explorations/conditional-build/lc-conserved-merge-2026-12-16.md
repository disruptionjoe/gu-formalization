---
title: Positive conserved forms preserve the two fixed quotient norms
status: exploration
doc_type: structural-result
created: '2026-12-16'
basis_revision: 89d535866fb2a383f36cdaa2a357727b9bbab313
program_target: BET-POSITIVE-MERGE
tier: T2
expected_delta: Positive conserved metric compatible with unchanged original view norms.
actual_delta: ESTABLISHED a nonunique positive conserved metric family on the existing512-dimensional predictive quotient.
class_covered: Fixed reference K95 principal Fourier system with generator -iN6, all complex1920 initial amplitudes, linear initialization and readout, finite-dimensional autonomous prediction.
premises:
- explorations/conditional-build/lc-view-jets-2026-12-14.md
- explorations/conditional-build/lc-support-descent-2026-12-15.md
- explorations/conditional-build/memory-two-map-2026-12-16.md
source_bridge:
  status: conditional
  reason: Frozen coefficient quotient, not a globally invariant D2 solution sector or physical observer law.
kill_condition: Failure of the exact intertwiner or observable-rank certificate invalidates this predictive quotient only.
missing_object: Same-action admitted domain and conserved current for a physical merged readout.
classification: CONVENTIONAL_COMPARATOR
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Positive conservation and unchanged local costs are compatible, but not selective

**ESTABLISHED:** the owned frozen N6 four-view predictive quotient admits a continuum of positive conserved Hermitian forms inducing exactly the previously fixed unit minimum-quotient norms on both original views. **UNDETERMINED:** a same-action physical domain/current and a rule selecting a norm. This is a SPECULATIVE lane-C auxiliary coefficient construction, not a physical-state adoption.

**GU-COMPARATOR-ROUTING:** Classification: `CONVENTIONAL_COMPARATOR`; [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md). Held K95; K77 control unused. No SOURCE, grade, verdict, cap, priority or physical-choice change.

program_target: BET-POSITIVE-MERGE; tier: T2; expected_delta: fixed-norm conserved positive merge; actual_delta: exact positive nonunique family.

## Scope and selection

LC395 is due. Both active bets have19 runs remaining; Positive Merge wins readiness because its [predictive quotient](lc-predictive-merge-2026-12-16.md) and [fixed minimum-quotient costs](lc-quotient-merge-2026-12-14.md) are already owned. Joint Witness needs a further interacting-domain prescription. This completes the predecessor's stated next test; it does not repeat its rank computation or refit its local norms.

[Preregistration](../../lab/process/lc-conserved-merge-preregistration-2026-12-16.json), commit cac902149479407761941f4f36bbac9bf36bbacb, precedes computation. E/R/U=.90/.01/.09 was explicitly verification-informed by a hand-derived candidate, not a blind discovery forecast. Outcome ESTABLISHED; Brier .0182. Starting basis89d5358; disjoint D2 review refinement2ff19ac was incorporated before publication without changing this test.

```gu-typed-objects
result: positive conserved auxiliary metric with fixed minimum-quotient view norms
carrier: four S128 outputs of E1920 LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: auxiliary positive-coordinate Hermitian dagger ON=frozen-coefficient-system
real_structure: complex amplitudes with independent bars; real rational Clifford coefficients
grading: information quotient only, not particles or gauge
action_owner: repository-construction -- D2 fixed-reference principal coefficients, no lower terms
target: finite coefficient metric compatibility MAP-TYPE=quotient
```

## Exact construction

Reuse Zx=(f,a,b,c)=(Fx,FN4x,FN5x,FN6x), rank512 and ZN6=MZ. Evolution is zdot=-iMz at unit real Fourier momentum, with no lower matrix V. It is not asserted to be a global invariant sector of coupled D2. Dagger is the positive-coordinate convention gamma_j†=sign(gamma_j²)gamma_j, not an action-derived star.

Write D=-gamma0 gamma6/2, U_j=gamma0 gamma_j/2, V_j=-gamma_j gamma6/4 for j=4,5. Inherited Clifford squares give

    D†=D, D²=I/2, U_j†=U_j, U_j²=I/2,
    U_j D=V_j=-D U_j, V_j†=-V_j, V_j†V_j=I/4.

The previously owned symbol is

    M = [ 0    0  0  I
          V4   D  0  U4
          V5   0  D  U5
          I/2  0  0  0 ].

Define covariance C(t)=G(t)^-1 by

    C(t) = [ I    0    0    -t D
             0   I/2   0    (1-t)V4
             0    0   I/2   (1-t)V5
            -t D -(1-t)V4 -(1-t)V5 I/2 ].

Direct multiplication proves MC=CM† for all real t. In the certificate this identity is affine in t and checked at five distinct rational values; equality at two already proves the affine identity. The Schur and congruence identities are polynomial of degree at most two and are checked at the same five values, so three suffice. Inverses and current identities are evaluated at the two fixed positive witnesses; the displayed congruence/inverse proof establishes the remaining open interval. The Schur complement of A=diag(I,I/2,I/2), with B the upper last column, is

    s(t)I = I/2 - B† A^-1 B = (1-t)(3t-1) I/2.

Thus this family is positive exactly for1/3<t<1. This is not a classification of all conserved metrics. For T=[[I,-A^-1 B],[0,I]], T†CT=diag(A,sI), and G=T diag(A^-1,s^-1 I)T†. Therefore M†G=GM and (-iM)†G+G(-iM)=0.

The fixed preregistered witness t=1/2 has s=1/8. The second fixed witness t=3/4 has s=5/32 and a distinct G. Endpoints1/3 and1 are singular; t=0 is indefinite. No solver or fitted normalization is used.

## The original norms really are unchanged

For q±z=(f,a±b), exact multiplication gives q±Cq±†=I256. A surjective q with metric G induces the minimum-extension squared norm y†(qG^-1q†)^-1y. Both views consequently retain their original unit norms. This is a minimum quotient construction, not restriction to an arbitrarily chosen embedding and not a sum of view costs.

The joint old readout O=(f,a,b) has covariance A, so its induced metric is diag(I,2I,2I), equivalently the K=0 member of the old fixed-norm merge family in(f,a+b,a-b) coordinates. Different t change correlations with the extra predictive coordinate c, not those costs. Conservation plus the two costs therefore does not select a unique extension.

The pulled-back form Z†GZ is positive semidefinite of rank512, radical kerZ of dimension1408, and conserved under -iN6. It is not positive on the entire1920 carrier, and its radical is not proved gauge. The original views alone remain non-autonomous. The unchanged-current obstruction in [moving-view-current](moving-view-current-2026-11-29.md) uses a different current convention; no contradiction or revival follows.

As an exact explanatory check, changing coordinates to(f,a-U4f,b-U5f,c) decouples the(f,c) oscillator from two D blocks. Hence M²=I/2: this quotient symbol is semisimple with real eigenvalues contained in{±1/sqrt(2)}, and its time generator has imaginary eigenvalues. This is a fixed principal-only quotient statement, not stability of the full frozen carrier, either stationary sheet, or the coupled action.

## Verification and continuation

[Probe](../../tests/program-focus/lc_conserved_merge_probe.py) and [certificate](../../lab/process/lc-conserved-merge-certificates.json):50 exact checks, authenticated inherited coefficients, Schur congruence, two-sided inverse, both fixed quotient norms, covariance and metric conservation, ambient semidefinite conservation, decoupling and planted wrong-sign/identity controls. Rank512 and the native onto map are inherited from the predecessor's exact pivot proof; this probe authenticates its certificate and dependencies, verifies its coordinate inverse and rechecks the intertwiner, rather than claiming a second independent rank proof. Reproduce with `python tests/program-focus/lc_conserved_merge_probe.py --verify` in the documented scientific environment. [T2 specialist review](../../lab/process/hostile-reviews/2026-12-16-lc-conserved-merge-review.md) is internal review, not external or Lean certification.

Positive Merge5->6/24,18 remaining; Joint Witness remains5/24,19 remaining. Scientific counter395->396; LB count unchanged. No matrix-cell/intersection/shrinkage or ledger movement. Ordinary B resumes by existing rules; Joint Witness leads the next LC tie-break if counts stay unchanged.

The useful continuation is a same-construction lower-term/domain/current bridge, not more auxiliary norm variants. A lane-B transfer requires physical readouts, admitted dynamics and an action-derived conserved pairing on the same system. No prescribed boundary, norm, state, density or realization is adopted here.

Plain English: one extra view already made this frozen mode predictable; it can also carry positive conserved costs that respect the two original views. Those requirements still leave a choice. The next question is whether the full action supplies and preserves the corresponding domain and current.
