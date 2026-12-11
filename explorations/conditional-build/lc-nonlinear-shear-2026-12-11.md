---
title: Exact nonlinear shear residual and coupled homogeneous constraint
status: exploration
doc_type: structural-result
created: '2026-12-11'
program_target: BET-COSMOLOGY
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Replace one assumed remainder component with the exact nonlinear shear term of the owned leading action.
actual_delta: ESTABLISHED radial cubic shear self-term and coupled lapse/scale/scalar identities in the leading4D model; nonlinear fate and native14D remainder UNDETERMINED.
class_covered: Positive-reference leading4D Einstein-frame metric/scalar action, real diagonal BianchiI on rectangular T3, positive lapse and scale, F-positive scalar chart; compactly supported time variations, full shear higher jets subject to the lapse constraint.
premises:
- lab/process/lc-nonlinear-shear-preregistration.json
- explorations/conditional-build/cosmology-roll-tensor-2026-12-08.md
- explorations/conditional-build/lc-shear-remainder-2026-12-10.md
source_bridge:
  status: conditional
  reason: Repository leading4D action only; omitted14D terms, source-selected state and cosmological observation map not supplied.
kill_condition: A failed identity binds this reduced-action diagnostic; no whole-theory, late-time nonlinear stability or empirical bet verdict.
---

# Shear self-interaction is radial; the background must evolve with it

program_target: BET-COSMOLOGY

tier: T2

expected_delta: compute the actual reduced anisotropic remainder, retaining its coupled constraints.

actual_delta: ESTABLISHED exact cubic self-term and constraint propagation; full nonlinear fate UNDETERMINED.

**GU-COMPARATOR-ROUTING.** Classification: `INTERNAL_STRUCTURAL_ONLY`. See [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md). Held K95 leading metric reduction, not the printed connection equation, source adjoint-one-form dark energy, a physical state or a measured energy. No new action or datum.

## Selection, criteria and reuse

Due LC at335; all three bets had23/24 runs used. The existing cosmology tie preference applies. [Preregistration](../../lab/process/lc-nonlinear-shear-preregistration.json) and forecast E/R/U=.75/.05/.20 were published at `da5634f69` before CAS. This forecast concerns completion of the exact action/constraint diagnostic, not a forecast of global instability. One registered attempt on nonlinear-shear-residual; historical linear-roll and conditional-bound attempts are reused, not recounted.

The [rolling tensor owner](cosmology-roll-tensor-2026-12-08.md) treats linear shear on an exact nonlinear isotropic background. The [remainder owner](lc-shear-remainder-2026-12-10.md) assumes a bound on an unspecified correction. The present computation supplies the nonlinear diagonal shear term **inside the same leading4D model**, together with the background equations it changes. It does not estimate the omitted14D terms. Scoped search of cosmology, shear and wedge owners found no existing full diagonal nonlinear action/constraint derivation; the quadratic scalar-sourced tensor result is a different perturbative question.

```gu-typed-objects
result: exact homogeneous leading-model nonlinear residual and constraint identity
carrier: real A,N,psi and two independent diagonal shear coordinates beta_i on T3 LAYER=observed BRIDGE=conditional-leading-reduction CHIRALITY=N/A
pairing: canonical higher-derivative action and auxiliary shear size, not positive physical energy ON=homogeneous_jets
real_structure: real metric and scalar, Fref and alpha positive
grading: nonlinear shear amplitude retained exactly inside leading4D action; no particle count
action_owner: repository-construction -- unchanged positive-moment Einstein-frame rewrite
target: action-to-reduced-equation derivation MAP-TYPE=restriction
```

## 1. Fixed action, lapse and endpoints

Use the owner's Einstein-frame action, writing F for its positive **constant** Fref, not the varying Jordan scalar:

```
S = integral sqrt(-g) [ F R + alpha C²/2 - (dpsi)²/2 - V(psi) ],
g = A(eta)²[-N(eta)² d eta² + sum_i exp(2 beta_i(eta)) dx_i²],
sum_i beta_i=0,  A,N,F,alpha>0.
```

V is the same owned scalar potential; no function is fitted or changed. Derivatives below are conformal-time primes until cosmic time is explicitly introduced. Set v_i=beta_i', w_i=beta_i'', S2=sum v_i². The exact reduced bulk Lagrangian is

```
L = -6F A'²/N + A² psi'²/(2N) - N A⁴ V
    + F A² S2/N
    + alpha/N³ sum_i (w_i - N' v_i/N)²
    + (2alpha/3N³) S2².                            (1)
```

The complete removed endpoint derivative, per unit coordinate spatial volume, is

```
d/deta [6F A A'/N + (4alpha/3) sum_i (v_i/N)³].  (2)
```

It is not a chosen physical boundary action. Equivalence here concerns local Euler equations with compactly supported variations; admitting nonzero endpoint variations requires keeping and matching their flux separately. In particular N' in (1) must be varied before fixing N=1.

Independent curvature checks on the volume-one conformal metric at N=1 give

```
R=S2,  Ric²=S2²+sum w_i²,
E_i=C_(0i0i)=-w_i/2-v_i²+S2/3,
C²=8 sum E_i²
  =2 sum w_i²+(4/3)S2² + d/deta[(8/3)sum v_i³]. (3)
```

The spatial magnetic Weyl part vanishes. The trace-free three-variable identity sum v_i⁴=S2²/2 gives the quartic term. The probe derives (3) independently from Riem²-2Ric²+R²/3 and from the electric Weyl components, and checks the lapse-aware endpoint.

Diagonal homogeneous reduction is consistent for this parity-even action: translations enforce homogeneity; the independent spatial reflections of the rectangular torus force off-diagonal metric and momentum equations to vanish on the ansatz. Lapse, scale, scalar and two shear variations cover the remaining components. This does not cover arbitrary off-diagonal homogeneous data or inhomogeneous modes.

## 2. Coupled equations, without discarding higher-derivative data

After variation, choose N=1. The two constrained shear Euler equations imply that all three trace-free quantities

```
j_i = beta_i''' - (F/alpha) A² v_i - (4/3) S2 v_i,
sum_i j_i=0,     j_i'=0                         (4)
```

are constant. Explicitly, variations of beta_1,beta_2 with beta_3=-beta_1-beta_2 give 2alpha(j_1'-j_3') and 2alpha(j_2'-j_3'); their trace-free sum gives (4). No condition j_i=0 is imposed. The map from beta_i''' to j_i is invertible at fixed lower jets, so the fourth-order shear data are retained, **subject to the coupled lapse constraint**.

The scale and scalar equations are

```
12F A'' + A psi'² -4A³ V +2F A S2 =0,
(A² psi')' + A⁴ V_psi =0.                       (5)
```

The lapse equation is

```
C = 6F A'² - A² psi'²/2 - A⁴ V - F A² S2
    -alpha sum w_i² +2alpha sum v_i beta_i'''
    -2alpha S2² =0.                             (6)
```

Writing E_A,E_psi,E_beta1,E_beta2 for the Euler expressions with convention partial L - D(partial L/partial q') + D²(partial L/partial q''), the exact identity is

```
C' = E_A A' + E_psi psi' + E_beta1 beta_1' + E_beta2 beta_2'. (7)
```

Thus constraint-satisfying initial data propagate under the other equations wherever the regular solution exists. A separate higher-derivative Noether-energy calculation gives energy=-C. This is a constraint identity, **not** a positive-energy statement.

Equations (4)–(6) supply a closed local reduced evolution/constraint system: evolve A,A',psi,psi',beta_i,v_i,w_i, with constant j_i and the two trace-free relations, on A>0 in the scalar chart. No future condition or stable subspace is selected. They do not provide a global continuation theorem.

## 3. The actual shear residual

Use Einstein cosmic time dt=A d eta, H=dot A/A, and u_i=dot beta_i. From (4), exactly,

```
u_i'' +3H u_i' +(2H²+Hdot-F/alpha)u_i
  = j_i A^(-3) + rho_i,
rho_i=(4/3)(sum_j u_j²)u_i.                     (8)
```

Primes on u in (8) denote cosmic derivatives. The self-term is cubic and radial in the two-dimensional trace-free shear plane. For beta=(-2h,h,h), u=dot h, its scalar value is 8u³. At infinitesimal shear it vanishes and the full owned rolling linear equation, including its integration constant, is recovered.

**ESTABLISHED at equation scope:** this explicit shear self-interaction has the same sign as each shear component. It is not an adverse-sign damping residual on the old positive-component cone. This is not a theorem that all coupled solutions grow: H,Hdot,A and psi now solve (5)–(6), rather than remaining the isotropic roll.

For comparison with the old absolute residual budget only, if

```
sum u_j² <= r² Hi²,
```

then for each component

```
|rho_i| <= (4r²/3) Hi² |u_i|
        <= (4r²/3)(Hi |u_i'|+Hi² |u_i|).         (9)
```

Consequently r²<10/21 puts this term below the former eta<40/63 margin **provided the former background inequalities and solution hypotheses also hold**. Hi is the old isotropic limiting Hubble constant, retained as a fixed reference for this auxiliary comparison, not a proved limit of anisotropic solutions. The bound is sufficient and deliberately conservative; the actual self-term's sign is favorable to that cone. It is not a physical amplitude cutoff or an adopted norm.

## 4. What prevents the old growth proof from becoming a nonlinear theorem?

The scale equation now gives

```
Hdot=V/(3F)-dot psi²/(12F)-(sum u_i²)/6-2H².     (10)
```

The lapse constraint contains both signs and higher shear jets. It cannot simply be replaced by the isotropic Friedmann equation to recover Hdot=-dot psi²/(4F). The old bounds Hi<=H<=4Hi/3 and Hdot<=0 therefore require a new coupled estimate, not substitution of (8) into the old proof. Likewise the cubic self-term is only one component of the difference from a fixed FLRW-background evolution.

This isolates two different remaining obligations:

1. **Owned equations, not yet analyzed globally:** establish an invariant region or controlled continuation for the coupled system (4)–(6), or exhibit its exit, with constraint-compatible initial data.
2. **Not supplied by this reduction:** an estimate for the omitted native14D terms on the same domain and variables. Nothing in the new cubic formula bounds them.

No claim of nonlinear blowup, stabilization, physical positivity, CMB compatibility or SOURCE validity follows.

## Results, review and accounting

| Question | Outcome |
|---|---|
| Exact nonlinear diagonal shear residual from the held leading action | ESTABLISHED, (8), with both polarizations |
| Lapse variation and constraint propagation retained | ESTABLISHED, (6)–(7) |
| Comparison with prior conditional residual margin | ESTABLISHED sufficient bound (9), conditional on its unchanged background hypotheses |
| Late-time nonlinear anisotropic fate / native14D accuracy | UNDETERMINED, with separate obligations above |
| Original physical cosmology bet and calibrated observations | UNDETERMINED; no empirical criterion met by this calculation |

[Probe](../../tests/program-focus/lc_nonlinear_shear_probe.py), [certificate](../../lab/process/lc-nonlinear-shear-certificates.json), [internal T2 review](../../lab/process/hostile-reviews/lc-nonlinear-shear-2026-12-11.md). Twenty-three exact assertions pass on production and replay. A hand-entered expected scale-EL sign was corrected when the derived expression disagreed; an algebraically equivalent sensitivity comparison was changed to an expanded-zero check. Review replaced a trivial numeric sign assertion with an actual wrong-quartic-sign Lagrangian mutation and its nonzero Euler discrepancy. No criterion, action or class changed. The omitted-N' control also fails against the correct constraint. The analytic scope/truncation argument is independently reviewed; this is not an external or Lean certification.

Forecast ESTABLISHED; Brier0.105, first registered attempt for this nonlinear-shear diagnostic. LC335→336, BET-COSMOLOGY23→24/24, LB207 unchanged. Its existing time box is exhausted and not extended. The original empirical bet is left UNDETERMINED, not scientifically killed by a reduced-model equation. No matrix/ledger absorption, SOURCE verdict, priority, packet-cap or physical-choice change.

Plain English: we have now computed a real nonlinear feedback term rather than assuming an error bound. Its sign does not damp the shear, but the same action also changes the expansion and scalar evolution, so the old growth proof cannot simply be reused. The next informative mathematical test is the coupled system's constraint-preserving evolution; the native14D accuracy question remains separate. This run consumes the final authorized cosmology slot, not a new packet.
