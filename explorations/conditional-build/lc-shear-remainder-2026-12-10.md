---
title: A relative-remainder budget for the upper-roll shear cone
status: exploration
doc_type: structural-result
created: '2026-12-10'
program_target: BET-COSMOLOGY
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Derive the omitted-term bound sufficient to retain the owned leading-model growing cone.
actual_delta: "ESTABLISHED conditional cone robustness for eta below 40/63 and a finite-radius exit implication for quadratic residuals. The native14D remainder bound remains UNDETERMINED."
class_covered: Leading4D metric-action upper roll with Hi>0, H/Hi in [1,4/3], Hdot<=0, retained shear integration constant j>=0, and a declared relative residual bound; no full14D transfer.
premises:
- lab/process/lc-shear-remainder-preregistration.json
- explorations/conditional-build/cosmology-roll-tensor-2026-12-08.md
source_bridge:
  status: conditional
  reason: Leading metric action and a conditional residual bound do not supply the full14D dynamics or a native remainder estimate.
kill_condition: A failed boundary inequality refutes this conditional cone certificate; no statement about all nonlinear continuations follows.
---

# How much omitted feedback can the shear-growth argument tolerate?

program_target: BET-COSMOLOGY

tier: T2

expected_delta: a concrete transfer requirement, not another leading eigenvalue.

actual_delta: ESTABLISHED conditional cone robustness for eta below 40/63; native14D residual magnitude UNDETERMINED.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Basis `ec64fcf5c14ee83462fa048d80d7e3427c046887`; preregistration `89cc8233f` published before computation. LC323, COSMOLOGY by the existing equal-remaining-budget tie preference. Geometry-versus-physics [routing](../../GEOMETER-VS-PHYSICS-OBJECTS.md) retained: the leading metric action is not the printed connection equation.

```gu-typed-objects
result: conditional relative-residual robustness of the upper-roll shear cone
carrier: leading four-dimensional metric-action shear jet (u,uprime) on the upper homogeneous roll LAYER=observed BRIDGE=conditional-build CHIRALITY=N/A
pairing: fixed auxiliary absolute-value jet size; not physical energy ON=shear_jets
real_structure: real homogeneous background and real shear amplitude
grading: leading reduction and perturbation amplitude; not particle grading
action_owner: repository-construction -- positive-moment reduced curvature action, not printed connection equation
target: remainder inequality to forward cone preservation MAP-TYPE=not-a-map
```

## 1. Reused owners and fixed class

The [rolling tensor result](cosmology-roll-tensor-2026-12-08.md) owns

    u'' + 3 H u' - m² u = j A^(-3),
    m² = 68 Hi² - 2 H² - Hdot,
    Hi <= H <= 4 Hi/3, Hdot <= 0, Hi > 0, A > 0.

Here Hi is the owner's asymptotic Hinf, not an initial Hubble value. Its cone u>0, w=u'-6Hi u>=0, j>=0 has an inward coefficient at least (40/9)Hi². That growth theorem is reused, not newly claimed. The earlier [tensor Taylor bound](bet-cosmology-tensor-taylor-2026-12-08.md) controls a short-interval leading-model approximation; it does not estimate omitted14D feedback.

Add rho to the right side, under the preregistered bound

    |rho| <= eta (Hi |u'| + Hi² |u|), eta >= 0.       (1)

Assume continuous coefficients and a locally Lipschitz residual giving a classical solution on the interval considered. The background inequalities and (1) must hold throughout that interval. They are hypotheses, not findings about the full theory. The cone is fixed by the owned argument, not adjusted to pass.

## 2. Exact margin and comparison

With w=u'-6Hi u, the complete retained equation gives

    w' = -(3H+6Hi)w + M u + j A^(-3) + rho,
    M = 32Hi² - 18Hi H - 2H² - Hdot >= (40/9)Hi².

Inside the closed cone u>=0,w>=0, u'=w+6Hi u>=0. Therefore

    w' >= -[3H+(6+eta)Hi]w + [40/9-7eta]Hi²u + j A^(-3). (2)

At u=0, u'=w>=0; at w=0, the remaining right side is non-negative whenever eta<=40/63. The standard first-exit/comparison argument for locally Lipschitz differential equations preserves the closed cone. For u(T)>0, it yields

    u(t) >= u(T) exp(6Hi(t-T)).                        (3)

**ESTABLISHED:** the preregistered strict bound eta<40/63 leaves a positive transverse margin. The non-strict endpoint also preserves the closed cone under these hypotheses; no robustness margin is claimed at equality. Formula (3) applies only while the hypotheses and solution exist.

Exact adverse control: freeze the bounding rectangle at H=4Hi/3,Hdot=0,j=0 and put rho=-eta(Hi u'+Hi²u). At w=0,u>0, w'=Hi²u(40/9-7eta). It points outward for eta>40/63. This is sharpness of the *rectangle certificate*, not an actual upper-roll solution or a universal stabilization threshold.

## 3. Quadratic nonlinear remainder and validity exit

If a fuller calculation establishes

    |rho| <= K Hi² (|u|+|u'|/Hi)², K>0,

on the declared jet ball Q=|u|+|u'|/Hi<=r, then (1) holds there with eta=Kr. Consequently

    r < 40/(63K)

is sufficient for cone preservation while inside the ball. A solution starting in the cone with u(T)>0, w(T)>=0 and Q(T)<=r cannot remain there beyond the loose bound

    (6Hi)^(-1) log(r/u(T)),

provided the background and residual bounds continue and the solution exists up to that time. If the solution or a hypothesis fails earlier, the guarantee ends there. Since Q>=u, (3) proves this bound; Q>=7u inside the cone would sharpen it but is unnecessary. This is a finite exit from the perturbative validity region. It is **not** a nonlinear blowup theorem or a proof that the subsequent evolution is unstable.

## 4. Three-state result and next test

| Question | Status and scope |
|---|---|
| Can the owned cone tolerate a declared relative residual? | ESTABLISHED, eta<40/63 on the stated rectangle and solution interval. |
| Can a quadratic residual be tolerated locally? | ESTABLISHED, conditional radius and validity-exit implication above. |
| Does native omitted14D feedback satisfy either bound? | UNDETERMINED; a native residual estimate in these shear variables is still needed. |
| Is full nonlinear late-time fate settled? | UNDETERMINED; this diagnostic stops at validity exit. |

The single useful successor is a native bound for rho after projecting the omitted terms onto this same shear equation. This note states what that calculation must deliver; it does not supply or assume it. No new boundary law, state, norm-as-energy, or physical rule is adopted.

## Verification and accounting

The [probe](../../tests/program-focus/lc_shear_remainder_probe.py) and [certificate](../../lab/process/lc-shear-remainder-certificates.json) check15 exact symbolic identities and controls. An initial unsimplified symbolic equality assertion was corrected to an exact expanded-zero check before acceptance; no criterion changed. The identities are machine-checked; cone invariance and continuation use the accompanying reviewed analytic argument. The LC forecast is scored only on this cone diagnostic; the published shared outcome template also mentions the separate regular-bank test, whose clause is inapplicable here. This diagnostic is not a new matrix-cell or ledger verdict. Forecast and bet accounting are recorded on acceptance; SOURCE, grades, packet limits and choice budget remain unchanged.

Acceptance: 15 exact assertions pass on generation and replay; [internal T2 review](../../lab/process/hostile-reviews/lc-shear-remainder-2026-12-10.md) accepts at scope. Forecast ESTABLISHED, Brier 0.065, registered attempt1 for this question. LC323->324; BET-COSMOLOGY22->23/24; LB198 unchanged. No source, ledger, grade, priority, packet-cap or choice-budget change.
