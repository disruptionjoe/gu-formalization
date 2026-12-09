---
title: Open Fourier admission retains every finite local jet
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS physical-state requirements
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Determine whether support-only admission escapes the local positive-current graph obstruction.
actual_delta: ESTABLISHED finite-jet fullness and polarized annihilator criterion; RULED OUT positive pointwise current graphs on the stated support-only tangent class. Nonlocal positive norms and genuinely constrained domains remain open.
class_covered: C2 pointwise independent-dual state graphs through zero matter, positive-definite quadratic temporal current, unchanged D2 ambient principal symbol, independent q1=0 allowed. Fermion tangent contains full-carrier smooth compact Fourier amplitudes in a nonempty open spatial patch; conjugate-paired support for real data. No constrained polarization or physical admission is inferred.
premises:
- lab/process/admission-local-jets-preregistration.json
- explorations/conditional-build/coupled-local-tangency-2026-12-08.md
- explorations/conditional-build/local-positive-descent-2026-12-03.md
- explorations/conditional-build/k2255-local-constraint-stability-2026-10-29.md
- explorations/conditional-build/cw-packet-transfer-2026-12-08.md
source_bridge:
  status: conditional
  reason: The D2 completion and full-polarization Fourier tangent domain are conditional objects; SOURCE does not select this physical fermion domain or its bar.
kill_condition: Exclusion binds only pointwise positive-current graphs on domains with the stated full local tangent jets; frequency-dependent bars, polarization constraints and different domains remain open.
---

# Removing frequencies need not remove local jets

program_target: LB-CLASS
tier: T1
expected_delta: Classify the local-data effect of support-only admission.
actual_delta: Support-only local graph class excluded; positive nonlocal norm control retained.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). No physical state, norm, boundary law or second action is adopted. The finite control below is an algebraic comparator, not a substitute GU equation. No novelty claim for Fourier polynomial duality or symmetrization.

```gu-typed-objects
result: support-only admission and pointwise positive-current tangency
carrier: full realification of E1920 on a frozen ambient spatial patch R13; arbitrary finite real carrier in theorem LAYER=ambient BRIDGE=conditional CHIRALITY=S-FULL-DIRAC
pairing: candidate positive quadratic temporal current; auxiliary Fourier norm in separate two-coordinate control ON=declared_coefficient_tangent
real_structure: underlying real3840 and conjugate-paired spatial Fourier amplitudes, not a physical bar
grading: finite spatial differential order and fermion amplitude
action_owner: repository-construction -- unchanged D2 independent-bar action for native implication
target: admitted data to finite local jet MAP-TYPE=homomorphism
```

## 1. Selection and fixed criteria

[Preregistration](../../lab/process/admission-local-jets-preregistration.json), commit `8ee173d64`, was published before computation. Counter312 is an ordinary main-track slot. D remains2/3 and E2/2; no consumed packet is reopened. This is a structural applicability test of the [coupled local tangency theorem](coupled-local-tangency-2026-12-08.md), not another pairing variant.

The predecessor requires unrestricted interior first jets. The question here is whether a global spectral restriction removes that premise. The [older polynomial-constraint theorem](k2255-local-constraint-stability-2026-10-29.md) and [local descent theorem](local-positive-descent-2026-12-03.md) are reused, not rerun. Targeted searches of conditional results and the reuse index found compact-support uniqueness, polynomial filters and band observation density, but not this explicit finite-jet applicability statement. Search is not a novelty certificate.

**Observer premise:** all coefficient components on an open Fourier patch; no physical detector or autonomous partial view. **Success/failure:** prove or refute finite-jet fullness, then apply the unchanged graph tangency necessity. Polarized John or constrained data are not silently put into this class. Fourier-band controls use no physical energy. Forecast E/R/U=.10/.80/.10 refers to existence of the local positive graph; a proof of exclusion resolves RULED OUT, not a GU verdict.

## 2. Every finite jet remains available

Let O be any nonempty open subset of R^d, V a finite-dimensional complex vector space, and

    D(O,V) = {f = inverse-Fourier(a): a in C_c^infinity(O,V)}.

Fix a point z0 and finite m. The linear evaluation map

    J_m f = (partial^alpha f(z0))_(|alpha|<=m)

is **onto the full finite jet space**. Fourier normalization constants do not affect the claim.

Proof. If its image were proper, a nonzero complex-linear functional on the finite jet space would annihilate it. Write its coefficients as row vectors ell_alpha. For every amplitude a,

    integral_O exp(i xi.z0) [sum_alpha ell_alpha (i xi)^alpha] a(xi) dxi = 0.

Testing arbitrary smooth compact amplitudes in each component makes the row polynomial in brackets zero on O. A polynomial zero on an open set is identically zero. All ell_alpha are zero, contradiction. This gives surjectivity, not merely density, because the target is finite dimensional. Each preimage is Schwartz, in every finite Sobolev space, and spatially analytic. No compact spatial support is asserted.

For real V, assume the allowed Fourier set contains O and -O. First construct a complex f with the prescribed real jet. Then Re f has the same jet, is real, and has Fourier support in O union -O. Thus real jets are also onto. An arbitrary small ball inside the allowed support suffices; it can lie entirely in a stable cone and below any positive finite bandwidth that leaves a nonempty open patch.

**Bounds and topology.** Surjectivity does not give inexpensive preparation or a uniform inverse as bandwidth shrinks. At any fixed O and m, select preimages of a finite jet basis to obtain a finite-dimensional continuous right inverse into any chosen finite Sobolev norm. Thus a norm ball around zero still has every infinitesimal tangent direction: epsilon f lies in the ball for sufficiently small epsilon. It need not realize a prescribed finite jet at fixed norm. A nonzero lower amplitude bound, fixed-norm sphere not containing zero, nonlinear restriction or requirement that q1 depend on f changes the premise.

The Fourier fields may be restricted to a local coordinate chart for jet evaluation; this does not establish membership in any global regulated D2 boundary domain. The assertion is about data at one initial time. It does not prove existence, global evolution or interaction preservation for any chosen support domain. If all such data are claimed admitted histories with a tangent graph, the necessary initial-time identity must already hold; failure there suffices.

## 3. Consequence for the unchanged D2 state graph

Reuse the inherited normalized primal/dual principal rows

    x_t = sum_a N_a x_a + Lx,
    y_t = sum_a partial_a(N_a^T y) - L^T y.

For a C2 pointwise graph y=F(z,q,x), F(z,q,0)=0, let B=D_x F at a zero-matter branch point and H=(B+B^T)/2>0. Independent first-order bosonic variation q1=0 is allowed. The bilinear D2 source starts at second order in fermion amplitude, as previously proved.

By section2, first jets of the assumed admitted fermion tangent data span all (x,x_1,...,x_13). Comparing the independent derivative coefficients in the linearized graph equation forces

    B N_a = N_a^T B,   H N_a = N_a^T H.

If N_a^2=-c I with c>0, every nonzero real v would obey

    (N_a v)^T H (N_a v) = v^T H N_a^2 v = -c v^T H v < 0,

contradicting H>0. Native K95 has c=1/2 in the three tilt directions and c=1/4 in the trace direction, inherited from the exact completed principal certificate. No new principal square or spectrum is inferred from a toy.

**RULED OUT in class:** support-only admission with a full-polarization open patch cannot rescue this pointwise nondegenerate-positive graph, even if the support is bounded or lies entirely in a stable spectral region. Failure is at initial first-order tangency, before second-order John preservation can rescue it. This is not a finding that the actual John class has these full fermion jets. It is not an exclusion of every local higher-derivative current, integrated positive quadratic functional, nonlocal graph or constrained physical state space.

Boundary restrictions that remove these packet tangent data can evade the hypothesis. One cannot add a box/trace law and assume the same Fourier packets still belong to its domain. If the packets remain admitted, boundary corrections preserving the interior equations cannot change this necessary interior identity.

## 4. The precise test for polarized admission

Let P(xi):C^r -> C^n be a specified smooth polarization map on O and allow all amplitudes P(xi)a(xi), a in C_c^infinity(O,C^r). The annihilator of the resulting m-jet image is exactly

    { (ell_alpha): p(xi) P(xi)=0 on O },
    p(xi)=sum_(|alpha|<=m) ell_alpha (i xi)^alpha.

The same integral proof proves both directions. Consequently this finite local jet image is proper **iff** a nonzero row polynomial of degree<=m annihilates the admitted polarization. This is a criterion, not an assertion that every polarization restriction reduces jets: changing polarization with xi can still span every jet up to a given order. A constraint on higher jets alone need not remove the first-jet obstruction.

For a real class, apply the criterion to the actual complexified polarization range, requiring that range to be compatible with conjugate pairing. For finitely many Fourier modes or a torus lattice, replace the open-patch argument by the exact finite evaluation rank; polynomial uniqueness on an open set no longer follows. For singular supports and variable-coefficient physical domains no transfer is asserted here.

| Candidate admission | What follows here | Three-state |
|---|---|---|
| Full fermion polarizations on any open support, including a finite band | All finite jets; positive local graph excluded | RULED OUT for that graph route |
| Fixed Sobolev norm ball about zero on that support | Same infinitesimal jets, no uniform preparation-cost claim | ESTABLISHED |
| Connection-only CW restriction | Does not by itself specify fermion tangent polarizations | UNDETERMINED physical transfer |
| Weighted John connection transform / completed graph | Needs the actual common fermion tangent-domain map, not a name match | UNDETERMINED |
| Polarized physical quotient | Test degree<=1 annihilator and same-action evolution preservation | UNDETERMINED until supplied |
| Homogeneous or finite-mode restriction | Full jet premise can fail; no positivity conclusion from that alone | ESTABLISHED premise distinction |

The owned [CW packet transfer](cw-packet-transfer-2026-12-08.md) restricts connection data and evolves a completed **base** fermion equation; it does not identify a joint ambient fermion domain. Its positive base symmetrizer remains valid in its scope. No CW or John physics claim is demoted by this table.

## 5. Positive control: stable waves with a nonlocal conserved norm

Take real two-component u on R2,

    u_t = N1 partial_1 u + N2 partial_2 u,
    N1=diag(1,-1), N2=[[0,1],[-1,0]].

At Fourier frequency k, N(k)^2=(k1^2-k2^2)I. On the fixed support
|k2/k1|<=rho with 0<rho<1, k1!=0, set r=k2/k1 and

    G(k)=[[1,r],[r,1]].

Then (1-rho)I<=G<=(1+rho)I and G N(k)=N(k)^T G. Hence iN(k) is G-skew-adjoint, and

    integral uhat(k)^* G(k) uhat(k) dk

is a positive conserved coefficient norm for free evolution. G(-k)=G(k), so conjugate-real fields are preserved. This norm depends on frequency and is nonlocal in physical space. The full constant-matrix pointwise symmetrizer still fails because N2^2=-I. An open patch in this stable region nevertheless has every finite local jet by section2. Thus **stable spectral evolution, positive nonlocal norm and failure of a pointwise positive graph can coexist**.

The control is fixed before computation and neither its support nor G is imported into GU. It supplies no native interaction, boundary law or current. An integral can be positive on spectrally restricted fields even when no positive pointwise density with the stated tangency property exists. This distinction prevents reading the new exclusion as a no-go for all positivity.

## 6. Verification, power and next discriminator

The exact probe checks centered-box moment ranks in8 and13 dimensions (the8-dimensional signature fixture is not a fresh9D completed-carrier calculation), shrinking-band determinants, lower-dimensional/polarization controls and the full two-coordinate algebra. These are finite controls, not a numerical proof of the continuum theorem. The arbitrary-order Fourier argument is the written proof. Native negative squares and bilinear source order are hash-pinned inherited results, not fresh full-carrier computation. Limited Lean checks cover finite linear-surjectivity transfer and the scalar positivity contradiction; it is not a Lean formalization of Fourier analysis or the native PDE.

**Linkage:** the same jet image controls local graph tangency and local differential constraints. Support exclusion alone need not shrink that image. No common physical state, current, boundary realization or backreacted spectrum is constructed. No large-kappa claim is added; use of the zero-matter branch retains its inherited scope. The general Fourier theorem is signature-independent; the native contradiction needs at least one negative principal square.

The most informative next input is an **owned polarization/constraint map for the admitted fermion tangent data**, with its first-jet image and preservation under the same coupled action. Merely changing the bandwidth, support cone or norm budget does not change the local theorem. An actual nonlocal bar/current could also escape this class, but must be tested as a common realization rather than borrowed from the positive control.

## Plain-English closeout

Removing frequencies can make evolution stable without removing any infinitesimal field value or derivative at a point. That means a support-only rule does not fix the particular local positive-current obstruction already found in the coupled model. This conclusion includes bounded frequency bands but does not exclude nonlocal positive norms: the explicit stable-wave control has one. The missing domain must therefore do more than limit frequencies if it is meant to support the tested local current. We now have an exact polynomial-annihilator test for whether a supplied polarization rule actually removes the relevant local data. Native interaction preservation and a physical current remain UNDETERMINED.

Accepted internal T1 after the stated control and real-range clarifications; [review record](../../lab/process/hostile-reviews/admission-local-jets-2026-12-08.md), [31-check certificate](../../lab/process/admission-local-jets-certificates.json), [probe](../../tests/program-focus/admission_local_jets_probe.py), [limited Lean](../../Lean/GUFormalization/AdmissionLocalJets.lean). Forecast RULED OUT scores .06, first registered attempt for this support-only applicability question; no retrospective historical attempt total is inferred. Counter312→313; LB189→190; bets and D/E caps unchanged.
