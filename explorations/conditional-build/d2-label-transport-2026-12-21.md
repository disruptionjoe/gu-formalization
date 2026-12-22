---
title: Full tensor-label transport for the native geometric lower operator
status: exploration
doc_type: structural-result
created: '2026-12-21'
basis_revision: 17c51ad02a992f68a709b3b3e21f5141006b032a
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Assemble the full W196 geometric lower action in the owned dilation frame.
actual_delta: ESTABLISHED full-domain map action and equivariant closure; complete finite-coupling descriptor inversion remains UNDETERMINED.
class_covered: Native zero-matter D2 real connection families Hom_SO3(W196,Ereal), rho1 rational frame and clock-dilation transport.
premises:
- explorations/conditional-build/d2-tensor-response-2026-12-21.md
- explorations/conditional-build/d2-frequency-connection-2026-12-21.md
- explorations/conditional-build/d2-native-lower-2026-12-21.md
source_bridge:
  status: conditional
  reason: Same reconstructed D2 operator; no SOURCE or W2 transfer.
kill_condition: Failure of this assembly would not establish native solution nonexistence.
---

# The lower operator now acts on whole tensor-labelled field families

**ESTABLISHED in the declared assembly scope:** an executable sparse formula for the native geometric lower operator on the entire finite space Hom_SO3(W196,Ereal), in the dilation frame used by B484. It retains both output-frame and input-label transport. Closure follows from the equivariant field construction, not from closing the eleven old point columns under a guessed matrix.

**UNDETERMINED:** the completed kernel/image descriptor with controlled inversion, the fixed-regulator mixed-response estimate, and nonlinear coupled convergence. Eight full U01 obligations remain open. U03 stays deferred; E1 is unspent/not ready. This result closes an assembly prerequisite, not L1 or L2.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; [method](../../lab/methods/source-native-comparator-routing.md). K95 held; K77 control only. No SOURCE, grade, scientific matrix cell, ledger verdict, cap, bet, priority or physical-choice change.

```gu-typed-objects
result: full tensor-labelled native lower-action interface
carrier: Hom_SO3(W196,Ereal) with full real primary-minus Clifford-valued one-form output LAYER=ambient CHIRALITY=N/A
pairing: original ambient metric and own-wedge Hodge ON=connection-forms
real_structure: real coefficients in Clifford grades1,2 modulo4
grading: exterior Clifford grade, not particle count
action_owner: repository-construction -- unchanged zero-matter D2 Sw
target: actual geometric lower action MAP-TYPE=differential-operator
```

program_target: LB-CLASS; tier: T2; expected_delta: full native label transport; actual_delta: ESTABLISHED map action and closure, descriptor inverse open.

## 1. Registration and reused evidence

[Preregistration](../../lab/process/d2-label-transport-preregistration-2026-12-21.json) was published at `aeade144f` before new controls. E/R/U=.70/.05/.25, readiness-informed, one attempt, cap70 grouped controls. The run began December21 and continued across local midnight; its preregistered artifact identifier is retained.

B482 already identifies the full tensor-equivariant finite family and its analytic descriptor. B484 specifies the dilation frame, including both native and W* transport. B496 supplies eleven independently differentiated natural seed columns. B497 supplies the full native stationary background to certified accuracy. None supplies the executable geometric lower action on arbitrary maps in the full family.

Read-only readiness review identified two conventions that must not be conflated: fixed-label output differentiation versus the Hom-bundle connection, and radial parallel frames versus the owned dilation frame. This run uses the latter and does not silently replace it by a parallel frame.

## 2. Domain, labels and affine lifts

Use B496's point y*=diag(-1,4,9,16), its constant rational adapted tangent frame F, ambient Gram G, native normal n=d rho, and rho=-y^-1(dt,dt). Here rho=1 and q(n)=1/2. W=U* tensor U=End(U); label(i,j) means e^i tensor e_j, hence matrix unit E_ji, not E_ij.

Let H be the actual SO3 stabilizer at this anisotropic representative. Its generators are obtained from spatial base matrices A with A_ij=1/y_ii, A_ji=-1/y_jj. The full admissible value space is

    M = Hom_H(W,Ereal).

No eleven-column restriction or output-grade truncation is used. A sparse array stores all196 input columns and arbitrary coordinates of the full declared real output carrier. Membership in M is the three infinitesimal intertwining equations; H is connected. The callable `lower` assumes this membership; `invariant` checks it separately. Arbitrary sparse arrays can be passed to the formula, but lift independence is claimed only on M.

For every vertical frame vector U_a choose a clock-ray-preserving base generator A_a:

    A_00 = -U_00/(2 y_00),   A_0i=0,
    A_i0 = -U_i0/y_ii,
    A_ij = -U_ij/(2 y_ii),                 i,j>=1.

Then -A^T y-yA=U_a and 2A_00=n_a at rho1. For horizontal directions choose K_a=0, using translations. On tangent coordinates the affine differential is diag(A, U -> -A^T U-UA); conjugate it by F before using it as K_a. With Gamma_a the full B496 Levi-Civita matrix, define B_a=Gamma_a+K_a. Exact identities give

    partial_a G + K_a^T G+G K_a=0,
    partial_a G = Gamma_a^T G+G Gamma_a,
    B_a^T G+G B_a=0.                                  (1)

For horizontal directions partial_a G=0, so Gamma_a is itself skew. These statements refer to this frame; skewness is not assumed for a bare coordinate connection in an arbitrary frame.

## 3. Fixed-label output derivative

For a map f in M, extend it by the clock-ray affine action and time translations, with constant coefficients in B484's transported Hom frame. At t=0, rho1, differentiate its output with its original coordinate label w held fixed. Equivariance and the covariant connection give

    nabla_a^out f = rho_E(B_a) f - f rho_W(K_a),
    rho_W(K)w=Kw-wK.                                  (2)

Here rho_E(B) acts by -B^T on the one-form factor and the exterior-power action of B on antisymmetrized Clifford blades. Equation(1) makes this a derivation of the fixed-metric Clifford product. We do not pretend that an arbitrary non-skew map is such a derivation.

On column(i,j), the right-label term in (2) is

    -sum_b K_bj f_(i,b) + sum_b K_ib f_(b,j).           (3)

This is the derivative of orbit transport at fixed w, not an extra subtraction of the label Levi-Civita connection. The Hom connection would instead subtract its own input connection; confusing the two loses the B496 constant-label derivative.

The complete geometric lower map is

    G_W f = sum_a P(e^a) [rho_E(B_a)f-f rho_W(K_a)].    (4)

It includes radial frame transport: it is not merely the initial-face tangential operator. For exp(lambda t), the time symbol lambda P(dt) is added separately. Equation(4) is at rho1 with the output normalization of the original Hodge-raised operator, before kernel/image projections.

### Why the entire domain closes

The identity component of the clock-ray affine group is locally transitive on the rho>0 fibre region in use, with stabilizer H. Each f in M therefore has a well-defined equivariant extension; two representatives differ by H and give the same field family. Two choices of A_a differ by an isotropy generator J, changing (2) by rho_E(K_J)f-f rho_W(K_J)=0. This proves lift independence for every f in M, not merely tested seeds.

The original native geometric differential operator is affine-natural and preserves its real primary-minus carrier. Applying it to that equivariant extension yields another equivariant family. Restricting back to the representative proves G_W M subset M. Dilation transport is the same construction used in B484, so the resulting lower coefficients transport as the owned constant blocks. The finite-dimensionality and closure are structural facts; no enumerated complete basis or minimal cyclic family is claimed. The implementation is a formula on all columns, usable without building a dense matrix on M.

## 4. Direct regression against B496

Let I_y(alpha tensor v)=alpha tensor c_y(v) and r=P(n)^2 I_y. Under clock dilation phi_a, rho becomes a²rho and

    r_(phi_a y) = a^4 R_E(a) r_y R_W(a)^-1.

Thus s=rho^-2 r, not r itself, has constant coordinates in B484's transported Hom frame. At rho1, for each fixed coordinate label w, the product rule gives

    G_W(r|_(rho=1))(w) = D(r(w)) - 2P(n)r(w).                  (5)

The producer evaluates the complete196-column map and compares (5) coefficient-for-coefficient with all eleven stored B496 geometric columns. It independently checks the normal derivative identity

    (nabla_a n)_b = n_a n_b - sum_c (B_a)^c_b n_c.

The normal covector has dilation weight a²; its squared-symbol seed has weight a⁴. The first test harness mistakenly used twice the first weight in this last identity. The exact check failed immediately; the harness was corrected to the displayed identity before acceptance. No preregistered criterion or B496 certificate changed.

## 5. Exact controls and remaining assembly

The producer checks31 grouped identities. It authenticates all lifts, frame and metric identities, the natural inclusion's fixed-label derivative for every196 label and14 direction, the full seed's intertwining property, and exact B496 regression. It applies G_W twice without projecting onto a seed span, checks H-equivariance and real grades after each application, and tests linearity. Dropped right-label transport, dropped dilation correction, transposed label convention and a non-equivariant single-column control are detected.

The complete first and second outputs have6289 and2769 nonzero coefficient entries respectively. These are support counts, not ranks, dimensions, closure lengths or particle counts. The certificate stores the full seed and first output and a digest of the second; deterministic replay recomputes them. Closure of arbitrary members of M rests on §3, not these examples.

The next coefficient operator is h^-1 I+G_W+V_Tstar(h), plus the time and normal symbols. B497 supplies Tstar with certified error; B496 supplies V_T. This run does not evaluate or invert that full projected descriptor, bound its inverse, compute its original regulated response, or prove nonlinear coupled convergence. Those remain required for the active U01 goal.

## 6. Acceptance and continuation

Exact producer and deterministic replay pass31 controls. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-21-d2-label-transport-review.md) accepts the scoped result; its three wording clarifications are incorporated. Native process gates pass. E/R/U=.70/.05/.25; outcome ESTABLISHED at the stated map-action scope, Brier .155. No full U01 obligation added or closed. Counter498->499, LB329->330; Joint18/Merge18 unchanged. LC499 is due next; the next ordinary B continuation is controlled kernel/image assembly using this full map action and B497's background oracle. U03 deferred; E1 unspent/not ready.
