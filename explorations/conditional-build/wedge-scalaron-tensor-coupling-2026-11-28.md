---
title: A retained scalaron requires a coupled tensor state in the wedge gravity class
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: LB-CLASS
tier: T1
expected_delta: Test the actual scalaron interaction against a tensor-free or zero-growing-data restriction, and characterize its quadratic future-bounded alternative
actual_delta: A future-decaying scalar wave forces growing tensor curvature from zero mean cosmological-Einstein-curvature data; a unique quadratic growing-amplitude relation cancels this response while leaving decaying tensor freedom
class_covered: Existing leading positive-reference K95 wedge metric coefficient family on expanding de Sitter, Fstar positive, ordinary smooth real periodic scalaron perturbations, full equations through second perturbative order, and the spatially homogeneous traceless tensor response
premises:
- explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md -- existing coefficient owner and positive moment cone
- explorations/conditional-build/localized-gravity-response-2026-11-28.md -- full curvature recovery and constraints, specialized here to the scalar-free Einstein-frame metric operator
- explorations/conditional-build/wedge-future-branch-2026-11-28.md -- future-local scalar selection and its limits; homogeneous result does not automatically admit inhomogeneous waves
- lab/sources/source-claim-register.yaml -- source action grammar and one-form DE are not this selected physical reduction/domain
source_bridge:
  status: conditional
  reason: The source does not select the finite-reference wedge action or this periodic scalaron/metric physical state space; the same-action interaction is derived within that repaired class, not imported as a source-GU equation
kill_condition: Nonzero mandatory quadratic tensor forcing excludes a tensor-free domain retaining this scalar mode; a nonzero retarded growing residue excludes the zero-z-data future-bounded perturbative prescription, not every nonlinear admissibility rule
classification: BRIDGE_OR_SEMANTIC_BOUNDARY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Conditional gravity-class evidence and pending versionless delta only; no source or ledger verdict change
---

# The scalar cannot remain dynamically separate from the tensor

program_target: LB-CLASS
tier: T1
expected_delta: Replace arbitrary diagnostic stress by the retained curvature scalar's own interaction, then test the coupled state condition.
actual_delta: The linear product restriction fails at quadratic order; a determined quadratic tensor correction survives this homogeneous response test.

**ESTABLISHED in the declared perturbative class:** a nonzero, future-decaying inhomogeneous scalaron wave produces a conserved quadratic stress with nonzero mean anisotropy. Let z denote the mean traceless linearized cosmological-Einstein curvature S=G_L[h] in the Einstein frame, as defined in §5. If z and its derivative start at zero, z develops a nonzero growing term. These are not the same as zero Weyl initial data. Its mean Weyl curvature grows as well. This uses the existing scalar degree of freedom; no extra matter field or action is added.

**RULED OUT:** keeping these scalar modes while setting their tensor response identically to zero; and demanding future-bounded second-order curvature while giving the growing amplitude of z zero independently of the scalar state.

**ESTABLISHED quadratic survivor:** future-bounded homogeneous tensor curvature imposes one explicit quadratic relation between the tensor initial data and the scalar data. A decaying tensor amplitude remains free. This is a necessary coupled-state relation, not an all-orders invariant domain, a physical quotient or a new source-selected prediction.

**NOT MODELED / UNDETERMINED:** physical admission of this state space, nonlinear global stability, all spatial tensor modes, a positive physical norm, source-selected CW transfer, and empirical cosmology. A future integral of a self-determined source does **not** alone prove acausality. Exact Einstein metrics and homogeneous isotropic scalar histories remain counterexamples to an indiscriminate interaction no-go.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or borders a conventional particle-physics comparator. Any result about a standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126` Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-mass route binds only that named model. It is not evidence for or against Weinstein's source-native mechanism without an explicit typed bridge. Read `lab/methods/source-native-comparator-routing.md` and follow its source-native pointers before reusing this result.

```gu-typed-objects
result: scalaron-sourced tensor response and quadratic initial-state relation
carrier: real reduced four-metric and its Legendre scalar, periodic spatial domain LAYER=observed BRIDGE=declared-leading-wedge-reduction CHIRALITY=N/A
pairing: classical Lorentz metric variation and conformal field redefinition; no physical quantum norm ON=reduced_metric
real_structure: minus-plus-plus-plus with native K95 coefficients upstream; no K77 or Riemannian transfer
grading: perturbative order and spatial scalar/tensor sectors, not chirality
action_owner: repository-construction -- existing leading wedge coefficient class, no added action
target: full second-order metric equations and mean Weyl curvature MAP-TYPE=intertwiner
```

## 1. Scope, source and selection

Basis `9a38c18d0d04190b1249a815acf8e4afbfd0b8c7`. Counter145 is ordinary B; no open T1 or ready priority-packet step. Target LB-CLASS. The prior [localized-response theorem](localized-gravity-response-2026-11-28.md) allows arbitrary conserved diagnostic stress. It does not prove that an admitted degree of freedom supplies that stress. The present remainder derives such a coupling from the same metric action and retains its restrictions.

The [future-branch result](wedge-future-branch-2026-11-28.md) is homogeneous and isotropic. Admission of spatial scalar waves is an additional explicit domain premise, not silently included in that theorem. The stronger alternative, an actual source-required gauge/current or particle-incidence map, still lacks its specified physical tuple. Here the action and interaction are already available. Outcomes distinguish an invariant product domain, a forced coupled graph, or a failed full-row bridge. One wave is sufficient for this second-order discriminator; an all-orders construction is not promised.

SC-ACT-02 (draft p45 eq9.8) and SC-ACT-05 (p46 eq9.20, with eq9.18–19) supply the printed grammar, not this reduced physical metric action. SC-COS-50/51 (TOE02:14:44/02:22:20) and SC-COS-52 (UCSD00:25:56–00:27:00) concern the source one-form proposal, not an authenticated scalaron identification. SC-META-52 (TOE01:17:10) records ultrahyperbolic debt, not this gravity-domain rule. Polarities remain unchanged. K95/K77, leading reduction/full14D, ordinary curvature/physical quotient and future convergence/causality remain separate under T02/T03/T11/T15/T16. Class-C representativeness and source necessity are unproved.

Standard tools: the conformal/Legendre rewrite is the metric f(R) transformation in [De Felice–Tsujikawa §2.3](https://arxiv.org/html/1002.4928v2); the constant-curvature metric operator is [Lü–Pope eq6](https://arxiv.org/html/1101.1971v3). We restore the coefficients and derive the relevant vertex below. Their AdS boundary/stability conclusions are not transferred to de Sitter. No novelty claim is made.

## 2. Same action, with the scalar exposed

Hold the owned four-dimensional action, modulo the constant Euler density,

`A R+alpha Ric²+beta R²+c`,
`A=-a`, `beta=5alpha/2`, `b=beta+alpha/3=17alpha/6`,
`a,b,c,alpha>0`, `F0=4bc/a-a>0`, `H²=c/(6a)`.

The positive-reference wedge has `a=99h m1/4`, `alpha=h m0/2`, `c=2115h m2/16`, with `h,m0,m1>0`, `m0m2>=m1²`. The quadratic terms equal `alpha C²/2+bR²` modulo Euler. Introduce `F=2bR-a`, `U(F)=(F+a)²/(4b)-c`. The Legendre equation recovers R, so this introduces no independent physical scalar.

In the F>0 chart set

`g_E=(F/F0)g_J`, `psi=sqrt(3F0) log(F/F0)`,
`V(psi)=F0² U(F)/F²`.

After the usual total derivative, the **same action** is

`S=integral sqrt(-g_E)[F0 R_E+alpha C_E²/2 -(d psi)²/2 -V(psi)]`.

The four-dimensional Weyl-square density is conformally invariant. At de Sitter `psi=0`, the two frames agree, `V'=0`, `V0=6F0H²`, and `V''=-mu²`, `mu²=a/(6b)>0`. This canonical scalar kinetic term is not a claim that the full theory has positive energy.

Let `g>0` solve `g(g+3H)=mu²`, and `lambda=-3H-g`. The existing moment cone gives `0<g<H`. In the Einstein-frame metric operator `beta_E=-alpha/3`, so its own scalar curvature coefficient vanishes. Its tensor strength is

`tau²=F0/alpha-2H²=66H²-17mu²>0`,
`r(r+3H)=tau²`, `r>0`, `s=-3H-r<0`, `Delta=r-s>0`.

These formulas rederive the tensor factor in this B-lane interaction calculation; the previous Lane-C spectrum is a check, not an automatic ledger promotion. The numerical growth-rate scan is not repeated for credit.

## 3. An actual conserved scalar source

Use the flat de Sitter quotient `R x T³`, with scale factor `a_s(t)=exp(Ht)`. A nonzero spatial Fourier covector along x1 has length k>0. At first order take

`psi=epsilon f(t) cos(k x1)+O(epsilon²)`, `g_E=g_dS+O(epsilon²)`.

Since V'=0, the first-order stress vanishes, so zero first-order Einstein-frame metric is consistent. The scalar equation is

`f''+3Hf'+(k² exp(-2Ht)-mu²)f=0`.                  (1)

Choose its future-decaying, nonzero solution. For example, with `gamma=g/H`, `nu=3/2+gamma`,

`f(t)=exp(lambda t) sum_(n>=0) a_n [(k/H)²exp(-2Ht)]^n`,
`a_0=1`, `a_n=-a_(n-1)/[4n(n+nu)]`.

The series converges absolutely with all needed derivatives on every finite interval and uniformly on future half-lines. Its recurrence proves (1), and `f~exp(lambda t)` in the future. Overall scalar amplitude is arbitrary; it is separated from epsilon if desired.

The coefficient of epsilon² in the scalar stress is

`T_mu nu=partial_mu psi1 partial_nu psi1 -g_mu nu[(d psi1)²-mu² psi1²]/2`.

Its divergence is `(box psi1+mu² psi1)d psi1=0`. This is the scalaron's stress from the same action, not an independently switchable improvement pulse. Spatial averaging gives

`rho_bar=[f'²+(k²/a_s²-mu²)f²]/4`,
`p_bar=[f'²+mu²f²]/4-k²f²/(12a_s²)`,
`rho_bar'+3H(rho_bar+p_bar)=0`, `mean T_0i=0`.

For `e=diag(2,-1,-1)`, the orthonormal mean traceless stress is

`mean T_hat^TF = e k²f²/(6a_s²)`.                         (2)

It is not zero for a nonzero mode. A sign change of the scalar or its cosine phase does not change this forcing. No assumption of positive total scalar energy is needed.

## 4. Full rows and constraint compatibility

At order epsilon² the metric equation is linear in its second-order coefficient h, with source `tau_mu nu=T_mu nu/2`. All nonlinear metric terms at this order vanish because h_E at first order is zero. The scalar coefficient at second order obeys a linear KG equation forced by the cubic potential; it does not enter T at this order because V'=0.

The mean scalar/constraint sector is compatible: `deltaH=rho_bar/(12F0H)` solves its 00 equation, and stress conservation gives the spatial trace equation. Homogeneous shear enters neither row at linear order. Mean momentum is zero. Source Fourier modes are only 0 and ±2k.

For completeness the other rows can be recovered covariantly. Put K=H², Lambda=3K, `B=F0-2alpha K`, `D=g box-Hess+Lambda g`, `rho=deltaR`, and `S=G_L[h]`. The full Einstein–Weyl linear operator is

`[alpha(box-2K)+B]S +(alpha/3)D rho-2alpha K g rho=tau`.    (3)

Here the trace is **algebraic**: `rho=-tr(tau)/F0`. There is no division by the vanishing Einstein-frame b. Solve (3) for S with this rho, then recover h by

`(box-2K)barh+2K g tr(barh)=-2S`,
`h=barh-g tr(barh)/2`.

The owned commutator `div(box X)=(box+5K)div X-2K d trX` implies homogeneous equations for `trS+rho`, `divS` and the de Donder constraint. A conserved past-compact extension therefore gives a full-row solution, as in the prior curvature-recovery proof with its trace step replaced by the algebraic one.

Such an extension does not require physically turning the scalar on. First solve the ordinary linearized Einstein equation `G_L[q]=tau` on a finite past neighborhood and the desired future. Its initial constraints are solvable: with zero initial spatial-metric perturbation, the trace of the extrinsic-curvature perturbation fixes the Hamiltonian source because H>0; the nonzero ±2k momentum constraints are solved by the inverse spatial Laplacian, and the zero-mode momentum source vanishes. Conserved-source Cauchy evolution propagates those constraints. Multiply q by a smooth past cutoff equal to one near t=0 and afterwards, and use `tau_ext=G_L[cutoff*q]`. It is conserved, past compact and equal to tau for t>=0. This is a mathematical extension, not a physical source-preparation claim.

Normally hyperbolic recovery on the globally hyperbolic de Sitter quotient then supplies all rows on every finite time slab; uniqueness glues them. The same argument underlying [Bär–Ginoux–Pfäffle, Theorem3.2.11](https://arxiv.org/html/0806.1036v1) is used in the owned recovery. Adding homogeneous tensor solutions can prescribe the mean tensor curvature and its derivative without disturbing the scalar constraints. In particular, setting those **two tensor data** to zero does not set all metric data to zero in the presence of scalar energy.

This proves a full formal second-order extension. It is not a theorem of nonlinear global existence, uniformly small perturbations for infinite time, or stability of every spatial mode.

## 5. The forced tensor equation and its nonzero curvature

Write the homogeneous traceless metric coefficient as logarithmic scale perturbations `u_i=e_i chi(t)`. Define

`L0=D_t²+3H D_t`, `z=L0 chi`.

In this mean polarization `S_hat^TF=e z`, where S is the linearized cosmological-Einstein tensor used in §4. Every zero-data statement below means z(0)=z'(0)=0; it does not mean only zero Weyl curvature or zero metric displacement.

The tensor quadratic action per polarization is `integral a_s³[alpha chi''²+B chi'²]`, times the positive polarization norm. Its Euler derivative is `2a_s³ L0(alpha L0-B)chi`. Combining with (2), with the normalization `E_gravity=T/2`, gives

`z''+3Hz'-tau² z=-Q(t)`,
`Q(t)=k² f(t)²/[12alpha a_s(t)²] >=0`.                    (4)

Q is nonzero and `Q=O(exp(-(8H+2g)t))`. A strictly tensor-free restriction z=0 contradicts (4). With `z(0)=z'(0)=0`, the exact response is

`z(t)=-[exp(rt) integral_0^t exp(-ru)Q(u)du`
`       -exp(st) integral_0^t exp(-su)Q(u)du]/Delta`.        (5)

Hence its growing coefficient is `-I/Delta<0`, where

`I=integral_0^infinity exp(-ru)Q(u)du`, `0<I<infinity`.     (6)

The integrand is continuous and nonnegative; a nonzero scalar solution cannot vanish on an interval. Decay proves finiteness. This conclusion holds for every nonzero k and every coefficient set in the declared class.

The mean electric Weyl curvature is `W_i=-e_i(chi''+Hchi')/2`. A growing z contributes

`W_i ~ -e_i (r+H)z/[2(r+3H)]`,                            (7)

so it is not a coordinate shear. Background Weyl and first-order Weyl both vanish; the second-order Weyl coefficient is gauge invariant under perturbative diffeomorphisms. Conformal invariance also transports this nonzero Weyl statement back to the Jordan metric at this order. This does not identify a quantum norm or physical detector.

The exponential is a statement about the second-order coefficient. At fixed nonzero epsilon perturbation theory eventually fails; no nonlinear singularity or amplitude-independent disruption time follows.

## 6. The quadratic coupled-state survivor

For general initial z0,z1 the growing coefficient is

`[z1-s z0-I]/Delta`.

Thus future-bounded homogeneous tensor curvature requires and, for (4), suffices that

`z1-s z0=I[psi1] >0`.                                    (8)

The functional I is quadratic in the admitted scalar data. One decaying tensor amplitude B_s remains free. The bounded solution is

`z(t)=B_s exp(st)`
` +[exp(rt) integral_t^infinity exp(-ru)Q(u)du`
`   +exp(st) integral_0^t exp(-su)Q(u)du]/Delta`.            (9)

Every term decays; if the forcing rate coincides with -s, the last term is a polynomial times exp(st), still decaying. This removes a potential hidden resonance exception.

For the future-amplitude normalization in §3 and k/H small,

`I = k²/[12alpha(r+8H+2g)] + O(k^4/H²)`

with constants at fixed H,g,alpha. The exact integral, rather than the small-k expansion, defines the relation for arbitrary k. A scalar amplitude multiplies I by its square. The homogeneous k=0 control gives I=0.

This is a **quadratic correction to a linear initial-data graph**, not evidence that every repair adds a freely adjustable parameter. Given the admitted scalar initial data, their linear future and I are determined. Writing I as a future integral does not by itself violate causality. Conversely, this construction does not prove a causal local implementation, full spatial nonlinear closure or robustness under independently variable future matter sources. The prior arbitrary-source causal obstruction still applies under its own admission premises.

The correction also does not tie a time-orientation bit to a scalar roll sign: it is even in the scalar amplitude and varies with the spatial state. No observer bit, physical rule or new choice family is adopted here.

## 7. Controls, survivors and next discriminator

- **GR response control:** with alpha=0 and the scalar treated as a calibrated matter control, `z=k²f²/(12F0 a_s²)`. There is no extra tensor pole. This limit is a diagnostic, not a continuation through formulas dividing by alpha.
- **Homogeneous scalar control:** k=0 gives no traceless stress. Exact FLRW remains a nonlinear invariant symmetry sector. Balanced superpositions in different spatial directions can also cancel the mean anisotropy; the sign-definite result is for the declared single Fourier mode and polarization, not every scalar profile. Nonzero output modes are not settled by a vanishing mean.
- **Einstein control:** every Einstein metric at the specified cosmological constant solves the original quadratic metric equations. Pure Einstein gravitational waves therefore have a nonlinear completion; they cannot be excluded using a generic gravitational-wave pseudostress argument.
- **Tuned tensor control:** equation(8) cancels this growing homogeneous response through quadratic order. It is not a proof of healthy energy or an all-orders admissibility rule.
- **Zero mean Weyl-data countercontrol:** the bounded graph can have W(0)=W'(0)=0 while z data are nonzero. Choose `z0=I/(r+2H)`, `z1=-H z0`, and `chi'(0)=z0/(2H)`. Then `z1-s z0=I`, while `W_i=-e_i(z-2H chi')/2` and its derivative vanish initially. This concerns the mean Weyl polarization only, not every Fourier component. It prevents interpreting the zero-z-data exclusion as a no-go for all initially invisible tidal data.
- **Domain ceiling:** periodic waves are ordinary smooth states on the declared torus quotient. Normalizable packets on R3 require their own constraint and spatial-moment handling; no unproved average estimate is imported here.

The next uncovered question is whether the coupled graph extends to the nonzero output tensor modes and higher interactions in a specified topology, or whether a source-selected physical domain changes this admission. The present scalar-to-mean-tensor vertex and its amplitude relation are consumed; repeating a scalar/tensor sign scan or replacing the scalaron by an arbitrary diagnostic pulse adds nothing. Actual retained gauge/current and particle-incidence bridges remain eligible alternatives under fresh ranking.

All pillars and the overall SOURCE/GU* program remain **INCOMPLETE**. A component's perturbative survivor is not a viable full theory. No DESI fit, new action, physical prescription, ledger verdict or published-paper change is made.

[Exact probe](../../tests/program-focus/scalaron_tensor_probe.py), [finite Lean core](../../Lean/GUFormalization/ScalaronTensor.lean), [evidence and independent reviews](../../lab/process/wedge-scalaron-tensor-coupling.json). The exact checks and Lean cover finite formulas, signs and amplitude algebra; Green-function existence, full constraint recovery, convergent series and interpretive limits are independently reviewed written mathematics.
