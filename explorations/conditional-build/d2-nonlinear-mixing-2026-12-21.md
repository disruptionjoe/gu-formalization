---
title: Native nonlinear correction couples frequencies and needs a nonstationary inverse
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 957cbae7ec4b25838c32ce201729fd0e721c325f
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test a frequency-uniform native nonlinear correction mechanism.
actual_delta: UNDETERMINED uniform nonlinear correction; exact mixed response and finite projected nonlinear solutions identified.
class_covered: B457 fixed small-h zero-matter constant-eta D2 connection map on one ordinary local fibre regulator and real clock, with B480 correction data.
premises:
- explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md
- explorations/conditional-build/d2-quantitative-harmonics-2026-12-21.md
- explorations/conditional-build/d2-linear-domain-2026-12-21.md
- explorations/conditional-build/d2-metric-quadratic-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same reconstructed action; no SOURCE or physical-state identification.
kill_condition: Failure to prove a uniform estimate is not nonlinear nonexistence.
---

# The nonlinear test needs the forced response, not just its interaction source

**UNDETERMINED:** the registered frequency-uniform correction estimate needed for actual nonlinear coupled convergence. This run does not establish an exact native cancellation of the large inverse factors, nor prove that they actually grow. It identifies the full response that must be bounded and obtains actual solutions of each finite projected metric problem. The amplitude neighborhood can shrink with the cutoff; the unprojected metric equation remains open.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: native mixed residual derivative and finite projected nonlinear correction
carrier: full primary-minus connection fields with constant basic eta and zero matter LAYER=ambient CHIRALITY=N/A
pairing: original integrated weak metric variation ON=basic-metric-tests
real_structure: real fields with conjugate periodic Fourier characters
grading: auxiliary Cauchy data and temporal harmonics, not physical modes
action_owner: repository-construction -- same D2 Sw
target: derivative of the actual connection-to-metric-residual map MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: nonlinear uniform correction; actual_delta: UNDETERMINED.

## 1. Fixed test and reuse

[Preregistration](../../lab/process/d2-nonlinear-mixing-preregistration-2026-12-21.json), published at `546ef9eab`: E/R/U=.20/.05/.75, readiness-informed, one attempt, cap40 grouped exact controls. ESTABLISHED requires a uniform correction mechanism sufficient for nonlinear convergence; neither a derivative identity nor finite invertibility meets that criterion.

[B457](d2-nonlinear-domain-2026-12-21.md) owns the actual nonlinear connection solution map S(b), with G(b)=E_g(S(b)). [B458](d2-quantitative-harmonics-2026-12-21.md) supplies the periodic version, exact zero mean, and stationary inverse estimates. [B480](d2-linear-domain-2026-12-21.md) completes the linear histories. [B448](d2-metric-quadratic-2026-12-21.md) owns the direct quadratic metric source S2 and its polarization B2. Reusing these does not supply an inverse of DG(b) at nonzero b. Targeted search of this lineage found no such bound.

Fix the same existential sufficiently-small h, ordinary regulator V, real clock omega and seed bank. These owners do not provide a numerical certified parameter triple with evaluated integrated matrices at all frequencies. The present results are analytic statements on that declared class, not a numerical computation at h=1/12.

## 2. Full mixed derivative on the native connection-solution map

Keep the metric fixed. Write the exact connection equation as

    E_T(Tstar+w)=L w+N(w,w),
    A=L M,   S(b)=Tstar+M a(b).

The auxiliary equation is A a+N(Ma,Ma)=0 with jets0..32 zero and jet33=b. Let K=DS(0). For initial directions u,c, differentiating twice gives

    A a_uc=-B_N(Ku,Kc),  auxiliary jets0..33 of a_uc =0,
    Z(u,c)=M a_uc,       L Z(u,c)=-B_N(Ku,Kc),
    D²G(0)[u,c]=H_gT Z(u,c)+B2(Ku,Kc).                 (1)

Here B_N is the full polarization (no factor1/2):

    B_N(U,V)=-(2/3)*^-1[Theta(UV+VU)+(UV+VU)Theta
                                  -U Theta V-V Theta U].

B2 is S2[U+V]-S2[U]-S2[V], using B448's ordered formula. It retains the derivative terms, the mass/Hodge variation and all three Tstar positions in the cubic action. H_gT Z retains the original geometric responses and fibre-face content. Thus testing B_N alone or B2 alone cannot decide the derivative of the metric residual. There is no metric perturbation in (1); this is the fixed-metric nonlinear route already selected by B457, not a replacement for full metric dynamics.

At general small b, V_c=DS(b)c instead solves

    (L+B_N(S(b)-Tstar, .)) V_c=0,
    DG(b)c=(D_T E_g at S(b)) V_c,                       (2)

with the derivative of the same auxiliary initial-data map. The highest-normal coefficient remains invertible on the original small-data neighborhood; the nonlinear connection map already owns this. It does not make the integrated metric row invertible.

## 3. Which frequencies and which inverse

Take u to be B457's real nonzero first-harmonic coupled tangent datum, so DG(0)u=0 and Ku is nonzero. Write its characters as u_+,u_- at labels +1,-1. For a datum c_j at label j, time-translation covariance of the coefficients and zero-jet forced solution yields only labels k=j+1,j-1 in (1). At k=0 the complete metric response vanishes: mean G(b)=0 for every small periodic b, hence mean D²G(0)[u,c]=0. The forced connection field at zero character need not vanish.

Let J_j=h B(v Q_j)^-1 be B480's auxiliary right inverse, with v=Vol(V). It obeys DG(0)J=I on nonzero characters. Characterwise, or on each finite cutoff with ordinary analytic output, the first variation of the **right-preconditioned** operator is

    DG(epsilon u)J = I + epsilon E + O(epsilon²),
    E_kj r = [H_gT Z(u,J_j r)+B2(Ku,K_j J_j r)]_k.    (3)

The notation Ku in (3) means the appropriate +1 or -1 part for k-j. The inverse in (3) is the input-frequency Q_j inverse. In contrast, a data-space iteration b -> b-JG(b) involves an output-frequency J_k. They are different compositions; switching denominators without changing domains is invalid. Both normalization factors h and v stay in either composition.

No analytic operator expansion on the Gaussian intersection is asserted: DG(epsilon u)J need not map that space to itself. Only this first variation is nearest-neighbor in harmonic index. S(epsilon u) is generally not a one-harmonic field. Higher Taylor coefficients can generate farther couplings, so (3) is not an exact tridiagonal representation of DG(epsilon u).

## 4. The estimate obtained, and the estimate still absent

Reserve fixed nested analytic margins for the finite derivatives and forced solution before choosing parameters, as in B480. For fixed u, homogeneous forward CK, the algebraic B_N, forced CK and the finite-order B448 metric variation give an unpreconditioned mixed bound

    ||[D²G(0)[u,c_j]]_(j±1)|| <= C_u exp(C|j|)||c_j||. (4)

Polynomial factors from derivatives are absorbed into the exponential. The original compact-fibre integral is bounded on those domains; no face is discarded. Equivalently this bound follows from the bounded second derivative of the uniform analytic map between reserved strips applied to a single character. There is no new lower bound in (4).

After inserting the owned J_j estimate, this gives only

    ||E_(j±1),j|| <= C_u exp(C|j|log(|j|+1)+C|j|).      (5)

This is an upper bound, not a measured rate or a proof of unboundedness. The base-test derivative factors in B448 force the zero-output cancellation, but that fact does not cancel Q_j^-1 at nonzero outputs. No exact native factorization accomplishing that cancellation is established here. Such a factorization could still exist.

On each finite window 0<|j|<=N the analytic matrix P_N DG(epsilon u)J_N equals identity at epsilon=0, so it is invertible in some neighborhood depending on N. This fact alone provides neither an N-independent neighborhood nor an inverse of the full operator. The remainder O(epsilon²) also has to be controlled, not just E. Shrinking analytic margins repeatedly is not a convergence proof. The Gaussian linear completion from B480 does not repair nonlinear composition.

**Missing object:** a right inverse or adequate approximate inverse for the actual DG(b), with estimates on a specified nonlinear-compatible scale uniform over the nonstationary backgrounds used in a convergent iteration. Equations(1)–(3) specify its first native mixing test. The absent estimate is not a new action, regulator, boundary choice, or evidence of nonexistence.

## 5. What can be solved exactly at each finite cutoff

There is a stronger finite statement than cancellation of finitely many amplitude orders. Let P_N project metric residuals onto labels 0<|j|<=N. Let J_N insert the B480 correction data for those labels only. On the finite-dimensional real space of conjugate-paired residual coefficients define

    F_N(epsilon,r)=P_N G(epsilon u+J_N r).

It is analytic near zero, F_N(0,0)=0 and D_r F_N(0,0)=I. The finite-dimensional analytic implicit-function theorem yields an analytic r_N(epsilon) near zero with

    P_N G(epsilon u+J_N r_N(epsilon))=0,
    r_N(0)=0,  r_N'(0)=0.                              (6)

The derivative vanishes because DG(0)u=0. Consequently S(epsilon u+J_N r_N(epsilon)) is an actual nonlinear connection solution on the same reserved domain, with every selected metric harmonic zero exactly and nonzero first physical tangent Ku. The mean metric row vanishes by the owned identity. Higher metric harmonics remain; no projection is inserted into the action or the connection equation. Reality follows from the real analytic theorem and conjugate-paired construction.

The allowed amplitude interval may depend on N. Neither convergence of r_N as N grows nor a common nonzero interval is proved. This does not promote the registered outcome to ESTABLISHED. It is a precise finite endpoint of the attempted uniform correction, not a substitute for the full equation.

## 6. Verification and next step

The [probe](../../tests/program-focus/d2_nonlinear_mixing_probe.py) passes25 grouped controls for ordered polarizations, the chain derivative, forced-source sign, normalization, preconditioner placement, sideband/zero-output bookkeeping and finite-window inference controls. These are algebraic controls authenticated to the cited native formulas, not evaluated native integrated matrices. Analytic applicability is the argument above, subject to [T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-nonlinear-mixing-review.md).

Outcome UNDETERMINED for uniform nonlinear convergence; E/R/U=.20/.05/.75 gives Brier .105. No claim that this method or native solutions are ruled out. The next attempt must estimate the full nonstationary inverse (including the remainder) or supply an alternative actual coupled analytic theorem. Do not spend follow-ups on the derivative formula, another finite cutoff, or another Gaussian-linear variant alone.

Counter481->482, LB316->317; both bets16/24 unchanged, LC483 precedence retained. Eight full U01 obligations remain, zero additions or closures. U03 deferred; E1 unspent/not ready. No physical or scientific status promotion.
