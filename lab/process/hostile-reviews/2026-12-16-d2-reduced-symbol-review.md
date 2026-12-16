---
title: D2 reduced-symbol specialist review
status: review
doc_type: internal-review
created: '2026-12-16'
---

# Independent internal T2 review

Candidate: [reduced coupled equations](../../../explorations/conditional-build/d2-reduced-symbol-2026-12-16.md), preregistration da5033bb2.

Read-only algebra/PDE specialist: ACCEPT after one wording correction, applied throughout: first normal order refers to the remaining connection amplitudes r, not the whole coupled equation, which retains metric derivatives up to third normal order.

Reviewed exact differential Schur reconstruction, derivatives of the inverse and varying inclusions, metric forcing, fibre integration, safe total-base bounds(6,4,4,2) and restricted base-normal bounds(4,3,3,1). The exact native witness P1 Pi P1 r=48r supports a nonzero tangential quadratic coefficient for sufficiently small nonzero h. Faithful complexification is legitimate. Native mass-skew and projector-dual controls corroborate the normal-order proof.

No material mathematical correction remains. The reviewer inspected the proof, probe and certificate but did not independently rerun the controls. Lead deterministic execution/replay passed30 grouped exact checks. Boundary reconstruction, admitted-domain well-posedness, canonical classification and positivity remain UNDETERMINED. No Lean or external-expert certification is claimed.
