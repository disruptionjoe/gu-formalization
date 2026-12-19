---
status: process
doc_type: internal-review
created: '2026-12-19'
---

# T2 review: D2 Schur current and trace transport

Read-only specialist `schur_current_review` accepts the [formal local bridge](../../../explorations/conditional-build/d2-schur-current-2026-12-19.md). No blocking mathematical correction was found. The reviewer made no edits or test runs; the lead serialized exact execution.

The projected kernel row is the actual variational q covector up to the nondegenerate restricted W pairing: native principal skew-duality plus semisimple zero gives kernel/image orthogonality. Hence E_q vanishes identically after reconstruction, not merely on reduced solutions. Pulling back the quadratic density and potential therefore omits no nonzero residual integration-by-parts term. Fixed-background inclusions may vary in coordinates; retaining their derivatives and C_h inverse derivatives is necessary.

The mixed X/Y caveat is correct and essential. A basic metric equation obtained after fibre integration cannot be used as a pointwise ambient equation. The current statement retains the original fibre-face/corner balance and does not establish a conserved base-slice norm. Prolonged boundary jets and a common potential representative are needed; arbitrary values-only data are not licensed.

The reviewer independently checked the native witness by hand. Normal flux vanishes since e0 wedge q=0. Only the Theta triple(0,4,5) contributes to the stated fibre pairing, giving−2. Both inputs are permitted real primary-minus c-negative grades. This is a coefficient witness, not proof those variations extend to coupled solutions.

Weakest reproducibility seam: the probe does not assemble the full mixed primitive potential or test the entire moving-projector system. Its scalar p(t,y) is unconstrained, unlike the native basic metric. Native applicability rests on inherited action/covector identities and the reviewed chain-rule proof. The lead made this limitation explicit, added the G0 covector identification and the one-triple hand derivation. The24 exact controls then replayed unchanged.

Acceptance is internal T2 only: formal variational-current and boundary-jet transport under the existing local quadratic reconstruction. Actual admitted solution/domain existence, evolution preservation, canonical constraints, positivity and integrable exterior generators remain UNDETERMINED. No outside or Lean certification is claimed.
