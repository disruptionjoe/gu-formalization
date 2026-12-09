---
title: Tensor growth survives the nonlinear scalaron roll with a universal limiting rate
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: BET-COSMOLOGY
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test long-time tensor fate on exact nonlinear upper-roll backgrounds instead of extending short-time Taylor coefficients.
actual_delta: ESTABLISHED an invariant growing shear cone on every owned positive-moment upper-roll background, with asymptotic exponent Hinf times (sqrt273 minus3)/2. Nonlinear scalar roll does not make these unrestricted linear tensor sectors stable; full14D and nonlinear anisotropic fate remain UNDETERMINED.
class_covered: Existing leading local4D wedge action with positive constant moments, alpha positive and b=17alpha/6; exact expanding upper-roll FLRW solutions in F>0 and real homogeneous traceless tensor perturbations on T3. Full fourth-order tensor initial data retained; no imposed future condition.
premises:
- explorations/conditional-build/bet-cosmology-nonlinear-roll-2026-11-28.md
- explorations/conditional-build/bet-cosmology-admission-roll-2026-12-03.md
- explorations/conditional-build/bet-cosmology-tensor-error-2026-12-07.md
- lab/process/cosmology-roll-tensor-preregistration.json
source_bridge:
  status: conditional
  reason: Leading K95 repository metric reduction and mathematical Einstein variables; no source-selected state, omitted14D remainder or calibrated observable transfer.
kill_condition: Excludes linear tensor stability of these upper-roll backgrounds with unrestricted homogeneous tensor initial data only; no whole theory, admitted-state or nonlinear anisotropic verdict.
---

# The scalar plateau does not remove the tensor instability

program_target: BET-COSMOLOGY
tier: T1
expected_delta: Test exact tensor fate on nonlinear upper-roll backgrounds.
actual_delta: ESTABLISHED growing shear cone and universal limiting exponent in the leading model; full14D transfer UNDETERMINED.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). GU* K95 working premise, not SOURCE. No action, reference distribution, state, bar, boundary rule or physical norm is adopted.

```gu-typed-objects
result: tensor evolution on exact nonlinear upper-roll backgrounds
carrier: real homogeneous traceless metric perturbations on leading4D FLRW T3 backgrounds LAYER=observed BRIDGE=conditional CHIRALITY=N/A
pairing: auxiliary tensor initial-data coordinates; geometric Weyl variation, not energy ON=linear_tensor_jets
real_structure: real Einstein-frame background and tensor amplitudes
grading: tensor amplitude order1, background fully nonlinear in the leading action
action_owner: repository-construction -- unchanged leading positive-moment wedge metric action
target: linear tensor evolution on nonlinear scalar background MAP-TYPE=intertwiner
```

## 1. Criteria and reuse

Preregistered at `e758766be` before exact computation. Due LC at311; all bets had21/24 runs used, so existing cosmology tie preference applies. This is one bet run, no D/E wave or new guessed action. The [nonlinear-roll theorem](bet-cosmology-nonlinear-roll-2026-11-28.md) already establishes both scalar endpoints. Its proof is reused, not a new result. The [constant-de-Sitter tensor theorem](bet-cosmology-tensor-stability-2026-11-28.md) and [short-interval waveform bound](bet-cosmology-tensor-taylor-2026-12-08.md) do not decide tensor fate along the complete nonlinear roll.

The prospective statement is that the complete tensor equation on this roll admits geometrically nontrivial growing shear with a rigorous class-wide limiting rate. Forecast E/R/U=.80/.05/.15, an analytic expectation rather than a blind discovery prediction or GU odds. Failure would bind that statement/class only. No fitted stable subspace or background change is permitted. Layer0: reduced metric shear is not the fermion growing cluster or the source adjoint-one-form dark energy.

## 2. Exact background and operator owners

Use the existing action

    S4=integral sqrt(-g)[alpha Ric²+(5/2)alpha R²-aR+c],
    b=17alpha/6>0, a>0, D=4bc-a²>0, F=2bR-a.

The positive moment cone supplies these inequalities. The upper roll has F>Fstar=D/a, outward scalar velocity and expanding H. Use any fixed positive mathematical Einstein reference Fref, not a measured Newton normalization. The same conformal dictionary gives

    S_E=integral sqrt(-g_E)[Fref R_E+alpha C_E²/2
                             -(dpsi)²/2-V(psi)],
    dt_E=sqrt(F/Fref) dt_J,  a_E=sqrt(F/Fref) a_J,
    V(F)=Fref²[(F+a)²/(4b)-c]/F²,
    6Fref H²=psidot²/2+V, Hdot=-psidot²/(4Fref).

The reused global theorem proves, in Einstein cosmic time t,

    H(t)->Hinf>0, Hdot(t)->0, F(t)->infinity,
    Hinf²=Fref/(24b), a_E(t) grows at least exponentially.

There is no finite-field new vacuum. Jordan curvature grows in that theorem; calling the Einstein plateau a bounded physical endpoint would be incorrect.

Fix the shear normalization g_E,ii=A² exp(2 delta h_i), sum_i h_i=0, and work to first order in delta. The conventional additive TT waveform is 2h_i; this constant factor leaves its linear equation unchanged. For each real homogeneous traceless polarization h (two diagonal independent ones suffice), the owned complete tensor row is

    h''''_eta-Q h''_eta-Q'_eta h'_eta=0,
    Q=q0 a_E², q0=Fref/alpha, D_eta=a_E D_t.       (1)

An independent action check gives the quadratic shear action per coordinate volume, up to endpoint terms,

    S_T^(2)=integral d eta sum_i[alpha (h_i,etaeta)²
                                      +Fref A²(h_i,eta)²].

The scalar kinetic/potential have no shear dependence on this volume-preserving path; the conformally removed Weyl-square term contributes 2 sum_i(h_i,etaeta)². The higher-derivative Euler operator of S_T^(2) is 2alpha times(1). This checks the inherited operator against the same variational owner.

Conformal time and the dimensionless tensor waveform are common to the two frames. This is the action-derived tensor row, not a coefficient fitted from the scalar potential. Linear scalar, lapse and trace rows are unforced by a homogeneous traceless shear on an isotropic background: rotation symmetry forbids a linear scalar-shear coupling, the volume change is zero at first order, and homogeneous diagonal parity eliminates momentum/off-diagonal rows. Thus delta psi=0 and these tensor solutions satisfy the full linearized reduced equations. This is not a claim about nonlinear anisotropic backreaction.

## 3. Exact first integral and cosmic-time equation

Equation(1) is an exact derivative. Its integration constant j is retained:

    j=h'''_eta-Q h'_eta,  dj/deta=0.

Put u=hdot and a_E=A. Chain rules give

    j=A³[u''+3Hu'+(2H²+Hdot-q0)u],
    u''+3Hu'-m²(t)u=j A^(-3),
    m²(t)=q0-2H²-Hdot.                            (2)

Equivalently, without integrating or deleting data,

    h''''+6Hh'''+(11H²+4Hdot-q0)h''
       +(6H³+7H Hdot+Hddot-3q0 H)h'=0.           (3)

The map from four initial h jets to (h,u,u',j) is invertible at every finite regular time because A>0. No condition j=0 is imposed as physics. On constant H, the polynomial is

    lambda(lambda+3H)(lambda²+3Hlambda+2H²-q0).

Dropping Q'_eta would change (3) by 2q0 H h' and is detected by the probe. The constant waveform is an exact zero-Weyl/local-shear-response control on every background. On T3 it can change torus moduli; it is not asserted to be globally pure gauge or to have zero metric response.

## 4. A nonempty open growing cone, without asymptotic spectral inference

A universal identity follows from the fixed curvature ratio:

    q0/Hinf²=24b/alpha=68.                        (4)

Every upper-roll background eventually enters and remains in
Hinf<=H<=4Hinf/3, Hdot<=0. Choose any such finite time T. Set r0=6Hinf and w=u'-r0 u. Equation(2) implies

    u'=r0 u+w,
    w'=-(3H+r0)w+[m²-r0(3H+r0)]u+j A^(-3).

Throughout that late region,

    m²-r0(3H+r0)
      >=[68-2(4/3)²-6(6+4)]Hinf²
      =(40/9)Hinf²>0.                            (5)

Hence u(T)>0, w(T)>=0, j>=0 defines a forward-invariant cone. Strict w>0,j>0 and arbitrary h give a nonempty open set in the full four-dimensional tensor initial-data space for each polarization. These data can be pulled back to any earlier finite regular time by the invertible linear IVP. This is an exhibited class of allowed perturbations, not a rule selecting physical histories. In particular

    u(t)>=u(T) exp[6Hinf(t-T)],
    h(t)>=h(T)+u(T)[exp(6Hinf(t-T))-1]/(6Hinf).

Linear solutions exist on every finite interval because the exact background is smooth there. This already proves a growing mode family on the nonlinear roll; a frozen limiting eigenvalue alone would not do so.

## 5. Exact limiting exponent

For a cone solution define r=u'/u>=r0. Its Riccati equation is

    r'=m²-3Hr-r²+j A^(-3)/u.                     (6)

The last term tends to zero exponentially by the cone bound and H>=Hinf. Background convergence gives m²->66Hinf². The right side has a negative quadratic leading term, so r is bounded above after T (the remaining coefficients/forcing are bounded). On this bounded interval it converges uniformly to

    f_inf(r)=66Hinf²-3Hinf r-r².

Its sole root above r0 is

    rplus=Hinf (sqrt(273)-3)/2,
    6Hinf<rplus<7Hinf.                            (7)

For every small delta>0 with rplus-delta>r0, f_inf is uniformly positive on [r0,rplus-delta] and uniformly negative on [rplus+delta,R] for a sufficiently large upper bound R. For all sufficiently late times the same signs hold in(6), so trajectories enter and cannot leave the delta interval. This proves r->rplus, rather than assuming an integrable coefficient error or interchanging limits. Integration of r=d(log u)/dt gives

    lim_(t->infinity) log u(t)/t = rplus.

Since h is the integral of positive u, eventually h>0 and the same logarithmic exponent holds for h. This is a linear tensor exponent in Einstein coordinate time, not a calibrated physical timescale or a uniform error theorem for arbitrarily large tensor amplitude.

At the existing normalized g=1/2 point, q0=153/4 and Hinf=3/4, so rplus=3(sqrt273-3)/8. For its owned 0<epsilon<=1/1000 initial family, H(0)<=1 and Hdot<=0; the cone is available from t=0 once that inherited constraint family is specified. The stronger root (sqrt154-3)/2 supplies a from-start comparison with H<=1, m²>=145/4. Here V(epsilon)=6-(21/8)(1-exp(-epsilon/sqrt3))² and the exact initial constraint gives H(0)²=(epsilon²/8+V(epsilon))/6. For 0<epsilon<=1/1000, exp(x)>=1+x implies 1-exp(-epsilon/sqrt3)>=epsilon/(sqrt3+epsilon); since (sqrt3+1/1000)²<21, H(0)²<1. Thus this from-start condition is checked, not inferred from a Taylor approximation. No numerical trajectory is needed and no new amplitude is chosen.

## 6. Geometric readout and survivors

For traceless Bianchi-I shear h_i, the orthonormal electric Weyl variation in Einstein variables is

    delta C_(0i0i)=-(h_i''+H h_i')/2
                 =-(r+H)u_i/2.                 (8)

It has the same positive logarithmic exponent for a nonzero cone polarization. The background Weyl tensor vanishes, making its first variation invariant under infinitesimal diffeomorphisms. It is a geometric curvature response, not an F/M/J coefficient detector, a quantum norm or an observational prediction. Passing to Jordan orthonormal components multiplies this Weyl component by F/Fref; it cannot turn the nonzero growing cone into a coordinate-rescaling mode. The scalar endpoint owner controls that conformal factor. No frame-independent numerical growth rate is asserted.

| Question | Three-state outcome | Scope |
|---|---|---|
| Growing tensor family on the exact nonlinear upper roll | ESTABLISHED | Invariant cone, full fourth-order initial data |
| Limiting exponent rplus/Hinf=(sqrt273-3)/2 | ESTABLISHED | Every owned positive-moment upper-roll background |
| Linear tensor stability restored by this scalar roll with unrestricted tensor data | RULED OUT | Same leading model only |
| Constant waveform and specially selected exceptional data | ESTABLISHED survivor/control | No claim all initial data grow |
| Fully nonlinear anisotropic end state or attraction basin | UNDETERMINED | Tensor backreaction beyond linear order not computed |
| Accuracy at long time in full14D, physical state/current or observations | UNDETERMINED | Omitted-term and state/observable bridges not supplied |

The all-moment ratio is independent of reference scale and the normalization of time, when expressed as rplus/Hinf. It depends on the owned curvature ratio b=17alpha/6 and positive-reference upper-roll theorem, not merely on ambient signature. No K77 transfer is asserted. A changed physical domain excluding this cone, order-reduced dynamics or higher-order completion is outside this result, not disproved.

## Verification, learning and closeout

[Exact probe](../../tests/program-focus/cosmology_roll_tensor_probe.py), [certificate](../../lab/process/cosmology-roll-tensor-certificates.json), [Lean core](../../Lean/GUFormalization/CosmologyRollTensor.lean), [criteria](../../lab/process/cosmology-roll-tensor-preregistration.json). The exact checks cover coordinate conversion, conserved momentum, constant-background factor, ratio, cone margin, Riccati algebra, Weyl component and controls. The global background theorem is reused. Cone invariance, continuation and Riccati trapping are analytic arguments requiring review, not facts proved by a finite assertion count. Lean covers finite polynomial/inequality cores only.

The new result answers the previously open nonconstant-background tensor question. It does not recount scalar endpoints or a short-time residue. The scalar can slow toward the Einstein-frame plateau while tensor anisotropy still grows; nonlinear scalar motion is therefore not a sufficient stability mechanism in this leading model. The most informative next transfer requires a bound for omitted14D/higher-order terms or a justified admitted tensor domain. Another amplitude census cannot supply either. This LC result has no automatic matrix/ledger absorption, SOURCE verdict, priority or physical-choice effect.

Accepted internal T1 after the normalization/range clarifications in the [review record](../../lab/process/hostile-reviews/cosmology-roll-tensor-2026-12-08.md).23 exact checks and five scoped Lean cores pass. Forecast ESTABLISHED scores .065, first registered attempt for this nonlinear-roll tensor question; historical scalar and de-Sitter tests are reuse, not new attempts. BET-COSMOLOGY21→22/24; counter311→312; other bets/LB counters and D/E caps unchanged.
