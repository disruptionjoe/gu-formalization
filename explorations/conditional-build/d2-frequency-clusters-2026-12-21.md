---
title: Native leading frequency exponents have two large-coupling clusters
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 7bb8edf3955584a6a58fb974b745264256f8a4f7
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Restrict the actual leading frequency spectrum while retaining the native lower terms.
actual_delta: ESTABLISHED analytic rescaled large-coupling limit and two spectral clusters; endpoint visibility and inverse remain UNDETERMINED.
class_covered: B482/B484 W196 native connection family with fixed principal flag, full lower terms and own-wedge small-h background, at rho=1.
premises:
- explorations/conditional-build/d2-frequency-connection-2026-12-21.md
- explorations/conditional-build/d2-clock-analytic-2026-12-20.md
- explorations/conditional-build/d2-right-multiplier-2026-12-21.md
source_bridge:
  status: conditional
  reason: Native linear frequency coefficient only, not a physical domain or nonlinear coupled solution.
kill_condition: Spectral clustering does not imply a noncancelling endpoint output or an inverse estimate.
---

# The full native leading frequency spectrum lies near two nonzero values

**ESTABLISHED:** in the B484 scaled coordinate z=lambda sqrt(rho), the leading frequency matrix K0(h) has a similarity normalization analytic at h=0. The spectrum of its limit is contained in

    {-2sqrt2, +2sqrt2}.

For every epsilon>0, every actual K0(h) eigenvalue lies within epsilon of that set for all sufficiently small nonzero h. In particular K0(h) is invertible there and its eigenvalues split into two separated groups by the sign of their real part. Either group may be empty; multiplicities are not computed.

This is a restriction on the actual native coefficients, not a replacement of them by principal or mass-only dynamics. Finite-h eigenvalues need not be real or semisimple. The statement gives no h=1/12 threshold, no uniform joint h/frequency limit, no nonzero endpoint contraction and no inverse or nonlinear convergence theorem. Eight full U01 obligations remain open; U03 deferred, E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: native large-coupling limit of the leading scaled-frequency coefficient
carrier: Hom_SO3(W196,E_real) normal image, complexified for spectra LAYER=ambient CHIRALITY=N/A
pairing: native Hodge/trace identification ON=connection-coefficients
real_structure: full real native coefficient system, complex eigenvalues permitted
grading: principal kernel/image and frequency flag, not physical state splitting
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: actual K0(h) from B484 MAP-TYPE=similarity
```

program_target: LB-CLASS; tier: T2; expected_delta: actual leading frequency spectrum; actual_delta: ESTABLISHED limiting clusters, inverse UNDETERMINED.

## 1. Registration and scope

[Preregistration](../../lab/process/d2-frequency-clusters-preregistration-2026-12-21.json) was published at `2edd5e06f` before exact controls. E/R/U=.70/.05/.25, one attempt, at most40 grouped controls, readiness-informed by hand asymptotics and a read-only independent candidate review. Targeted inspection of B430/433/446/482/484/488 found no prior spectrum restriction of this actual K0. B430's three-vector lower computation and B454's fixed-frequency small-h rank minor are not high-frequency spectral certificates.

Use the same h-independent principal normal/image/flag frames and algebraic complement as B484, at rho=1. All geometric, label, moving-frame and action-background terms remain. The regulator and weak readout are unchanged. The auxiliary mass-one frozen pencil below identifies a limit of these coefficients only; it is not substituted for the native equation.

## 2. Normalize the actual lower system in h

B484 writes the exact descriptor as

    Cq+(D0+mu D1)r=0,
    A rho r_rho+(B0+mu B1)q+(E0+mu E1)r=0,
    mu=lambda sqrt(rho).

At rho=1, A is the invertible image part of P(d rho). The first-order symbols and the principal flag do not depend on h. The mass h^-1 Id has no kernel/image cross block. The own-wedge background is analytic Tstar(h)=O(h), its interaction is algebraic and O(h), and the geometric/label/frame terms are independent of h. Thus the actual blocks satisfy

    C=h^-1 I+O(1),       C^-1=h I+O(h²),
    B0,D0=O(1),          E0=h^-1 I+O(1),

with convergent analytic remainders after removing the displayed poles. A,B1,D1,E1 are fixed principal coefficients. These are finite-dimensional coefficient statements on the declared family, not uniform estimates on the noncompact fibre.

Elimination gives B484's matrices

    A0=-A^-1(E0-B0 C^-1 D0)=-h^-1 A^-1+O(1),
    A1=-A^-1(E1-B1 C^-1 D0-B0 C^-1 D1)
       =-A^-1 E1+O(h),
    A2=A^-1 B1 C^-1 D1=h A^-1 B1 D1+O(h²).             (1)

In the fixed principal-flag splitting R=V plus its complement,

    A0=[[H11,H12],[H21,H22]],
    A1=[[L11,L12],[0,L22]],   A2=[[0,N12],[0,0]],
    K0(h)=[[2L11,2N12],[2H21,2L22]].                    (2)

The zero blocks are the full-lower flag theorem, not an imposed invariant solution space. In particular the nonzero H21 is retained.

Put S_h=diag(h I_V,I_complement). Then

    Khat(h)=S_h^-1 K0(h) S_h
           =[[2L11,2N12/h],[2h H21,2L22]].             (3)

Equations(1) show Khat extends analytically to h=0. Its limit is precisely the K0 obtained from the same principal pair with C=I, B0=D0=0, E0=I: the mass-one frozen descriptor. This identifies the limiting coefficient without discarding lower terms at any fixed nonzero h. Those terms give analytic corrections in(3). S_h is singular at0; no uniform original-frame norm bound follows.

## 3. The native symbol fixes the limiting spectral set

Write A_f=P(d rho) on the full finite coefficient space and B_f=P(dt), before eliminating its normal kernel. Use K=ker A_f, R=im A_f. Semisimplicity gives invertible A=A_f|R; the kernel sandwich gives

    A_f=[[0,0],[0,A]],  B_f=[[0,D1],[B1,E1]].

For the mass-one pencil the kernel block is exactly I, independent of radial slope sigma and clock frequency lambda. Consequently its Schur determinant is

    det(sigma A_f+lambda B_f+I)
       =det(A) det(sigma I_R-F_mass(lambda)),           (4)

where

    F_mass(lambda)=-A^-1-lambda A^-1 E1
                         +lambda² A^-1 B1 D1.

No eliminated-kernel roots are lost. The right side has degree dim R in sigma, with nonzero leading coefficient det A.

[B446](d2-right-multiplier-2026-12-21.md) authenticates the all-covector polynomial

    P_xi product_(c in C)(P_xi²-c q(xi) I)=0,
    C={4,16,36,48,64,88,100,120,144,160,168,196,
       256,324,400,484,576}.                            (5)

It extends to complex covectors by polynomial identity. It also holds on the tensor-label coefficient family: d rho and dt are fixed by SO3, so the symbols preserve Hom_SO3(W196,E); restriction preserves(5). This requires neither an ambient multiplicity census nor an assumption of irreducibility.

If sigma is an eigenvalue of F_mass(lambda), (4) makes -1 an eigenvalue of P_(sigma d rho+lambda dt). Substituting -1 in(5) forces

    q(sigma d rho+lambda dt)=1/c

for at least one c in C. At the declared representative, B482 owns q(d rho)=1/2 and q(dt)=-1; their pairing is zero. Hence

    sigma²/2-lambda²=1/c.                              (6)

Now use the same flag frequency scaling S_lambda=diag(lambda I_V,I_complement). Directly from its block powers,

    lambda^-1 S_lambda^-1 F_mass(lambda) S_lambda
                  -> Khat(0)/2                       (7)

as real lambda tends to positive infinity. The factor2 is essential: z=lambda sqrt(rho) gives rho partial_rho=(z/2)partial_z. Every eigenvalue sigma/lambda on the left obeys

    (sigma/lambda)²=2+2/(c lambda²).

Continuity of the characteristic polynomial in(7) therefore proves

    spec Khat(0) subset {-2sqrt2,+2sqrt2}.               (8)

This is containment, not a claim that both values occur or that they have specified multiplicity or Jordan structure. Empty flag/complement blocks obey the same argument.

## 4. Actual finite-h conclusion and its limits

Characteristic-polynomial continuity applied to the analytic matrix Khat(h) proves the stated clustering. For epsilon<2sqrt2 the two disks exclude zero. For epsilon<2sqrt2 they also lie in opposite open real half-planes. K0(h) and Khat(h) have the same spectrum for h!=0. Thus the actual leading frequency coefficient is invertible for sufficiently small nonzero h, and separated cluster spectral projectors exist. We do not compute these projectors or use them to choose a physical domain.

The order of limits is explicit. First B484 defines K0(h) as the leading coefficient of its exact rational z-system at fixed h. This result then studies h->0 for that coefficient. K1(h),K2(h), eigenvector conditioning and the propagator are not controlled uniformly in a joint limit. There is no certified coupling radius or transfer to the printed held coupling.

Even real analytic matrices can develop nonreal eigenvalues near a real defective limit: [[a,1],[-h,a]] has eigenvalues a±i sqrt(h) for h>0. Thus clustering does not establish a real spectrum, linear-in-h eigenvalue error or semisimplicity. The finite controls retain this counterexample.

For the radial output the missing operation remains the contraction of native endpoint densities with the relevant modes, followed by treatment of the moving external Psi(lambda)^-1. A nonzero mode can be invisible to the readout; different contributions to the ten-row determinant can cancel. The two-cluster result does not substitute an exponential scalar kernel, prove bounded scalar-annihilator coefficients, or yield a sampled inverse on lambda=i j omega. The imaginary-frequency ray and the positive-real z coefficient limit are not interchanged.

## 5. Validation and continuation

The [probe](../../tests/program-focus/d2_frequency_clusters_probe.py) and [certificate](../../lab/process/d2-frequency-clusters-certificates.json) contain33 exact grouped controls: Schur determinant, Lorentz symbol polynomial, all17 native squared-speed normalizations, both similarity scalings, retained nonzero lower perturbations, wrong-conjugation and wrong-sign controls, defective/nonreal splitting and output invisibility. These are algebraic controls for the native written proof; they do not assemble the full native matrices. The initial probe failed because Sympy's characteristic-polynomial variable did not retain the requested symbol assumptions. Comparing exact coefficient lists corrected that harness check; no scientific criterion or result changed.

Independent final T2 review and deterministic replay are recorded in the [review](../../lab/process/hostile-reviews/2026-12-21-d2-frequency-clusters-review.md). Outcome ESTABLISHED; Brier .155. Counter489->490,LB322->323; bets Joint17/Merge17 unchanged. Eight full U01 obligations unchanged, zero additions/closures. U03 deferred, E1 unspent/not ready. B490 next targets native endpoint visibility/noncancellation or the corresponding quantitative inverse input; LC491 retains precedence when due. No further generic entire-function inference is licensed.
