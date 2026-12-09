---
title: Native John shifts exclude fixed full-polarization stable-cone support
status: exploration
doc_type: structural-result
created: '2026-12-08'
program_target: LB-CLASS physical-state requirements
tier: T1
classification: INTERNAL_STRUCTURAL_ONLY
expected_delta: Test whether a fixed support-only ambient fermion domain can preserve the actual John interaction family while excluding negative principal frequencies.
actual_delta: RULED OUT fixed full-polarization stable-cone ambient support invariant under the declared native John shifts; exact negative spatial orbit and primary-minus reality verified. No coupled spectral verdict.
class_covered: Frozen ambient K95 coefficient Fourier spaces H_S=L2(S;E1920), S measurable with positive Lebesgue measure, all polarizations at each allowed frequency, S contained almost everywhere in q_sp>=0. Fixed domain invariant under the two declared first-order John multiplier maps and conjugates. Prescribed connection coefficients, not a simultaneously backreacted physical solution or a completed base-only PDE.
premises:
- lab/process/john-support-orbits-preregistration.json
- explorations/conditional-build/john-view-transfer-2026-11-30.md
- explorations/conditional-build/native-graph-preservation-2026-12-01.md
- explorations/conditional-build/admission-local-jets-2026-12-08.md
source_bridge:
  status: conditional
  reason: The frozen ambient completion, full-polarization Fourier domain and permission of both independently prescribed John directions are not a SOURCE-selected common state/action/boundary realization.
kill_condition: Nonzero native shift vertices and a negative-square vector in their positive integer orbit exclude this fixed support-only stable-cone class. Polarized, moving, joint-state-selected and different domains are not exhausted.
---

# Two admissible connection modes defeat a fixed stable-support rule

program_target: LB-CLASS
tier: T1
expected_delta: Class-level interaction-preservation test, beyond local-current tangency.
actual_delta: Fixed stable-support class excluded; no coupled spectral verdict.

**GU-COMPARATOR-ROUTING: INTERNAL_STRUCTURAL_ONLY.** [Routing](../../lab/methods/source-native-comparator-routing.md). Coefficient task maps are not physical detectors. No new action, norm, preparation, background or physical selection rule is adopted. The result concerns a class of proposed joint-domain prescriptions, not the validity of CW connection admission itself.

```gu-typed-objects
result: native multiplier shifts and full-polarization support invariance
carrier: frozen ambient K95 E1920 Fourier fields on spatial R13 with separately prescribed John connection modes LAYER=ambient BRIDGE=owned-coefficient-adapter-only CHIRALITY=S-FULL-DIRAC
pairing: auxiliary coefficient L2 for the support domain, not energy ON=coefficient_fields
real_structure: complex fermions with conjugate-paired primary-minus real connection modes; no physical adjoint selected
grading: connection perturbation order and spatial versus spacetime frequencies
action_owner: repository-construction -- completed ambient principal matrices and printed John coefficient adapter; no common backreacted solution asserted
target: invariance of H_S under frequency-shifting native multipliers MAP-TYPE=intertwiner
```

## 1. Fixed question and reuse

[Preregistration](../../lab/process/john-support-orbits-preregistration.json) was published at `6a8d77e0c` before computation. Counter313 selects regular LB-CLASS, not LC. D2/3 and E2/2 remain unchanged. This is one structural successor, not a D3 dispatch or reopened packet.

The [previous result](admission-local-jets-2026-12-08.md) shows why an open full-polarization frequency band does not rescue a positive **pointwise** current graph. A positive nonlocal norm remained a legitimate control. This run asks a different question: can such a fixed support-only domain stay inside the real-principal region under the actual John shifts? No repeated norm or band-width census is needed.

Reuse: [John family and adapter](john-view-transfer-2026-11-30.md), [completed symbols and moving base graph](native-graph-preservation-2026-12-01.md). Existing strict John-product failures concern closure of connection transforms, and the resonant lattice concerns a different connection amplitude system. Neither is identified with this fermion-domain test. No LC result is absorbed into a scientific matrix row. No novelty is claimed for Fourier shift identities or elementary translation-orbit arguments.

**Observer premise:** every fermion polarization is allowed at each admitted spatial frequency; readout F is used only to certify that a native matrix is nonzero, not as an energy or detector. **Fixed outcome:** a nonzero invariant domain is ESTABLISHED if exhibited; exclusion of all domains in this declared class is RULED OUT; a missing native map is UNDETERMINED. Forecast E/R/U=.05/.85/.10 targets this class, not GU-wide odds.

## 2. The two native modes

Use orthonormal covector coordinates, ordered here as (0,1,2,10,4), with respective K95 signs (-,+,+,-,+). The owned John family is

    xi=(a-br, a+br, b-ar, b+ar, h),  h=+/-6,
    b0=theta6 gamma7-theta7 gamma6,
    T(xi)=(12-P(i xi))b0.

The two members fixed before computation are

    xi_A=(1,1, 2,2, 6),  (a,b,r,h)=(1,2,0,6),
    xi_B=(1,1,-2,2,-6),  (a,b,r,h)=(1,0,2,-6).

Both have spacetime square q(xi)=36 and spatial square q_sp=37. At kappa12 the strict all19 CW condition is q_sp>36; each has margin1. Direct native calculation checks (12+P(i xi))T=0, coefficient conjugation T(-xi)=conj T(xi), and the corresponding conjugate free residuals. The [owned primary-minus rule](native-john-real-form-2026-12-03.md) is anti-linear with gamma_I^sharp=(-1)^[r(r+1)/2] gamma_I. Fresh checks give real part grade1, imaginary part grade2, and T(xi)^sharp=-T(-xi) for each mode. Thus the real oscillating connection is skew in that owned form; coefficient conjugation alone would not prove this. These are actual linear connection modes, not separately constant quadratures and not a newly claimed nonlinear connection solution.

For raw metric weights d_a, let s_a=sqrt(abs(d_a)). The owned adapter is

    rho_a(T)=sum_I T_(a,I) s_a / product_(j in I) s_j gamma_I,
    V(T)=-sum_a N_a diag(rho_a(T)).

The full E1920 coefficient map V is nonzero for each of the four signed modes. Exact block witnesses are stored in the certificate. This needs **nonzero**, not injective or invertible, V: a full-polarization support domain allows an input vector on which V acts. The real quadrature12b0 is the same for both positive modes and is another control, but the proof retains the whole complex T and its conjugate, not a constant off-shell replacement.

Let p_A,p_B be spatial parts (delete only component0). Their sum has components

    v=p_A+p_B: v1=2, v10=4, all other spatial components0,
    q_sp(v)=2^2-4^2=-12.

This is the spatial symbol relevant to evolution in base time; q(xi_A+xi_B) is a different number. In raw-frame matrices the orthonormal symbol is Nhat(k)=sum_a k_a s_a N_a. Fresh full-carrier sparse Clifford multiplication verifies Nhat(v)^2=-12 I. No sign conclusion is imported from connection spacetime resonance.

## 3. A support-orbit theorem for every measurable S

Let H_S={u in L2(R^d;C^n): support uhat subset S almost everywhere}, with **all** C^n polarizations allowed. For a constant nonzero matrix V and nonzero shift p, define

    (K_p u)^hat(k)=V uhat(k-p).

Then

    K_p H_S subset H_S  iff  (S+p)\S has measure zero.             (1)

Sufficiency is the support formula. For necessity, if A=S intersect ((R^d\S)-p) has positive measure, choose a bounded positive finite-measure subset A0 and a vector w with Vw!=0. Take uhat=1_A0 w. Its image is nonzero outside S, contradiction. Bounded spectral subsets also put this test data in every finite Sobolev space, so a common first-order generator domain does not remove the witness. Smooth amplitude availability is unnecessary for this measurable theorem.

Apply (1) to the A and B multipliers. Iteration gives S+n v subset S modulo null sets for every integer n>=0. For almost every k in S, countably many null exceptions can be removed so all k+n v belong to S and to the stipulated stable region. But

    q_sp(k+n v)=q_sp(k)+(4 k1-8 k10)n-12 n^2 -> -infinity.        (2)

Explicitly remove C_n={k in S: k+n v not in S} and the translates B-n v of B=S\{q_sp>=0}; the countable union is null. This contradicts q_sp>=0 for every remaining k. Therefore S has measure zero and H_S={0}.

**RULED OUT in class:** any nontrivial fixed full-polarization Fourier domain contained in the real-principal cone and invariant under these two native multiplier maps. This includes an arbitrary measurable stable subset, not just an open cone, a rectangular band or a finite numerical truncation. No positive form was fitted or even assumed; the failure is dynamical preservation of the proposed support condition.

The same orbit also leaves any uniform finite bound on all normal frequencies, or on |k10| alone, because k10+4n is unbounded. It does not test a bound solely on the separate trace frequency k13. More generally, a fixed bounded spectral set cannot be invariant under even one nonzero translation with nonzero full-polarization multiplier. This is an auxiliary support statement, not a physical ultraviolet cutoff verdict.

## 4. What interaction preservation means here

The preregistered condition is invariance under the named interaction maps. It is also a necessary condition for a fixed H_S preserved by a finite Fourier-polynomial generator with these nonzero, distinct shifts and constant spatial differential/lower part. To see this, localize an input spectral support to a small ball so its finitely many distinct translated copies are disjoint; the offending output cannot cancel another shift or the unshifted part. The necessity argument applies on a finite-measure subset of S in that ball. Time phases exp(i omega t) are nonzero scalars and do not alter it.

For a formal connection expansion with a fixed, epsilon-independent H_S, preservation through second order implies the first-order preservation identity coefficientwise. Higher-order corrections cannot cancel a nonzero first-order component outside S. This does **not** prove that the specified two modes have a common nonlinear completion or that all joint physical histories may choose their amplitudes independently. A joint selection rule may forbid the pair, correlate fermions with the connection, or change the domain with epsilon/time. Those are outside the tested prescription.

Crucially, iteration of support inclusions is **not** a proof that one solution excites all orbit points. At each admitted output frequency H_S again permits every polarization; the argument may choose a different input vector for the next map. Products of the matrices along one trajectory can vanish. The exact nilpotent-vertex control demonstrates this distinction. No finite-strength backreaction spectrum, persistent growth rate or failure of every nonlocal norm follows.

## 5. Surviving classes and a base-space countercontrol

For a specified polarized fibre E_k, the correct invariance condition becomes

    V_p E_k subset E_(k+p) almost everywhere.                   (3)

If V_p annihilates E_k, no support propagation is forced there. The exact rank-one matrix control exhibits nonzero V with a nonzero annihilated polarization. Equation(3), plus free evolution, lower terms, all actual shifts and the common current/boundary law, is the next useful test once an owned E_k exists. No polarization is selected here.

A moving domain can also evade the fixed-S premise, but its transport and current must be supplied; saying it moves is not a positivity proof. A connection-dependent domain, discrete singular-support history space, or restricted family of admitted connection histories also requires a separate test.

The completed **base-space** equation on R3 used in the moving-graph and packet-transfer owners has no independently evolved normal Fourier labels. Restricting the present modes to the section drops their normal shifts; the sum of their base shifts is (2,0,0), with square+4. Thus this negative-orbit argument does not kill that base model or its auxiliary symmetrizer. An ambient-to-base domain bridge remains UNDETERMINED. This is a required scope check, not an optional interpretation.

| Question | Three-state result | Scope |
|---|---|---|
| Native free equations, strict CW admission and nonzero vertices for A/B | ESTABLISHED | Frozen linear connection and coefficient adapter |
| Fixed full-polarization stable-cone H_S preserved by these shifts | RULED OUT | Ambient spatial L2, nontrivial measurable S |
| Fixed bound on k10 magnitude or all normal frequencies preserved by the same pair | RULED OUT | Same full-polarization domain class |
| Polarized or moving physical domain | UNDETERMINED | Needs actual fibre map / transport and coupled preservation |
| This negative-orbit argument does not transfer to base-only evolution | ESTABLISHED | Normal frequency shifts are not its variables |
| One trajectory grows along the full orbit / backreaction instability | UNDETERMINED | Support closure is not excitation or a spectral bound |

## 6. Verification and decision

The exact probe checks the full on-shell John residuals, all19 margins, conjugate reality, native coefficient vertices and full E1920 sum-symbol square. Scalar orbit algebra and annihilated-polarization/zero/nilpotent/base-only controls supplement the written measurable-support theorem. Limited Lean verifies the polynomial/rank-control implications, not Fourier measure theory or a nonlinear PDE theorem. General support-orbit arguments are signature-independent once a negative spatial-square orbit direction exists; the displayed witness and adapter are K95-specific. No K77 rerun.

The scope does not require a stationary large-kappa background or fibre regulator. It requires the frozen full ambient coefficients and independent allowance of the two declared linear John directions. Lower smooth backreaction and a common global boundary realization are not evaluated. A failed witness would have stopped the proposed native application; a zero vertex or an annihilated polarization is detected by the controls.

**Linkage:** local-jet fullness previously obstructed a local current; this run independently obstructs interaction preservation of a fixed support-only stable region. It does not convert those into a universal positivity no-go. Next: an owned polarized-domain map satisfying (3), or an explicitly transported common domain/current—not another support cutoff. D3 remains gated and E exhausted; physical choices0, SOURCE/grades/priorities unchanged.

## Plain-English closeout

Two connection waves can each satisfy the owned CW condition while their interactions force a support-only fermion rule to allow frequencies outside the stable principal region. The issue is not how tightly the frequency band is drawn: no nonzero fixed full-polarization support of this kind works. A physical rule could still restrict which polarizations occur, correlate matter with the connection, or move the domain. The calculation does not show that one physical solution runs away, and it does not apply to the separate base-only model. It gives a sharper test for the missing rule: check the actual polarization transport under each native frequency shift.

Accepted internal T1: [review](../../lab/process/hostile-reviews/john-support-orbits-2026-12-08.md), [35-check certificate](../../lab/process/john-support-orbits-certificates.json), [probe](../../tests/program-focus/john_support_orbits_probe.py), [limited Lean](../../Lean/GUFormalization/JohnSupportOrbits.lean). Forecast RULED OUT scores .035, first registered fixed-support orbit attempt; no retrospective historical attempt total inferred. Counter313→314; LB190→191; bets and D/E caps unchanged.
