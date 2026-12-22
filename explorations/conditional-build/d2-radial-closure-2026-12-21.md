---
title: Finite bounded frequency realization of the native radial response
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 1cf439adfca714b7fde5537c09eabda47c19dff3
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Close B485 finite bounded-coefficient realization for the actual radial response.
actual_delta: ESTABLISHED finite bounded realization and component bounded index; harmonic inverse remains UNDETERMINED.
class_covered: B482/B485 W196 zero-matter stationary linear D2 response at fixed sufficiently small nonzero h and original B488 ordinary coordinate ball inside the analytic chart.
premises:
- explorations/conditional-build/d2-radial-period-2026-12-21.md
- explorations/conditional-build/d2-radial-edge-2026-12-21.md
- explorations/conditional-build/d2-frequency-connection-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same reconstructed-action stationary linear response; no sampled inverse or nonlinear convergence yet.
kill_condition: Bounded index does not itself establish a lower bound at harmonic samples.
---

# The native radial response has a finite bounded frequency realization

**ESTABLISHED:** for the fixed class below, the original integrated response entries and determinant are components of finite entire-vector systems whose coefficient matrices are rational in frequency and bounded at infinity. In particular they have bounded index. This closes the specific finite-realization prerequisite left UNDETERMINED in B485; it does not prove a sampled inverse or nonlinear convergence.

The new input is the **native algebraic-period structure**, together with the half-integer edges established in B488. Generic holonomicity was insufficient, as B485's Gaussian countercontrol demonstrated. No density, regulator, boundary law or output is replaced. The construction is an existence proof with exact algebraic controls, not a numerical assembly of the full period system or its dimension.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control. No SOURCE, grade, scientific matrix cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: bounded rational frequency realization and component bounded index
carrier: B482 Hom_SO3(W196,E_real) response, complexified frequency LAYER=ambient CHIRALITY=N/A
pairing: original integrated weak metric output ON=original-fixed-coordinate-ball
real_structure: native real labels and coefficients; auxiliary complex analytic continuation only
grading: normal kernel/image and flag; no particle grading
action_owner: repository-construction -- same zero-matter D2 Sw
target: original response Q_ODE and determinant MAP-TYPE=intertwiner
```

program_target: LB-CLASS; tier: T2; expected_delta: bounded native realization; actual_delta: ESTABLISHED finite closure and component bounded index, no inverse claim.

## 1. Registration, scope and reuse

[Preregistration](../../lab/process/d2-radial-closure-preregistration-2026-12-21.json), published at `3b19009f2`, fixes E/R/U=.60/.05/.35, one readiness-informed attempt and at most50 grouped controls. The hand closure identities, primary theorem check and read-only candidate review preceded registration; exact controls followed publication. B490 is ordinary B at counter490/LB323; LC491 follows.

B485 owns the original ten-dimensional integral's radial reduction. B488 supplies its two edges and their monodromy. B484 supplies the full rational frequency precursor, retaining lower terms and mixing. B482 supplies entirety and non-identical vanishing of the selected response determinant for its sufficiently small fixed h and R. B486 supplies the lift into B457's nonlinear boundary parameterization. B489's nonzero leading frequency clusters are compatible but are **not needed** for the present closure; no inverse of K0 is used.

Fix one h and R in that class; all constants and dimensions below may depend on them. No uniformity as h approaches0, no h=1/12 result and no exchange of limits is claimed. The result concerns the stationary linear response, not the derivative at an arbitrary nonstationary solution.

## 2. The actual weights belong to a regular-singular period module

Reuse B485's finite list of weights

    w_A(s)=integral_(V_s) 2s^-3 A(y(s,xi)) dxi,
    a=s_-=(1+R)^-1/2, b=s_+=(1-R)^-1/2.

Here A is algebraic in the native chart, including the original density and all weak-output coefficient factors; V_s is the exact semialgebraic slice of the original ball. Fixed-h coefficients are constants, not necessarily algebraic numbers. This causes no issue over C.

To type these as periods, pass to a finite algebraic cover on which the finitely many algebraic factors are rational. Write P for the polar divisor and B for the lifted ball-boundary divisor, and use the relative pair (X\P,B\P). The chain lies in X\P and its boundary in B\P, not on the removed polar divisor. The native algebraic factors and their chosen cover branch are analytic and unramified on a neighborhood of the compact real chain. Compactification and resolution can therefore be chosen to leave that neighborhood unchanged. After deleting finitely many complex parameter values, the pair and its boundary strata form smooth algebraic families. The chain is a locally constant relative homology class, paired with a relative de Rham class (the top-degree form, with its boundary restriction handled by the relative complex).

This is a **relative, potentially nonproper** period, not an appeal solely to a proper-smooth theorem. The relative complex is computed by a mapping cone; after resolving the boundary, its finite stratum complex yields extensions and subquotients of Gauss-Manin systems of smooth algebraic strata and complements. Regularity of those systems and closure under extensions/subquotients give a regular-singular differential module for the finitely many weights and their derivatives. Shrinking the parameter base only adds a finite singular set; regularity also applies at infinity.

Primary reference: Deligne, [Equations differentielles a points singuliers reguliers](https://publications.ias.edu/sites/default/files/Number9.pdf), LNM163(1970), II7.9, printed pp118–120, with II4 closure properties. The relative-pair reduction above is the application to the native domain; it must not be replaced by the assertion that every holonomic weight is regular.

A rational gauge, allowing finitely many apparent singularities, then presents this module as

    v'(s)=sum_j R_j/(s-a_j) v(s).                         (1)

The original weights are rational rows of v. One may use a derivative-generated realization of the original weights before making this rational gauge. Reference for allowing apparent poles in a global Fuchsian presentation: Binyamini–Novikov–Yakovenko, [Quasialgebraic Functions](https://www.wisdom.weizmann.ac.il/~dnovikov/Papers/QAlgFun.pdf), Banach Center Publications94(2011), section2.1. No claim preserves the original polar set or bounds the dimension effectively.

## 3. A closed contour recovers the original interval, including its edges

B488 proves, for each original weight near either endpoint,

    w(s)=delta^(9/2) g(delta),    g analytic.

Thus local continuation around either edge multiplies the chosen germ by -1. This also holds for derivatives, rational linear combinations and the chosen solution vector v in(1). It is a property of this vector, not scalar monodromy of every solution of(1). Zero weights cause no difficulty.

Take a basepoint c in(a,b), a positive loop A around a and a positive loop B around b, with thin connecting paths and no other singularities enclosed. The kernel used below is single-valued in this neighborhood; s=0 remains outside. The commutator contour

    C=A B A^-1 B^-1

returns the chosen branch to itself. For an original integrable weight times an analytic kernel, write L=integral_a^c and R=integral_c^b. Shrinking the endpoint circles gives contributions -2L,-2R,-2L,-2R, respectively, hence

    integral_a^b w(s)H(lambda,s) ds
          = -1/4 integral_C w(s)H(lambda,s) ds.          (2)

The small circles vanish because the original weight has order at least9/2. Reversing the commutator changes the sign convention. Apparent poles may be avoided by small detours; the recovered original integrand is regular there, so they do not alter(2).

Crucially, **only the recovered original integrand is shrunk**. Auxiliary rational moments can have nonintegrable endpoint orders. Keep their common contour fixed, avoiding every finite pole and0. On its lifted branch all auxiliary functions return to their initial value, so integration by parts has no missing endpoint term. Equation(2), rather than deletion of boundary terms, authenticates equivalence to the original output.

## 4. Normalize the moving endpoint before forming the auxiliary state

Set

    R(lambda)=K0+K1/lambda+K2/lambda²,
    H(lambda,s)=Psi(lambda s) Psi(lambda)^-1
              =S_(lambda s)^-1 U(lambda;s²,1) S_lambda. (3)

All original terms can be grouped as contractions of this normalized propagator with rational s factors and finitely many Laurent powers of lambda. This follows from their original linear dependence on U and its derivatives. It does **not** treat arbitrary uncontracted entries of Psi and Psi^-1 as separately entire.

On a fixed s contour away from0, the original U solves an ODE with polynomial lambda dependence and prescribed initial value at s=1. Its solution on each contour path is entire in lambda. The S factors in(3) introduce only a finite pole at lambda=0; H is single-valued in lambda. This also holds uniformly along the compact contour. The endpoint loops do not encircle0 and the kernel has no other s singularity there.

Let W=v tensor H. Residues R_j act on the period factor; K_i act on the left kernel factor. These actions commute. Right multiplication by R(lambda) acts on the kernel's right index. Then

    W_s=[lambda K0+K1/s+K2/(lambda s²)
                    +sum_j R_j/(s-a_j)]W,
    W_lambda=[s K0+K1/lambda+K2/(lambda²s)]W-W R(lambda). (4)

The last right-action term is indispensable: the initial frequency endpoint moves. It is retained throughout.

## 5. Finite rational-moment closure without dividing by K0

For rational r(s) with poles away from C, let I_r=integral_C r W ds. Combining the two equations(4) and integrating (s r W)_s around the lifted closed contour gives

    lambda I_r' = -I_(r+s r')
                  -sum_j R_j I_(s r/(s-a_j))
                  -lambda I_r R(lambda).               (5)

Use(5) for polynomial moments r=s^n, n>=0, and zero-pole moments r=s^-k, k>=1. Polynomial division gives

    s^(n+1)/(s-a) = polynomial of degree n
                     + constant/(s-a).

For negative powers, partial fractions of s^(1-k)/(s-a) use zero-pole orders at most k and a simple pole at a. For a=0 the expression is r itself. Also r+s r'=(n+1)r or(1-k)r, respectively. Thus these rows introduce no higher polynomial degree or zero-pole order. Their frequency coefficients are constant/lambda plus the retained bounded right system.

For a nonzero finite pole a and k>=1, instead use direct frequency differentiation:

    I_((s-a)^-k)' = K0[I_((s-a)^-(k-1))+a I_((s-a)^-k)]
                  +(K1/lambda) I_((s-a)^-k)
                  +(K2/lambda²) I_(1/[s(s-a)^k])
                  -I_((s-a)^-k) R(lambda).             (6)

For k=1, the first term includes I_1. Partial fractions in the third term introduce only a simple zero pole and orders at a at most k. Thus no pole order grows here either.

Choose a finite rational basis containing: polynomial powers from0 through the largest degree needed by the original rational recovery rows; zero poles through the largest required order (at least1); and poles at every nonzero Fuchsian or recovery-row pole, up to its required order (at least1). Equations(5)–(6) close on exactly such a finite space. After vectorizing matrix entries they give

    I'(lambda)=B(lambda)I(lambda),

where B is rational and bounded at infinity. No commutativity among K0,K1,K2 is assumed; no inverse of K0 or scalar spectral decomposition occurs. Finite auxiliary poles at lambda=0 are permitted. This is the missing finite closure, not a truncated infinite moment hierarchy.

## 6. Entire realization and the actual determinant

Each fixed-contour auxiliary moment has only a finite pole at lambda=0 and is holomorphic elsewhere. Multiply the whole vector by a sufficiently large nonnegative power lambda^N. The resulting vector is entire and satisfies a system with coefficient B+(N/lambda)I, still rational and bounded at infinity.

The native output also has finitely many Laurent powers. Include finitely many shifted copies of the moment vector, with a common large power chosen so every copy is entire. Their systems differ only by an integer/lambda term. Constant linear contractions then represent lambda^M Q for M>=0 in a finite entire-vector realization. Tensor powers and direct sums give an entire vector Z with bounded rational system and a constant row c such that

    cZ=lambda^M f,       f=det Q,    M>=0.                (7)

This does not append an unbounded lambda^m coefficient to the differential system. Shifts are separate states; tensor-product systems use sums of bounded rational generators. B482 already proves f itself is entire and nonzero as a function in the selected class; the present proof does not prove it is nonzero at every frequency.

To include the unscaled determinant directly, append f using

    f'=lambda^-M (cB-(M/lambda)c) Z.                    (8)

Its coefficients remain rational and bounded at infinity. The augmented vector (Z,f) is entire and solves a homogeneous system of the required type. The same argument includes each entire unscaled response entry.

Shah–Wiener, [Distributional and Entire Solutions of Ordinary Differential and Functional Differential Equations](https://www.maths.tcd.ie/EMIS/journals/HOA/IJMMS/Volume6_2/386850.pdf), IJMMS6(1983), pp251–252, Theorem2.17, supplies **componentwise bounded index** for entire solutions of such systems. The conclusion is stronger than bounded index of a vector norm alone. Thus the actual determinant has an integer N_f such that, at every z and for every j>=0,

    |f^(j)(z)|/j! <= max_(0<=k<=N_f) |f^(k)(z)|/k!.

The index and constants have not been numerically evaluated. This theorem's hypotheses are supplied by sections2–6, not by generic exponential type or holonomicity.

## 7. Controls, limits and next decisive test

The [exact probe](../../tests/program-focus/d2_radial_closure_probe.py) checks rational moment closure, noncommuting left/right systems, the commutator normalization, finite pole clearing, tensor-product realization and planted omissions. It does not formalize Deligne's theorem or compute the native period matrices. The written relative-period bridge and its independent review are essential evidence, separate from the finite algebra checks.

B485's Gaussian countercontrol remains valid: exp(-s²) is irregular at infinity, so it does not meet section2's premise. The present proof uses both the global regular-period class and the actual edge monodromy; neither generic analytic edges nor generic holonomicity suffice.

**Still UNDETERMINED:** a quantitative lower bound for det Q at imaginary harmonic samples; a sampled inverse norm; a nonstationary inverse; and nonlinear convergence of the full coupled solution. The next native test is to derive and authenticate a zero-neighborhood estimate from bounded index, then select one admissible frequency whose harmonic samples avoid those neighborhoods quantitatively. Stationary linear control must subsequently be carried through B486 and the nonlinear analytic-loss argument. No ordinary inverse-function theorem is invoked across an uncontrolled loss.

Eight full U01 obligations remain open, zero full additions/closures. U03 stays deferred; E1 remains unspent/not ready. This closes a named analytic prerequisite within L1/L2 without relabeling it as completion of either obligation. LC491 retains precedence.

## 8. Acceptance and accounting

The37 exact grouped controls and replay passed. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-radial-closure-review.md) accepts the written theorem and controls. The reviewer required distinguishing the removed polar divisor from the retained relative boundary; section2 now does so explicitly. Initial probe issues were an accidentally commuting countercontrol fixture and structural-versus-expanded Sympy equality; both were repaired without changing the scientific criterion. Outcome ESTABLISHED, Brier .285. Counter490->491, LB323->324; Joint17/Merge17 unchanged. No matrix cell/intersection moved.
