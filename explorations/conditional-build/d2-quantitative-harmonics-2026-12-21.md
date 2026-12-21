---
title: Quantitative harmonic correction bounds and an exact stationary coupled control
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 35ed11db08cfeb2a04494062c85efafb1da5d618
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test whether native analytic response bounds close time-dependent coupled convergence.
actual_delta: ESTABLISHED almost-every-clock inverse and formal coefficient bounds, periodic zero-mean identity and exact base-independent coupled families; time-dependent convergence UNDETERMINED.
class_covered: Native D2 zero-matter constant-eta sufficiently-small-positive-h local system, fixed ten correction seeds and ordinary fibre regulator; periodic analytic data are proof coordinates only.
premises:
- explorations/conditional-build/d2-common-harmonics-2026-12-21.md
- explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md
- explorations/conditional-build/d2-higher-compatibility-2026-12-21.md
- explorations/conditional-build/d2-image-values-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same reconstructed zero-matter local equations, not SOURCE or a physical admission law.
kill_condition: An abstract entire-function countermodel does not establish native divergence or nonexistence.
---

# Quantitative control improves; the time-dependent convergence question stays open

**ESTABLISHED:** for suitable fixed small h and ordinary regulator V, almost every real oscillatory clock omega in a compact positive interval has native response inverses bounded by exp(C j log(j+1)). The B457 formal coefficients can consequently be chosen with norms at most A^n exp(C n² log(n+1)), on one fixed periodic analytic domain. This supplies a conservative amplitude radius for every actual finite connection approximation, but not a convergent coupled time-dependent family.

A separate exact control is **ESTABLISHED:** sufficiently small base-independent auxiliary data give actual coupled solutions, with nonzero connection tangent available. Their basic metric remains eta and their fields are stationary in every base coordinate. They do not replace the nonzero-clock problem or establish general constraint preservation.

**UNDETERMINED:** exponential or better native inverse estimates, actual convergence of the nonzero-clock branch, full L1/L2, held h=1/12 and exterior readiness. Eight full U01 obligations remain; U03 deferred, E1 unspent/not ready.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: quantitative native harmonic bounds and stationary exact coupled control
carrier: real primary-minus connection fields, zero matter, fixed basic eta LAYER=ambient CHIRALITY=N/A
pairing: original raw fibre-integrated weak basic metric variation ON=basic-metric-tests
real_structure: analytic complexification with conjugate harmonic completion
grading: analytic amplitude order and temporal character, not physical modes
action_owner: repository-construction -- unchanged D2 Sw at zero matter
target: boundary data to coupled equations MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: quantitative convergence test; actual_delta: ESTABLISHED estimates and stationary control, time-dependent convergence open.

## 1. Registration and reuse

[B456](d2-common-harmonics-2026-12-21.md) supplies the entire frequency response and a forward exponential bound, with simultaneous invertibility but no quantitative inverse. [B457](d2-nonlinear-domain-2026-12-21.md) supplies a holomorphic nonlinear connection solution map S on a small analytic-data ball and consistent formal coupled corrections. Its derivative is the same auxiliary homogeneous map; both h and coordinate volume are retained in the response lift. [B452](d2-higher-compatibility-2026-12-21.md), section3, owns the full positive-order base-test derivative structure.

Targeted reuse found no quantitative infinite-harmonic inverse or the explicit exact stationary extraction in those owners. The existing Tstar branch is stationary, but does not itself supply the arbitrary small fibre-data family below. This is not a corpus-wide novelty claim.

[Preregistration](../../lab/process/d2-quantitative-harmonics-preregistration-2026-12-21.json) published at `2ed037103`: E/R/U=.70/.01/.29, readiness-informed, one attempt, at most60 grouped controls. Outcome ESTABLISHED for the registered quantitative test, Brier .1742. This outcome does not mean convergence was proved.

## 2. Fix h and V before choosing a clock

Write Q(lambda) for B456's volume-normalized ten-by-ten metric response. Fix the same ten rho-normal data extensions. B454's small-h point limit has a nonzero determinant polynomial, and B453's eleven-image minor is independently nonzero in that limit. Choose one frequency outside both limiting exceptional sets, then small h, then an ordinary V inside the B457 nonlinear neighborhood. Impose also the finite small-h condition preserving one nonzero B453 image derivative at lambda=0 for the stationary control below. At these fixed choices both entire functions

    f(lambda)=det Q(lambda),
    g(lambda)=the eleven-image evaluation minor

are not identically zero. Their entire dependence follows from the fixed linear PDE with frequency only in exp(lambda t) initial data. All relevant fixed derivatives and point evaluations obey B456's exponential upper bounds. Thus f and g have finite exponential type. The eleven data lie on the same rho-normal surface and center as the correction bank. The regulator does not vary with j or omega from now on.

The statement is existential for sufficiently small h. Constants below depend on these choices; none has been numerically certified at h=1/12.

## 3. An almost-every-clock lower bound

Here is the scalar analytic lemma used on f. If f is a nonzero entire function of finite exponential type, then for almost every omega in any [a,b] with 0<a<b,

    f(i j omega) != 0 and
    |f(i j omega)| >= exp(-C_omega j log(j+1)), j>=1.      (1)

Finite exceptional small j are absorbed into the constant. This is not a uniform estimate over all clocks or a procedure selecting an explicit numerical clock.

**Proof.** Divide the finite zero at0 first. Jensen's formula bounds the zero count, with multiplicity, by N(r)<=C(1+r). Hadamard factorization gives

    f(z)=z^m exp(alpha z+beta) product_n (1-z/z_n)exp(z/z_n).

LITERATURE: these classical inputs are stated in O. Costin's [complex-analysis notes, sections42.4 and43](https://people.math.osu.edu/costin.9/805/c10.pdf), Theorems42.8 and43.1. The frequency sampling estimate below is proved here; no theorem about native spectra is imported.

For fixed j exclude clocks whose i j omega lies within j^-2 of a zero. Only O(j) zeros can meet the sampled segment i j[a,b]. Each excludes an interval of omega of length at most2j^-3. The total excluded measure is O(j^-2), summable. The first Borel--Cantelli argument (the measure of the union of all tails tends to zero) implies that almost every clock avoids these disks for all sufficiently large j. Remove also the countable set of exact-zero clocks.

Put z=i j omega and r=|z|, comparable to j. Split the canonical product at |z_n|=2r. For the near factors, distance>=j^-2 gives log|1-z/z_n|>=-C-3log(j+1). There are O(j) such factors. Their exponential terms contribute at worst

    -|z| sum_(|z_n|<=2r) 1/|z_n| >= -C r log(r+1),

by the zero-count bound and summation by parts; finitely many small zeros are harmless. For the far factors, |z/z_n|<1/2 and

    log|(1-w)exp(w)| >= -C|w|²,
    sum_(|z_n|>2r) |z_n|^-2 <= C/r.

Their total is at worst -Cr. The polynomial and exponential prefactor cost at most O(r+log r). These bounds prove(1). Polynomials and zero-free exponential functions fit the same conclusion directly.

Apply(1) to f; exclude the discrete zeros of g(i omega) as well. For almost every remaining clock, the independent tangent construction of B457 still works and every harmonic inverse exists. The adjugate entries have exponential upper bounds, so

    ||[v_R Q(i j omega)]^-1|| <= C exp(C j log(j+1)),       (2)

where v_R=Vol(V)>0 is fixed. Reality supplies negative j. No lower bound for an individual eigenvalue is inferred from determinant rank alone; the adjugate is explicitly included.

## 4. Put the same nonlinear map on periodic analytic data

This is an explicit strengthening of B457's bounded-time-neighborhood statement, not a silent use of a global strip. The coefficients, rho-normal initial surface, fixed regulator and constant basic eta are invariant under **all real basic-time translations**. The data are independent of the other three basic coordinates.

For the selected clock, use bounded holomorphic data periodic in t with period2pi/omega, on |Im t|<rho and a fixed initial fibre polydisc. Apply B457's uniform nonlinear CK construction in disks centered at each real t. One fixed strip margin controls all initial derivatives; coefficient bounds and highest-jet inversion are independent of the real center. Therefore one fixed normal radius and a smaller time-strip width work at every center. Uniqueness identifies solutions on connected overlaps and identifies translation by one period. A further fixed shrink controls M and the metric density.

Thus the same S is holomorphic from a small periodic analytic input ball B_rho into fields on a fixed smaller strip and fibre neighborhood. Its original integrated metric residual G is holomorphic into a fixed B_sigma, 0<sigma<rho. No compactification, physical boundary condition or extra periodicity law is adopted: this is a proof class of actual local solutions, restricted back to any bounded base patch if desired.

Moreover G(b) has exactly zero temporal mean for **every** small periodic datum. In B452's full weak variation every basic test is differentiated at least once. Spatial derivative terms vanish after base integration by parts because their coefficients are spatially constant. The rest are positive time derivatives of periodic analytic coefficients, whose mean is zero. No fibre integration by parts or face cancellation is involved. This exact identity is stronger than checking the zero character separately at each formal order in this class.

## 5. Quantitative formal coefficients and actual finite approximants

Let R_<=n be the B457 boundary repair on zero-mean trigonometric polynomials with |j|<=n. Its j component is

    -h exp(i j omega t) sum_l b_l [v_R Q(i j omega)]^-1_lm r_j,m.

For a residual bounded on the sigma strip, Fourier coefficient extraction on any fixed narrower strip gives |r_j|<=||r||_sigma exp(-sigma'|j|omega), 0<sigma'<sigma. The input norm costs exp(rho|j|omega), and there are at most2n terms. All h, volume and seed norms are fixed. Equation(2) consequently gives

    ||R_<=n r||_B_rho <= exp(C n log(n+1)) ||r||_B_sigma.   (3)

Taylor coefficients of G have bounded multilinear norms <=M K^k after shrinking the input ball; Cauchy estimates and polarization supply K. Keep the B457 nonzero compatible first tangent b1 and its permanent recursive choices. At order n, nonlinear terms have arity k>=2 and total child order n. Expanding the recursion produces rooted ordered trees with n first-order leaves, no unary internal vertices, and at most n-1 internal vertices. At a vertex with m descendant leaves, (3) costs at most exp(C m log(m+1)). Therefore the product of all repair costs is at most exp(C n(n-1)log(n+1)).

The number of such ordered trees is at most an exponential in n: each has at most2n-1 vertices, and summing the usual balanced-parenthesis encodings bounds the count by a constant times16^n. The product of analytic vertex factors M K^k is also exponential, since the sum of arities equals the number of edges, at most2n-2. Absorb these factors and ||b1|| into A. We obtain

    ||b_n||_B_rho <= A^n exp(C n² log(n+1)).               (4)

The same bound, with changed constants, applies to the field coefficients obtained by composition with S. It is an upper bound, not observed growth and not evidence that the series diverges. It does not imply a positive convergence radius or any finite Gevrey order.

For truncation order r choose 0<q<1 with q/(1-q)<epsilon, where epsilon is the input-ball radius, and take

    |tau| <= q A^-1 exp(-C r log(r+1)).                    (5)

Then each ||tau^n b_n||<=q^n for n<=r, so the truncated datum stays in the fixed ball. Its S-image is an actual nonlinear connection solution on the fixed domain and has original metric residual O(tau^(r+1)). Equation(5) is a sufficient, generally very conservative radius; it is neither maximal nor uniform in r. The time-dependent coupled convergence question is still open.

## 6. Why the present hypotheses cannot provide an exponential inverse by themselves

The following is an **abstract analytic countercontrol**, not the native Q. Define

    F(z)=product_(k>=1) (1+z²/4^k)^(2^k).                 (6)

The product converges uniformly on compact sets because its tail logs are bounded by C|z|² sum2^-k. It is entire, real and even, with zeros at +/-i2^k of multiplicity2^k. For r=|z|, split at2^K<=max(2,r)<2^(K+1). The near sum of upper logs is O(r), using sum2^k(K-k+1)=O(2^K), and the far sum is bounded by r² sum_(k>K)2^-k=O(r). Thus |F(z)|<=A exp(B|z|): it has finite exponential type.

For any fixed real oscillatory clock omega>0, choose j_k nearest2^k/omega. Then |j_k omega-2^k|<=omega/2. If a sample is a zero, invertibility already fails. Otherwise its k-th factor has log modulus at most

    2^k log(C omega/2^k),

while all other factors together contribute at most O(2^k). Hence along that subsequence log|F(i j_k omega)|<=-c j_k log j_k+O(j_k). No inverse bound exp(Cj) can hold on every harmonic of any such clock. Almost every clock still avoids all exact zeros.

This countercontrol can retain the owned low-frequency small-h pattern: multiply one diagonal entry of diag(d1 lambda^3,...,d6 lambda^3,d7 lambda,...,d10 lambda) by F(h lambda), with nonzero real d_l chosen to have the B454 determinant coefficient2652950875/262144. As h->0 at fixed lambda, F(h lambda)->1 locally uniformly; the limiting determinant remains that coefficient times lambda^22. For every fixed h>0, the same high-multiplicity sampling obstruction remains. This does not reproduce the native PDE, its regulator or its coefficients. It shows why entire type, reality, the leading determinant and generic nonvanishing alone do not settle the needed native estimate.

The conclusion is restricted to real oscillatory clocks sampled on the imaginary lambda axis. It is not a theorem about every complex ray. A complex seed and its conjugate generally generate m lambda+n conjugate(lambda), so choosing a single favorable complex ray would not automatically solve the real nonlinear problem either.

## 7. Exact stationary coupled families, kept separate

Restrict S to small boundary data independent of every basic coordinate. Translation invariance and uniqueness make the actual connection field base-independent. In the full original weak metric variation, every basic test derivative contracts with a base-independent coefficient, integrated on fixed V. Base integration by parts kills the entire metric equation exactly, not just its Taylor coefficients. Thus

    E_T(S(b))=0,    E_g(S(b))=0                           (7)

for these actual fields, with the fixed basic metric eta and zero matter. B453's nonzero image-frame derivative at zero frequency supplies a datum with DS(0)b!=0 for sufficiently small h. The resulting analytic family is nonconstant as a family of connection fields. No assertion of nonzero self-interaction or physical inequivalence is made.

This is a useful same-action exact solution control. It is not a time-dependent solution, does not converge the B457 nonzero-clock branch, and does not show that arbitrary initial constraints propagate. A statement that *no actual coupled solutions exist* would be too strong; a statement that the active dynamic L1/L2 obligation is solved would also be too strong.

## 8. Next discriminator and verification

The next native question is whether the **actual** integrated response has additional zero-multiplicity, separation or coercivity structure yielding a substantially better inverse estimate, or whether an alternative coupled existence construction avoids this harmonic inverse. Even an exponential inverse would require an analytic-scale convergence argument; fixed loss of time-strip width cannot be charged infinitely often for free. General Banach IFT is not supplied by the current input-to-smaller-output map.

[Probe](../../tests/program-focus/d2_quantitative_harmonics_probe.py), [certificate](../../lab/process/d2-quantitative-harmonics-certificates.json) and [independent review](../../lab/process/hostile-reviews/2026-12-21-d2-quantitative-harmonics-review.md) distinguish finite exact controls from the analytic proofs above. The probe does not certify native high-frequency coefficients or a numerical clock. No Lean certificate is claimed.

Counter458->459, LB299->300, bets13/24 each unchanged. LC459 is due next. Eight full U01 obligations remain, zero added or closed. U03 deferred and E1 unspent/not ready. No scientific matrix movement.
