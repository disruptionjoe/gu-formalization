---
title: Native boundary rank and interaction-dressed spectral admission
status: exploration
doc_type: structural-result
created: '2026-12-04'
program_target: LB-CLASS
tier: T2
expected_delta: Compute previously uncomputed boundary rank and construct an actual John interaction graph with full lower-completion diagnostic.
actual_delta: ESTABLISHED native boundary rank122850 and explicit principal John graphs; unchanged full-lower transfer has a nonzero residual. Physical boundary and admitted-state selection remain UNDETERMINED.
class_covered: Fixed-geometry nonnull K95 connection boundary traces and a prescribed actual John A1 harmonic on the completed E1920 coefficient system; first interaction order.
premises:
- explorations/conditional-build/requirements-boundary-traces-2026-12-03.md
- explorations/conditional-build/wedge-retained-symbol-2026-11-28.md
- explorations/conditional-build/matter-admission-interaction-2026-12-03.md
- explorations/conditional-build/native-graph-preservation-2026-12-01.md
source_bridge:
  status: conditional
  reason: Distinct own-wedge boundary and prescribed printed-connection/completed-fermion constructions; no common coupled source background or physical selection.
kill_condition: A failed fixed graph or trace candidate binds only that candidate, never all physical realizations.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Native boundary rank and interaction-dressed spectral admission

program_target: LB-CLASS
tier: T2
expected_delta: Quantify native boundary freedom and construct the actual John principal graph with full-lower diagnostic.
actual_delta: Boundary rank122850; principal graph exists, unchanged lower transfer has exact nonzero residual; physical selection UNDETERMINED.

**GU-COMPARATOR-ROUTING — scope before inference:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). GU* K95 working premise. No SOURCE transfer, physical law or priority change. `observer_readout_premise`: F is a coefficient task map, not a physical detector. `property_layer`: fixed-geometry ambient boundary trace and prescribed coefficient dynamics.

```gu-typed-objects
result: boundary-admission-wave
carrier: tangential real u(H) traces and E1920 coefficient histories LAYER=ambient BRIDGE=conditional CHIRALITY=N/A
pairing: native boundary alternating trace form; no physical positive form ON=fixed_geometry_boundary_carrier
real_structure: real u(H) complexified to End(C128); primary-minus John connection with paired Fourier harmonics
grading: Clifford parity and form degree, not particle content
action_owner: repository-construction -- own-wedge boundary; separately prescribed printed John coefficient and completed fermion operator
target: constructive boundary rank and forced spectral graph MAP-TYPE=intertwiner
```

## 1. Native boundary rank — ESTABLISHED at fixed geometry

Use the owned connection potential and alternating form at deltaB=0, including pullback to a nonnull fibre face. Its radical/rank is that of the native nonnull principal operator

    (P_tau t)_a = -sum_b eta_tau eta_b {gamma_a gamma_tau gamma_b,t_b},
    (P_tau t)_tau=0.

The sum omits repeated indices. Multiplication by the nondegenerate native trace/form pairing identifies P with the alternating boundary form, up to an overall nonzero normalization. Normal one-form traces are excluded. The real u(H) carrier has dimension16384 per tangential slot; its faithful complexification is the complete Clifford matrix algebra. No Clifford-grade restriction is imposed.

### Exact block decomposition

For a blade M in one-form slot b != tau, define S=(M xor {b}) with the tau bit removed. P preserves S. Each S block has26 basis elements (b,S xor {b} xor epsilon{tau}), with13 choices of b and two epsilon values. Complex orthogonal transverse permutations carry subsets of equal size into each other. Signature changes are invertible complex diagonal frame changes, so do not change rank; the real rank equals the complexified rank. This is a rank argument, not positivity or a physical-signature identification.

| Size p of S | Block rank | Multiplicity |
|---|---:|---:|
|even p=0,2,4,6,8,10|26|binomial(13,p)|
|odd p=1,3,5,7,9,11|4|binomial(13,p)|
|p=12|24|13|
|p=13|0|1|

Summing gives:

| Toy / carrier | Tangential trace dimension | rank omega | radical dimension | r=rank/2 |
|---|---:|---:|---:|---:|
|n=4|48|30|18|15|
|n=6|320|210|110|105|
|full n=14|212,992|122,850|90,142|61,425|

An independent analytic proof uses t_b=gamma_b Gamma_S gamma_tau^epsilon. Its off-diagonal coefficient is -eta_tau^(epsilon+1)[(-1)^p+(-1)^(1_{a in S}+1_{b in S})]. For even p the13-by13 cross-parity block is a scalar multiple of the adjacency matrix of two disjoint cliques; for odd p it is a complete bipartite adjacency matrix. A clique on m>=2 vertices has rank m, an isolated vertex rank0; a complete bipartite graph with both parts nonempty has rank2. Two parity-cross blocks give the stated26/4/24/0 ranks. This supplies a proof of the full-carrier count, not a numerical-rank extrapolation.

Exact rational elimination is independently implemented and compared with SymPy. Toy labels are exhaustively enumerated; full14 uses the proved invariant blocks/permutation covariance, with explicit K95 checks and the independently owned Hodge implementation on one representative per Clifford grade (not every blade).

### What this says about selection

After quotienting the radical, the symplectic space has dimension122,850. The owned stationary branch has a nonzero reduced boundary trace at sufficiently large finite |kappa|. Lagrangian subspaces containing that line form a Lagrangian Grassmannian of dimension

    r(r-1)/2 = 1,886,484,600 per boundary point.

This is mathematical freedom before extra restrictions, not a physical choice count or physical degrees of freedom. Smooth boundary fields of such choices have functional freedom. Metric variations, corners, domain invariance, differentiability and charges remain UNDETERMINED. The computation does not intersect every physical requirement or establish an identifiability count for the complete missing package.

Clifford-even and Clifford-odd trace spaces are isotropic because omega pairs opposite parities. Each descends to a Lagrangian half of W/rad(omega). The maximal-isotropic preimage is the parity subspace plus the full radical. Leading branch T1 is odd. The next coefficient can be tested without guessing a branch. In the owned rational Nomizu frame (time3, trace4, tilts10/12/13), the same source is exactly J=-T1, with t_a=21/4 for a0..4 and15/4 otherwise. This checks the different frame normalization against the own-wedge action, rather than substituting the W2 operator. The recursion gives

    T_w=h T1+h² T2+O(h³), h=1/kappa,
    T2=-P2(D_B T1), P2(Z)=-star_inverse{Theta,Z}.

T2 has21 nonzero grade2 coefficients. On a trace-normal face (old index4), P_nu T2=0: its even part is radical, so the odd-plus-radical trace law contains this branch through order h². On each of the other nine tested basis-normal faces, P_nu T2 is nonzero. For example old tilt index10 gives exterior slot0, Clifford blade8=gamma3, coefficient3/4. The even part is then not radical, so the leading odd trace law does not contain the branch at the next order. These nine include both positive-shape and tilt normals. This is a face-dependent asymptotic membership calculation, not a tilt/trace physical interpretation. All-order inclusion on the trace face, moving geometry, mixed/null faces and an interaction-preserved boundary law remain UNDETERMINED. No parity law is selected or adopted.

## 2. Actual John harmonic — principal constructive survivor, full-lower residual

Fixed preregistration: p0=p1=1,p4=6,kappa12, beta=theta6 gamma7-theta7 gamma6; v=(12-P(ip))beta. The real A1 connection supplies vertices V_+=(V_real+i V_imag)/2 and V_-=(V_real-i V_imag)/2. Input k4=-6,k10=5 has q=11; outputs k+p_sp and k-p_sp have q=-24 and120. This A1 coefficient solves the declared frozen linearized printed equation, (12+P(ip))v=0. It is prescribed on the fermion side; no common coupled source background is asserted.

Principal generators A=-iN(k), B=-iN(k'). For y=epsilon exp(i nu t)H x, the first-order invariance equation is

    i nu H + H A - B H = V.

With T(H)=N(k')H-HN(k), T obeys m(T)=0 where

    m(z)=z^4-2(q_in+q_out)z^2+(q_out-q_in)^2.

If d=m(-nu) is nonzero, let Q(z)=(m(z)-d)/(z+nu). The forced solution is H=i Q(T)V/d. This is the polynomial inverse of the fixed Sylvester operator, not a fitted norm or freely chosen restriction. Left multiplication L_N(H)=N(k')H and right multiplication R_N(H)=HN(k) commute, with squares q_out I and11I. Hence (T²-q_out-11)²=44 q_out I on the whole matrix space. This proves the polynomial identity and invertibility, beyond the probe's check on V. The denominators are1252 for the unstable output and11620 for the other output. Both full1920-carrier Sylvester identities vanish exactly; each H has225 Clifford blocks and3139 nonzero blade coefficients.

The input generator has imaginary nondefective eigenvalues ±i sqrt11. Therefore exp(i nu t)H exp(At)x0 is bounded for all real t at these fixed frequencies. H is unique in the prescribed monochromatic transfer ansatz; it is not a unique general moving graph or a unique forward-bounded response. No uniform estimate over an entire wavefront cone, physical positive norm or finite-interaction-strength stability follows. This is the first interaction coefficient, not a uniform all-time approximation to the full interacting solution.

### Initial preparation and visible response

For initially zero output, the first-order coefficient is

    y1(t) = [exp(i nu t)H exp(At) - exp(Bt)H]x0.

In the plus channel B²=24I. Its growing projector is Pi_g=(I+B/sqrt24)/2. The native vertex gives Pi_g H !=0, and the named F readout sees it:

    (F Pi_g H)_(0,0), blade193=gamma0 gamma6 gamma7
       =459/313 + (54 sqrt6/313)i.

Thus some input polarization produces visible exp(sqrt24 t) growth in this first-order response. Bounded particular preparation instead requires the growing initial component epsilon Pi_g H x0. Stable homogeneous additions remain possible on the forward half-line. The geometry has permitted a corrected domain, but this calculation has not selected how it is prepared.

For an arbitrary forcing f, suppressing the growing homogeneous part can be expressed as a future integral -integral_t^infinity exp(B_g(t-s))Pi_g f(s)ds, when it converges. This standard linear-response comparator does not establish acausality in the fixed known monochromatic class: its future is already determined by its parameters. An owned same-past/different-future intervention class and binding selection law are still missing. Physical causal selection is UNDETERMINED.

### Full lower completion retained

With the owned full lower L, A_full=A+L and B_full=B+L. The same graph leaves residual

    R_full = H L-L H.

Exact witnesses in the current raw rational Clifford frame are:

|Harmonic|slot|blade|coefficient in R_full|
|---|---|---|---:|
|plus|(0,0)|65=gamma0 gamma6|33/2504|
|minus|(0,0)|65=gamma0 gamma6|-99/23240|

The unchanged transfer is **RULED OUT for these two fixed principal graphs**. This does not exclude a different full-operator graph. No lower operator has been dropped in this residual. An independent bit-parity contraction verifies these coefficients and the F growing witness without using the producer's Clifford multiplication routine. The exact full graph would instead solve i nu H+H(A+L)-(B+L)H=V; its spectrum, boundedness and preparation are UNDETERMINED here. The usual Sylvester inverse formula alone cannot establish a positive physical state space.

## 3. What changed

|Question|Three-state result|What remains|
|---|---|---|
|Native nonnull connection boundary rank|ESTABLISHED rank122850, radical90142|Coupled metric/corner form and boundary realization|
|Pointwise branch-containing boundary selection|ESTABLISHED large family; native selection UNDETERMINED|Additional derived restrictions, not an arbitrary member|
|Natural parity membership|ESTABLISHED through h² on trace-normal face; nonzero obstruction on other tested normals|All-order/domain/interaction test on trace face|
|Actual John principal forced graph|ESTABLISHED at first interaction order for the fixed two harmonics|Full completion and uniform admitted-domain control|
|Same graph with full lower completion|RULED OUT unchanged transfer, exact residual above|A different full graph is not excluded|
|Physical positivity, current and causal preparation|UNDETERMINED|Derived physical pairing/current, binding selection and boundary law|

The two arcs have **not** been identified with each other. One is own-wedge connection boundary algebra; the other is prescribed printed-John/completed-fermion evolution. A common variational transfer is still required. The shared lesson is precise: a permissible subspace is not a selected, preserved physical state space. The boundary calculation measures the unselected freedom; the interaction calculation exhibits a correction and the exact term that prevents its unchanged extension.

The most informative next calculation is the **full-lower interaction-dressed Sylvester problem on the exact reachable closure generated by the actual John vertex**, with its boundedness and preparation conditions tested together. Fix that closure from the operators before solving; do not choose a stable subspace to make it pass. This is a recommendation within the current interaction-preservation priority, not a new packet or reprioritization. The native constraint/boundary realization remains the leading dependency; a boundary parity continuation is a narrower alternative. LC cadence and all prior packet limits remain unchanged.

## Verification and accounting

[Preregistration](../../lab/process/work-packets/boundary-admission-wave-2026-12-04.md), published5bbe8d1af before computation; [shared probe](../../tests/program-focus/boundary_admission_wave_probe.py); [exact certificate](../../lab/process/boundary-admission-wave-certificates.json); [specialist reviews](../../lab/process/hostile-reviews/boundary-admission-wave-2026-12-04.md). Two read-only internal specialists, no external review or proof-assistant certification. Toy exhaustive subsets, full invariant-block proof, independent rank elimination, signed-Hodge controls, branch-source/recursion checks, actual vertex/Sylvester checks and independent selected coefficient contractions.

Forecasts: boundary .85/.05/.10 -> ESTABLISHED, raw multiclass Brier .035; principal graph .75/.10/.15 -> ESTABLISHED, .095; unchanged lower transfer .15/.65/.20 -> RULED OUT, .185. Each is registered attempt1 for its named operational target; historical totals unknown, predecessors explicitly reused, no GU posterior. An initial slow symbolic simplification was interrupted and replaced by exact radical expansion; no criterion or object changed.

Scientific counter276->277; LB-CLASS162->163; bets unchanged, next LC279. No SOURCE verdict, scientific ledger, pillar, priority or physical choice-budget change. Neither a boundary law nor an admitted physical class was adopted. The three physical-state/current/boundary requirements remain separately unclosed.


Validation closeout:178 exact checks reproduced by `--verify`; program-focus, conditional-evidence, frontmatter, forecasts, links and whitespace checks pass. Comparator routing retains the same five legacy unclassified items. Typed-carrier audit retains three inherited November29 defects outside this footprint; this wave adds none. No audit baseline or rule was changed.
