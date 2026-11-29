---
title: Global compatible-state lifting for the selected CW descriptor
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: X-P1-P2
tier: T1
expected_delta: Resolve global lifting of the owned intrinsic future-boundary field through every threshold, with a finite regularity cost and complete forced descriptor reconstruction.
actual_delta: Every closed off-band cluster has constant half-rank and a globally polynomially bounded right inverse. The intrinsic quadratic boundary field lifts with finite Sobolev loss; independent decays are contractive. A degree-one polynomial resolvent remainder restores every forced descriptor row.
class_covered: Selected full frozen printed low-Phi K95 bosonic descriptor at fixed real nonzero kappa; all nineteen clusters, all real spatial frequencies, auxiliary coefficient Sobolev norms and suitably differentiable prescribed forcing.
premises:
- explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md
- explorations/conditional-build/cw-fullsystem-domain-2026-11-27.md
- explorations/conditional-build/cw-one-sided-boundary-2026-11-27.md
- explorations/conditional-build/cw-edge-decay-and-global-norm-2026-11-28.md
- explorations/conditional-build/cw-global-quadratic-boundary-2026-11-28.md
source_bridge:
  status: conditional
  reason: The printed endpoint template is SC-ACT-02 p45 eq9.8, but the selected low-Phi realization, frozen coefficients and auxiliary state completion are not source-selected physical laws. No transfer to the own-wedge, K77 or fermion operator.
kill_condition: A finite-frequency rank loss or failure of the two-sided residue identity would invalidate this global lifting route; no all-GU verdict follows.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# Result

program_target: X-P1-P2
tier: T1
expected_delta: Lift the owned CW boundary field to controlled full descriptor state.
actual_delta: Global finite-loss compatible lift and exact prescribed-forcing reconstruction; nonlinear closure remains open.

**ESTABLISHED:** The already-owned quadratic future-boundary quantity can be
lifted to a compatible descriptor state with **some finite Sobolev loss**,
uniformly up to and including every output threshold from its closed
off-band region, in every momentum direction.
Independent decaying states have a global coefficient-norm contraction.
The algebraic forcing component is an affine spatial operator on F plus a
constant matrix on its first time derivative; including it gives the **full
forced equation**, not merely projected rows. The algebraic correction has zero projection onto each finite cluster.

**NOT MODELED / UNDETERMINED:** an explicit optimal lifting exponent, global
forced-history estimates in a nonlinear iteration space, nonlinear invariant
domain, source physical current/norm, or variable-coefficient/wedge transfer.
No repair, physical reference or source-selected prediction is installed.
All pillar and overall SOURCE/GU* outcomes remain INCOMPLETE. This resolves a
named construction burden; it does not establish a complete selection law.

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact contains or
> borders a conventional particle-physics comparator. Any result about a
> standard Higgs/VEV, ordinary family index or net chirality, SO(10) `126`
> Majorana mechanism, anomaly selector, VEV-only breaking or familiar vector-
> mass route binds only that named model. It is not evidence for or against
> Weinstein's source-native mechanism without an explicit typed bridge. Read
> `lab/methods/source-native-comparator-routing.md` and follow its source-native
> pointers before reusing this result.

```gu-typed-objects
result: globally controlled compatible CW state lift and forced descriptor reconstruction
carrier: full Clifford-valued bosonic oneforms dimension229376 LAYER=ambient BRIDGE=conditional-printed-low-Phi CHIRALITY=N/A
pairing: auxiliary positive Hermitian coefficient norm and Euclidean full-frequency Sobolev weight, not physical Krein energy ON=compatible-descriptor-state
real_structure: frozen K95; complex Fourier carrier with coefficient-real conjugation control; no K77 or completed fermion transfer
grading: polynomial spectral clusters, not physical chirality or family count
action_owner: source-print -- selected printed endpoint realization; not corrected own-wedge Euler equation
target: intrinsic boundary field to compatible state MAP-TYPE=intertwiner
```

## 1. Reuse and predeclared test

Basis4519b82df. The full descriptor, local threshold chains, polynomial paired
residues and45-derivative quadratic bound are owned by the five premise files.
They explicitly leave global full-state lifting open. We do not repeat their
kernel census, local bilinear estimates or high-frequency countersequence.

The new route uses both sides of the resolvent identity and constant-rank
semialgebraic inversion. If rank drops at a finite threshold, an inverse can
blow up there despite polynomial coefficients. If it does not, global finite
loss follows without a dense229376-square spectrum. This is one bounded
extension of the completed CW boundary investigation, justified by an actual
unresolved state map and a new shortcut. The alternative source/fermion
bridge was checked first; its remaining dictionary is not resolved by another
abstract projector identity.

Twenty inline correlated lenses supplied algebra, category lifting, number
and exact arithmetic, semialgebraic growth, harmonic analysis, PDE constraints,
control, spectral theory, topology, representation, Krein, gauge custody,
symplectic, numerical conditioning, causality, nonlinear regularity, geometry,
optimization, source reading and hostile counterexamples. They are heuristics,
not independent votes. Independent final acceptance is recorded separately.

## 2. Actual descriptor and polynomial identities

Write `L(z,K)=z A+C(K)`, `A=P(tau)`, `C=kappa+P(iK)`, with tau²=−1.
The source realization has the owned scalarizer

    m(u,q)=u² product_a(u²-4a q),
    B=b(P,q),  b(u,q)=[m(-kappa,q)-m(u,q)]/(kappa+u),
    L B=B L=d(q)I,  d(q)=kappa² product_a(kappa²-4a q).

The nineteen factors are `{1,12,22,30,36,40,42,-1,...,-12}`. Set
`q_a=kappa²/(4a)`, `delta_a=-Q_sp(K)-q_a`. The paired polar remainder is

    L(z,K)^-1 = sum_a (U_a+z V_a)/(z²-delta_a) + H(z,K).        (1)

All U,V are polynomials in K with constant nonzero denominators;
`deg U<=39`, `deg V<=38`. Distinct delta values differ by nonzero constants.
Let `Pi=V A`, `N=U A`. Owned identities, continued polynomially, include

    Pi²=Pi,  Pi N=N Pi=N,  N²=delta Pi,
    Pi V=V,  N V=U,  N U=delta V,  V C=-N.                   (2)

Use the **left** inverse too. Reducing `L(U+zV)` modulo `z²-delta` gives

    A U+C V=0,  C U+delta A V=0,
    C Pi=-A N,  C N=-delta A Pi.                              (3)

These are not inferred from the projected ODE alone. They ensure that a
homogeneous cluster solution is a solution of every descriptor row.
Furthermore A is injective on ran Pi: `Ax=0` and `Pi x=x` imply `x=VAx=0`.

## 3. Constant rank at every threshold

Let r_a be the owned multiplicity of the massive symbol eigenvalue -kappa
on its nonnull shell q_a. The full exterior decomposition gives

| a | r_a |
|---|---:|
| 1 | 45057 |
| 12,22,30,36,40,42 | 13,78,286,715,1287,1716 |
| -1,-2,-3,-4,-5,-6 | 78,286,715,1287,1716,1716 |
| -7,-8,-9,-10,-11,-12 | 1287,715,286,78,13,1 |

The sum is57330; the finite compatible state rank is114660, not229376.
These multiplicities are reused, not freshly inferred from a small example.
On the open common-CW region, `rank Pi=2r_a` and `tr N=0`. A polynomial
idempotent has constant integer trace on connected real K-space, so its rank
remains2r_a everywhere; polynomial continuation gives `tr N=0` everywhere.

For delta>0, N on ran Pi has eigenvalues ±sqrt(delta), each multiplicity r_a.
At delta=0, the actual C kernel has dimension r_a: q_a is nonzero, and the
owned symbol decomposition makes its -kappa eigenvalue semisimple with that
multiplicity. For v in ker C, the exact identity

    L(z)^-1 A v = v/z

and the Laurent expansion (1) imply `Pi v=v` and `Nv=0`. Conversely (3)
gives `Cx=0` whenever `Pi x=x` and `Nx=0`. Thus

    ker(N|ran Pi)=ker C,   dim ker N=r_a,
    rank(N|ran Pi)=r_a,   im N=ker N inside ran Pi.             (4)

Every threshold chain therefore has length exactly2; there are no hidden
size-one blocks. This agrees with the owned shell-chain proof, now used at
all factors and points. An equivalent polynomial check is

    det L = kappa^114716 product_a [4a(z²-delta_a)]^r_a.

Define `G_a=N_a+sqrt(delta_a)Pi_a` on the **closed** set `S_a={delta_a>=0}`.
It has rank r_a throughout S_a, including its boundary. At threshold its image
is exactly the kernel in (4). This is the condition that an arbitrary merely
square-zero matrix would not supply.

## 4. Global lift without a singular Jordan frame

Take the Moore–Penrose inverse G_a^+ in the already-declared auxiliary
coefficient norm. Constant rank makes this a continuous semialgebraic matrix
on S_a. This is elementary: with B=GG*, rank r>0 and e_j its elementary
symmetric eigenvalue functions,

    G^+ = G* [sum_(j=0)^(r-1) (-1)^j e_(r-1-j)(B) B^j]/e_r(B).

On a constant-rank stratum e_r>0. The finite spectral theorem verifies this
formula on nonzero singular values; G* kills its zero-eigenspace contribution.
Complex coefficients are treated as real and imaginary coordinates.

For each R, the maximum of `1` and `||Pi G^+||` on `S_a intersect {|K|<=R}`
is finite by closedness and continuity, and semialgebraic by quantifier
elimination. A one-variable semialgebraic function has polynomial growth:
[Coste, Proposition2.11](https://arxiv.org/pdf/2611.31550), authored2002 notes,
pp30–31. Thus for fixed nonzero kappa there are finite C,m>=0 such that

    R_a(K)=Pi_a G_a^+(K),   ||R_a(K)||<=C <K>^m.                (5)

No exponent uniform in kappa is asserted. Null directions at infinity and
approach to delta0 are included in the radial maximum. The weight is the
Euclidean magnitude of **all13** spatial variables, not Q_sp or delta alone.

If Y belongs pointwise to im G, `G RY=Y` and `Pi RY=RY`, because G Pi=G.
Projecting after G^+ matters when Pi is oblique. Plancherel yields, every real s,

    ||R Y||_H^s <= C ||Y||_H^(s+m).                            (6)

Extend the multiplier by zero outside S_a when acting on Fourier fields
supported there. This extension need only be measurable.
This is an L2-Sobolev multiplier estimate; it needs no frequency derivatives.
It does not establish smoothness at threshold, preservation of Schwartz decay
in position, or arbitrary Lp bounds. Nor is auxiliary minimum norm a physical
selection law: every other lift differs by an admitted kernel state.

The owned quadratic Y obeys `(N-sqrt(delta)Pi)Y=0` and `Pi Y=Y` off-band.
At positive delta this is im G; at zero (4) gives the same equality. Threshold
values of an L2 Fourier field are immaterial on the measure-zero hypersurface;
our right inverse nevertheless stays bounded there. Combining (6) with the
owned45-derivative bound gives, for s>=0,

    ||R Y(f,g)||_H^s <= C_s (||f||_Hmodal^(s+m+45)||g||_Hmodal
                         + ||f||_Hmodal||g||_Hmodal^(s+m+45)). (7)

This is a finite, unoptimized derivative cost. It is not a fixed-Sobolev-index
contraction argument.

## 5. Independent decays and full forced reconstruction

For d_a in ran Pi_a intersect ker G_a, N_a d_a=−sqrt(delta_a)d_a.
Consequently `d_a(t,K)=exp(-sqrt(delta_a)t)d_a(0,K)` is a compatible homogeneous
state and

    ||d_a(t)||_H^s <= ||d_a(0)||_H^s,  t>=0.                  (8)

At threshold this is stationary. The direct sum uses each actual cluster's
coefficient norm; synthesis costs at most the finite19-term sum. No global
same-order equivalence to arbitrary synthesized initial-field norm follows.
The general lift of a given Y is RY+d; this freedom has not been selected away.

Equation(1) supplies the missing forced algebraic rows. H has no finite poles
and is a polynomial in z. B has total differential degree<=39; d has degree38
with constant nonzero leading z coefficient. Polynomial division therefore gives

    H(z,K)=H0(K)+z H1,  deg_K H0<=1,  H1 constant.             (9)

Comparing L times (1), using (3), gives

    A H1=0,  A H0+C H1=0,  C H0+sum_a A V_a=I.               (10)

The two-sided identities also give `R_a(z)L(z)=Pi_a`, where R_a denotes
its rational summand in (1). Thus `Pi_a L^-1=R_a`. Comparing the polynomial
part and the other distinct pole parts gives

    Pi_a H0=Pi_a H1=0,  Pi_a U_b=Pi_a V_b=0 (b!=a).         (10b)

For prescribed sufficiently smooth F, choose each `x_a(0) in ran Pi_a` and solve

    x_a'=N_a x_a−V_a F.

This stays in ran Pi. Then

    T=sum_a x_a−H0 F−H1 F'                                 (11)

satisfies `A T'+C T=−F` in **every row**, by (3) and (10), and
`Pi_a T=x_a` by (10b). The algebraic correction therefore preserves the
prescribed cluster boundary data. Initially the
forcing offset `−H0 F(0)−H1 F'(0)` must be included; homogeneous compatibility
alone is not the affine forced constraint. For example C2-in-time forcing
suffices for the classical calculation; weaker distributional forms need their
own domain statement. The algebraic term obeys the simple bound

    ||T_alg(t)||_H^s <= C (||F(t)||_H^(s+1)+||F'(t)||_H^s).   (12)

The right polynomial identities are likewise

    H1 A=0,  H0 A+H1 C=0,  H0 C+sum_a Pi_a=I.               (12b)

For any sufficiently differentiable solution `AT'+CT=-F`, (12b) gives
`T=sum_a Pi_a T-H0 F-H1 F'`. Hence (11) also exhausts the classical solutions:
there is no additional homogeneous algebraic freedom at this frozen owner.
This is descriptor reconstruction, not a growth estimate.

On growing clusters use initial x_a=R_a Y_a+d_a when the future integral Y_a
exists with the owned bounds. On stable clusters retain compatible initial
data. Formula(11) is an exact reconstruction for the prescribed forcing. It
is not a global-in-time uniform bound on the full forced evolution. At a
zero-rate threshold a generic forcing may still cause secular response;
(5) does not make a divergent future-time integral converge.

Taking F=Q(T,T) is the nonlinear equation, and F' then contains T'. The
reconstruction is an identity, not a solved derivative-losing nonlinear fixed
point. Full forced-history estimates and a justified iteration method remain
next; no new future prescription is installed to secure a pass.

## 6. Controls, scope and continuation

The exact probe checks all nineteen scalar residues, multiplicity arithmetic,
a native actual hook resolvent witness, regular companion inverses including
threshold, an oblique projector, a rank-drop counterexample and a descriptor
with a nonzero algebraic derivative term. Finite Lean checks algebraic cores;
constant-rank applicability, polynomial growth and function-space completion
remain reviewed prose. No world-novelty claim: the matrix and semialgebraic
methods are standard, and their applicability is what is added here.

**Survivor:** a global finite-loss compatible lift for this frozen printed
owner, with independently retained decays and the exact forcing offset.
**Remaining:** a complete nonlinear invariant domain, physical state/current,
source selection and transfer to variable coefficients or corrected wedge.
No observation completeness, arrow orientation, gravity stability, physical
positivity, or generation prediction follows.

Next compare a tame forced-history/iteration estimate against another actual
source bridge. Do not repeat the quadratic boundary convolution or turn the
existence of some m into a small or optimal regularity claim.

## 7. Source/anomaly audit retained without false transfer

The independent source reread confirms the zero-order primitive NE vertex
in `source-prescription-current-2026-11-13.md` C5. Its stronger identification
of the entire printed block with coherent d_A is unproved: d0 and diagonal
central-varpi have different literal cell support. C5's injective current test
uses the vertex and held duality, so survives without that identification.
The left-tilted d_A calculation in `source-gauge-mixing-quotient-2026-11-24.md`
section6 remains a coherent reconstruction; literal eq9.16 membership is not
established. Passive reference-frame transport and a fixed-reference affine
shift are different tests. Neither an ordinary dictionary mismatch nor its
passive-covariance countercontrol settles the source's full fermion law.

The blind anomaly follow-up confirms AC-1 section2.5's compact-to-noncompact
homotopy inference needs correction. Spin(6,4) has two ordinary pi4 generators;
the complete16 still has even doublet multiplicity under both. A potential
stronger Spin(10) bordism pullback is a separately scoped calculation, not
accepted here as the native full-U anomaly verdict. Its exact symmetry,
allowed bundles and fermionic complex remain the relevant inputs. The audit
is retained so the science pivot does not lose this correction; no local
anomaly sums were rerun or given new credit.
