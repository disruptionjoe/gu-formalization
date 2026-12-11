---
title: Internal T2 review of the coupled normal-feedback criterion
status: review
doc_type: internal-review
created: '2026-12-11'
brief_version: '1.4'
---

# Internal T2 review

Basis `e0a19f3f0`, prospective criteria `cf99b725a`; reviewed the [candidate](../../../explorations/conditional-build/lc-feedback-2026-12-11.md), [probe](../../../tests/program-focus/lc_feedback_probe.py), certificate and prior LC owner. Read-only specialist review; no outside review or proof-assistant certification.

Five lenses: graph dynamics (PRINCIPLE/high), Banach regularity (PRINCIPLE/high), operator inequalities (PRINCIPLE/high), native-owner custody (DIRECT/high), adversarial controls (DIRECT/high).

Recommendation: accept with the invariant-graph qualification integrated before acceptance.

- Exact graph-normal identity retains -Dh partial_u f.
- Expansion follows from the symmetric-part estimate and minimum rate sqrt3.
- Approximate-graph comparison remains valid, becoming vacuous when its right side is negative. It does not establish expansion near an approximate graph.
- A closed infinitesimal normal cocycle requires d=0. Otherwise the linearized defect may couple amplitude variations. The candidate now states this explicitly.
- The conditional derivative criterion addresses omitted feedback, rather than repeating triangular graph existence. No native bound is supplied.

The reviewer inspected code and certificate but did not independently rerun the reported37 checks; the lead serialized exact generation and fresh replay. An initial probe assertion compared unexpanded symbolic expressions; expanding their difference corrected the assertion without changing the criterion or result.

Three-charge close: (1) no summary overreach at the conditional scope; never say native feedback is small; (2) printed K95 rate coordinates and auxiliary norm are distinct from D2 dynamics; (3) downstream dispositions none. Native flow, invariant graph, domain/derivative/residency estimates and physical quantum mass gap remain UNDETERMINED.
