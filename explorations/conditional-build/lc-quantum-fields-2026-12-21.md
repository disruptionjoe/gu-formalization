---
title: Weak quantum field equations on the fixed smoothed Hamiltonian form domain
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: e99325d65a29a498921302506d8fa8f6ec351630
program_target: BET-JOINT-WITNESS
tier: T2
classification: CONVENTIONAL_COMPARATOR
expected_delta: Justify the fixed quantum field equations on a common invariant energy form domain.
actual_delta: ESTABLISHED smeared quantum equations on the full invariant form domain; local current/endpoint and native transfer UNDETERMINED.
class_covered: Fixed LC455 strict-cone scalar Fock/Gaussian model, normalized Haar T2, unchanged S and C Wick potential; real finite-Fourier smearings and all Hamiltonian form-domain states.
premises:
- explorations/conditional-build/lc-smoothed-witness-2026-12-21.md
- explorations/conditional-build/lc-smoothed-limit-2026-12-21.md
- explorations/conditional-build/lc-smoothed-flow-2026-12-21.md
source_bridge:
  status: conditional
  reason: Supplied scalar comparator, not a native K95 action/domain/current bridge.
kill_condition: No original-bet or native kill; no unbounded operator product or local-current claim.
---

# The quantum evolution implements the stated smeared field equation

**ESTABLISHED, SPECULATIVE comparator:** for the unchanged
smoothed Wick Hamiltonian, all energy form-domain states satisfy the smeared
quantum equations

    d_t <psi_t,q(f) chi_t> = <psi_t,p(f) chi_t>,
    d_t <psi_t,p(f) chi_t> = -<psi_t,q(Omega² f) chi_t>
                            -F_f(psi_t,chi_t),                 (1)

for every real finite-Fourier admitted f. The two initial vectors are arbitrary
and evolve independently by the same unitary group. Each displayed matrix
element is C1 in time. F_f is a bounded form on the energy form domain; it
is **not** asserted to send each state to a Hilbert-space vector.

**UNDETERMINED:** quantum local composite-current and endpoint operator
domains, original-bet completion, and native K95 transfer. These equations
are stronger than conservation of the supplied Fock norm, but do not complete
those remaining obligations.

> GU-COMPARATOR-ROUTING — scope before inference. This conventional scalar
> comparator binds only its supplied action and admission domain. It is not
> evidence for or against Weinstein's source-native mechanism without a typed
> bridge. Read [source-native routing](../../lab/methods/source-native-comparator-routing.md).

Classification: `CONVENTIONAL_COMPARATOR`. K95 held, K77 unused control.
Zero new action variants, physical choices, SOURCE, grade, scientific matrix
cell/intersection, ledger verdict, cap or priority changes. No lane-B absorption.

```gu-typed-objects
result: interacting quantum field equations as bounded energy-domain forms
carrier: full strict-cone scalar Fock/Gaussian space LAYER=toy CHIRALITY=N/A
pairing: inherited positive Fock inner product, conjugate-linear first slot ON=Hamiltonian-form-domain
real_structure: real finite-Fourier test fields and Gaussian real coordinates
grading: strict-cone admission, no occupation truncation or gauge count
action_owner: comparator -- unchanged LC455 nonlocal Wick interaction
target: full-form-domain Heisenberg matrix elements MAP-TYPE=evolution
```

program_target: BET-JOINT-WITNESS; tier: T2; expected_delta: field/domain bridge;
actual_delta: ESTABLISHED full-Q field equations; current/endpoint and native transfer open.

## 1. Selection and the exact unchanged model

LC475 is due. Joint and Merge both have9 runs remaining. Joint wins the
readiness tie because [LC467](lc-smoothed-flow-2026-12-21.md) explicitly leaves
this fixed quantum domain question open. Merge's closed large-amplitude test
is not repeated. Targeted reading of LC455/459/467 found Hamiltonian existence,
cutoff convergence and classical flow, but not(1) on the full quantum form
domain. No corpus-wide novelty claim.

[Preregistration](../../lab/process/lc-quantum-fields-preregistration-2026-12-21.json)
was published at `7ffc06924` before controls: E/R/U=.75/.01/.24, one attempt,
cap40 grouped controls. The domain may not silently be strengthened if the
full-domain proof fails.

Keep Lambda={(k,l): |k|>=1, |l|<|k|}, Omega_n=sqrt(k²-l²)>=1,
K=dGamma(Omega), S=(1-Delta)^(-1/2), phi=Sq and the same covariance0<C<=8.
In the owned Gaussian realization the multiplication potential is

    V=(1/4)integral [phi^4-6C phi²+3C²],
    W=V+b>=0, b=96,
    Q=D(K^(1/2)) intersect D(W^(1/2)),
    ||psi||_Q²=||K^(1/2)psi||²+||W^(1/2)psi||²+||psi||².

The associated self-adjoint H is unchanged. Its form h obeys
`||psi||_Q²=h[psi]+(b+1)||psi||²`. Hence U_t=exp(-itH) is an isometry on Q
and strongly continuous there, by spectral calculus. This is the quantum
form domain, **not** the classical phase space D(Omega) times L2.

The familiar Ehrenfest formula needs domain hypotheses. As a primary-source
comparison, Friesecke–Schmidt, [arXiv:1003.3372, Theorem1](https://arxiv.org/abs/1003.3372),
works on an invariant operator-domain intersection and explicitly does not
treat general form-domain extensions. We therefore prove the needed form
statement below rather than cite that theorem as a transfer.

## 2. Fields and the force are controlled on this same domain

Use the usual physical oscillator normalization,

    q(f)=[a(Omega^-1/2 f)+a†(Omega^-1/2 f)]/sqrt2,
    p(f)=-i[a(Omega^1/2 f)-a†(Omega^1/2 f)]/sqrt2.

The real-space pairing and complex-linear extensions use the inherited real
Fourier convention; [q(f),p(g)]=i<f,g> on finite oscillator vectors. For
finite-Fourier f the standard annihilation estimate, obtained directly by
summing occupation coefficients, is

    ||a(v)psi|| <= ||Omega^-1/2 v|| ||K^(1/2)psi||,
    ||a†(v)psi||²=||a(v)psi||²+||v||²||psi||².

Thus q(f), p(f) and q(Omega²f) are bounded Q-to-Hilbert maps. Their
self-adjoint realizations are the finite-mode position/momentum operators
with the identity on the other modes. In particular Q lies in their operator
domains. No claim q(f)Q subset Q or p(f)Q subset Q is needed.

For g=Sf define the random multiplication expression and its form

    F_f=integral (phi³-3C phi)g,
    F_f(psi,chi)=integral_Gaussian conjugate(psi) F_f chi.   (2)

The inherited smoothed field has a jointly measurable L4 spatial version
almost surely; its fourth moment is finite. The polynomial representation
of V follows from that version and the owned L2 Wick limit. Set
L=integral phi^4. Pointwise square completion and normalized Haar volume give

    V+(3/2)C²=(1/4)integral(phi²-3C)²,
    L <= 8W+18C².                                      (3)

The latter follows from `x^4 <=2(x²-3C)²+18C²` and b>=3C²/2.
For j=1,...,4, Holder bounds

    |integral phi^(4-j) g^j| <= L^((4-j)/4)||g||_4^j
                             <= (1+L)||g||_4^j.

The lower-degree Wick terms obey the same type of bound. Consequently every
coefficient in the translated potential is bounded in absolute value by
`c_f(1+W)`. Weighted Cauchy–Schwarz makes each a bounded Q×Q form, including
F_f. This is a form estimate, not a proof that F_f psi lies in Hilbert space.

## 3. Weyl groups preserve Q and are strongly continuous in its norm

Let W_q(s)=exp(is q(f)), W_p(s)=exp(is p(f)). Define
`h_s(psi,chi)=h(W_A(s)psi,W_A(s)chi)` for A=q(f) or p(f).
The exact conjugations use `W_q* p W_q=p+s f` and
`W_p* q W_p=q-s f`. Thus

    h_q,s-h = s p(f)+(s²/2)||f||² I,                    (4)

and, as forms,

    h_p,s-h = -s[q(Omega²f)+F_f]
       +(s²/2)[||Omega f||² I+3 integral(phi²-C)g²]
       -s³ integral phi g³+(s⁴/4)integral g⁴ I.         (5)

Here an operator such as p(f) denotes its matrix-element form. The Wick
covariance is held fixed. In particular, the linear coefficient includes
`-3C phi`, and the quadratic one includes `-C`; they are not dropped.

These identities do not assume an operator core for H. For the free K form,
finite oscillator vectors are a form core by its explicit occupation-spectrum
description. Finite-mode displacement gives(4) and the free part of(5)
there and extends to D(K^(1/2)) by the free field bounds and closedness,
using both signs of s. For the potential, finite-mode position multiplication
and Gaussian unitary translation give the identities as measurable
multiplication formulas. The Gaussian translation factor belongs to the
unitary representation; it is not an additional potential. The pointwise
bounds from(3) give both directions of the potential-domain preservation.
Thus the full identities hold on Q, and W_A(s)Q=Q.

All coefficients in(4)-(5) are bounded Q forms. Uniformly for |s|<=s0,
`||W_A(s)||_(Q->Q)` is bounded, and h_s is a polynomial in s with values in
bounded Q forms. Its derivative at zero is

    c_q(psi,chi)=<psi,p(f)chi>,
    c_p(psi,chi)=-<psi,q(Omega²f)chi>-F_f(psi,chi).      (6)

There is also strong continuity on Q, not just Hilbert continuity. For any
psi in Q, Hilbert strong continuity plus local Q boundedness implies weak-Q
convergence to psi: bounded sequences have weakly convergent subsequences
in the Hilbert space Q, and their Hilbert limit identifies every such limit.
Equations(4)-(5) imply `||W_A(s)psi||_Q² -> ||psi||_Q²`. Weak convergence
plus norm convergence proves strong-Q convergence. The group law extends
this to every s. This closes the seam that mere domain invariance would not.

## 4. Bounded-Weyl differentiation proves the field equations

For psi,chi in D(H), differentiate the bounded-Weyl matrix element using
only strong Hilbert differentiability of U_t. With h_s as above,

    d_t <psi_t,W_A(s)chi_t>
       =i[h(psi_t,W_A(s)chi_t)-h(W_A(-s)psi_t,chi_t)]
       =i(h_s-h)(W_A(-s)psi_t,chi_t).                  (7)

The second equality is exact because W_A(s)W_A(-s)=I. No expression H A psi
or A H psi is introduced. Integrate(7) between0 and t. Spectral cutoffs of H
approximate arbitrary psi,chi in Q in the Q norm. U_t preserves that norm,
and both W_A(s) and the displayed forms are bounded there. Hence the
integrated identity extends to all Q states.

Subtract the constant `<psi_t,chi_t>=<psi,chi>` and divide by is. Since
Q is contained in D(A), `(W_A(s)-I)/(is) chi_t -> A chi_t` in Hilbert norm.
The right side becomes

    integral_0^t [(h_s-h)/s](W_A(-s)psi_r,chi_r) dr.

Polynomial form-norm differentiability from(4)-(5), strong-Q continuity and
a uniform energy-norm bound justify dominated convergence. The limit is
`integral_0^t c_A(psi_r,chi_r)dr`. Since c_A is a bounded Q form and U_t is
strongly continuous on Q, this integrand is continuous. This proves(1),
including its C1 assertion, for all Q states. Negative t follows by the
same oriented integral. No polynomial H-core or cutoff operator-domain
convergence is used.

Equivalently, the second derivative of the q(f) matrix element is its
negative free-frequency term minus(2). It is **not** the classical nonlinear
force evaluated at the mean field. For a scalar Gaussian variable of mean m
and variance v, `E[x³-3Cx]-(m³-3Cm)=3mv`; that exact control illustrates the
missing moments without asserting that an interacting state stays Gaussian.

## 5. Canonical algebra and limits of the result

The equal-time bounded Weyl relation also transports exactly:

    W_q(s,f;t) W_p(r,g;t)
      =exp(-isr<f,g>) W_p(r,g;t) W_q(s,f;t),
    W_A(s;t)=U_t* W_A(s) U_t.

This requires no products of unbounded fields on an unproved fixed core.
It preserves the supplied canonical algebra; it is not a derivation of a
native observable algebra or a local energy/current operator.

LC467's classical symplectic current and endpoint primitive remain on their
classical domains. Equations(1) do not define quantum coincident-point
products, a local stress tensor, or a quantum version of that endpoint
primitive. A future test must specify those composites and their domains
on this same model. No new smoothing choice or repetition of Hamiltonian
existence is warranted. The original unsmoothed spectral-escape result
stands, and the bet is neither completed nor killed.

## 6. Verification and continuation

[Probe](../../tests/program-focus/lc_quantum_fields_probe.py),
[certificate](../../lab/process/lc-quantum-fields-certificates.json),
[review](../../lab/process/hostile-reviews/2026-12-21-lc-quantum-fields-review.md).
Thirty exact controls check translated Wick coefficients, free shifts,
quartic bounds, oscillator differential identities on Schwartz functions,
CCR signs, mean-force nonclosure and the bounded-Weyl identity. They do not
prove the infinite-mode domain theorem by sampling; that proof is §§2–4.
Independent T2 review accepted the full-domain argument and inference ceiling; all30 controls replayed exactly and native gates passed before publication. No Lean or external certification. Outcome ESTABLISHED; Brier .1202.

Counter475->476, Joint15->16/24, Merge15/24, LB312 unchanged. Zero new action
variants; cumulative Joint variants6. Eight U01 obligations unchanged;
U03 follow-ups deferred, E1 unspent/not ready. B476 resumes actual native
metric/connection compensation after B474. No priority or Joe decision.
