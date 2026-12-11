---
title: The secular mean slope survives the full consistent cubic-trace family
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: LB-CLASS descriptor-to-state requirements
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Decide whether the prior bank obstruction extends to the full owned consistent cubic-trace space without fitting a larger bank.
actual_delta: "ESTABLISHED preparation-independent nonzero secular mean-source slope at the original signed p/m frequencies. Bounded quartic mean response is RULED OUT in this full consistent cubic-trace class with fixed lower-order inputs; actual nonlinear fate remains UNDETERMINED."
class_covered: Frozen K95 printed kappa12, fixed owned first/second-order John profiles and cubic forcing, arbitrary complete consistent cubic traces at signed p/m with conjugate reality, arbitrary quartic growing mean trace; formal fixed-time epsilon4 hierarchy. No varied lower-order history, full nonlinear solution or SOURCE necessity claim.
premises:
- lab/process/full-trace-secular-preregistration.json
- explorations/conditional-build/consistent-trace-2026-12-09.md
- explorations/conditional-build/mean-trace-map-2026-12-10.md
- explorations/conditional-build/mean-bounded-response-2026-12-10.md
source_bridge:
  status: conditional
  reason: Owned printed coefficient equations do not establish common action/state/boundary dynamics, a uniform nonlinear remainder or a source-required bounded-coefficient preparation.
kill_condition: A native homogeneous consistent trace with a secular output, or a non-simple finite resolvent pole at the declared frequencies, defeats the extension argument. Only the fixed lower-order coefficient preparation class is tested.
---

# A full preparation-class statement, without a larger tuned bank

program_target: LB-CLASS

tier: T1

expected_delta: replace the16-parameter bank restriction by the full owned consistent cubic-trace family.

actual_delta: ESTABLISHED invariant nonzero secular slope across that full family; bounded quartic mean response RULED OUT at this fixed coefficient scope.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Basis `9a1f1bf33f2f13836c41ef9740bbdcf90f9245d7`; preregistration `a4879f4a8` published before computation. Regular325, LC not due. [Geometry-versus-physics routing](../../GEOMETER-VS-PHYSICS-OBJECTS.md) T09–T17 applies: printed equation, action variation, coefficient output and physical observable remain distinct.

```gu-typed-objects
result: preparation-invariant secular quartic mean output
carrier: full K95 printed E229376 at original signed p/m labels, complete consistent cubic traces and quartic mean coefficients LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: finite coefficient boundedness only; no positive physical energy ON=coefficient_histories
real_structure: opposite Fourier labels conjugate, paired outputs real
grading: fixed-time epsilon order and Fourier label; not particle grading
action_owner: source-print -- frozen low-Phi printed equation, not an action Euler equation
target: complete cubic trace to growing quartic mean source MAP-TYPE=homomorphism
```

## 1. Statement and exact quantifiers

Fix the original lower-order John profiles, frequencies, forcing, kappa=12 and printed equation used by [mean-trace-map](mean-trace-map-2026-12-10.md). At each original Fourier label k, the [complete trace theorem](consistent-trace-2026-12-09.md) gives

    e3,k(0)=h_alg,k+eta_k, eta_k in im Pi_k.

Allow **every** eta_k in this full114660-complex-dimensional space, not just the16-real-parameter source-generated bank. Opposite labels remain conjugate. Also allow arbitrary independent growing quartic mean initial trace. The first- and second-order histories and the resulting cubic forcing are fixed. Altering those is a different test.

**Proposition.** In this class the named growing mean-source coordinate (a,form mask,Clifford mask)=(-12,2,3) has

    F_eta(t)=s t+b_eta(t), s=1805120/403,

where b_eta is bounded for t>=0. Therefore every corresponding quartic mean response is an exponential homogeneous term plus

    -(451280/1209)t + a bounded function.

No consistent cubic preparation and no free quartic mean trace makes this response bounded on the half-line. The size of the bounded remainder may depend on eta; no uniform bound over unbounded preparation amplitudes is asserted.

This is a formal coefficient theorem. It is not a claim that an actual nonlinear solution grows without bound, or that a uniformly bounded coefficient expansion is source-required. Requirements(i)–(iii), action-class representativeness and physical preparation remain UNDETERMINED. No matrix/ledger row or SOURCE grade changes.

## 2. Full resolvent, rather than determinant counting

Let T=P(dt), S=P(i k_spatial), A=12I+S and q(z)=-z²-r². The complete-trace owner gives, away from q=0 and massive poles,

    R(z)=(A+zT)^(-1)
        = Z(z)/12-P(z)Z(z)/144
          +sum_a (12-P(z))/(144-4a q(z)) Pi_a(z),     (1)
    P(z)=zT+S,
    a in {1,12,22,30,36,40,42,-1,...,-12}.

Z and Pi_a are polynomial spectral projectors in P(z)²/q(z), so they are analytic wherever q is nonzero. This is the owned full matrix-inverse identity, not an inference from determinant multiplicities or the42-state realization. The owned polynomial part at infinity has degree at most1; the corresponding generalized-zero descriptor block has index at most2.

At the two original spatial labels,

    r_p²=585/4, omega_p=27/2;
    r_m²=45,    omega_m=-9.

The possible finite poles obey

    z²=-(r²+36/a).

The [probe](../../tests/program-focus/full_trace_secular_probe.py) checks all19 values for each label. They are strictly positive inside the parentheses, distinct, and nonzero; their minima are441/4 and9 respectively. Each scalar denominator has simple zeros because its derivative8az is nonzero there. At a massive pole q=36/a!=0, all projector numerators are analytic and all other massive denominators are nonzero. Thus **every matrix entry of R has at most a simple pole**.

The apparent q=0 singularities cannot introduce additional poles: the owned determinant is

    det(A+zT)=12^114716 product_a(144-4a q(z))^(d_a/2).

At q=0 it is nonzero. Since A+zT is a polynomial matrix, its inverse is analytic in a neighborhood of such a point. The projector singularities there are removable. Also A is invertible at z=0 for both labels, as checked exactly.

These observations bound pole orders of the actual inverse. A repeated determinant factor alone would not do so.

## 3. Consequence on the entire consistent tangent space

Set K=A^(-1)T. In the complete-trace decomposition K=N on im J with N²=0, and K_F invertible on im Pi. The homogeneous finite generator is F=-K_F^(-1). Multiplication of the inverse by T gives

    R(z)T = N on im J,
    R(z)T = (zI-F)^(-1) on im Pi.                    (2)

Thus the resolvent of F has at most simple poles, all among the imaginary frequencies in§2. By finite-dimensional Jordan decomposition, F is semisimple with purely imaginary spectrum. Every homogeneous consistent solution exp(Ft)eta is bounded for all real t in a fixed auxiliary coordinate norm. This statement is over the full im Pi, not over the sparse bank.

Demodulation replaces F by G=F-i omega I. It preserves semisimplicity and imaginary spectrum. There is a zero demodulated frequency at a=1, but it is **semisimple**. This does not contradict the previous forced42-state nilpotent block: augmenting a resonantly forced ODE by a constant coordinate can produce a Jordan chain even when its homogeneous generator is semisimple.

Exact countercontrol: the homogeneous two-state generator N=[[0,1],[0,0]] has only zero eigenvalues but inverse off-diagonal z^(-2) and a linearly growing solution. This defeats an eigenvalue-only shortcut; the simple-pole proof excludes precisely this possibility in the declared native finite tangent. A below-threshold r²=0,a=-1 control gives real poles±6, showing why the spatial-frequency premise matters.

## 4. Bounded changes of preparation cannot change secular slope

Two consistent solutions with the same forcing differ by a homogeneous finite solution. In the demodulated variables,

    delta v_k(t)=exp(G_k t)delta eta_k.

The full quartic mean-source formula is

    F(t)=mathcalG[t R31+R40
          +sum_k B(U_-k,h_alg,k+v_k(t))].             (3)

All U, h_alg, R31 and R40 are fixed here. The difference between two preparations is therefore a finite sum of fixed linear output maps applied to bounded homogeneous histories. It is a bounded finite oscillatory sum. Hence it cannot alter the coefficient of t.

Use eta=0 as a convenient reference member of the complete affine family. It is consistent, not adopted as physical. The previous [exact slope certificate](../../lab/process/mean-bounded-response-certificates.json), derived from the native42-state reachable forced realization, supplies its secular coefficient. The new probe independently reproduces its projector and all30 output slopes from the stored A,C,Z matrices; the named coordinate has s=1805120/403. Since every other consistent preparation changes only the bounded term, that same coefficient holds throughout the full family.

The old identity C N Z_bank=0 is **not** used to extrapolate from16 directions to114660. The full-space resolvent argument supplies that extension. The small realization supplies only the inhomogeneous reference slope.

At this order, other cubic Fourier labels cannot change the mean in(3): U has support only at signed p/m, and the mean bilinear pairing requires opposite labels. This support observation does not classify their own evolution. Nor does the present theorem authorize changing the second-order correction, which would change the fixed forcing and possibly the secular coefficient.

## 5. Mean response and the scope of the exclusion

For the named a=-12 output, lambda=sqrt(3)>0 and

    y'=lambda y+(lambda/12)F_eta.

Every constant or oscillatory term b exp(i nu t) has a bounded particular solution

    (lambda/12)b exp(i nu t)/(i nu-lambda).

The linear source s t has particular solution -s t/12-s/(12lambda). Consequently the general solution is

    y(t)=c exp(lambda t)-s t/12+bounded_oscillatory_part(t). (4)

If c=0, the nonzero linear term is unbounded. If c!=0, the exponential dominates the linear and bounded terms. No choice of the free mean initial trace produces bounded y. One coordinate suffices to exclude boundedness of the complete growing mean output. This proves the proposition.

| Question | Outcome |
|---|---|
| Homogeneous complete consistent input histories bounded at signed p/m | ESTABLISHED from simple finite resolvent poles and imaginary spectrum. |
| Secular slope unchanged by any consistent cubic preparation with fixed lower orders | ESTABLISHED; s=1805120/403 in named output. |
| Bounded quartic mean response somewhere in this full preparation class | RULED OUT, even with arbitrary free quartic mean trace. |
| Changing lower-order histories, frequency pair or equation removes the slope | UNDETERMINED; outside the fixed class. |
| Actual nonlinear solution boundedness, physical observability, positive state or gauge meaning | UNDETERMINED; no uniform nonlinear remainder/common physical realization supplied. |

The number114660 is per complex Fourier label, not a physical degree-of-freedom count. Conjugate opposite labels are not additional independent complex choices. No fraction of the full theory or physical-state dimension follows.

## 6. Verification and inference limits

The certificate contains101 exact checks of shell factors, simple scalar roots, q=0 controls, the inherited native slope and scalar response identities. The full native operator is not densely enumerated. The finite-dimensional matrix resolvent/Jordan and bounded-output implications are reviewed written proofs, relying on the owned full-symbol and complete-trace theorems.

The [Lean core](../../Lean/GUFormalization/FullTraceSecular.lean) checks that adding a bounded change preserves a linear-plus-bounded form, bounds sums, proves nonzero-linear-plus-bounded cannot be bounded on t>=0, and verifies coefficient/margin arithmetic. It does **not** formalize the native resolvent, spectral bridge, perturbation expansion or actual nonlinear stability. Two specialist reviews and a hostile review accepted this scoped proof before acceptance.

Forecast E/R/U=.65/.15/.20 is for the full-class secular-invariance proposition; the associated bounded-response consequence is RULED OUT. These are not conflicting forecast labels. The earlier two bank diagnostics remain distinct attempts and evidence.

## 7. What changes and what is next

The fixed lower-order preparation question is closed at formal epsilon4 scope: a larger cubic trace bank cannot remove this secular term. Repeating bank searches under the same fixed forcing would add no discriminator. This is a statement about that class, not a priority-policy amendment.

The next informative distinction is **secular drift versus resummable motion**: determine whether the exact secular vector is tangent to an already owned family of lower-order solutions, with its modulation equation derived by solvability and a controlled remainder. Such a test would keep the printed owner and declare the family first; it would not assume that a frequency shift stabilizes the system or silently replace the current fixed-background class. Without that owner, the precise remaining requirement is a uniform nonlinear continuation/remainder, not another initial-trace choice.

## Acceptance and accounting

101 exact assertions pass on generation and replay. The limited Lean file compiles with the pinned compiler, serialized at -j1. [Internal T1 review](../../lab/process/hostile-reviews/full-trace-secular-2026-12-11.md) records two specialist and one hostile acceptance; no outside review or complete native Lean formalization is claimed. Forecast ESTABLISHED, Brier0.185, first registered full-consistent-trace invariance attempt; preceding bank tests remain distinct. Regular325->326; LB199->200; all bets and packet caps unchanged. No SOURCE, ledger, action-class, grade, priority or physical-choice change.

Native focus, delta, kill-target, frontmatter, routing, path-hygiene, roadmap-link and whitespace checks pass. The typed-carrier audit retains the same four inherited defects, with no new defect. Protected science, prior forecasts/reuse, bet and packet budgets, local links and the exact14-file footprint were checked against the basis.
