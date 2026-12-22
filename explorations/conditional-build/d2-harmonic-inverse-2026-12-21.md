---
title: An exponential stationary inverse on native nonzero harmonics
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 9e929ecfafb8f83d1f53194f61e91011f6244f5e
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Quantify the native response inverse after the bounded-index realization.
actual_delta: ESTABLISHED exponential harmonic inverse and stationary lifted right inverse with analytic-width loss.
class_covered: B482/B490 original W196 stationary D2 response at fixed small positive h and ordinary local ball, nonzero harmonics, B486 lift into B457.
premises:
- explorations/conditional-build/d2-radial-closure-2026-12-21.md
- explorations/conditional-build/d2-tensor-response-2026-12-21.md
- explorations/conditional-build/d2-tensor-lift-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same reconstructed-action stationary derivative and original weak output; nonstationary inverse and nonlinear convergence remain open.
kill_condition: A stationary inverse with fixed exponential analytic loss is not a nonlinear inverse theorem.
---

# One compatible clock has a quantitatively controlled stationary inverse

**ESTABLISHED:** for each fixed admissible h and ordinary ball for which B482's response determinant is not identically zero, almost every positive clock frequency omega has constants C,A>0 such that

    ||Q_ODE(i j omega)^-1|| <= C exp(A |j|), j in Z\{0}. (1)

The same clock can avoid the B486 lift poles. There are parameter triples meeting these estimates and the earlier B457 analytic nonvanishing requirements simultaneously, by the joint-parameter argument below. The original action, output, lower terms and regulator remain unchanged.

This closes the **stationary nonzero-harmonic inverse estimate** left open after B490. Combined with B486, it gives a right inverse of the derivative of the original weak output at the stationary solution, on a specified Fourier coefficient space with sufficient analytic width. It does not give a same-space bounded inverse, a zero-mode inverse, a nonstationary inverse or nonlinear convergence.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held, K77 control. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: stationary harmonic response inverse with declared analytic loss
carrier: B482 finite W196 labels lifted into B457 analytic boundary data LAYER=ambient CHIRALITY=N/A
pairing: original integrated weak basic metric output ON=original-fixed-coordinate-ball
real_structure: real native coefficients with conjugate-paired Fourier modes
grading: temporal harmonics and normal image, not physical gauge or particles
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: Q_ODE inverse and DG_h,R(0) right inverse MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: quantitative stationary inverse; actual_delta: ESTABLISHED exponential stationary bound, no nonlinear closure.

## 1. Registration and native inputs

[Preregistration](../../lab/process/d2-harmonic-inverse-preregistration-2026-12-21.json), published at `0ace37268`, fixes E/R/U=.70/.02/.28, one readiness-informed attempt and at most40 exact grouped controls. Hand complex-analysis reasoning and a read-only specialist review informed the forecast. The parameter-intersection caveat was identified before registration. B492 is ordinary B after LC491; no open Tier1 work is displaced.

Fix h>0 sufficiently small and an original sufficiently small ordinary ball V_R inside the common native coefficient/solution chart. B482 owns an entire ten-by-ten matrix Q(lambda)=Q_ODE(lambda,h,R) of finite exponential type, with det Q not identically zero for its admissible choices. B490 proves that f=det Q is a component of a finite entire-vector bounded-rational frequency system, hence has bounded index. B486 identifies its fields with actual derivatives of the single nonlinear connection map S_h. The present argument uses these specific premises; entire exponential type and holonomicity alone are still insufficient, as B485 already established.

Constants below may depend on h,R and omega. Their numerical values, the bounded index and the finite period matrices have not been assembled. This is an existence estimate in the stated small-h local class, not a certificate at h=1/12 or at an arbitrary previously selected clock.

## 2. Bounded index gives a local lower bound away from zeros

Let f be any nonzero entire function of bounded index N, and define

    a_k(z)=f^(k)(z)/k!,
    M(z)=max_(0<=k<=N)|a_k(z)|.

By definition |a_j(z)|<=M(z) for every j>=0. M is positive everywhere: if it vanished at one point then every derivative would vanish there and f would be identically zero. On a straight path of unit speed,

    |d a_k/dt| <= (k+1)|a_(k+1)| <= (N+1)M, k<=N.

The maximum of finitely many locally Lipschitz moduli is locally Lipschitz; its upper derivative is bounded by (N+1)M almost everywhere. Apply Gronwall along the path in both directions. In particular,

    M(z) >= M(0) exp(-(N+1)|z|).                        (2)

Normalize translates g_z(w)=f(z+w)/M(z). Their Taylor coefficients at0 are bounded by1, so

    |g_z(w)| <= 1/(1-|w|), |w|<1,
    max_(0<=k<=N) |g_z^(k)(0)|/k! =1.                   (3)

The family is normal on the unit disk. Its compact closure in the compact-open topology contains no identically zero function, since the finite jet equality in(3) survives limits.

For each function g in that compact closure choose a radius r in(1/2,3/4) whose circle has no zero. Its minimum modulus on the circle is positive. In a neighborhood of g, each h has boundary modulus at least m_g>0 and, by Rouche's theorem, the same finite number n_g of zeros inside that circle, counted with multiplicity. Divide h by the monic product of those zeros. The quotient is holomorphic and zero-free on the closed disk. On its boundary its modulus is at least m_g/(2r)^n_g; the minimum-modulus principle gives the same lower bound at0. Therefore

    |h(0)| >= [m_g/(2r)^n_g] product_(ell=1..n_g)|z_ell|.

Take a finite cover of the compact family by these neighborhoods. It supplies constants c>0 and integer K>=0 such that every g_z has at most K zeros in |w|<=1/2 and

    |g_z(0)| >= c min(1,dist(z,Z_f))^K,                (4)

where Z_f is the global zero set and dist(z,empty)=infinity. The distance to any enclosed zero is at least the global distance; n_g<=K and the minimum in(4) is at most1. The case n_g=0 uses the empty product1. At an actual zero the lower bound is zero; no positive lower value there is asserted.

Combining(2) and(4) gives

    |f(z)| >= c M(0) exp(-(N+1)|z|)
                         min(1,dist(z,Z_f))^K.          (5)

This is the needed quantitative zero-neighborhood statement, not just a bound on zero multiplicity. A disk of radius R can be covered by O((1+R)^2) disks of radius1/2, so the same argument gives at most C0(1+R)^2 zeros there, counted with multiplicity. The quadratic count is sufficient; no sharp zero-density theorem is needed.

## 3. Almost every clock avoids exponentially small zero neighborhoods

Fix a compact frequency interval 0<a<b. For j>=1 define

    E_j={omega in[a,b]: dist(i j omega,Z_f)<exp(-j)}.

Only zeros in |z|<=jb+1 can contribute. Each zero excludes an interval of real omega of length at most 2exp(-j)/j: this follows by projecting the small disk onto the imaginary axis and dividing by j. The preceding zero count gives

    measure(E_j) <= C1 j exp(-j),                      (6)

after enlarging C1 for small j. The sum is finite. Borel-Cantelli therefore says that almost every omega belongs to only finitely many E_j. Use the same argument for -i j omega; the union of these two null exceptional sets remains null. Alternatively the native real-coefficient conjugation symmetry supplies the negative harmonics.

Remove also every exact harmonic hit f(i j omega)=0. For each nonzero j its frequency set is discrete, because f is not identically zero. Their countable union is null. For every remaining omega, inequality(5) and dist>=exp(-|j|) give, for sufficiently large |j|,

    |f(i j omega)| >= c M(0)
                 exp(-[(N+1)b+K]|j|).

The finitely many initial values are nonzero; take their positive minimum after multiplying by this exponential weight. Thus for that single omega there are c_omega,B>0 with

    |det Q(i j omega)| >= c_omega exp(-B|j|)
                         for all nonzero integers j.   (7)

No statement covers every omega. For example a bounded-index sine can vanish at all harmonics of a particular clock. Nor is a numerical admissible omega or a computed threshold supplied here.

## 4. The native inverse and lift retain their normalizations

B482 gives ||Q(lambda)||<=C(1+|lambda|)^p exp(A|lambda|) on the fixed common chart. Each entry of adj Q is a sum of ninefold products, so it satisfies a bound of the same exponential-polynomial type. Equations(7) and Q^-1=adj Q/det Q imply(1), absorbing polynomial powers into a slightly larger exponential. This is a matrix norm bound, not merely nonvanishing of its determinant.

The literal original output is

    Qraw(lambda)=v_R Q(lambda), v_R=Vol(V_R)>0,
    Qraw^-1=v_R^-1 Q^-1.                               (8)

No normalization is silently changed. B486's exact boundary lift B_lambda satisfies

    DG_h,R(0) B_lambda c=exp(lambda t) Qraw(lambda)c.

Its finite pencil J_h(lambda) is invertible outside a finite set. Excluding clocks for which a nonzero harmonic hits that set removes another countable null set. J_h^-1 then has at most polynomial growth along the remaining harmonics. The B norm of B_(ijomega) also includes exp(|j|omega T), where T bounds the imaginary part of the clock on the fixed initial complex chart, and a fixed orbit-transport constant. There is **no old extra factor h** in this bank.

Consequently, with constants C,p>0 and beta>=0 depending on the fixed choices,

    ||B_(ijomega) Qraw(ijomega)^-1||_(C10 -> B)
                 <= C(1+|j|)^p exp((beta+omega T)|j|).  (9)

This preserves the original regulator and the common neighborhood; none is shrunk separately for each harmonic.

## 5. Compatibility with the earlier simultaneous construction

A full-measure frequency set need not intersect an arbitrary dense residual set. Residual density alone is therefore **not** the justification for combining(7) with B457.

Use the existing connected real-analytic parameter wedge (h,omega,R) in B456/B457, narrowed to the common B482/B486/B488 chart. All earlier rank and nonvanishing requirements there are complements of countably many **nontrivial real-analytic zero loci**: the harmonic determinant conditions and the eleven-field independence minor. Each such zero locus has Lebesgue measure zero, so their union is null. Their nontriviality on the connected wedge is already owned; restriction to a nonempty open parameter box does not turn a nontrivial analytic function into the zero function.

For the new determinant, choose a fixed lambda_* at a point where B482 proves it nonzero, and a connected open (h,R) neighborhood inside the common admissible class. The real-analytic function |det Q(lambda_*,h,R)|² is not identically zero. Outside its null zero locus, f_(h,R) is nonzero as an entire function. B490 applies on these slices, and sections2–4 give the desired good-clock set of full one-dimensional measure on each slice. Fubini therefore gives a full-measure set of good triples in a bounded parameter box. This set is measurable: existence of constants in(7) is the set union_(m,n>=1) intersection_(j!=0){|det Q(i j omega,h,R)|>=m^-1 exp(-n|j|)}, a countable union of countable intersections of continuous inequalities. Lift-pole exclusion is likewise measurable and null on each slice.

Intersect with the earlier analytic nonvanishing conditions. The intersection still has full measure in that box and is nonempty. Thus one may fix a single triple satisfying both the new quantitative inverse and the older simultaneous construction requirements. This is an existence choice within the already-authorized conditional local class, not tuning a physical datum or changing the functional.

For a previously fixed arbitrary h,R outside this joint argument, sections2–4 still apply whenever their stated slice premises hold, but no blanket claim imports all earlier conditions onto that slice without checking them.

## 6. A stationary right inverse with an explicit analytic-width margin

For a zero-mean Fourier coefficient sequence r=(r_j)_(j!=0) in C10 define

    ||r||_sigma=sum_(j!=0) exp(sigma |j|)||r_j||.

Choose sigma>beta+omega T and write epsilon=sigma-beta-omega T>0. Then(9) makes

    R_stat r = sum_(j!=0) B_(ijomega) Qraw(ijomega)^-1 r_j (10)

absolutely convergent in B, with

    ||R_stat r||_B <= C sup_(n>=1)(1+n)^p exp(-epsilon n)
                         ||r||_sigma.

The supremum is finite. The bounded derivative DG_h,R(0) commutes with this convergent sum. The output clock chart is nested in the input clock chart by B457/B486. The output Fourier series therefore converges there, and hence

    DG_h,R(0) R_stat r = sum_(j!=0) exp(i j omega t) r_j. (11)

Reality is preserved by r_-j=conjugate(r_j), since the owned coefficients and lift commute with conjugation. This is an actual stationary linear right inverse on the stated coefficient space. It is not a right inverse on every analytic germ or on arbitrary output data of the original output Banach space. In particular, nonlinear residuals are not yet proved to have the extra width sigma required by(10).

No zero-mode inverse is constructed. B452/B457's restricted zero-character metric cancellation remains its own premise within that constant-eta, fixed-regulator construction. The current estimate neither broadens it nor identifies it with invertibility at lambda=0.

## 7. Why nonlinear convergence remains open

The main new fact is an **exponential**, rather than unquantified, stationary inverse cost. Repeated corrections can still accumulate that cost. As a supplied scalar countercontrol, a recurrence a_1=1 and a_n=exp(c n) a_(n-1), c>0, has

    a_n=exp(c[n(n+1)/2-1]),

so an exponential per-order multiplier does not imply an exponentially bounded coefficient sequence. This is not the native recurrence and does not prove divergence. It shows why (1) alone does not close B457's convergence condition.

Remaining native obligations: a compatible nonstationary inverse or a nonlinear analytic-loss scheme that actually closes, control of the correction sequence on one common domain, and then the full coupled preservation and exterior requirements. Neither ordinary same-space inverse-function reasoning nor a fictitious superexponential submultiplicative Fourier weight is used.

## 8. Verification and accounting

[Probe](../../tests/program-focus/d2_harmonic_inverse_probe.py) and [certificate](../../lab/process/d2-harmonic-inverse-certificates.json) supply exact controls for the finite analytic identities, zero-distance sampling estimates, summability, matrix/volume normalization, lift poles, coefficient-width margin and misleading countercontrols. Compactness, Rouche, Borel-Cantelli, Fubini and the native bridges are the written proofs above, not claims that finite samples prove asymptotic bounds. The37 controls and replay pass; [independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-harmonic-inverse-review.md) accepts the scoped proof. Initial symbolic structural-equality checks were repaired by simplifying zero differences; no scientific criterion changed. Two probe labels were narrowed to describe only their finite algebraic checks. Outcome ESTABLISHED, Brier .1688.

Counter492->493, LB324->325; Joint17/Merge18 unchanged. Eight full U01 obligations remain open, zero full additions/closures; U03 deferred,E1 unspent/not ready. B493 should address native nonlinear/nonstationary control using this stationary estimate. No scientific matrix cell or intersection moves.
