---
title: Native null geometry forces a resonant hidden fermion response
status: exploration
doc_type: structural-result
created: '2026-11-28'
program_target: BET-2PLUS1
tier: T1
expected_delta: Decide whether stationary nonlocal separation survives the actual native lower coefficients beyond the local graph exclusions
actual_delta: A null Clifford annihilator yields actual observed massless modes with nonzero same-frequency hidden forcing; no stationary Fourier complement admits these packets, while a secular history lift survives
class_covered: Existing completed weighted wedge/SE fermion reconstruction on the native K95 flat observed section, F=U=0 split connection, b=H density jet and inherited normal jets; every nonzero constant chiral weight pair; stationary Fourier graphs admitting the displayed complex smooth annular packets
premises:
- Native trace-reversed DeWitt normal metric and nonzero shape tensor, not a positive normal comparator
- Owned normalized-time operator and complete lower maps; no source-selected action or physical quotient
- Constant coefficients along the flat section; full complex Dirac carrier and ordinary coefficient L2 for packet estimates
- Spatial translation invariance of the proposed graph; its symbol is a finite linear map almost everywhere on the admitted inputs
source_bridge:
  status: conditional
  reason: Source claims effective low-curvature separation but selects neither this reference, its current/physical domain nor an exact stationary complement
kill_condition: A failed native coefficient, observation, resonance or rotation binding invalidates the exclusion; spectral overlap or a zero-frequency rank alone does not suffice
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Lane C retention only; no scientific matrix or ledger absorption
---

# A regular observed mode can drive a secular hidden response

**INTERNAL T1 ACCEPTANCE:** Two independent specialists and one hostile reviewer checked the final artifacts; 71 exact controls and six finite Lean cores support the stated calculation. The earlier review-service failure is retained in the acceptance history. The written geometric/PDE argument is internally reviewed, not fully formalized or externally certified. No scientific matrix or ledger verdict changes.

program_target: BET-2PLUS1
tier: T1
expected_delta: Test actual effective nonlocal separation beyond pointwise graphs.
actual_delta: Exact resonant forcing prevents stationary Fourier splitting; history lifts and a physical quotient remain open.

**ESTABLISHED (exact finite witness):** On this existing reference, native null geometry produces an observed plane-wave branch with a nonzero hidden response at the same frequency. Smooth annular packets give genuine L2 states with hidden amplitude growing linearly in time. The construction uses the actual trace-reversed normal metric, not an arbitrary block-matrix toy.

**RULED OUT (internally reviewed conditional class result):** A stationary spatial Fourier graph that splits the full hidden/observed evolution while admitting all the exhibited packets. Allowing an unbounded multiplier elsewhere does not solve its algebraic resonance equation. This is stronger than the previous pointwise-graph obstruction, but is not a bet-wide or source-level kill.

**NOT MODELED / UNDETERMINED:** Source-selected low-curvature scales, physical weak currents, norms and quotients, realized chirality/count, other connections and full source GU. Observed evolution already closes: the result does **not** show hidden-to-observed feedback. A physical quotient removing this hidden response is not excluded by literal observation, because that response lies in its kernel.

```gu-typed-objects
result: native resonant hidden response and stationary splitting obstruction
carrier: full complex Dirac S128; observed6S and hidden9S LAYER=ambient+observed BRIDGE=held-contraction-and-normal-jets CHIRALITY=S-FULL-DIRAC
pairing: coefficient Hermitian norms for finite algebra and L2 packet control; not a selected physical pairing ON=held_reference
real_structure: complexified K95 native DeWitt geometry; K77 and a physical real quotient not transferred
grading: temporal characteristic eigenspaces, not weak or family chirality
action_owner: repository-construction -- existing weighted wedge/SE reference, no new action
target: stationary Fourier lift of observed evolution into full evolution MAP-TYPE=intertwiner
```

> **GU-COMPARATOR-ROUTING — scope before inference.** This artifact borders generation/chirality comparisons. Its internal operator result is not evidence against the source-native 2+1 mechanism without the action/current/domain/count bridge. Read [source-native routing](../../lab/methods/source-native-comparator-routing.md).

## 1. Source, reuse and decision boundary

Basis `1d4ef34cef9e849c8af71f505bb01bfd641cbf26`. SC-CHI-01 (draft p52 after eq11.6), SC-CHI-04 (p64 iii), and SC-CHI-51/52 (TOE02:36:29/02:37:07) assert effective separation through the VEV/mass/low-gravity mechanism. SC-CHI-53's reconnection statement is belief-graded. SC-OP-04 (p46 eq9.16) supplies operator grammar; SC-OP-05 leaves southeast alternatives open. These do not require exact stationary complements. The [source custody audit](source-premise-custody-2026-11-25.md) already distinguishes the toy ambient R/4 from an unauthenticated observed scalar/current map: a flat base retains ambient curvature and nonzero II.

Reuse [normalized evolution complement](bet-2plus1-evolution-complement-2026-11-27.md): all nonzero constant chiral weights cancel from the complete normalized reference. Its six observed principal channels are equivalent to the hidden Clifford channel, but its first prolongation excludes every C1 pointwise graph. That does not settle a spatially nonlocal graph. The [weak-transport result](source-weak-action-transport-2026-11-13.md), §§4–5, already owns generic Schur and Duhamel bounds and their near-characteristic failure. We compute the native resonant coefficient missing from those generic estimates.

Graph/Riccati methods are standard; [Makarov–Schmitz–Seelmann, 1307.6439](https://arxiv.org/abs/1307.6439) emphasize their operator-domain hypotheses. We do not transfer their symmetric self-adjoint block theorem to this triangular reference. The necessary Fourier equation below follows directly. No world-novelty claim is made.

## 2. Null geometry supplies the witness

Let H have metric g=diag(-1,1,1,1), N=Sym²H*, and retain the native normal form

    B(n,m)=tr(g^-1 n g^-1 m) - (1/2)tr(g^-1 n)tr(g^-1 m).

For a nonzero null covector l, write xi=l^sharp and f_v(n)=n(xi,v). Inverting this trace reversal gives

    B^-1(f_v,f_w)=(1/2)g(xi,xi)g(v,w).

Indeed the ordinary symmetric-tensor inverse gives half the sum of the two contractions; its trace correction cancels the product g(xi,v)g(xi,w). With Q(v)=(1/2)c_N(B^-1 f_v),

    {Q(v),Q(w)}=(1/4)g(xi,xi)g(v,w) I.                 (1)

Thus the four Q_h span a totally isotropic four-plane when l is null. Independence follows from injectivity of v -> sym(xi tensor v). The usual exterior-algebra realization of a complex Clifford module gives common annihilator dimension2 in S32. This number is an algebraic spinor dimension, not a family count. The exact probe independently checks every coefficient of (1) for arbitrary l, then constructs a nonzero spinor by Q0 Q1 Q2 Q3 applied to a coordinate vector in S128.

Set b=l psi, scalar companion zero, with Q_h psi=0. In the native notation of the previous result,

    B_h= -sum_n gamma^n b(S_n e_h),
    A_n= sum_h gamma^h b(S_n e_h),
    G= sum_n gamma^n A_n,
    C_h=B_h-gamma_h G,  C_n=A_n-gamma_n G.

Here S_n=-(1/2)g^-1 n and the scalar lower row is zero. Consequently B_h=0 and G=+sum_h gamma^h B_h=0. The entire observed lower output vanishes; the hidden output A remains. Its normal Clifford trace vanishes, so it lies in the actual hidden kernel, rather than an incorrectly projected receiver.

There is also a direct nonvanishing proof. Impose c_H(l)psi=0 in addition to the four normal conditions. These five independent isotropic Clifford vectors have a common annihilator of dimension4 in S128. For such a nonzero psi,

    A_n=-(1/2)c_H(r_n)psi,  r_n(v)=n(xi,v),
    c_H(l) A_n=-n(xi,xi)psi.                           (2)

Some symmetric n has n(xi,xi) nonzero. Hence A is not in ker c_H(l), while im c_H(l) lies in that kernel. A same-frequency homogeneous hidden correction cannot cancel A. This proof and the probe's explicit witness are complementary; the probe's witness need not satisfy the extra horizontal annihilation condition.

## 3. Actual normalized Fourier resonance

Use the exact original six observed coordinates (u0,u1,u2,u3,x,h), with b_j=gamma_j u_j. The previous result supplies

    h_dot = H(k)h + B0 o,        H(k)=i alpha.k,
    o_dot = O(k)o,              O(k)=i A_o(k)+V0.

Hidden H acts on nine copies; alpha_i=-gamma0 gamma_i. All lower terms and time signs are retained. For l=(1,1,0,0), the explicit vector

    o=(gamma0^-1 psi, gamma1^-1 psi,0,0,0,0)

satisfies V0 o=0 and A_o(e1)o=o. Thus at k=r e1, r>0, O(k)o=i r o. The hidden characteristic projections are P±=(I±alpha1)/2, and the probe gives

    (P+ B0 o)_[hidden copy3, spin1] = 1/6 - i sqrt(2)/12 != 0,
    ||o||²=64/3,        ||P+ B0 o||²=32/3.             (3)

These are exact values in Q(i,sqrt2,sqrt3), not finite-field rank inferences. The projection uses the actual normal gamma kernel coordinates. Every constant nonzero chiral weight pair has the same conclusion by the already-proved complete time-normalization cancellation.

A stationary graph h=T(k)o requires

    T(k)O(k)-H(k)T(k)=B0.                              (4)

Apply it to o and then P+. Its left side is zero and its right side is nonzero by (3). Thus no finite linear T(k) can satisfy (4) on this input. This does not merely find an isolated zero-frequency defect.

The flat section, DeWitt form, shape tensor, F=U=0 split connection and density normal jet b=H are equivariant under spatial rotations acting on H, Sym²H and spinors. Rotations preserve the time normalization and contraction. A smooth local angular spin lift transports the witness to an open cone; radial scaling gives every positive magnitude. This suffices for a positive-measure obstruction without assuming a global eigenframe. Pointwise transport gives a witness at every nonzero k. A measurable Fourier multiplier finite almost everywhere on all these observed packets cannot evade (4) by being unbounded at other frequencies.

## 4. A genuine wave-packet solution, not a nonnormalizable plane wave

Choose a smooth cutoff chi supported in a compact annulus inside that angular cone, and use the rotated o(k). With zero initial hidden data, the exact solution is

    o(t,k)=exp(i|k|t) chi(k)o(k),
    h(t,k)=t exp(i|k|t) chi(k)P+ B0 o(k)
      + [exp(i|k|t)-exp(-i|k|t)]/(2i|k|) chi(k)P- B0 o(k). (5)

The hidden principal alpha are Hermitian in the stated coefficient norm, so P± are orthogonal. Parseval gives

    ||h(t)||_L2 >= |t| ||chi P+ B0 o||_L2.

The coefficient is nonzero and bounded away from zero relative to input on a sufficiently small angular patch. On the axis its squared ratio is1/2 by (3); continuity, rather than an unproved global norm invariance, supplies a patch bound. Every finite-time state is smooth and L2. The growth is secular, exactly linear in this component, not evidence of exponential runaway, a quantum ghost, or nonlinear breakdown. The nonresonant part stays bounded on the chosen annulus. No physical lifetime follows without units, scales, state/current and coupling selection.

Equation (5) is an explicit history-dependent lift. A split that depends on elapsed time can exist even though a stationary split cannot. The observed equation is autonomous throughout: the extension is one-way and nonsplit as a translation module. This is not a proof that observed histories require hidden feedback.

## 5. Controls, escapes and the next useful bridge

- Equal spectral values alone are insufficient: the owned common channel (0,0,0,0,v,10v) has V0=B0=0 and is an unforced massless observed branch. The probe retains it.
- A scalar shifted channel O=ik+mu, H=ik, B=1 has stationary lift T=1/mu for mu nonzero. Zero forcing also admits a split at resonance. These calibrate the necessary equation rather than importing a positivity model.
- Earlier exploration found a modular kernel and then an exact kernel of the raw horizontal lower map. Neither rank is the final proof: the explicit annihilator and coefficient (3) replace any characteristic-zero inference from a modular rank equality.
- Domains excluding the exhibited observed packets, time/history-dependent lifts, changed readout, other F/U or curved coefficients, independent barred maps and source-selected physical quotients remain distinct. A quotient killing the resonant hidden image is compatible with literal observation at this algebraic gate, since that image is observation-null. Gauge/BRST consistency is unproved.
- Approximate separation on a specified finite time interval is not excluded. Scaling a coupling to epsilon would make this response proportional to epsilon*t; that toy scaling is not a source-derived curvature identification or an adopted repair.

The most valuable remaining physical discriminator is the actual source current/quotient on this resonant image. Repeating local graph, constant-weight or generic Schur calculations adds nothing. The next ordinary B slot follows the already-recorded comparative kinematic-fit task. This lane-C result is not absorbed into a scientific matrix cell or physics ledger without a separate B derivation.

No action, physical state rule or choice family is adopted; the historical grouping remains10/4/net6/0 source-selected predictions. No source, canon or ledger verdict changes. The [probe](../../tests/program-focus/fermion_response_probe.py) has71 exact controls; [certificate](../../lab/process/fermion-response-certificates.json), [finite Lean core](../../Lean/GUFormalization/FermionResponse.lean) and [acceptance-status evidence](../../lab/process/bet-2plus1-fermion-response.json) distinguish exact algebra, written geometric/PDE proof, internal review and physical validation.

## Acceptance correction — 2026-11-28

Independent review corrected the displayed identity in §2 to G=+sum_h gamma^h B_h. The probe computes G directly; B_h=0, G=0 and the resonant receiver are unchanged. The final-hash acceptance record distinguishes internal mathematical/native/hostile review from external certification; the six Lean declarations check only the stated finite algebra cores. No physical state selection, source-required exclusion, or bet-wide kill follows.
