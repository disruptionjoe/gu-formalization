---
title: Transverse resonant packets are bounded in a weighted input class without selecting their on-shell data
status: exploration
doc_type: structural-result
created: '2026-11-30'
program_target: BET-MASS-GAP
tier: T2
expected_delta: Decide a local packet estimate for the owned singular response and whether boundedness selects a prescription.
actual_delta: Fixed-output phase derivative 4/9 gives a uniformly time-bounded first quadratic response for compact Fourier H8 inputs; both temporal limits differ by a fixed resonant jump and boundedness leaves homogeneous shell data free.
class_covered: Selected complex frozen K95 low-Phi printed equation at kappa12, local smooth polarization charts at the owned H1 plus H1 to A1 resonance, compact Fourier H8 input amplitudes and smooth bounded homogeneous shell kernels.
premises:
- explorations/conditional-build/bet-mass-gap-singular-response-2026-11-29.md
- explorations/conditional-build/bet-mass-gap-resonant-return-2026-11-28.md
source_bridge:
  status: conditional
  reason: SC-ACT-02 p45 eq9.8 supplies equation grammar, not this K95 realization, weighted state space or shell prescription; source K77 remains open.
kill_condition: Failure of fixed-output transversality or the stated weighted estimate stops this packet construction.
classification: INTERNAL_STRUCTURAL_ONLY
target_claim: NONE-NOT-A-KILL
canon_verdict_change: none
matrix_or_ledger_effect: Nonabsorbed LC evidence only; no source, ledger, pillar or scientific cell verdict change.
---

program_target: BET-MASS-GAP
tier: T2
expected_delta: Local packet estimate, with the function-space cost explicit.
actual_delta: Bounded weighted packets survive; their asymptotic shell freedom remains.

# A pole in the kernel is not an unbounded packet response

**ESTABLISHED, conditional GU*:** the owned local distributional quadratic response defines a uniformly bounded-in-time spatial H^s packet map for the weighted input class below. **UNDETERMINED:** the corresponding ordinary unweighted Sobolev estimate, nonlinear closure, physical state selection or quantum mass gap. The old regular deletion-graph exclusion is unchanged.

> **GU-COMPARATOR-ROUTING — scope before inference.** `INTERNAL_STRUCTURAL_ONLY`; [routing](../../lab/methods/source-native-comparator-routing.md). Classical opposite-frequency mixing is not a quantum gap. No K77 or full-source transfer.

```gu-typed-objects
result: weighted packet estimate for singular quadratic response
carrier: selected complex K95 connection displacement LAYER=ambient BRIDGE=selected-low-Phi-printing CHIRALITY=S-FULL-DIRAC
pairing: auxiliary coefficient norm ON=frequency-amplitudes
real_structure: complex Fourier charts; reflected conjugate charts, not a selected physical real form
grading: A1/H1 algebraic modes only
action_owner: repository-construction -- selected printed equation
target: quadratic packet response MAP-TYPE=homomorphism
```

## Preflight, reuse and outcomes

Basis89e6f4087, counter191: due LC, MASS-GAP and COSMOLOGY tied at13 runs remaining; register-order selects MASS-GAP. Reuse the actual full-carrier numerator, nonzero receiver and simple-pole division; no spectrum or resonance census. `observer_readout_premise`: no global positive observer or self-sufficient partial view. `property_layer`: ambient coefficient packets, not physical probability, energy or records. Expected cost: one local chart and integral estimate. Outcomes: transverse phase plus a norm estimate gives a scoped survivor; failed transversality stops this chart; a free shell coefficient prevents selection credit. Strongest alternative is the already authorized John packet test, performed next with its own proof. LC is not absorbed as a cell result.

## 1. Fix output momentum before differentiating

Use the inherited phase Delta=wp(k)+wm(l)-wo(k+l). At the actual triad k=(21/2,6), l=(-3,-6), the frequencies are27/2,-9,9/2. The old derivative -8/9 held l fixed. For packet integration one instead fixes p=k+l:

    partial_k4 Delta|p = partial_k4 Delta - partial_l4 Delta
                      = -8/9 - (-4/3) = 4/9.                 (1)

Shrink to a compact chart where this derivative stays nonzero, the three frequency branches remain real and the other scalarizer factors stay nonzero. With the remaining12 k coordinates denoted sigma, (p,Delta,sigma) is a smooth change of variables. The measure Jacobian and all coefficient derivatives used below are bounded on this fixed chart. This is a time resonance with different group velocities, not a stationary phase in the input variable. The [space-time resonance framework](https://arxiv.org/abs/1102.1695) is the literature comparator; the proof here is elementary and local.

## 2. Precise packet class and bound

Let fhat,ghat have support in fixed compact13-dimensional frequency charts and belong to H^8 in those frequency variables. Smooth packets first, followed by density, suffice. H^8 embeds in C^1 since8>13/2+1. This is an additional spatial-moment/weight cost; it is **not** an estimate using only ordinary unweighted spatial H^s data.

Insert a fixed smooth joint cutoff chi(k,l) supported inside the chart. From the owned division write W=F pv(1/Delta)+V delta(Delta), where LF=-Delta Q. Take V a fixed smooth bounded bilinear kernel on the shell in ker L. Arbitrary tangential-distribution V from the older classification is **not** covered by this estimate. Push the remaining sigma integral into the vector amplitude A(p,Delta), including F, chi, fhat, ghat and the Jacobian. Extend it smoothly by zero to a fixed symmetric interval [-a,a]. The response is

    What(t,p) = exp(i wo(p)t) [ pv int_-a^a exp(it d) A(p,d)/d dd + C(p) ]. (2)

C is the pushed-forward V term. For each fixed V, with constants depending on V and the chart, we have

    sup_p (|A(p,0)| + ||partial_d A(p,.)||infinity + |C(p)|)
      <= C_chart ||fhat||H8 ||ghat||H8.                       (3)

To prove the uniform time bound, subtract A(p,0). The constant part of the principal value integral is2i A(p,0) Si(at). Splitting the sine integral at1 and integrating its tail by parts gives |Si(u)|<=3 for all realu. The remainder obeys |A(p,d)-A(p,0)|<=|d| sup|partial_d A|. Thus

    |pv int exp(it d) A(p,d)/d dd|
       <= 6|A(p,0)| + 2a sup|partial_d A(p,d)|.               (4)

Output p has fixed compact support. Plancherel with the bounded weight <p>^s gives, for every fixed real s,

    sup_t ||W(t)||H^s_x <= C_s ||fhat||H8 ||ghat||H8.         (5)

This proves a localized quadratic map. It neither sums higher perturbative orders nor proves a nonlinear admitted domain. A zero-cutoff edge, different polarization chart or additional shell requires its own control.

## 3. What boundedness does not choose

The subtracted integrand in(4) is L1 in d, so its Fourier transform tends to zero. Since Si(at) tends to +/-pi/2,

    exp(-i wo t) What(t,p) -> C(p) +/- i pi A(p,0), t -> +/-infinity. (6)

For smooth packets this holds pointwise and in L2_p by compact-support domination. The two reduced limits differ by **2i pi A(p,0)**, independent of C. Nonzero A(p,0) occurs for suitable localized polarizations: the owned residue is nonzero, and a sufficiently small patch prevents cancellation of a chosen nonzero component. Future cancellation chooses C=-i pi A(p,0); past cancellation chooses the opposite sign. These choices are realizable by V=-i pi F|shell and V=+i pi F|shell respectively, which lie in ker L because LF=-Delta Q. Both are bounded, and every C arising from a fixed smooth admissible shell kernel V is also bounded. Boundedness therefore supplies no arrow or unique prescription. No claim of physical causality follows from these Fourier signs. Persistent shell waves need not lie in spacetime L2.

## Postflight

ESTABLISHED: local weighted packet survivor and asymptotic jump. UNDETERMINED: unweighted sharp estimate, nonlinear closure, physical norm/causality and shell selection. No physical choice adopted; historical10/4/net6/0 unchanged. Counter191->192, MASS-GAP11->12. The next MASS-GAP discriminator is a source-constrained shell prescription or genuinely nonlinear domain estimate, not another pointwise pole or smooth-graph calculation.

`linkage`: printed P, actual Q and strict CW input core are shared with the prior bet; the same response exposes boundary freedom. No physical readout, record, positive current or gravity scale follows. `close_match`: standard transverse time-resonance cancellation; agrees at the local analytic level, no physical identification. Load-bearing native algebra OWNED; general Fourier estimate proved here using standard analysis; physical interpretation NOT MODELED. The exact certificate checks phase arithmetic, not the analytic theorem in Lean.
