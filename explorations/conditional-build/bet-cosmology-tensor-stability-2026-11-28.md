---
title: The fixed wedge curvature ratio cannot stabilize both de Sitter metric sectors
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: BET-COSMOLOGY
tier: T1
expected_delta: Test the independent tensor channel hidden by exact FLRW and decide joint scalar/tensor linear stability across the fixed-ratio coefficient class
actual_delta: Every expanding de Sitter background in the nonzero fixed-ratio quadratic class has a gauge-invariant growing scalar or tensor mode; positive reference moments give tensor growth faster than twice H
class_covered: Linearized unrestricted real local four-dimensional metric Euler equations with constant A, alpha nonzero, beta=5alpha/2, and c admitting an expanding de Sitter background; ordinary smooth local perturbations including homogeneous anisotropy
premises:
- Owned leading wedge metric reduction and its fixed Ricci-square/R-square ratio; scalar full-row identity and critical witness reused
- Lorentz signature minus-plus-plus-plus, expanding flat de Sitter patch with Lambda=3H squared positive, A Lambda+c/2=0
- Complete fourth-order metric equations retained with ordinary real local modes; no order reduction, state projection or physical quotient assumed
- Positive finite covariantly moving reference moment cone only for the stronger specialized tensor-rate bound
source_bridge:
  status: conditional
  reason: Source supplies neither this repaired leading reduction and reference nor the physical admission of its extra metric modes; SC-COS one-form claims are not identified with this quadratic cosmology
kill_condition: An admitted gauge-invariant growing mode excludes local linear stability in the declared class; a failed full-row, gauge or coefficient match defeats that inference only
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Lane C context only; no scientific matrix or physics-ledger absorption without separate lane-B rederivation
---

# Exact isotropy hides an independent unstable sector

program_target: BET-COSMOLOGY
tier: T1
expected_delta: Check the full tensor channel and the simultaneous stability of the existing coefficient class.
actual_delta: The scalar and tensor mass relation forces a local growing mode; signed reference changes that fix the scalar do not fix both sectors.

**ESTABLISHED:** For the declared nonzero-quadratic fixed-ratio class, every expanding de Sitter background has an ordinary real local linearized metric solution with growing gauge-invariant curvature. At least one scalar or tensor growth exponent satisfies

    r/H >= [sqrt(71/3)-3]/2 = 0.9324... .                   (1)

For the existing positive finite-reference wedge subclass, the tensor sector alone has

    r_T/H >= [sqrt(11883/235)-3]/2 = 2.0554... .             (2)

**RULED OUT:** Local linear stability of all ordinary metric perturbations on these backgrounds, including attempts to stabilize both sectors by only changing nonzero constant coefficients while preserving `beta/alpha=5/2`. This covers the previously retained signed-reference *scalar* survivor at this additional tensor gate. It does not invalidate its correctly scoped scalar calculation.

**ESTABLISHED mathematical survivors:** Exact isotropic solutions, specially restricted linear data, and the singular `alpha=beta=0` formal Einstein limit. None is thereby a selected physical repair.

**NOT EXCLUDED / UNDETERMINED routes:** Changed curvature ratios or equations and as-yet unbuilt physical-domain/quotient prescriptions. Their viability is not established by this exclusion.

**NOT MODELED / UNDETERMINED:** Full14D or higher-order stability, nonlinear anisotropic endpoints, quantum norms/ghost removal, source-native cosmology or an observed time to disruption. Arbitrarily small amplitudes postpone nonlinear departure; exact zero amplitudes do not grow. The bound is on a linear exponent relative to this model's H, not an amplitude-independent deadline or a DESI prediction.

```gu-typed-objects
result: local de Sitter scalar/tensor stability discriminator
carrier: real reduced four-metric, homogeneous traceless spatial perturbations and conformal scalar representatives LAYER=observed CHIRALITY=N/A
pairing: real Lorentz metric variation and orthonormal curvature components; no physical quantum norm ON=reduced_bosonic_metric
real_structure: minus-plus-plus-plus and native K95-derived coefficients upstream; no K77 or positive-comparator transfer
grading: scalar versus tensor under background spatial rotations; not fermion chirality
action_owner: repository-construction -- owned leading wedge quadratic metric reduction and its structurally defined fixed-ratio extension
target: full linearized Euler rows, scalar curvature and electric Weyl curvature MAP-TYPE=intertwiner
```

## 1. Why this test, and what was already known

Basis `1254dcd1f9281ded7bfc81f4eadf45fafcf2eaa5`. Counter135 mandates LC-BETS; all three active bets have17 runs left. BET-COSMOLOGY wins the tie by a supplied-input gate which adds no matter action: exact FLRW discards the Weyl/tensor perturbation, expressly left open by the [nonlinear roll result](bet-cosmology-nonlinear-roll-2026-11-28.md). Its exact background and FLRW stable manifold are not a stability statement for general metric perturbations.

Reuse, do not regrade: [wedge Einstein reduction](wedge-shiab-einstein-reduction-2026-11-27.md) owns the action coefficients, positive moment cone and scalar row; [growth/reference comparison](bet-cosmology-wedge-growth-2026-11-27.md) owns the signed scalar survivor and pure-Einstein control; [volume-restricted analysis](unimodular-lambda-and-scalar-2026-11-28.md) owns a full-row critical scalar representative. The [causal-source result](wedge-causal-source-response-2026-11-28.md) concerns an independently forced scalar response. This wave needs no source-preparation assumption.

Predeclared outcomes: a stable tensor sector leaves that repair alive at this gate; an admitted growing tensor excludes robust local isotropic stability; a joint coefficient identity can extend the exclusion beyond positive references. The strongest alternative, adding conventional dust/radiation and its full constraint, introduces a physical stress bridge that source GU has not selected. That comparison remains available; the present vacuum test is cheaper and broader.

Source custody: SC-ACT-01/02 (draft p43–45, eq9.1/9.4/9.7–9.10) supplies action grammar and printed variations, not this uniquely selected metric reduction. SC-ACT-05 (p46 eq9.20, with eq9.18–9.19 type information) supplies total residuals, not a derived observed Hilbert stress. SC-COS-50/51 are TOE2025 02:14:44/02:22:20; SC-COS-52 is UCSD2025 00:02:05, completed00:25:56–00:27:00. Their source-native adjoint-one-form and identity claims are not conventional scalar quintessence. All register polarities and verdicts stay unchanged. K95/K77, complete versus reduced equations, state admission and physical norms remain separate under GEOMETER-VS-PHYSICS.

The quadratic-gravity operator is known. [Lü–Pope, eq6](https://arxiv.org/html/1101.1971v3) gives its general constant-curvature linearization *before* imposing their later `alpha=-3beta` specialization. We use the local differential identity as a check, not their AdS boundary/stability conclusions. A direct de Sitter Bianchi-I derivation below fixes signs independently. No world-novelty claim is made.

## 2. Structural class and full tensor equation

Hold the real constant-coefficient action density

    A R + alpha Ric² + beta R² + c,
    alpha !=0, beta=(5/2)alpha,
    Lambda=3H²>0,  A Lambda+c/2=0.                         (3)

The last relation ensures the de Sitter metric solves every background row; both quadratic Euler tensors vanish on four-dimensional Einstein backgrounds. No division by A is needed, so A=c=0 is also admitted if alpha is nonzero. Boundary terms are handled by compact interior variations. The calculation is local or per unit homogeneous coordinate volume; an infinite homogeneous action or R3-L2 state is not asserted.

Set `a_i=exp(Ht+epsilon u_i(t))`, `sum u_i=0`, with unit lapse after variation. The exact directional rates are `H_i=H+epsilon u_i'`. To quadratic order,

    R=12H²+epsilon² sum(u_i'²),
    Ric²=36H⁴+epsilon²[6H² sum(u_i'²)
                       +sum(u_i''+3H u_i')²]+O(epsilon⁴).

The volume `a_1 a_2 a_3=exp(3Ht)` is exact along this shear path. The quadratic action is

    integral exp(3Ht) sum[
      (A+6alpha H²+24beta H²)u_i'²
      +alpha(u_i''+3H u_i')²]dt.

After integrating the cross term with its **time-dependent** volume, the last square becomes `alpha u_i''²` up to a boundary. Define

    B_T=A+6alpha H²+24beta H²
       =A+2Lambda(alpha+4beta).

Each traceless polarization obeys

    D_t(D_t+3H)[alpha D_t(D_t+3H)-B_T]u_i=0.              (4)

This is a full-row mode, not an ansatz-only equation. Before fixing lapse/volume, take `a_i=exp(V+epsilon u_i)`, arbitrary `N(t),V(t)`. The action has no linear shear term for any N,V, so the linear Hamiltonian and spatial-trace equations vanish. Homogeneity and diagonal reflections make momentum and off-diagonal rows zero. At the isotropic background, rotation covariance makes the traceless-spatial linear operator the same on every polarization; the difference equations from the shear variation therefore supply all remaining rows. The exact probe checks the arbitrary-lapse/volume evenness and curvature expansion. Equivalently, these perturbations are four-dimensional transverse-traceless and `delta R=0`; Lü–Pope eq6 reduces to the same tensor factor.

The extra tensor mass convention is

    (box-2Lambda/3-M_T²)h_mu nu=0,
    M_T²=-B_T/alpha=-A/alpha-22Lambda.                    (5)

The sign is calibrated independently by (4): when `B_T/alpha>0`, there is a real positive root `r_T(r_T+3H)=B_T/alpha`. This is not an inference from the word “ghost.”

## 3. The growing anisotropy is not gauge

For `u_i=v_i exp(rt)`, `sum v_i=0`, at least one nonzero v_i, the orthonormal electric Weyl curvature is

    delta C_(0i0i)=-(u_i''+H u_i')/2
                 =-r(r+H)v_i exp(rt)/2.                 (6)

It is nonzero for r>0. Background Weyl curvature vanishes, so its linear variation is invariant under infinitesimal coordinate changes. Constant u_i, by contrast, only rescales spatial coordinates and has zero Weyl curvature; the GR decaying shear mode is also retained as a control. This proves a local geometric instability without claiming a physical quantum norm, a normalizable homogeneous state on R3, or growth on every cosmological history.

## 4. Joint scalar/tensor theorem, including exceptional coefficients

Let `b=beta+alpha/3=17alpha/6`. The owned scalar mass is `m_s²=A/(6b)=A/(17alpha)`. Equation (5) implies exactly

    M_T²+17m_s²+22Lambda=0.                               (7)

For Lambda>0, both masses cannot be nonnegative. A mass label alone would not be enough; the mode admission checks are:

* If M_T²<0, equations (4) and (6) give a full-row growing tensor mode with nonzero Weyl curvature.
* If m_s²<0, the owned full conformal row is `delta E=D[(A-6b box)phi]`, `delta R=-(3box+4Lambda)phi`, where `D=g box-Hess+Lambda g`. A scalar exponential with `r(r+3H)=-m_s²` gives nonzero curvature unless `F0=A+8bLambda=0`.
* At that exceptional F0=0, `m_s²=-4H²`. The explicit representative `phi=t exp(Ht)/(15H)` gives `delta R=exp(Ht)`, `D(delta R)=0`, and `(A-6b box)phi=2b delta R`. Thus every metric row still vanishes and curvature still grows. This is the existing critical witness, not a division by F0 or a new inference from a degenerate mass formula.

The branches exhaust the class. In particular, at B_T=0 the tensor factor has repeated massless roots, but the scalar is strictly unstable; at m_s²=0 the tensor is strictly unstable. There is no simultaneous zero-mode exception.

The rate bound is also class-wide. Put `x=m_s²/H²`. The scalar and tensor tachyon strengths are `-x` and `17x+66`, respectively, when positive. Since

    17(-x)+(17x+66)=66,
    max(-x,17x+66)>=11/3,

at least one admitted curvature mode has (1). Equality of the two strengths occurs at `x=-11/3`; the critical scalar case has strength4 and is safely covered. This is an exponent bound, not a proof that every state contains that mode.

## 5. Positive moments and the prior signed reference

The owned wedge coefficients are

    alpha=h m0/2, A=-99h m1/4,
    Lambda=235m2/(88m1), h!=0,
    m0,m1>0, m0m2>=m1².

They give

    -M_T²=(235/4)m2/m1-(99/2)m1/m0
          >=(37/4)m1/m0>0,
    -M_T²/H²=66-(13068/235)u,
    u=m1²/(m0m2) in (0,1].

The sharp minimum is `2442/235`, yielding (2). A spread of positive reference scales can make the scalar growth arbitrarily slow, but makes this tensor strength larger. The constant h and an overall reversal of the action/reference sign do not change these mass ratios. No physical matter-energy equivalence follows from that sign invariance.

The existing signed witness `(m0,m1,m2)=(1,-1,-5)` keeps `m_s²=99/34>0` and `Lambda=1175/88>0`, but now has

    M_T²=-1373/4<0.

It remains a valid scalar-stability counterexample to the positive-measure scalar theorem. It fails the added joint local metric stability test. No signed prescription is adopted.

The existing `(m0,m1,m2)=(0,-1,-3)` control is genuinely different: alpha=beta=0 removes the fourth-order sectors and leaves formal Einstein-plus-Lambda gravity. Equations dividing by alpha do not apply. Whether that zero-total-weight reference is source-admissible, preserves other required kinetic terms, or survives higher orders is open. Merely finding a signed functional with those moments does not establish a complete viable theory.

## 6. Controls, limits and follow-through

Controls include ordinary GR with no extra scalar/tensor branch; a healthy-mass flat tensor comparator with alpha<0 (a mass check, not positive quantum norm); conformal gravity's distinct ratio beta=-alpha/3 with homogeneous tensor roots 0,-H,-2H,-3H; the critical B_T=0 repeated-root case; the F0=0 scalar witness; zero scalar coefficient; nonzero growing Weyl versus coordinate-rescaling shear; and the signed and alpha0 reference examples. The finite Lean module checks the polynomial factor, mass relation, incompatibility, moment bound and nonzero curvature kernels. The geometry/full-row argument is written and independently reviewed, not wholly Lean-formalized.

The conclusion applies to the **complete leading fourth-order local equations**, not automatically to an effective-field-theory prescription that order-reduces and discards extra poles, a PT/fakeon quantization with different domain, or a supplied physical quotient. Those change the admitted dynamics/states and need their own fidelity and causal-response tests. Different Shiab members, changed curvature ratio, nonlocal reduction, higher-order14D effects, non-de-Sitter backgrounds and ordinary nonlinear evolution are also outside. Exact FLRW trajectories remain solutions; their restricted stability does not become robust anisotropic stability.

No empirical BET-COSMOLOGY kill criterion, CMB fit, source-selected prediction, new action variant or physical choice is earned. Source GU and the full repaired program remain **INCOMPLETE**. This is a lane-C discovery, with no automatic scientific matrix or physics-ledger absorption.

**Next decision:** the positive- and signed-nonzero-reference sign-scan route is covered at this local joint gate. Before absorbing into B, rederive the coefficient/mode relation under B scope. The sharp surviving reference question is alpha0: does the same reduction also erase a required gauge/matter kinetic term, or can a source-grounded finite reference retain those while supplying Einstein gravity? Name the actual action/carrier before calculating; do not infer a shared coefficient from analogy. A changed physical-domain prescription remains another candidate, but must pass the sourced causal-response test in its own equation owner. No new repair is selected here.
