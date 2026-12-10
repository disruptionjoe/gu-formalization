---
title: Analytic inverse-mass preparation is unique locally but encounters native resonant poles
status: exploration
doc_type: structural-result
created: '2026-12-10'
program_target: LB-CLASS descriptor-to-state requirements
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Distinguish analytic history selection from formal inverse-kappa expansions and test transfer to the owned John inputs.
actual_delta: ESTABLISHED analytic uniqueness and finite-frequency existence with a controlled remainder; fixed native cubic forcing has a nonzero pole at h=1/12. Strict physical-coordinate analyticity excludes homothetically scaled oscillatory John modes as well as growing modes. Nonlinear physical selection remains UNDETERMINED.
class_covered: Fixed finite constant printed coefficient descriptor, C1 fixed-time histories analytic at h=1/kappa=0, fixed finite real time-Fourier forcing; native K95 frozen reference and fixed signed p/m cubic source controls. No varying nonlinear-background theorem.
premises:
- lab/process/analytic-preparation-preregistration.json
- explorations/conditional-build/consistent-trace-2026-12-09.md
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
- explorations/conditional-build/mean-residual-2026-12-09.md
source_bridge:
  status: conditional
  reason: The printed coefficient family and analyticity condition do not supply a SOURCE physical-state/current or coupled branch and domain.
kill_condition: A failing exact resolvent/projector identity invalidates the corresponding fixed-forcing statement; no all-preparation or SOURCE exclusion.
---

# Analyticity selects a germ, not automatically the held interacting branch

program_target: LB-CLASS

tier: T2

expected_delta: test actual analytic preparation rather than repeat formal-series matching.

actual_delta: a unique small-h history exists for finite-frequency forcing, but its native fixed-cubic control is singular at the held mass; oscillatory branch preservation is also a separate obligation.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). The radiation-reaction analogy is literature only; no preparation rule is adopted. LC319 was completed first; this is regular320. Basis for criteria `bc04ab497`, published preregistration `c87414569`; LC result `7bab0bd17` changes no analytic criterion. E/R/U=.65/.10/.25 concerns the diagnostic statement in the preregistration, not a probability that GU has a physical slow manifold.

```gu-typed-objects
result: fixed-domain analytic preparation and native resonant continuation control
carrier: finite complex coefficient E, native printed E229376 at fixed spatial Fourier labels LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: auxiliary finite-dimensional induced operator norm only, no energy or positive physical state ON=coefficient_histories
real_structure: opposite Fourier labels paired by coefficient conjugation; complex holomorphic parameter germ with real-positive h restriction
grading: h powers, Fourier labels and algebraic/free descriptor coordinates; not particle grading
action_owner: source-print -- frozen low-Phi printed coefficient equation, not own-wedge Euler equation or completed E1920 fermion equation
target: solution germ h to C1([0,T0],E), fixed physical coordinates MAP-TYPE=homomorphism
```

## 1. Three parameters and a fixed meaning of analytic

Let h=1/kappa, epsilon be the interaction/amplitude parameter, and T0>0 a fixed observation interval. The declared condition is a convergent power series in h at0 with values in C1([0,T0],E). Equivalently use its complex holomorphic extension on a disk. The C1 norm is sup|u|+sup|uprime| in any fixed finite-dimensional auxiliary norm. Physical time, spatial labels, reference and norm do not change with h.

For the fixed linear problem, write

    u+h(T uprime+S u)=-h f.                              (1)

T,S are constant; T need not be invertible. The [owned free mean vector](consistent-trace-2026-12-09.md) satisfies TE=-2E. Thus

    c exp(kappa t/2)E = c exp(t/(2h))E                    (2)

solves (1) with S=f=0. At kappa12 its rate is6. It is singular as h→0, although epsilon c exp(6t)E is analytic in epsilon. Finite growth at weak amplitude is not finite growth at small inverse mass. The completed fermion rate near0.735 belongs to another operator: this calculation does not assign it a kappa dependence.

## 2. Uniqueness of an analytic history, if it exists

Suppose two C1-valued analytic germs solve (1) with the same forcing. Their difference v satisfies v+h(Tvprime+Sv)=0. Comparing coefficients in C0 gives

    v0=0,   vn=-(T v(n-1)prime+S v(n-1)).

By induction every coefficient is zero, so convergence implies the two germs agree. This argument does not require an invertible T, a diagonalization, a chosen initial trace or a positive pairing. It excludes every nonzero homogeneous analytic history, not just growing ones.

The same uniqueness implication holds for the fixed semilinear equation u+h(Du+Q(u,u)+s)=0 on a common Banach history class where D and the bilinear Q map continuously to the equation space: coefficient zero forces u0=0, and each next coefficient depends only on earlier ones. This is **uniqueness conditional on analytic existence**, not an infinite-dimensional implicit-function theorem. The repo already owns the formal recursion; no new credit is claimed for it.

Analyticity is stronger than smooth asymptotics. For h>0 the control

    v_h(t)=exp((t-2T0)/(2h))E,  0<=t<=T0,

is a nonzero growing solution whose C1 norm and every h derivative vanish faster than every power as h→0. Extending it by zero for h<=0 is a smooth C1-valued germ, flat at0, but not analytic. Thus even all orders of a formal series fail to determine a smooth prepared history. The bound comes from t-2T0<=-T0: any polynomial in 1/h is dominated by exp(-T0/(2h)). This control chooses no physical preparation.

## 3. Actual analytic existence and a remainder on a declared forcing class

Take fixed f(t)=sum_j exp(i omega_j t) f_j with finitely many real omega_j and fixed vectors f_j. Put B_j=S+i omega_j T. Then

    u_h(t)=-h sum_j exp(i omega_j t)(I+h B_j)^-1 f_j.      (3)

For b=max_j ||B_j|| and |h|b<1, this is a genuine C1-valued analytic solution, hence the unique germ by §2. The initial trace is determined by (3), including the forced algebraic coordinates of the descriptor. No separate freely growing homogeneous term is compatible with this analytic condition.

Truncate each inverse after powers0,...,N-1. The Neumann-series identity gives the explicit C1 bound

    ||u_h-u_h^[N]||_C1 <=
      |h| (|h|b)^N/(1-|h|b) sum_j (1+|omega_j|)||f_j||.   (4)

This is an auxiliary norm bound, not an energy estimate. The sufficient disk need not be maximal; poles of the resolvent control continuation beyond it. It is a forced response family, not a proof of a nonlinear invariant slow manifold. For forcing analytic in h, the uniqueness argument still applies; existence additionally needs a uniform convergent forcing/domain bound.

The older countercontrol u+h(uprime-f)=0, f(t)=1/(1-t), on 0<=t<=T0<1 has coefficients of magnitude (n-1)! at t=0. It therefore has no analytic C1-valued solution germ at h=0 despite having ordinary local solutions for each fixed nonzero h. Smooth or even analytic forcing in t does not suffice. See [owned formal-series control](printed-equation-jets-and-symbol-2026-11-27.md) §2. Finite-frequency support is a real restriction in §3, not a universal PDE theorem.

## 4. Native fixed-cubic forcing: a nonzero pole at the held value

Now freeze the original signed p/m Fourier labels and the leading cubic source R3,k from [mean residual](mean-residual-2026-12-09.md)/[error trace](error-trace-2026-12-09.md). Their frequency coordinates are

    p=(27/2,21/2,6),   m=(-9,-3,-6)   in slots(0,4,5),
    q(p)=q(m)=-36.

This is a declared **fixed-forcing control as h varies**. We do not claim that these fixed profiles continue solving the nonlinear system at every kappa.

Let B_k=P(i k), so (3)'s harmonic coefficient is -h(I+hB_k)^-1 R3,k. The owned annihilating polynomial

    m_k(x)=x² product_a(x²+4a q(k))

has a simple root at x=-12. Let p_k(x)=m_k(x)/(x+12) and

    Pi_res=p_k(B_k)/p_k(-12).

It is the exact projector onto that eigenspace; the zero block multiplicity is retained. Therefore the potentially singular part is

    -h/(1-12h) Pi_res R3,k,
    Res_(h=1/12) u_h = (1/144) Pi_res R3,k.               (5)

The new exact calculation finds nonzero projected forcing for all four signed labels. Examples (form mask, Clifford mask):

| Input | Nonzero coefficient of Pi_res R3,k |
|---|---|
| p | (2,4): -2449864372/13857 |
| m | (1,2): -1234162512/4619 |
| -p,-m | coefficient conjugates |

All native eigenprojector and idempotence checks pass; the certificate gives full vectors and residues. Hence this unique analytic germ has a nonremovable pole at h=1/12 for the fixed cubic forcing. It cannot reach the held kappa12 solution as a finite C1 history by regular continuation in h.

This is **not** nonexistence of a forced history at kappa12. Resonant forcing can instead produce secular-in-time terms, and ordinary descriptor solutions depend on free data. Combining a particular solution with an h-dependent homogeneous term may cancel the pole at h=1/12, but cannot preserve the analytic germ at0: §2 leaves no nonzero analytic homogeneous correction. The exact scalar control u+i h uprime=-h exp(12it) illustrates the distinction: its solution u=i t exp(12it) exists at h=1/12. A family canceling the pole is -h[exp(12it)-exp(it/h)]/(1-12h), whose added homogeneous term is nonanalytic at0. Nor is this a no-go for a jointly varied frequency/background or a nonlinear resummation; those change the fixed-forcing class and need their own common-domain proof.

## 5. Does the same condition retain the owned oscillatory John branch?

The original free inputs u_p,u_m obey (12I+P(i k))u_k=0. Holding their coefficient vectors fixed and scaling k_h=k/(12h) gives the exact homogeneous linear family

    u_k exp(i k.x/(12h)),  (kappa I+P(i k_h))u_k=0.       (6)

At fixed physical coordinates this nonzero family is not analytic at h=0. Its temporal frequencies are nonzero, and its C1 norm grows like1/h with fixed nonzero amplitude. Even multiplication by a fixed positive power of h does not restore analyticity: evaluate at spatial origin and any fixed t>0, where each nonzero temporal phase has an essential singularity at h=0. The spatial frequency in(6) varies with h, so the fixed-S theorem in §2 is not used to prove this exclusion. This is a free on-shell input comparison, not the nonlinear John solution family.

Thus strict fixed-coordinate analyticity is not a selective filter that automatically keeps these oscillations while deleting growth. It removes both. In fast coordinates x=h xi the same homogeneous printed equation becomes independent of h: (I+P(partial_xi))u=0. Both the John oscillations and exp(xi0/2)E are then h-independent and hence analytic. This analyticity uses a fixed xi-domain. A fixed physical-time horizon maps to an h-dependent expanding xi-domain, so no uniform fixed-physical-time stability follows. This h-dependent identification changes the selection condition; it does not resolve stability or count as a physical clock choice.

An envelope-analytic condition with oscillatory phases factored out is a distinct candidate, not tested or adopted here. It would need to exclude the growing transverse homogeneous data while preserving the actual interactions and derive a common domain/remainder. The fixed-forcing pole shows why phase and resonance handling matter.

## 6. Literature, outcomes and next discriminator

**LITERATURE:** Herbert Spohn, *The critical manifold of the Lorentz–Dirac equation*, Europhysics Letters (2000), DOI10.1209/epl/i2000-00268-x, [arXiv:physics/9911027](https://arxiv.org/abs/physics/9911027). The asymptotic no-runaway condition and perturbative critical-manifold construction are the comparator. This is not a universal theorem that analyticity alone selects physical solutions in GU. No novelty claim for the analytic uniqueness or finite-resolvent argument.

| Question | Outcome |
|---|---|
| At most one fixed-domain analytic germ for the same equation/forcing | ESTABLISHED |
| Actual analytic solution and remainder for finite fixed Fourier forcing | ESTABLISHED |
| Native fixed cubic response regularly reaches h=1/12 | RULED OUT for this fixed-forcing response by (5) |
| Strict fixed-coordinate analyticity retains homothetically scaled free John inputs | RULED OUT for family(6) |
| Analytic nonlinear invariant branch preserving native interactions and physical current | UNDETERMINED |
| Transfer of this parameter law to the completed fermion growth | UNDETERMINED; no common kappa-dependent operator supplied here |

These are scoped diagnostics, not a ledger, SOURCE or whole-candidate kill. Analyticity can determine preparation in a declared class; it does not establish existence at the held parameter or compatibility with the intended branch. Requirements(i)–(iii) remain separate and open.

The single most informative next native test remains the mean-return affine functional on the **free consistent traces**, retaining the derived compulsory cubic part. It can tell whether cancellation is automatic, impossible in a stated class, or an explicit preparation constraint. If an envelope-analytic candidate is later declared, it must be tested against that functional and the resonant amplitude equations, not inferred from a formal h series. No revised rule is adopted in this run.

Plain English: the slow-branch idea has genuine mathematical force once analyticity and the parameter limit are specified. For a simple forcing class it fixes an actual solution, but the native cubic control hits a resonance before providing a regular answer at the held value. The same strict rule also discards the fast oscillatory inputs we intended to retain. The open question is an interacting preparation with a common domain, not another count of formal series coefficients.

## Verification and accounting

41 exact assertions pass on generation and replay; [internal T2 review](../../lab/process/hostile-reviews/analytic-preparation-2026-12-10.md) accepts at scope. Forecast ESTABLISHED, Brier 0.195, registered attempt1. Regular320->321; LB195->196; all bets unchanged. No ledger, pillar, SOURCE, priority or choice change. No physical rule is adopted.

Process validation: focus, conditional-evidence, kill-target, frontmatter, routing, current links, public-path hygiene and whitespace pass. The whole-repo typed-carrier scan retains four inherited failures in untouched files; none is introduced here. Previous forecasts/reuse records, other bets, all scientific matrix cells and packet caps were compared to the frozen basis and preserved.
