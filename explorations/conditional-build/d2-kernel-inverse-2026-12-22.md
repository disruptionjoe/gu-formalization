---
title: A certified full native kernel inverse at finite small coupling
status: exploration
doc_type: structural-result
created: '2026-12-22'
basis_revision: 58f2903a98c9e50c3b13e7c2c938319f427666bd
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Implement and bound the actual normal kernel descriptor.
actual_delta: ESTABLISHED full-domain projector and finite-coupling kernel inverse with explicit errors.
class_covered: Native zero-matter D2 Hom_SO3(W196,Ereal), B498 rational dilation frame at rho1, full B497 invariant stationary background.
premises:
- explorations/conditional-build/d2-normal-kernel-2026-12-16.md
- explorations/conditional-build/d2-label-transport-2026-12-21.md
- explorations/conditional-build/d2-background-oracle-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same reconstructed D2 connection equation; no SOURCE, W2 or full coupled-domain transfer.
kill_condition: An inverse for the kernel block alone cannot establish the original output inverse or nonlinear convergence.
---

# The algebraic kernel row can be solved with a certified error

**ESTABLISHED in the declared small-coupling class:** the full native kernel row has an executable inverse at every positive rational coupling in an explicit nonempty interval. The procedure retains the actual geometric lower map and the complete stationary background through a certified enclosure. Both the finite-series error and background error are bounded.

**UNDETERMINED:** inversion of the original regulated metric response, fixed-parameter mixed-response control, nonlinear coupled convergence and full L1/L2. Eight full U01 obligations remain open. U03 remains deferred; E1 unspent/not ready. This is a quantitative implementation of the previously qualitative mass-dominant kernel inverse, not a new physical state or a completed domain.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No scientific matrix cell/intersection, ledger verdict, SOURCE, grade, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: controlled native kernel descriptor inversion
carrier: Hom_SO3(W196,Ereal), all196 labels and full primary-minus real Clifford one-form outputs LAYER=ambient CHIRALITY=N/A
pairing: original own-wedge Hodge mass identification ON=connection-forms
real_structure: real coefficients in grades1,2 modulo4
grading: normal kernel/image, not physical constraints or particles
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: inverse of mass-dominant kernel row MAP-TYPE=linear-operator
```

program_target: LB-CLASS; tier: T2; expected_delta: native kernel inverse with rigorous errors; actual_delta: ESTABLISHED controlled kernel inversion.

## 1. Registration and reuse

B500 follows LC499. [Preregistration](../../lab/process/d2-kernel-inverse-preregistration-2026-12-22.json) was published at `5588d8e39` before new controls: E/R/U=.75/.02/.23, one readiness-informed attempt, cap80 grouped checks. Read-only review identified the rational-frame normalization and whole-domain norm requirements.

B386 already proves the full normal kernel/image splitting. B482/B484 prove qualitative invertibility for sufficiently small h. B497 supplies the full native background oracle, and B498 supplies arbitrary-map geometric lower action and closure. None of those results evaluates a global lower-map norm or an explicit kernel-inversion interval. These are reused premises, not repeated new results. No sample-column closure or W2 background is substituted.

## 2. Polynomial projector in the native frame

Let P=P(n), n=d rho at the B498 point, q=G^-1(n,n)=1/2. The native Hodge identification is unchanged. In B386's orthonormal normal frame, P has blocks

    [[0,A],[eta A,0]],

where A is -2 times two clique adjacency matrices for even subset size p, or +2 times a complete bipartite adjacency matrix for odd p. The additional normal one-form slot is zero. For an even clique of size k, the eigenvalues of A are -2(k-1) and2 (the latter only if k>1). For odd p, A^3=4p(13-p)A. Hence a complete, possibly redundant cover of the nonzero squared eigenvalues for general nonnull n is

    4q d,   d in D={1²,...,12²} union {p(13-p):p=1,3,...,11}.

The symmetric graph blocks prove diagonalizability of P²; this is stronger than a rank assertion. Native affine/frame covariance conjugates P, and P(c n)=cP(n), so squared eigenvalues scale with q. This authenticates the polynomial in the rational anisotropic frame without assuming the frame change is norm-preserving. Both signs are included; the implementation here uses q=1/2.

Define

    pi(x)=product_(d in D)(1-x/(4q d)),
    Pi=pi(P²),    g(x)=(1-pi(x))/x,    P#=P g(P²).

Then Pi²=Pi, P Pi=Pi P=0, P P#=P# P=I-Pi. Pi includes the entire zero normal slot and projects along im(P), not along a chosen positive orthogonal complement. All coefficients are rational. These polynomials preserve the real carrier and H-intertwining conditions because the native symbol does. No physical norm or admission rule is selected.

The implementation acts on complete sparse maps, applying the native symbol columnwise; it does not assemble a dense matrix or restrict to a seed span. Independent native wedge/Hodge controls and non-unit-q tests authenticate the normalization; graph identities supply coverage of every block, rather than inferring a theorem from the controls.

## 3. Bounds on the full array space

Use the coefficient l1 norm summed over all196 labels and all output one-form/Clifford coordinates. This is an auxiliary computational norm. Restriction to the actual H-intertwining subspace cannot increase an ambient operator bound.

Let d_i be the diagonal ambient metric entries, M=product_i max(1,|d_i|), d_min=min_i|d_i|. Left or right multiplication by a Clifford blade costs at most M. The native formula for P(e^a) has at most12 outputs per input, two anticommutator terms, and denominator d_a d_b. Thus

    ||P(e^a)|| <= p_a=24 M/(|d_a|d_min),
    ||P(n)|| <= p=sum_a |n_a|p_a.

Writing pi(x)=sum c_j x^j gives explicit rational bounds

    p0=sum_j |c_j| p^(2j) >= ||Pi||,
    p#=p sum_j |g_j| p^(2j) >= ||P#||.

They are deliberately conservative. No normalization of an unowned eigenbasis enters them.

For B498's matrices B_a=Gamma_a+K_a and label generators K_a, let row(B) be the maximum absolute row sum, col(B) the maximum absolute column sum, and abs(B) the sum of all absolute entries. On output one-forms -B^T costs row(B); on all exterior Clifford grades the bound abs(B) covers every possible replaced index. Right-label transport costs row(K)+col(K). Therefore the **full** geometric lower map satisfies

    ||G_W|| <= L=sum_a p_a [row(B_a)+abs(B_a)+row(K_a)+col(K_a)].

This includes radial dilation transport and every label term. It is a termwise bound on the actual formula, not a maximum observed on a few arrays.

## 4. Full background and shared coupling interval

Use B497's native Picard iterates T_n and true background Tstar. Every iterate and the limit lie in its unit coefficient ball for 0<h<=h0. Let C be its certified transport norm into the present frame, Bnew its quadratic interaction constant, and epsilon_n its old-frame tail. Then

    ||T_n,new||, ||Tstar,new|| <= C,
    ||V_Tstar||, ||V_Tn|| <= 2 Bnew C,
    ||V_Tstar-V_Tn|| <= 2 Bnew C epsilon_n.

These are the actual native six-term polarized interactions, not the leading h coefficient. Define on ker(P) intersect M

    Rstar=Pi(G_W+V_Tstar)Pi,   Rn=Pi(G_W+V_Tn)Pi,
    Rbound=p0²(L+2Bnew C),
    hmax=min(h0,1/(4 Rbound)).

Thus r=h Rbound<=1/4 on the explicit common interval. The certificate stores all rational constants and hmax (approximately5.42257e-564). This extremely conservative interval is a constructive existence certificate, not a practical estimate of the admissible coupling range. The old background sample h0/2 is not presumed to satisfy this new bound. No claim is made at h=1/12, or that this conservative interval is maximal.

The kernel row is C_h=h^-1 I+Rstar. Its inverse is

    C_h^-1=h sum_(k>=0)(-h Rstar)^k,
    ||C_h^-1|| <= h/(1-r).

The same bound applies to h^-1 I+Rn. Since G_W and V preserve M and the real carrier, compression and the convergent inverse preserve the declared kernel domain. This is finite-dimensional coefficient inversion at fixed background, not an evolution theorem.

## 5. Certified matrix-free application

For a real equivariant kernel input v (rational coefficients for exact implementation), use n Picard updates and m>=1 Neumann terms:

    y_(n,m)=h sum_(k=0)^(m-1)(-h Rn)^k v.

Put delta_n=p0² 2Bnew C epsilon_n. The error bound is

    ||C_h^-1 v-y_(n,m)||
      <= h ||v|| r^m/(1-r) + h² delta_n ||v||/(1-r)².       (1)

The first term is the geometric-series tail. The second is the resolvent identity between the true and approximate-background kernel blocks. Both denominators use bounds valid for the two operators; there is no uncontrolled inverse perturbation.

`KernelInverse.apply(v,h,tolerance)` chooses n and m so each term is at most half the tolerance. It returns a finite rational array and its bound. Termination follows from B497's contraction and r<=1/4; this is not a claim of inexpensive evaluation at arbitrary accuracy. The input must satisfy the actual H-intertwining equations and P v=0, which the finite evaluator checks. A non-kernel datum is not silently projected and declared equivalent.

The recorded application uses a normal-valued equivariant map on all196 labels, with zero columns represented implicitly, two Picard updates, two Neumann terms and h=hmax/2. It checks the finite residual independently against the true-background enclosure. It is an authentic application of the full operator; general coverage rests on the operator identities and bounds above.

## 6. What remains

This supplies C_h^-1 and P# as certified callable operators for B484's descriptor. It does not yet evaluate the image propagator or the original fixed-regulator output. In particular, the chosen h has no newly certified nonzero integrated-response determinant merely because the kernel is invertible.

The next native use is to assemble the actual eliminated image blocks with these operators and control their contribution to the fixed-parameter mixed metric response. Nonstationary inverse bounds and nonlinear closure remain separate. No new top-level U01 obligation is added or closed, and this result does not spend the exterior follow-up or reopen U03.

## 7. Validation

[Exact producer](../../tests/program-focus/d2_kernel_inverse_probe.py) and [certificate](../../lab/process/d2-kernel-inverse-certificates.json) pass43 grouped checks, and deterministic replay reproduced the entire certificate. The certificate records an inverse output with1140 nonzero coefficients, a support count only. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-22-d2-kernel-inverse-review.md) accepts the scoped proof and the corrected control wording. Internal agent review and exact arithmetic are not external-expert or proof-assistant certification. An initial harness used a Python integer conversion directly on a SymPy Boolean; it failed before graph controls and was corrected. A later omission control incorrectly assumed the selected kernel input had a nonzero compressed geometric contribution. Its compressed contribution is zero, although the raw geometric output has3655 coefficients. The corrected control states only that the raw geometric action is nonzero; it does not show that omission changes this particular inverse application; the proof and inverse criteria are unchanged. Large exact rational certificates use unrestricted integer-to-decimal conversion. No registered criterion changed.

Outcome ESTABLISHED, Brier .1158. Counter500->501, LB330->331; Joint18/Merge19 unchanged. Eight full U01 obligations unchanged, zero additions/closures. B501 continues the actual image/output assembly; LC503 precedence, U03 deferral and E1 authority remain unchanged.
