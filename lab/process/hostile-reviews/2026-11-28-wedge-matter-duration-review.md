# Wedge matter-duration: internal T1 review

Accepted after two noncontributing specialists and one hostile reviewer verified four frozen artifacts, scientific payload and seven dependency hashes. Reconnaissance contributors did not review acceptance.

| Reviewer | Role | Verdict |
|---|---|---|
| duration_ode_review | ODE inequalities, barriers and integration | ACCEPT |
| duration_gr_review | Gravity conventions and full metric variation | ACCEPT |
| duration_hostile_review | Counterexamples and source/reduction scope | ACCEPT |

All three independently checked the full trace/constraint/spatial rows, general-fluid conservation, positive-W threshold ordering, open endpoints, arbitrary EOS and density sign, F=0 and low-H limits. Negative W need not be monotone, but cannot reset a stage after an upward positive-threshold crossing. The NEC-violating long-history control proves density positivity is insufficient. GR and radiation controls are separate consistent classes. No required scientific correction followed review.

Root ran49 exact checks and identical replay, plus13 finite Lean cores. Reviewers checked hashes and content without claiming a fresh heavy execution. The initial Lean definition needed the noncomputable marker for real arithmetic; the corrected targeted project-root run passed. ODE integration and native physical applicability remain reviewed prose, not full proof-assistant certification.

Ceiling: a uniform contiguous epsilon[7/5,8/5] duration below0.827 e-fold in the declared leading positive-coefficient flatFLRW class with conserved total NEC fluid and fixed clock. This is not an empirical matter-era or source-GU verdict. Native stress/clock, retained parent and changed reference/curvature hypotheses remain open.

## Frozen hashes

- `explorations/conditional-build/wedge-matter-duration-2026-11-28.md`: `04ed3c67b2c2c3c542d359b3f5d27d13a12cf67468448844585a2a0136ba92d0`
- `tests/program-focus/wedge_matter_duration_probe.py`: `bdc5c2328dfb577da069e130693dd170fb238f17798ac531ecbc78d21b03b4c5`
- `Lean/GUFormalization/WedgeMatterDuration.lean`: `481d9d1fd26ca42da81f1e02bb0763b8a338c68e6e0349443c716c5a6523cabc`
- `lab/process/wedge-matter-duration-certificates.json`: `463e120a7d0d17d8003f00fbf2c0fe9f28fc5042247c59144f1d7768ff5ae3b2`
- `lab/process/wedge-matter-duration.json#scientific_payload`: `97856837a86c891263ea9a03facfafd71a70cbd0e55072bd512f801400d0721e`

Payload excludes only top-level status and verification.
