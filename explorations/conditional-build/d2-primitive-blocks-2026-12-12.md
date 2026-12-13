---
title: Local primitive D2 blocks and the geometric second-chain terms
status: exploration
doc_type: structural-result
created: '2026-12-12'
program_target: LB-CLASS
tier: T2
expected_delta: Supply formulation-labelled local weak metric/connection blocks and quadratic fermion source for U01
actual_delta: ESTABLISHED explicit local weak blocks and geometric response recipes; sharp native principal matrix and global U01 realization UNDETERMINED
class_covered: Existing D2 epsilon=1 chart, primitive base metric and ambient connection, independent bars; own-wedge zero-matter germ, compact local test variations
premises:
- explorations/conditional-build/d2-common-functional-2026-12-08.md
- explorations/conditional-build/wedge-shiab-action-recheck-2026-11-27.md
- explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md
source_bridge:
  status: conditional
  reason: The existing D2 member is conditional GU* K95; no SOURCE identification or physical state is supplied
kill_condition: No physical-class kill; test local differentiation consistency and completion of the declared blocks
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
---

# Local U01 calculation: the primitive field map belongs in the Hessian

program_target: LB-CLASS

tier: T2

expected_delta: local weak coupled metric/connection blocks and bilinear source, not a global response inverse.

actual_delta: ESTABLISHED local weak-block completion under the preregistered scope; sharp strong symbols and global realization remain UNDETERMINED.

**GU-COMPARATOR-ROUTING:** Classification: `INTERNAL_STRUCTURAL_ONLY`; [lab/methods/source-native-comparator-routing.md](../../lab/methods/source-native-comparator-routing.md). W2, printed equations, independent duals and physical adjoints remain different constructions. No norm is named energy.

Basis `40c27302169a48ff3b6c76c7ba3b1a79d1813a6e`. Joe's retained Go selects the local U01 calculation; [criteria and forecast](../../lab/process/d2-primitive-blocks-preregistration-2026-12-12.json) published at `58378fe67` before computation. Target is the non-cell prerequisite U01/OPEN-HESSIAN, not a matrix decision. Counter346 is ordinary B; next LC trigger347. No unfinished Tier1 acceptance is recorded. No D/E or exterior wave is reset or consumed.

```gu-typed-objects
result: local weak second variation and explicit geometric response recipes of the existing D2 candidate
carrier: g on X4, varpi and independent E1920 spinors/dual rows on Y14; epsilon=1 fixed local chart LAYER=ambient CHIRALITY=S-FULL-DIRAC
pairing: native real trace/top-form functional and w times independent dual contraction ON=compact-local-test-variations
real_structure: held K95 real geometry and primary-minus connection class, independent complex bars
grading: exterior degree, primitive field jets and matter amplitude; no physical particle count
action_owner: repository-construction -- unchanged D2 Sw+SF
target: weak local Frechet blocks and quadratic source MAP-TYPE=intertwiner
```

## 1. Fixed class, background and limits

Use exactly [D2 §§1–5](d2-common-functional-2026-12-08.md):

    S_D = S_w + Re integral w barChi D Chi,
    T=varpi, B=A0[g], AF=spin(nabla_split[g])+T, epsilon=1,
    w=rho0 dmuG/d14z, rho0=sqrt(|det g|/|det y|).

Primitive perturbations are u_i=(p_i,t_i), p_i=p_i(x) symmetric on X, t_i=t_i(x,y) in the declared connection real form. The t_i are held coefficient perturbations in the stated moving orthonormal spin trivialization; its constant primary-minus form fixes the connection real tangent class. Matter/dual variables are independent. No arbitrary ambient metric variation is substituted for p. The existing epsilon=1 chart is retained; this is not an ungaugefixed epsilon constraint analysis.

The background is constant Lorentz g0 downstairs, with the **own-wedge** invariant stationary germ Tstar(h) and zero matter, for sufficiently small |h|. The displayed differential formulas hold on the full local chart before specializing T=Tstar. Its coefficients are explicit functions of background fields/jets; no numerical stationary seed or finite-h spectral data are supplied. In particular the two certified W2 roots/sheets are **not** backgrounds for this calculation. Their D2 transfer remains UNDETERMINED. No result at kappa12 follows from the germ existence theorem.

Use the existing fixed compact product regulator and smooth interior test variations. The resulting metric row is a base covector after fibre integration. This test core is not an admitted history class or a new boundary law. No moving-face, corner or infinity flux is discarded to claim integrable generators. The separately authorized finite-h exterior follow-up remains unspent.

## 2. Explicit geometry responses, including second variations

All formulas below use ordinary coordinate differentiation and finite matrix operations. They specify local bidifferential coefficient maps; they do not invert a PDE. Subscripts 1,2,12 mean coefficients in R[s,t]/(s²,t²), with g(s,t)=g+s p1+t p2. Thus 12 is the mixed derivative, with no factorial. Products use the subset rule

    (UV)_I = sum_(J disjoint K, J union K=I) U_J V_K.

For a matrix M, its inverse N has

    N1=-N M1 N,   N2=-N M2 N,
    N12=N M1 N M2 N+N M2 N M1 N-N M12 N.             (1)

This rule, not an unresolved symbol deltaA0, is used throughout.

### 2a. Base connection and ambient metric

Write L_bcd(g)=partial_b g_dc+partial_c g_db-partial_d g_bc. Then

    Gamma(g)^a_bc = (1/2) g^ad L_bcd(g),
    Gamma_i = (1/2)[(g^-1)_i L(g)+g^-1 L(p_i)],
    Gamma_12 = (1/2)[(g^-1)_12 L(g)
                    +(g^-1)_1 L(p2)+(g^-1)_2 L(p1)].       (2)

Spatial derivatives commute with these variation rules. At constant g0 the first term of Gamma12 vanishes, not the other two.

In the symmetric-matrix fibre coordinates, C_mu=Gamma_mu^T y+y Gamma_mu and theta=dy−C dx. Let Q(C)=[[I,0],[-C,I]], and M(y)=diag(y,K_y), with K_y(v,z)=tr(y^-1 v y^-1 z)−tr(y^-1 v)tr(y^-1 z)/2. Then

    G=Q^T M Q,
    G_i=Q_i^T M Q+Q^T M Q_i,
    G_12=Q_12^T M Q+Q^T M Q_12+Q_1^T M Q_2+Q_2^T M Q_1. (3)

Q_i has only lower-left block −C_i. y and M(y) are fixed under primitive g variation, but their **coordinate derivatives are retained**. det Q=1 gives delta_g dmuG=0 at fixed y. With a_i=(1/2)tr(g^-1 p_i),

    w_i=w a_i,
    w_12=w[a1 a2−(1/2)tr(g^-1 p1 g^-1 p2)].               (4)

This is not the moving-section identity rho0(g,g)=1 and not the invariant-density replacement.

### 2b. Ambient Levi–Civita, split and spin connections

For coordinate indices I,J,K on Y, define the matrices

    (L_I(G))_JK=partial_I G_JK+partial_K G_JI−partial_J G_IK,
    Lambda_I=(1/2)G^-1 L_I(G).

Its responses are **explicitly**

    Lambda_I,i=(1/2)[(G^-1)_i L_I(G)+G^-1 L_I(G_i)],
    Lambda_I,12=(1/2)[(G^-1)_12 L_I(G)
        +(G^-1)_1 L_I(G_2)+(G^-1)_2 L_I(G_1)+G^-1 L_I(G_12)]. (5)

Choose a smooth local oriented, **block-adapted** orthonormal coframe e0(y)=diag(eH(y),eN(y)) for M(y), independent of g, with its existing local spin lift; e=e0 Q, E=e^-1. This is a computational bundle identification, not a new physical frame/state law. Its g responses are e_i=e0 Q_i, e_12=e0 Q_12; E responses follow (1). Derivatives in y of e0 are not set to zero. The frame connection is

    omega_I=e Lambda_I E+e partial_I E.                    (6)

For every I and J in {1,2,12}, evaluate its response by

    omega_I,J = sum_(A disjoint B disjoint C; union=J)
                  e_A Lambda_I,B E_C
                +sum_(A disjoint C; union=J) e_A partial_I E_C. (7)

The empty-subscript entries are the background quantities. Equations(1)–(7) explicitly evaluate the two metric response orders of the connection, including inverse-frame and derivative terms.

In this adapted frame P=diag(I4,0), N=I−P are constant. The split frame connection is

    omega_split=P omega P+N omega N.

This includes moving coordinate-projector contributions: in the coordinate frame Pcoord=E P e, the same formula is Pcoord Lambda Pcoord+Ncoord Lambda Ncoord+Pcoord dPcoord+Ncoord dNcoord. Omitting dPcoord would change the answer. Apply the fixed spin representation to omega and omega_split to obtain b_i,b_12 for B and c_i,c_12 for AF−T. These are linear spin-representation maps with the owner's fixed Clifford convention; equivalently spin(omega)=omega_ab gamma^a gamma^b/4 in an orthonormal frame. No equality of B and AF is asserted.

### 2c. Clifford, Hodge and insertion

Coordinate Clifford maps are gamma^I=E^I_a gamma^a and gamma_I=e^a_I gamma_a; use the already evaluated e/E coefficients. The metric Clifford 3-form Phi3 is its fixed antisymmetrized cubic product. Its first/mixed responses are the subset product rule on all three factors, including mixed e/E coefficients. Theta=*_G Phi3.

For any r-form alpha, the coordinate Hodge is given by the alternating tensor times sqrt(|det G|) and the product of r inverse metrics, with the usual 1/r! normalization. Since dmuG is g-independent here, **Hodge_i and Hodge_12** are obtained by replacing respectively one inverse metric by (G^-1)_i, or one by (G^-1)_12 plus each ordered pair of distinct factors by (G^-1)_1 and (G^-1)_2. No volume-response term is omitted in this primitive chart. Therefore

    Theta_i=Hodge_i Phi3+Hodge Phi3_i,
    Theta_12=Hodge_12 Phi3+Hodge_1 Phi3_2
              +Hodge_2 Phi3_1+Hodge Phi3_12.               (8)

Equations(1)–(8) supply the geometric second-chain maps. They are finite coordinate recipes for any smooth local background, not tabulated entries of a full stationary spectral matrix.

## 3. Bosonic weak blocks

Reuse the [corrected wedge action](wedge-shiab-action-recheck-2026-11-27.md) with its fixed real trace normalization. Let S=*_G, F=F_B, Y=D_B T, and

    R=FT+TF+(YT+TY)/2+(2/3)T³,
    L_w=tr(Theta R)+(kappa/2)tr(T S T).

Products are ordered matrix wedges. Define

    F_i=D_B b_i,
    F_12=D_B b_12+b1 b2+b2 b1,
    Y_i=D_B t_i+b_i T+T b_i,
    Y_12=b_12 T+T b_12+b1 t2+t2 b1+b2 t1+t1 b2.           (9)

There is no primitive t12. R_i follows Leibniz. Its complete mixed term is

    R_12=F_12 T+T F_12+F1 t2+t2 F1+F2 t1+t1 F2
       +(Y_12 T+T Y_12+Y1 t2+t2 Y1+Y2 t1+t1 Y2)/2
       +(2/3) sum over six ordered words in (T,t1,t2).     (10)

The local weak Hessian is

    H_B(u1,u2)=integral tr[
       Theta_12 R+Theta1 R2+Theta2 R1+Theta R_12
       +(kappa/2)(t1 S t2+t2 S t1+t1 S2 T+T S2 t1
                  +t2 S1 T+T S1 t2+T S12 T)].             (11)

Here S_i is the Hodge response acting on the one-form to its right. Setting both p_i=0 gives the connection block, one p_i=0 the mixed blocks, and both t_i=0 the metric block. The formal adjoint between the mixed blocks is with respect to the **real variational dual**, not a positive physical adjoint.

The terms containing b12, Theta12 and S12 cannot be thrown out merely because the primitive background is stationary. In schematic pullback notation,

    H_primitive = Dphi^* H_aux Dphi + (dL_aux) D²phi.

The auxiliary B and Theta rows are not independent primitive equations and generally do not vanish. Equation(11) includes the second term. This is a concrete distinction from merely differentiating the old frozen fermion matrix.

As a directly evaluated strong block, put K=D_B Theta and t=delta varpi. The connection Euler linearization at fixed metric is

    H_TT[t]=−{Theta,D_B t}+{K,t}/2+kappa S t
      −(2/3)[Theta(Tt+tT)+(Tt+tT)Theta−t Theta T−T Theta t]. (12)

On the compatible reference K=0; keep the general formula for differentiation. Its connection derivative order is at most1. No positivity or spectral sign follows.

For the base metric row, (11) defines the unique distributional differential on compact tests by integrating the p derivatives in x and integrating coefficients over V_y. In components, if the density depends on base jets g_(alpha),

    E_g= sum_alpha (−partial_x)^alpha integral_Vy
                         partial L/partial g_(alpha) dy.  (13)

There is no independent pointwise ambient-metric equation. No fibre boundary integration is needed to justify (13). A fully expanded, cancellation-resolved native principal matrix is not exported by (11)–(13).

## 4. Fermion rows and the evaluated quadratic source recipe

In coordinates, with nabla_I=partial_I+AF_I on spinors, put

    Z_IJ=nabla_I zeta_J−nabla_J zeta_I,
    (D Chi)_J=gamma^I Z_IJ−(1/2)gamma_J gamma^K gamma^I Z_IK+nabla_J nu,
    (D Chi)_scalar=G^IJ(nabla_I zeta_J−Lambda^K_IJ zeta_K
                            +(partial_I f0)zeta_J)
                      −(11/12)gamma^I nabla_I nu.          (14)

This retains the owned weighted codifferential sign and all four completion blocks. f0=log rho0, and f0_i=a_i. Let c_i be the split spin-connection response from(7). The metric vertex V_i is explicitly the following substitutions in(14):

- Replace Z_IJ by c_i,I zeta_J−c_i,J zeta_I in the terms linear in Z.
- Add gamma_i^I Z_IJ and replace each of the three gamma factors in the cubic product in turn by its response from(8)'s Clifford recipe.
- Replace nabla_J nu by c_i,J nu in the last top-row term.
- In the scalar row add (G^-1)_i^IJ times the old parenthesis, and G^IJ times `c_i,I zeta_J−Lambda_i^K_IJ zeta_K+(partial_I a_i)zeta_J`.
- Add −(11/12)[gamma_i^I nabla_I nu+gamma^I c_i,I nu].

Thus V_i is specified by (1)–(8),(14), not left as delta_gD. For a connection perturbation t, substitute c_i→t and set geometric/weight responses to zero, recovering the already authenticated V_t=sum A^I diag15(t_I).

At zero matter the linearized Hessian has bosonic block(11), independent fermion/dual block wD and its integration-by-parts dual, and **zero** boson–matter mixed blocks. For first-order matter chi,bar_chi the first nonzero source is instead

    J2[p,t]=Re integral w bar_chi [V_p+V_t+a_p D] chi.     (15)

The order-two bosonic response equation, if the free homogeneous bosonic input is held zero, is H_B q2=−J2. No solution or inverse of that equation is constructed here. At an on-shell unbarred input D chi=0, the weight term vanishes in the value of (15), but must not be deleted from its off-shell variational definition. The closed state/domain and current questions remain separate.

## 5. Derivative orders: conservative bounds, not class membership

The explicit dependency chain gives G,e algebraic in (g,partial g), Lambda and B/split at most second base-metric jets, and F_B at most third. Sw has metric density jets at most3 and connection jets at most1. General Euler counting therefore gives the safe bounds H_gg<=6, mixed blocks<=4, while the direct calculation(12) sharpens H_TT<=1. These are **upper bounds**, not assertions that sixth/fourth derivatives survive. Antisymmetry and natural-lift identities may cancel leading terms. The fermion operator is first order in matter, with metric coefficients at most second base-metric jets; J2 is its explicit weak source, not a new stress-energy interpretation.

The sharp coupled principal-symbol orders and nonzero leading coefficients remain **UNDETERMINED** until the native contractions and base integrations by parts are resolved. As the [order dispatch](../../lab/process/d2-order-dispatch-2026-12-12.md) already states, C membership also requires the governing order convention and other membership conditions. This calculation neither selects that convention nor rules D2 in or out.

## 6. The three framings, without a new queue

1. **Boundary energy — attach/defer.** The [keystone checkpoint §3](../../lab/process/keystone-checkpoint-2026-12-12.md) already names the observed charge, admissible spinor problem, energy conditions and exterior/domain identity. Not all existing exclusions are local: stationary-measure and preparation statements have different premises. A boundary energy theorem is not supplied by internal transmission cancellation or this weak Hessian. No new literature claim about Boulware–Horowitz–Strominger is used; the exterior remains separately scoped.
2. **Observer choices as gauge — adapt/attach.** Reuse [interpretive triage](../../lab/process/interpretive-ideas-triage-2026-12-11.md), atlas and rule ledger. Section/clock/scale changes need their actual intertwiner and common readout class; changing density convention changes the action. The local blocks retain those responses but do not derive gauge generators or useful invariant readouts. No covariance-based selection rule is adopted.
3. **Positive classification and benchmark — attach, distinguish.** Coverage/necessity remains the class-level question; these blocks supply a construction prerequisite. BET-JOINT-WITNESS already starts from a fixed working comparator/minimal pair. A successful toy witness would test joint compatibility, not by itself calibrate the whole research pipeline. A known-answer/held-out process benchmark would need separately frozen scoring and comparison criteria; none is started here.

## 7. Verification and closeout

[Probe](../../tests/program-focus/d2_primitive_blocks_probe.py) and [certificate](../../lab/process/d2-primitive-blocks-certificates.json) retain the free-word mixed Hessian and connection-row polynomials, plus exact rational coordinate controls. Native 14D triangular geometry, inverse responses, base Christoffel mixed variation, projectors, fixed-fibre density and selected degree2/3 Hodge minors are checked. The general Hodge rule and metric-vertex rule are analytic product identities, not a claim of exhaustive finite coefficient coverage. A separate generic moving-coframe control checks frame reconstruction and coordinate/adapted split equality through mixed order and detects deletion of dP. It is not a native-curvature certificate. Thirty-three grouped controls pass; the generic coordinate-LC control is marked generic and is not a flat-ambient replacement for the native background. Omission controls detect loss of the second geometry term, inverse cross terms and density correction.

**ESTABLISHED:** the preregistered local weak-block and geometry-response recipe. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-12-d2-primitive-blocks-review.md) accepts this scope after clarifying the block-adapted frame and primitive real-form identification. Full U01 realization remains **UNDETERMINED**. Forecast E/R/U=.50/.05/.45, attempt1, scores0.455; this forecasts calculation completion, not GU truth. Scientific counter346→347 and LB215→216; the next scientific slot is due LC under the unchanged rule. No bet, D/E/exterior cap, matrix-cell/intersection, ledger verdict, grade, SOURCE or physical-choice change. No global domain, resolvent, stationary spectrum, generator classification, positive state or physical readout is supplied by this local calculation.


Observer/readout premise: all fields in the declared local primitive chart are retained, no positive view, autonomous detector or quotient is selected. Coefficient/current sources are variational covectors, not physical detectors. Linkage: U01/OPEN-HESSIAN gains the local weak operator and source recipes; OPEN-EXTERIOR, OPEN-COMMON, requirements(i)–(iii), class-C membership and SOURCE keep their existing UNDETERMINED scopes. The five-line generator/interface obligations are not discharged.

**Plain English:** we now have explicit local formulas for how the connection and base metric respond together, including the first fermion source. The metric dependence of the frame contributes extra second-variation terms that a frozen-operator calculation misses. This supplies a concrete local part of U01; it does not supply its global solution or physical boundary/state law. After the due LC slot, the most informative continuation of this object is to resolve the sharp native mixed principal blocks and their cancellations, using these same formulas rather than restarting the variational setup. The separately authorized exterior estimate remains unspent.
