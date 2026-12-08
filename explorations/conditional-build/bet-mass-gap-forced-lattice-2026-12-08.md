---
title: Explicit forced estimate on the owned resonant lattice
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: BET-MASS-GAP
tier: T2
expected_delta: Explicit lattice forcing budget, then unchanged B/C typed dispatch
  criteria.
actual_delta: ESTABLISHED sufficient38-spatial-derivative residue budget with one-time-derivative
  descriptor contact term for prescribed forcing; nonlinear error transfer remains
  UNDETERMINED.
class_covered: GU* K95 frozen printed connection lattice; separately prescribed John/completed
  fermion phase evolution and unselected state-boundary maps.
premises:
- explorations/conditional-build/cw-state-lifting-2026-11-28.md
- explorations/conditional-build/bet-mass-gap-lattice-evolution-2026-12-07.md
source_bridge:
  status: conditional
  reason: Repository constructions; no common source-selected physical domain/current
    transfer.
kill_condition: Only stated computational class; missing transfer is UNDETERMINED,
  not universal exclusion.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-SOURCE-KILL
canon_verdict_change: none
---

# Explicit forced estimate on the owned resonant lattice

program_target: BET-MASS-GAP
tier: T2
expected_delta: Explicit lattice forcing budget, then unchanged B/C typed dispatch criteria.
actual_delta: ESTABLISHED sufficient38-spatial-derivative residue budget with one-time-derivative descriptor contact term for prescribed forcing; nonlinear error transfer remains UNDETERMINED.

**GU-COMPARATOR-ROUTING:** INTERNAL_STRUCTURAL_ONLY. [Routing](../../lab/methods/source-native-comparator-routing.md). No physical energy, detector, SOURCE verdict or adopted selection rule.

## Scope, reuse and fixed criteria

Basis0142ad0b3; prospective criteria/forecast `b2b59588a`, [preregistration](../../lab/process/work-packets/forcing-packet-dispatch-2026-12-08.md). Due LC, all three bets tied20/24; choose MASS because its missing source-to-branch estimate bears on the new stability packet. No guessed action, new background or CW restriction.

**Reuse correction:** [Nov28 state lifting](cw-state-lifting-2026-11-28.md) already reconstructed prescribed forced solutions, including the degree-one polynomial part of the descriptor inverse. Dec7's source-lift gap must not be read as saying that identity was unbuilt. New here is an explicit sufficient lattice degree and forcing estimate, not a new general descriptor reconstruction theorem. The old finite-loss global lifting exponent and this lattice forcing exponent concern different maps.

```gu-typed-objects
result: explicit forced lattice coefficient estimate
carrier: full complex Clifford-valued bosonic oneforms dimension229376 on owned rank2 spatial lattice LAYER=ambient BRIDGE=conditional-printed CHIRALITY=N/A
pairing: auxiliary coefficient l1 and weighted Wiener norms ON=printed-compatible-state
real_structure: K95 frozen complex Fourier carrier; no physical positive adjoint selected
grading:19 massive symbol factors and38 temporal poles; not particle species
action_owner: source-print -- selected frozen low-Phi endpoint, not own-wedge Euler or completed fermion equation
target: prescribed forcing to all native descriptor rows MAP-TYPE=intertwiner
```

## Proposition and proof

Use exactly k1=21n/2−3l, k4=6(n−l), r²=k1²+k4² and κ=12. Let a run through {1,12,22,30,36,40,42,−1,…,−12}, β_a=36/a. Prior lattice arithmetic gives r=0 or r²≥45. Fix any finite T and auxiliary coefficient l1 norm. Begin with finite lattice Fourier sums, C² time forcing f, and compatible homogeneous branch data b.

Write M_k(z)=12I+P(z dt+ik), and use the owned full-carrier identity

\[
m(P,q)=0,\quad m(x,q)=x^2\prod_a(x^2-4aq),\qquad q=-z^2-r^2.
\]

For c=144∏_a4a, set

\[
 b(x,q)=\frac{m(-12,q)-m(x,q)}{x+12},\quad
 N_k(z)=b(P(zdt+ik),-z^2-r^2)/c,\quad
 L_k(z)=\prod_a(z^2+r^2+\beta_a).
\]

The numerator vanishes at x=−12, so b is polynomial. Multiplying gives **both** M_k N_k=N_k M_k=L_k I. Its degree with weight1 for x and2 for q is39. Thus the inverse has the already-owned decomposition

\[
 M_k(z)^{-1}=H_0(k)+zH_1+\sum_{a,\sigma}\frac{R_{a\sigma}(k)}{z-\lambda_{a\sigma}(k)},\quad
 R_{a\sigma}=\frac{N_k(\lambda_{a\sigma})}{L'_k(\lambda_{a\sigma})},
\]

where λ_aσ=σ√(−r²−β_a). H0 is affine in spatial frequency and H1 is constant, by the reused two-sided contact identities. All38 poles are simple on this lattice; no choice of eigenvectors or Jordan frame enters. Each residue maps into ker M_k(λ), since M_k(λ)R=0.

Here

\[
 L'_k(\lambda_{a\sigma})=2\lambda_{a\sigma}\prod_{b\ne a}(\beta_b-\beta_a).
\]

The mass differences are fixed nonzero rationals. At r=0, |λ|≥√(6/7); at r²≥45, |λ|≥√(r²−36)≥r/√5≥(1+r)/4. Also |λ|≤6(1+r) everywhere. The weighted-degree39 numerator therefore obeys ||N_k(λ)||≤C_N(1+r)^39, and consequently

\[
 \boxed{\sum_{a,\sigma}\|R_{a\sigma}(k)\|\le C_R(1+r)^{38}.}
\]

All constants depend only on the fixed finite coefficient matrices and κ; they are independent of the lattice label. For reproducible nonnumeric constants one may take C_N as the sum of absolute coefficients of b/c with each x replaced by6||P(dt)||+||P(dx1)||+||P(dx4)|| and each q by36 (increase any base below1 to1). Then C_R=4 C_N∑_a|∏_{b≠a}(β_b−β_a)|⁻¹ is sufficient. A numerical full-carrier C_N is not evaluated here; the **explicit result is the derivative exponent**, not a practical sharp constant. At the poles q=β_a is fixed, so this majorant is conservative. No claim of optimality or necessity of38 derivatives.

For W^s with norm ∑_k(1+r)^s||f_k|| and B^s with norm ∑_(k,a,σ)(1+r)^s||b_kaσ||, the all-row solution of M_k(∂t)u_k=f_k is

\[
u_k(t)=\sum_{a,\sigma}e^{\lambda_{a\sigma}t}b_{ka\sigma}
 +H_0(k)f_k(t)+H_1\dot f_k(t)
 +\sum_{a,\sigma}\int_0^t e^{\lambda_{a\sigma}(t-s)}R_{a\sigma}(k)f_k(s)\,ds.
\]

Multiplication by M(D) and the reused polynomial inverse identities prove all rows. This is the Nov28 formula with its forcing sign changed from −F to f. Initial data must include the contact offset: u(0)=∑b+H0 f(0)+H1 f'(0). One cannot independently set u(0)=0 for arbitrary forcing. Since Re λ≤6,

\[
 \boxed{\|u(t)\|_{W^s}\le e^{6t}\|b\|_{B^s}
 +C_H(\|f(t)\|_{W^{s+1}}+\|\dot f(t)\|_{W^s})
 +C_R\int_0^t e^{6(t-s)}\|f(s)\|_{W^{s+38}}\,ds.}
\]

The integral part alone belongs to B^s; the algebraic contact part need not be homogeneous-compatible branch data. For infinite Fourier sums take f∈C([0,T],W^{s+38})∩C¹([0,T],W^s) and b∈B^s. The estimate defines the Fourier limit and the equation holds distributionally. Claim classical strong solutions only with the additional time/spatial regularity needed by M(D), not from this norm bound alone. s≥0 suffices for the stated Wiener interpretation.

## What this does and does not supply

ESTABLISHED: a finite Fourier residual with controlled derivatives has a prescribed **linear** correction bound, including the usually missed contact term. The exact two-dimensional descriptor control I+N∂t, N²=0, gives u=f−Nf'; dropping f' fails for f=(0,t²).

UNDETERMINED: a nonlinear approximation-error theorem. Substituting f=Q(u,u)−Q(u_app,u_app)−residual puts derivatives of the unknown error into f' and loses38 spatial derivatives in this bound. The estimate therefore does not close a same-W^s Gronwall/fixed-point argument. This is a limitation of this sufficient estimate, not a no-go for sharper estimates, analytic scales or cancellations. No small residual by itself yields a nonlinear solution error or a finite-strength spectral certificate.

UNDETERMINED: transfer to Packet B's completed E1920 fermion phase generator. The printed bosonic scalarizer cannot be reused as its resolvent. No physical energy, positive state, quantum mass gap or SOURCE statement follows. The lattice/sign/κ dependence is explicit; K77 not rerun.

## Verification and accounting

[Probe](../../tests/program-focus/forced_lattice_probe.py), [certificate](../../lab/process/bet-mass-gap-forced-lattice-certificates.json):34 lattice checks plus6 separate Packet B elimination checks, including independent rational mass-difference products and a descriptor-contact failure control. The full229376 polynomial theorem and affine contact part are reused from their owners, not independently recomputed here. Analytic estimate is not a Lean proof. [T2 review](../../lab/process/hostile-reviews/forcing-packet-dispatch-2026-12-08.md) records acceptance separately.

Prospective forecast .75/.05/.20 resolves ESTABLISHED at prescribed-linear scope, Brier .105; named attempt1, historical related total unknown. Scientific299→300, MASS20→21/24, zero streak0; no LB increment or ledger grade movement. The next useful estimate must address the actual nonlinear derivative loss or the completed fermion profile/resolvent; another mass-factor census adds nothing.
