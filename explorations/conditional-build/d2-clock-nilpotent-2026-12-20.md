---
title: Exact finite-coupling nilpotence improves the actual clock estimate
status: exploration
doc_type: structural-result
created: '2026-12-20'
basis_revision: e1c2bf8f5cd28b410e7a5137a2e69e1fdde96711
program_target: LB-CLASS
tier: T2
expected_delta: Extract full finite-h square-zero identity and improve the actual variable-coefficient frequency estimate.
actual_delta: ESTABLISHED F2 squared equals zero and a three-halves Fourier majorant; optimal regularity and full coupled L1/L2 remain UNDETERMINED.
class_covered: Actual D2 zero-matter homogeneous small-h branch, G0-invariant imaginary connection tangents on a compact nonnull rho collar, actual kernel inverse and varying lower terms.
premises:
- explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md
- explorations/conditional-build/d2-clock-mode-2026-12-20.md
- explorations/conditional-build/d2-clock-synthesis-2026-12-20.md
- explorations/conditional-build/d2-clock-mixing-2026-12-20.md
source_bridge:
  status: conditional
  reason: Same reconstructed D2 action and declared local tangent sector, not SOURCE or a physical state law.
kill_condition: Exact failure of native identity or estimate; no kill or physical exclusion is claimed.
---

# The full quadratic coefficient is square-zero, despite lower-term mixing

**ESTABLISHED on the actual native clock sector:** the complete finite-h quadratic-frequency matrix satisfies F2(rho,h)^2=0 wherever the owned kernel inverse exists. This yields an ordered variable-coefficient bound

    ||U(rho,omega)|| <= K s^(1/2) exp(M |rho-rho0| s^(3/2)),
    s=(1+omega²)^(1/2).                                    (1)

Actual lower terms, their mixing and the derivative of F2 are retained. The sufficient Gaussian Fourier condition can therefore be weakened to weight exp(a s^(3/2)). The exponent3/2 is an upper estimate, not an optimality or necessity claim. Full real-metric L2, general L1 and the exterior remain **UNDETERMINED**.

K95 held; K77 unused control. No physical norm, clock, admission domain, boundary realization, cap, bet, priority, SOURCE, ledger or scientific matrix-cell change. This is a same-construction local linearized theorem, not a global existence result.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.


Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing method](../../lab/methods/source-native-comparator-routing.md). The auxiliary matrix controls do not supply native physics.

program_target: LB-CLASS; tier: T2; expected_delta: native finite-h identity and improved estimate; actual_delta: ESTABLISHED within the existing clock sector.

```gu-typed-objects
result: exact square-zero Schur coefficient and actual local frequency estimate
carrier: SO3-invariant imaginary connection tangent values on native Y14 LAYER=ambient CHIRALITY=N/A
pairing: native algebraic kernel/image decomposition; auxiliary finite-dimensional norm only ON=local-coefficient-bundle
real_structure: inherited imaginary real sector, complexified for Fourier synthesis
grading: normal kernel/image, not particle or gauge grading
action_owner: repository-construction -- unchanged D2 own-wedge functional at its zero-matter homogeneous branch
target: solution trace and actual ordered propagator MAP-TYPE=intertwiner
```

## 1. Selection, reuse and correction

B432/LB279 resumes after LC431. The active focus remains L1/L2; no unfinished Tier1 was identified on this chain. This result supplies a stronger actual local domain estimate upstream of P-row hosting and does not itself move any cell or intersection. E1 remains unspent.

[Preregistration](../../lab/process/d2-clock-nilpotent-preregistration-2026-12-20.json), published at59137afe2 before exact controls: E/R/U=.80/.03/.17, verification-informed by the inherited kernel identity and a proposed lifting argument. E occurs; Brier .0698. One sector, at most50 grouped controls; no new ansatz or lower-module census.

The [closed-normal owner §2](wedge-kernel-constraint-2026-11-28.md) already proves the **full-carrier** identity

    Pi P_xi G P_xi Pi=0                                   (2)

for every covector xi at a nonnull normal; G is the normal group inverse. [Prolongation §2](d2-normal-prolongation-2026-12-19.md) reuses it for the kernel-to-kernel differentiated symbol. Neither owner extracts the full finite-h F2 square or the estimate below. The constant frozen analytic estimate is also [already owned](d2-frozen-trace-2026-12-19.md); we do not substitute a pointwise matrix exponential for a varying-coefficient propagator.

**Correction to B429/B430 uncertainty:** those owners correctly avoided inferring finite-h nilpotence from the three-dimensional principal module alone, but overlooked that(2) gives exactly the missing full-carrier implication. Actual mixing remains real; it does not defeat this identity. Their statements leaving finite-h F2^2 open are superseded here. The auxiliary matrix hJ+h²J^T in B429 remains a valid generic warning but violates(2)'s resulting native Schur identity and is not a possible counterexample in this declared native class.

## 2. Finite-h identity with the complete kernel inverse

Use the actual [clock reduction](d2-clock-synthesis-2026-12-20.md):

    C q+(D0+lambda D1)r=0,
    A r_rho+(B0+lambda B1)q+(E0+lambda E1)r=0,
    r_rho=(F0+lambda F1+lambda² F2)r,
    F2=A^-1 B1 C^-1 D1.                                  (3)

All blocks depend on rho and the fixed actual h. They retain orbit transport, moving frames/projectors, background interaction and geometric terms. C and A are invertible on a sufficiently small collar. No numerical small-h threshold, or validity specifically at h=1/12, is asserted.

Write i_K,i_R for kernel/image inclusions and p_K,p_R for their coordinate inverses. At each point, with normal tau=d rho and time covector xi=dt,

    G=i_R A^-1 p_R,
    B1=p_R P_xi i_K,             D1=p_K P_xi i_R.

The SO3 fixed spaces are preserved by these equivariant principal maps and spectral projectors, so the full-carrier identity(2) restricts to them. Thus

    D1 A^-1 B1=p_K P_xi G P_xi i_K=0.                    (4)

For the **actual** C^-1, with no commutation assumption,

    F2²=A^-1 B1 C^-1 [D1 A^-1 B1] C^-1 D1=0.             (5)

This holds at each permitted finite h and rho, not just at first order in h. All derivative contributions are lower frequency order and remain in F0,F1; they do not change(5). Nilpotence neither makes F2 zero nor proves a fixed small module is invariant. B429's nonzero seed and B430's outside response both stand.

## 3. A variable-coefficient estimate that retains mixing

Shrink the existing complex rho disk so F0,F1,F2 and F2' are holomorphic and bounded. This follows from the owned analytic reduction and inverse; derivative bounds follow on a smaller closed disk. Identities(4)-(5), first proved on the real collar, extend holomorphically. Constants below depend on h, the collar, frames and actual coefficients, but not omega.

For real omega, let

    F=F0+i omega F1-omega² F2,      v=s^(1/2),
    y=v F2 r,                      z=(r,y).

Differentiating along rho and using F2²=0 gives exactly

    z_rho=L z,
    L = [[F0+i omega F1,           -omega²/v I],
         [v(F2'+F2 F0+i omega F2 F1),       0 ]].           (6)

No derivative of F2 is omitted, and F2 need not have constant rank or a fixed image. We use neither diagonalization nor a rho-dependent eigenbasis.

Since s>=1 and |omega|<=s, every block in(6) is bounded by a constant times s^(3/2): omega²/v<=s^(3/2), v|omega|<=s^(3/2), and v<=s^(3/2). Thus ||L||<=M s^(3/2). Ordered Picard iteration along a straight complex segment gives

    ||z(rho)|| <= exp(M |rho-rho0| s^(3/2)) ||z(rho0)||.

The initial lift obeys ||(r0,vF2(rho0)r0)||<=K s^(1/2)||r0||, proving(1). This proof works with the actual F0,F1, however they mix the old three-field span.

The lift introduces no extra admitted data. Set d=y-vF2 r. Equations(6) imply

    d_rho=omega² F2 d.                                    (7)

For each finite omega, zero initial d stays zero by ordinary finite-dimensional uniqueness. Hence the lifted system restricted to its prescribed initial graph is equivalent to the original reduced ODE. Alternatively apply the bound directly to the lift of its already-owned ODE solution. It is an analytic estimate, not a new physical enlargement.

## 4. A strictly larger actual trace class

Replace the old Gaussian auxiliary input space by

    Y_a={r0: integral_R exp(2a s^(3/2)) |rhat0(omega)|² d omega < infinity},
    a>0.

For a'>0 and a collar radius delta with a'+M delta<a, the polynomial prefactor in(1) is absorbed by the strict margin. Thus

    ||r(rho)||_(Y_a') <= C_(a-a'-Mdelta) ||r0||_(Y_a)

uniformly for |rho-rho0|<=delta. The constant includes K. Reconstruction is unchanged:

    rhat=U rhat0,          qhat=(R0+i omega R1)rhat,
    Rj=-C^-1 Dj.                                         (8)

Its additional polynomial factor, every fixed time derivative, and every fixed rho derivative are absorbed on a smaller radius. For rho derivatives use holomorphy and Cauchy estimates inside the strict margin. Because s^(3/2) dominates |omega|, Fourier inversion is locally uniformly convergent for complex time t as well. The fields are jointly analytic and all original independent linearized rows survive synthesis, through the same native equivariant transport and imaginary-sector decoupling as B426. No metric row is silently frozen or dropped.

For native-real fields impose rhat0(-omega)=conjugate(rhat0(omega)); the actual real coefficient matrices preserve this. Within this declared Fourier class, the compatible value trace remains exactly

    r0 in Y_a,           q0=R0(rho0)r0+R1(rho0)partial_t r0,

with q0 in every Y_b, b<a. Finite-band uniqueness of the reduced ODE, followed by increasing bandwidth, proves uniqueness within the class. We do not classify all analytic local germs. This is still whole-time history on a fibre-normal face, not arbitrary initial data at one base-time instant.

Every Gaussian-decaying input belongs to Y_a for every finite a. Conversely a nonzero fixed image vector with Fourier profile exp(-b s^(3/2)), b>a, belongs to Y_a but to no positive Gaussian-weight space. Choose the profile even and its vector real for reality. Thus the improvement genuinely enlarges the constructed actual input/solution family; it is not just a renamed estimate.

## 5. Limits and controls

Square-zero alone does not prove a linear-frequency bound: the auxiliary real-coefficient system F=-omega²J+i omega J^T, J=[[0,1],[0,0]], has F²=-i omega³ I and eigenvalues with real parts of order |omega|^(3/2). This is a control, not a native lower matrix or evidence of native growth at that rate. Additional native constant-rank relations may improve(1). We establish no optimal exponent, Gaussian necessity, unrestricted Sobolev estimate or positive conserved state.

[Probe](../../tests/program-focus/d2_clock_nilpotent_probe.py), [certificate](../../lab/process/d2-clock-nilpotent-certificates.json):27 exact grouped controls. They include the authenticated principal block, a doubled block with arbitrary noncommuting kernel inverse, explicit mixing across copies while F2²=0, a genuinely varying square-zero coefficient with full derivative, the lifted graph and defect equations, Fourier reality and frequency power bookkeeping. The doubled system and two-dimensional varying example are auxiliary controls. The full native proof is(2)-(5), not an inference from those samples. B430's exact outside coefficient is explicitly retained. Independent replays of B429 and B430 accompany acceptance.

[Independent T2 review](../../lab/process/hostile-reviews/2026-12-20-d2-clock-nilpotent-review.md) checks the native full-carrier transfer, moving-coefficient estimate and Fourier interpretation. This is internal verification, not an external certificate or Lean formalization.

**Continuation:** L1 now has a larger actual local trace family; sharp analytic-radius control and the full real-metric coupled L2 remain open. Do not assemble more leading seed blocks solely to decide F2²: that identity is now settled in this sector. An improved bound needs additional full-coefficient structure; the full metric/domain continuation remains eligible. Eight U01 obligations remain, zero added or closed. E1 is unspent and not licensed by this compact collar. December26 checkpoint unchanged.

Counter432→433, LB279→280; bets unchanged10/24 each; next ordinary B433. No scientific matrix-cell/intersection/shrinkage, SOURCE, grade, ledger verdict, cap, priority or physical-choice change.

### B433 strengthening — ordinary Fourier-analytic profiles

[Full principal flag](d2-clock-analytic-2026-12-20.md) extracts all constant-rank moment identities, proves preservation of the resulting flag by the actual frequency-linear term, and retains moving-frame derivatives. The sufficient variable-coefficient exponent improves further from3/2 to1 on the same clock sector. The square-zero identity and3/2 bound above remain valid; optimality, general tangential data, full real-metric L2 and exterior remain open.
