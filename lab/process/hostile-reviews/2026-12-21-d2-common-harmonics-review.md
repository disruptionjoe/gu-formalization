---
title: Independent T2 review of common native harmonic response
status: process
doc_type: review
created: '2026-12-21'
---

# Scoped acceptance after volume normalization correction

An independent read-only mathematical specialist reviewed the [candidate](../../../explorations/conditional-build/d2-common-harmonics-2026-12-21.md), preregistration and probe. Accepted the uniform linear CK normalization, analytic parameter dependence on the connected admissible wedge, nontrivial determinants and countable Baire avoidance. This is internal mathematical review, not an external or proof-assistant certificate. The reviewer did not run tests.

One required correction was integrated: Q_j is normalized by coordinate volume, so correction of a raw integrated residual uses [Vol(V_R) Q_j]^-1. The owner now retains that factor, and the probe includes both its correct inverse and the omitted-factor countercontrol. A second clarification retains the additional tangential derivative used when subtracting initial data to form the first-order forcing; a fixed Cauchy shrink controls it.

The strongest overclaim is extending simultaneous invertibility to a controlled infinite-frequency inverse or nonlinear coupled solution. The owner explicitly withholds both and supplies an unbounded-inverse countercontrol. The remaining forced/nonlinear common-domain lemma is named separately. The lead generated and replayed23 exact controls; symbolic matrix equalities were normalized before comparison. These checks support the finite algebra, not a computational proof of CK or Baire.
