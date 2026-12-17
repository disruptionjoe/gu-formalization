---
title: D2 face sign specialist review
status: review
doc_type: internal-review
created: '2026-12-17'
---

# T2 review

One independent read-only mathematical specialist inspected the [candidate](../../../explorations/conditional-build/d2-face-sign-2026-12-17.md), probe, certificate, preregistration, predecessor and source-routing instructions. No reviewer edits or probes; lead serialized exact verification.

**ACCEPT the T2 partial result**, subject to lead replay. D>0 gives g<0,x>1,A>0, so f>=0 and N<=0. Equality forces alpha=r=(x-1)/2, hence {b,c}={a,d}; the equality families force t2=0 or t1=0. Thus strict stationary feasibility forces N<0. The inherited coercivity, face reduction, axis positivity and singular-Hessian treatment support the equivalence of full-A nonnegativity with stationary-region infeasibility. The rational control is correctly excluded by its negative squared shift. No spatial ordering or physical conclusion is imported.

The reviewer requested removing ambiguity between dimensional a and normalized alpha in the machine-readable expressions. The lead changed the emitted f,A,B expressions to use the literal symbol alpha and regenerated the certificate. Deterministic replay passes all15 exact checks. The weakest inherited dependencies remain native-to-polynomial identification and aligned-shift positivity, which are explicitly cited rather than re-derived. No Lean or external certification is claimed. Full-A sign remains UNDETERMINED.
