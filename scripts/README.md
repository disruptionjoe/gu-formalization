# scripts

This folder holds repository tooling for contributors and scheduled local checks. These scripts
support reproducibility and review; they do not validate research claims by themselves.

## Live tools

- [`research_context.py`](research_context.py) - read-only entry view from
  `CURRENT-STATE.yaml` and the first complete level-two section of
  `VERIFICATION.md`, including grades and reproduction commands. Run
  `python3 scripts/research_context.py` from the repository root with
  `requirements.txt` installed (the reader uses PyYAML). It omits the accumulated
  summary and all but the lead of `next_condition`, explicitly labeled partial.
  It writes no files, keeps no cache, and does not select work or certify
  freshness. Read the full relevant state, remaining verification sections,
  source-routing rules, and exact artifacts before reusing a claim. The section
  is shown in file order; the reader does not infer which result is newest or
  most important.
- [`reproduce_all.py`](reproduce_all.py) - one-step Python certificate runner. Quick mode runs
  the tracked `tests/` certificates; full mode also includes paper candidate and draft
  certificates. Use `--tracked-only` for local or scheduled runs that should ignore unrelated
  untracked certificate work, `--list` to inspect the sweep without running it, and `-k SUBSTR`
  for a focused subset.

## Boundaries

- The public reproduction guide is [`../REPRODUCE.md`](../REPRODUCE.md).
- The computational certificate map is [`../tests/README.md`](../tests/README.md).
- Process gates, including the reproduction harness scope check, live under
  [`../process_gates/`](../process_gates/).
- A green script run means the selected certificates reproduced on the local machine. It does
  not change claim status, canon verdicts, public posture, or research truth.

## Frozen claims index (Tool 1)

`python scripts/claims.py build --basis HEAD --limit 200 --write` reads **committed Git blobs**, not working-tree science, newest filename dates in conditional-build first. `--limit 0` explicitly requests all exploration notes; other roots are not yet covered. JSONL begins with a generated provenance header, followed by one record per unambiguous literal claim. JSON is generated here, not a new editable science ledger. Regenerate it; edit only source owners. `scripts/claims-normalization.json` is the reviewed, reversible alias table (process vocabulary only).

Queries: `owns positivity`, `undetermined --requirement i`, `ruled-out`, `established`, `since <ancestor>`, `depends <owner-file>`. The existing reader also accepts `research_context.py --claims-topic <topic>`. Query output gives compact coverage; full exclusions and source hashes are in `lab/process/claims-parse-report.json`. Generated missing-object counts are distinct result-file mentions, not proof of causal blockage.

Failure modes: duplicate/malformed YAML is reported, mixed-status rows are rejected, unstructured prose/SURVIVES/INCOMPLETE is not promoted into three-state claims, unsupported escaped table pipes are reported, missing object/requirement/scope stays untyped. Explicit requirement tags only; thematic membership is never guessed. Unknown aliases stay visible in exact UNDETERMINED contexts. No long log is altered. Coverage gaps warrant a separately authorized metadata cleanup, not automatic repair.

Self-test: `python tests/process-tools/test_claims.py` (PyYAML as in existing research_context). Acceptance sample and manual alias-count comparison live in `lab/process/claims-acceptance.json`. Generated requirement summaries cap output below20KB and disclose omission counts.
