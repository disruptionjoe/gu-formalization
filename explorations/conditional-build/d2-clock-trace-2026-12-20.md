---
title: Actual D2 clock traces retain the native current and extend through a matching face
status: exploration
doc_type: structural-result
created: '2026-12-20'
basis_revision: f1a50d13828b7a80fc57326602b140843d8f4cef
program_target: LB-CLASS
tier: T2
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Authenticate the normal-current quotient and actual local transmission of the Gaussian trace family.
actual_delta: ESTABLISHED nondegenerate restricted image current and unique same-profile local continuation with matching primitive jets; full domain UNDETERMINED.
class_covered: Actual zero-matter homogeneous small-h D2 branch; G0-invariant imaginary tangent sector, timelike dt locus, nonnull fibre-normal rho face, Gaussian Fourier whole-time profiles.
premises:
- explorations/conditional-build/d2-clock-synthesis-2026-12-20.md
- explorations/conditional-build/d2-clock-mode-2026-12-20.md
- explorations/conditional-build/d2-schur-current-2026-12-19.md
- explorations/conditional-build/d2-normal-kernel-2026-12-16.md
source_bridge:
  status: conditional
  reason: Actual restricted linear interior traces, not a physical boundary domain or SOURCE identification.
kill_condition: Failure of pairing restriction or actual trace/current transfer in this class; no global or source kill.
---

# Actual traces carry flux and glue locally

**ESTABLISHED:** the free image variables of the owned actual D2 clock solutions carry a nondegenerate alternating normal current. Matching the same whole Gaussian time profile on the two sides of the same local fibre face gives a unique analytic continuation within the inherited Gaussian Fourier class, with matching primitive jets. On the doubled finite image-current quotient, the matching diagonal is maximal isotropic.

This is an actual local solution/trace adapter, not merely formal jet matching. It does not select a physical boundary domain, prove positivity, or complete the exterior. Full L1/L2 and the eight identified U01 obligations remain **UNDETERMINED** as scoped in the convergence owner; no atomic obligation closes.

GU-COMPARATOR-ROUTING: Classification: `INTERNAL_STRUCTURAL_ONLY`; see `lab/methods/source-native-comparator-routing.md`. The finite matrices below are verification controls, not native operators or an alternative action. K95 held; K77 unused control. No SOURCE, grade, matrix-cell/intersection, ledger verdict, cap, bet, priority or physical-choice change.

program_target: LB-CLASS; tier: T2; expected_delta: actual trace/current compatibility; actual_delta: ESTABLISHED in declared restricted class.

```gu-typed-objects
result: native current on actual Gaussian traces and local identity transmission
carrier: G0-invariant imaginary primary-minus connection tangent fields, fixed basic metric and zero matter LAYER=ambient CHIRALITY=N/A
pairing: inherited real trace/Hodge mass pairing and primitive alternating normal current ON=connection_coefficients
real_structure: imaginary Clifford sector with real coefficient coordinates
grading: normal kernel/image, not physical polarization or gauge quotient
action_owner: repository-construction -- unchanged D2 own-wedge small-h zero-matter stationary branch
target: actual local traces on a fibre-normal face MAP-TYPE=pullback
```

## 1. Selection and exact new content

B428/LB276 follows LC427 under the unchanged rule. No unfinished Tier1 was identified. The current class-wide hosting alternatives still lack their owned bridge, so this is LB-CLASS U01/L1 continuation. It supplies a restricted actual trace adapter; it cannot change a physical matrix cell or intersection. L2's real-metric sector stays separate.

[Clock synthesis](d2-clock-synthesis-2026-12-20.md) owns actual Gaussian-profile solutions; [Schur current](d2-schur-current-2026-12-19.md) owns formal current pullback and jet reconstruction; [normal kernel](d2-normal-kernel-2026-12-16.md) owns semisimplicity on the whole native coefficient carrier. Those results are reused. What was not supplied was nondegeneracy after compact isotropy restriction, and the resulting current/identity-matching statement on this **actual** trace family. No new rank census or exterior calculation is performed.

[Preregistration](../../lab/process/d2-clock-trace-preregistration-2026-12-20.json), published at `4ce393fe1` before controls: E/R/U=.80/.03/.17, verification-informed. One trace family, at most40 grouped controls, no second sector or boundary realization. The rho face is the existing analytical interface for local extension; this run does not identify it with the capped exterior face.

## 2. Native pairing survives the compact isotropy restriction

At a clock representative let V be the real imaginary primary-minus connection coefficient space and W its symmetric nondegenerate native mass pairing. No positive replacement of W is made. Its nondegeneracy in this sector can be checked in the owned Clifford blade frame: the allowed imaginary grades0,3 mod4 have diagonal nonzero real trace squares, distinct blades are trace-orthogonal, and the form-slot metric is nonsingular. Equivalently the owned coefficient-conjugation is an isometry and its eigenspaces are W-orthogonal and nondegenerate.

The clock owner's stabilizer is the compact group SO(3) (or its compact spin lift, acting by conjugation on connection coefficients). It preserves the imaginary carrier, W and the normal symbol P=P(d rho). This is the action-owned form/Clifford naturality at a point fixed by that stabilizer. Let E=V^SO(3), and average its representation over normalized Haar measure:

    H = integral R(g) dg,     H²=H,     im H=E.

Since R(g) preserves W, inversion invariance of Haar measure gives H^t W=W H. If e in E is W-orthogonal to E, then W(e,v)=W(e,Hv)=0 for every v in V. Nondegeneracy on V implies e=0. Thus **W restricted to E is nondegenerate**. Compactness and preservation of W are both essential hypotheses, not consequences of invariance alone.

The current is the owned alternating bilinear form

    J_n(u,v)=W(u,Pv),       P^t W+W P=0.                 (1)

Its overall inherited scalar normalization and face orientation do not affect rank. Because P commutes with the compact action and has semisimple zero, the owned kernel/image splitting restricts to

    E=E0 direct-sum E1,    E0=E intersect ker P,
    E1=E intersect im P=im(P restricted to E).           (2)

The last equality follows either by commuting the algebraic spectral projectors with H or by averaging a preimage. W(E0,E1)=0 follows from skew-duality. Consequently W is nondegenerate on each summand, P is invertible on E1, and

    rad(J_n restricted to E)=E0,
    J1=J_n restricted to E1 is nondegenerate alternating. (3)

The nonzero invariant image witness in the clock owner ensures E1 is nonzero. Hence its real dimension d is even and at least2. No numerical d or physical degree-of-freedom count is asserted. This is a current quotient of coefficient traces, not a quotient by proved gauge transformations.

## 3. Evaluate the current on actual solution traces

Use the clock-synthesis owner's notation: a=i0 q+i1 r, with moving analytic kernel/image frames, and

    q=R0(rho)r+R1(rho) partial_t r,
    partial_rho r=F0(rho)r+F1(rho)partial_t r
                              +F2(rho)partial_t² r.    (4)

Every coefficient is the actual one, including orbit/frame transport and lower terms. For r0 in the owned Gaussian Fourier class X_a, the synthesis theorem gives an actual analytic solution on a common rho collar, with all independent coupled tangent rows satisfied in this imaginary sector.

For any two such variations, (3) implies on rho=rho0

    J_n(a1,a2)=r1^t J1(rho0)r2.                         (5)

The reconstructed kernel coordinates and their time derivatives have not been discarded from the fields or other faces; they drop out of this **normal** current because E0 is exactly its radical. Metric and matter variations are zero here, so the inherited primitive current restricts to the connection current (1); there are no mixed metric-current terms to suppress. Statements about lateral faces still require the full reconstructed fields.

Equation(5) is not vacuous on actual solutions. Any a,b in E1 can be realized at a chosen time on the face by r1(t)=f(t)a and r2(t)=f(t)b, where f is a real Gaussian with sufficiently rapid Fourier decay and f(t0)=1. These lie in X_a after choosing that decay parameter. Choose a,b with a^t J1 b nonzero. Their actual reconstructed solutions then have nonzero normal pairing at that point. This demonstrates a genuine flux-carrying family, without claiming a positive flux or a conserved positive norm.

No integral over a noncompact G0 orbit or whole fibre is taken. This is the local current density/normal coefficient. There is no inferred finite total charge, current conservation after dropping side flux, or physical symplectic state space.

## 4. Actual matching and its precise maximality statement

Take the same native background, frames and coefficients on two adjacent pieces of the **same** local collar. On each use the actual Gaussian solution class. Matching the whole r0(t) profile on rho=rho0 matches q0 by(4), since tangential derivatives of an identical profile agree. The common Fourier propagator then supplies one analytic solution through the face, whose restrictions are the two solutions by the owned uniqueness theorem. Conversely a single such solution has identical traces from both sides.

Every finite primitive jet required by the inherited current or identity-transmission relation agrees: normal derivatives follow by differentiating(4), tangential derivatives from the common analytic profile, and moving coefficients are identical. No frozen inverse or unprolonged substitution is used. This is stronger than matching formal arbitrary jets because these jets belong to actual solutions. Matching values at one time would not suffice; the datum is a whole time profile. Across repeated adjacent collars the statement is local wherever the inherited coefficient and Gaussian estimates apply, not an unlimited continuation theorem.

There is also a finite pointwise statement. On E1 plus E1 give the two faces opposite orientations and form J1 direct-sum (-J1). Its diagonal

    Delta={(r,r):r in E1}

has zero pairing and dimension d, exactly half the nondegenerate doubled dimension2d. More explicitly, (a,b) is orthogonal to every(r,r) precisely when J1(a-b,r)=0 for all r, hence a=b. Thus Delta equals its own orthogonal complement: it is maximal isotropic in this **finite image-current quotient**. Actual matched profiles realize every diagonal value at a point.

This does not assert maximality in the full primitive boundary jet space, classify the radical of that space, or impose a one-sided Lagrangian boundary condition. Opposite-face current cancellation is the inherited identity-transmission mechanism, now authenticated on actual fields in this restricted sector. We have not selected a new boundary realization or completed the exterior domain.

## 5. Verification, remaining work and accounting

[Probe](../../tests/program-focus/d2_clock_trace_probe.py) and [certificate](../../lab/process/d2-clock-trace-certificates.json):17 exact grouped controls. A finite cyclic invariant-pairing descriptor checks averaging, nondegeneracy, semisimple splitting, the current radical and doubled diagonal. Noninvariant-pairing and noncompact null-fixed-space countercontrols show why the hypotheses matter. A derivative-bearing reconstruction checks normal-current independence and catches the false inference from one-time value matching and the omission of moving coefficients. These controls are not the SO(3) native assembly; the native conclusion is the general proof and owned premises above.

Prior clock-mode and synthesis probes are replayed as inherited evidence, not counted as new discoveries. [Independent T2 review](../../lab/process/hostile-reviews/2026-12-20-d2-clock-trace-review.md) and native process gates are required before acceptance. No Lean or external-expert certification is claimed.

**Next ready L1 question:** improve or explicitly evaluate the actual reduced frequency bound on this sector, or obtain a controlled larger solution domain. This trace/current result alone does not remove the Gaussian assumption or construct base-Cauchy evolution. Full real-metric L2, physical admission, global trace maximality and E1 remain separate. A new restricted trace fact is not an extra atomic U01 obligation.

Postflight: counter428->429, LB276->277; bets unchanged (Joint10/24, PositiveMerge9/24). Eight U01 obligations remain (zero added, zero closed); E1 unspent, U03 deferred. No cell/intersection/shrinkage, ledger verdict, SOURCE, cap or priority movement. December26 checkpoint unchanged.
