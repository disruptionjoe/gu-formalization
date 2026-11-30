---
title: Completed fermion growth is already present in the lower term
status: exploration
doc_type: structural-result
created: '2026-11-30'
program_target: LB-CLASS
tier: T1
expected_delta: Separate principal, lower-only and mixed instability; test the actual fermionic scalar cone and state the joint admission criterion.
actual_delta: All thirteen completed principal matrices obey the reciprocal K95 Clifford relation. The tangential principal evolution is bounded; the lower term alone has two certified growing rank4 clusters. A uniform-in-tangential-frequency estimate separates this growth from arbitrarily fast normal principal growth. The naive cone cutoff pulled back along i(k)=(k,0_normal) retains the already-owned k=+/-1 completed instability. Joint CW admission needs the image of both linearized field equations, not merely a nonzero current derivative.
class_covered: K95 repository-completed wedge/SE fermion member on E1920 and its O8 record, actual lower L, fixed section normal-jet completion, tangential axis1 and held F. Full principal Clifford identity only; no full ambient lower PDE or source-selected physical state.
premises:
- explorations/conditional-build/dirac-threshold-memory-2026-11-29.md
- explorations/conditional-build/cw-driven-fermion-2026-11-29.md
- explorations/conditional-build/bet-2plus1-cw-admission-2026-11-29.md
- explorations/conditional-build/fermion-common-module-2026-11-29.md
- lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md
source_bridge:
  status: conditional
  reason: Source p46 eq9.16 displays southeast zero and unspecified candidate grammar; this completed member has southeast -11c_j/12 and held normal jets. No common coupled background, fermion-state admission or physical quotient identifies the computed member with a source-required theory.
kill_condition: Bounded principal evolution with lower-only unstable modes excludes the claim that this completed tangential growth requires an unstable principal frequency. It does not exclude a different completion or joint state rule.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: COMPLETED-FERMION-GROWTH-REMOVED-BY-PRINCIPAL-CONE-ALONE
target_claim_verdict: EXCLUDED_IN_DECLARED_CLASS
canon_verdict_change: none
matrix_or_ledger_effect: Conditional mathematical evidence only; no source, scientific cell, ledger, pillar or choice-budget verdict change.
---

# The principal cone does not explain all the completed fermion growth

**GU*, conditional completed member.** The time-normalized spatial principal symbol has a scalar square. The frozen
first-order evolution factors a scalar wave operator with its opposite-spatial
partner; the entire time-containing symbol does not itself have a scalar square. Nevertheless the already-owned tangential
exponential instability requires the lower completion, and that lower term
is itself unstable. These are two distinct mathematical facts. They neither
identify the physical fermion domain nor diagnose a condensate.

| State | Finding |
|---|---|
| ESTABLISHED | On full E1920, all thirteen spatial/normal time-normalized matrices obey the exact Clifford relation (1). |
| ESTABLISHED | For tangential axis1, the principal evolution is bounded for every fixed real momentum; the completed evolution has the uniform-in-momentum estimate (3). |
| ESTABLISHED | The lower term L alone has a growing rank4 cluster in each of two exact512-dimensional O8 blocks, with real parts greater than1.2353. FL=0 makes these nonzero-eigenvalue modes F-invisible before interaction. |
| RULED OUT | The naive cutoff pulled back along i(k)=(k,0_normal) removes the known completed tangential instability: Q(i(+/-1))=1. This rule is an identity on these records, not an owned ambient or full CW projector. |
| NOT MODELED / UNDETERMINED | A jointly admitted physical fermion/connection domain, identity with wedge imaginary-connection packets, a native condensate, physical time normalization, or K77 transfer. |

```gu-typed-objects
result: completed fermion principal cone and lower instability
carrier: E=(S128)^15 with O8=(S128)^8 record LAYER=ambient BRIDGE=held-section-normal-jet-completion CHIRALITY=S-FULL-DIRAC
pairing: auxiliary coefficient norms and max-block Hilbert norm ON=full-held-coefficient-carrier
real_structure: K95 native rational Clifford algebra with complex coefficient representation
grading: matrix parity only; no physical chirality or connection conjugation-parity identification
action_owner: repository-construction -- completed wedge/SE member, not printed southeast-zero source symbol
target: principal symbol, completed evolution and F MAP-TYPE=intertwiner
```

## 1. Preflight, reuse and source custody

`program_target: LB-CLASS`; `tier: T1`;
`expected_delta:` principal/lower separation and joint admission criterion;
`actual_delta:` exact principal factorization, certified lower-only growth and
paired-range admission. Kill scope is above. The wave began
November29 and completed November30. Counter189 permits ordinary B; no dueLC,
new stationary seed, state rule, coupling, condensate or action is introduced.

Reuse lookup found no literal match for the combined query; direct owners
8437fd0e, dd6f0a72 and cc23731b2 were read. They own the k=+/-1 instability,
operator coefficients and CW transfer gap, but do not isolate L or certify the
full13-generator relation here. The common-module result already shows a
separate **secular** response can survive a semisimple principal member; that
is precedent, not a proof for the present exponential cluster.

**Observer/readout premise:** full indefinite state, partial F, no demand for a
positive global observer or individual view autonomy. **Property layer:**
completed coefficient evolution, not physical probability, energy or records.

The source extraction of p46 eq9.16--20 owns independent barred/unbarred fields
and a bilinear current. It displays a southeast-zero candidate. The exact
fixture here instead has southeast `-11 c_j/12`, and L fixes the existing
`F=U=0`, `b=H` normal-density/connection completion. Do not call its scalar
square the printed source's Dirac-square theorem.

Outcomes were: principal growth would prioritize principal admission; lower
or mixed growth would require the lower completion/domain. The exact relation
and lower-only certificate select the latter. Spatial-L2 driven evolution is
a surviving harder alternative, but cannot replace the missing common-domain
map. No world-novelty claim; the linear ODE and range arguments are standard.

## 2. Full principal algebra and the tangential bound

Let d=(-1,1,1,1,2,2,2,2,6,12,-2,-2,-2,-4) and
N_a=A_0^{-1}A_a for a=1,...,13. Rational Clifford computation on E1920 gives

    N_a N_b + N_b N_a = (2 delta_ab/d_a) I.                 (1)

Thus N(eta)^2=Q(eta)I, Q=sum_(a=1)^13 eta_a^2/d_a.
At frozen coefficients, (partial_t-N(partial))(partial_t+N(partial))
=partial_t^2-sum_a partial_a^2/d_a. This opposite-partner factorization
is distinct from squaring the full symbol tau I+N(eta).
For the principal Fourier evolution M_pr=-i N(eta):

- Q>0: two imaginary frequencies, a diagonalizable matrix (the polynomial is square-free), and bounded
  evolution at each fixed eta.
- Q<0: real growing/decaying frequencies +/-sqrt(-Q).
- Q=0: N^2=0; nonzero N gives linear secular growth. Explicit witness:
  eta1=1, eta13=2. Cone-boundary nilpotence is not bounded oscillation.

Both signs occur: each N_a has zero trace by anticommutation with an
invertible different generator, hence so does N(eta).
These pointwise statements are not a uniform estimate near Q=0. A function
space, cone-boundary control and interaction invariance are additional debts.
The cone is geometrically compatible with an ultrahyperbolic comparator; it is
not the bosonic printed operator's nineteen-cluster CW domain.

On the held tangential axis, N1^2=I holds also on O8. Exactly,

    exp(-ik N1 t) = cos(kt) I - i sin(kt) N1.                (2)

In the maximum of eight standard128-spinor Hilbert norms, the probe supplies
conservative bounds ||N1||<=62/3 and ||L||<=167/4 by triangle inequalities
on concrete Clifford blades. Set K=1+62/3=65/3. Duhamel and Gronwall give

    ||exp(t(L-ik N1))|| <= (65/3) exp((10855/12)t),           (3)
    t>=0, all real k.

The large constant is a certificate, not a rate prediction. It is independent
of tangential frequency. This completed one-axis system therefore does not
have arbitrarily fast growth as |k| grows. Nothing in (3) bounds arbitrary
normal frequency or the distinct wedge operator.

## 3. Lower-only certificate and the scalar-cone test

The probe reconstructs actual L entries over Q(i,sqrt2,sqrt3), with directed
interval enclosures. Its exact zero pattern separates two512 blocks. A verified
invariant-graph contraction in each block gives rank4 clusters centered at

    1.235710262883134 + 0.084821381074517 i,

with certified disk radii below0.000317 and0.000315 respectively. Every
cluster eigenvalue has real part>1.2353. The contraction bounds are<0.061;
the complement inverse-defect/isolation budgets are<0.061. Numerical Schur vectors
only initialize these certificates. No eigensolver tolerance is used as proof.

The exact identity FL=0 implies F annihilates these entire spectral clusters:
L is invertible on each cluster, so every cluster vector is L of a cluster vector.
At nonzero k the owned FM0=D(k)F similarly explains F-invisibility of growing
modes, since D(k) has only imaginary spectrum. The old interaction then exposes
them; it does not create the zero-coupling instability.

L and N1 do not commute. We do **not** claim the lower-only cluster continues
to the previously certified k=1 cluster without crossings. The two claims
actually needed are proved separately: the principal part alone is bounded;
L alone is unstable. Mixed terms alter the spectrum.

Define the tested naive cutoff explicitly: embed the completed momentum by
i(k)=(k,0_normal), and multiply every record coefficient by
1_{Q(i(k))>=0}. At held k=+/-1, Q(i(k))=1. The earlier
completed k=+/-1 growing modes would all remain under this formal restriction. Therefore that restriction alone does not cure this completed
system. The held normal jets are not an assertion that these trajectories lift
to normal-constant ambient solutions. This finding does not prove that a full
CW-type joint rule admits them.

## 4. What a nonzero background would have to change

At a genuinely common background write the coupled linearized equations as

    B a = J' u,       D u + K_c a = 0,       a in D_CW.      (4)

Here u includes barred variables and the chosen reality/domain data;
K_c is the connection variation in the fermion equation, distinct from the
norm constant K in (3). All operators must have a common declared domain.
Exact admission is

    (J'u,-Du) in range(a -> (Ba,K_c a), a in D_CW).          (5)

This supplies a practical test without inventing a Green inverse. Nonzero
J' is insufficient: even injective J' can be accommodated by admitted a for
every u. Conversely J'u in B(D_CW) alone is insufficient because the second
field equation can fail. The probe gives exact2-dimensional controls for
both errors; the finite logical core is checked separately in Lean.

At the previously declared common zero-fermion/product-domain background,
J'=0 and K_c=0; reuse the earlier conditional decoupling result. A classical
nonzero spinor background and a quantum bilinear condensate with zero
one-point spinor expectation are different inputs. The latter requires its
state, response/self-energy and linearization; it cannot be substituted into
(4) by relabeling a mean-field matrix.

W216 remains a conditional BdG proxy; W224 §5 explicitly leaves the native
interacting condensate unbuilt. Moreover W216's9/(2Rs) ceiling depends on
W175, whose native gap is withdrawn in CURRENT-STATE. That ceiling is not an
available admission or stability certificate. No condensate construction is
opened by this wave.

## 5. Off-shell and physical interpretation audit

| Owner | What remains valid | What does not transfer |
|---|---|---|
| c39f7baa /8437fd0e constant C4(T45) | Exact closure, fixed-control growth, visibility, memory and estimator results at stated parameters | The constant control is off-shell for the selected printed connection equation; no coupled physical instability |
| dd6f0a72 | Full CW-mode local vertex rank and conditional zero-background tangent lemma | A current vertex is not a fermion-state admission rule |
| cc23731b2 | Weak growth exposure under a generalized periodic full CW-shell coefficient | No global spatial-L2 or joint physical-background theorem |
| This wave | Completed-member scalar principal cone, L-only growth and uniform tangential estimate | No source-operator theorem, physical vacuum diagnosis or identification with wedge normal packets |

Bounded-error estimation remains an auxiliary control result at its owned
observable parameter points. It does not stabilize the state or supply a
physical observer. The rates0.73493 and1.23571 are coefficient-time rates;
a time/scale dictionary and common cosmological background are missing.
Feynman/Hardy and pair-creation interpretations remain comparators with no
state/propagator/current map supplied here. No continuum bath is introduced.

## 6. Validation, linkage and continuation

The exact probe reports108 checks and two rigorous lower-only spectral graphs.
Finite Lean checks cover algebraic eigenmode and joint-admission implications,
not the full Clifford calculation, analytic semigroup estimate or ambient PDE.
Two specialist and one hostile internal reviews accept the corrected scope.
All nine finite Lean statements compile. Eight relevant process gates pass;
the same three historical typed-carrier defects and historical reverse-scaffold
literal-sentence defect remain outside this footprint. Details live in the evidence.

**Shared objects / linkage:** existing A0/Aj, lowerL, O8 and F distinguish
principal admissibility from completed dynamics (ESTABLISHED). Joint CW
fermion admission, physical norm/current, persistent records and source
selection remain NOT MODELED / UNDETERMINED. No added choices or ledger verdicts.
**Close match:** a strongly hyperbolic tangential principal system with an
unstable bounded lower perturbation; ordinary finite-dimensional spectral
and joint-range theory, not a BCS identification.

Next: test the missing joint normal-jet/fermion admission bridge using (5),
or a source-faithful completion discriminator; compare against the metric
Gauss--Codazzi bridge under ordinary selection. Do not spend another wave
changing constant controls or treating a hand-chosen stable eigenspace as CW.
The time-normalized principal cone is now owned for this member; interacting
preservation and full-domain transfer are the exact revival inputs.
