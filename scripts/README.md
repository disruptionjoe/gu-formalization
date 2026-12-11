# scripts

This folder holds repository tooling for contributors and scheduled local checks. These scripts
support reproducibility and review; they do not validate research claims by themselves.

## Live tools

- [`research_context.py`](research_context.py) — read-only opening projection from
  current owner files: authority/scope, obligations, owned construction, changed
  paths, next action/dependency, then history on demand. Use
  `python3 scripts/research_context.py --task <owner-note.md> --since <decision-commit>`
  for a resumed task. Task excerpts are literal, not instructions or a selection.
  Missing typed blocks, unknown decision bases and changed dependencies require
  explicit expansion. `--full` retains the legacy complete live projection;
  `--full --history` includes dated history. Specialized `--target`, `--claim`,
  reuse and other queries retain their existing source checks. Requires PyYAML;
  writes no files/cache and does not certify freshness or choose work.
  Failure: invalid paths, unreadable metadata and unknown revisions fail visibly;
  incomplete owner prose is not completed by inference. Applicable instructions
  must still be read before an effect. Acceptance and limits:
  [`process-efficiency implementation`](../lab/process/process-efficiency-implementation-2026-12-11.md).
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

Literal missing-object extraction also accepts explicit table columns and labeled
spans inside the same UNDETERMINED claim. It keeps the quote, locator and extraction
origin; no neighboring paragraph, thematic assignment or new alias is inferred.
The normalizations remain the reviewed reversible mapping.

Self-test: `python tests/process-tools/test_process_efficiency.py` and `python tests/process-tools/test_claims.py` (PyYAML as in existing research_context). Acceptance sample and manual alias-count comparison live in `lab/process/claims-acceptance.json`. Generated requirement summaries cap output below20KB and disclose omission counts.

## Digest and requirement cards (Tool 2)

`python scripts/digest.py --since HEAD~30 --write` fetches origin, freezes origin/main, and quotes changed exploration/work-packet notes grouped by explicit packet pointers. `--since 2026-12-01T00:00:00Z` uses commit timestamps; `--basis SHA --no-fetch` is explicit historical/offline mode, never a freshness claim. Significance is always an unfilled human/model placeholder. Full commit/file inventory and parse errors remain in `lab/process/whats-new-digest.json`. Actual deltas, scopes, status tables and named remaining-work sections are verbatim; mixed outcomes are not collapsed. Forecasts are file-associated, not necessarily predictions of each extracted claim.

State cards read the frozen claims index and compare its input hashes. Only explicit requirement tags produce card entries; untagged claims stay unassigned. `requirement-state-drift.json` detects explicit claim-ID/status disagreements and stale inputs, but marks semantic prose comparisons UNDETERMINED instead of claiming agreement. It never edits `docs/positivity-physical-state-requirements.md`. Missing/invalid frontmatter, deleted notes, unknown Git ranges and unparseable dates are reported. The 30-commit acceptance inventory explicitly lists parse omissions and lack of inferred packet/requirement membership.

Self-test: `python tests/process-tools/test_digest.py`. Acceptance: `lab/process/digest-acceptance.json`; no scientific counter credit.
## Incremental process checks and declared verifier replay

`python scripts/process_lint.py --base <commit> --head HEAD --json` checks
new conditional-build results in a committed range: typed object declarations,
required metadata, valid forecasts/Brier scores, and a matching pending forecast
with a criteria source in a **strictly earlier commit**. It warns about lexical
absence/overclaim phrases; a warning is not a semantic judgment. `--staged`
checks index content before commit and explicitly reports that publication has
not happened. Committed-range mode flags dirty/untracked result files.

This is a narrow incremental check, not a substitute for required repository
validators. Existing global validator debt remains separately reported. Commit
order proves recording order, not when an agent actually performed a calculation.
No scientific grade or policy is generated by this tool.

```sh
python scripts/reproduce_all.py --verified-manifest scripts/verify-manifest.json --incremental
python scripts/reproduce_all.py --verified-manifest scripts/verify-manifest.json --fresh
python scripts/reproduce_all.py --verified-manifest scripts/verify-manifest.json --full
```

The verified mode executes **only explicitly declared `--verify` contracts**.
`--full` runs every declared safe contract freshly; it does not discover all
Python files. Unknown probes, missing dependencies, incomplete contracts and
unsupported argv fail closed. A cache hit is `CACHED_PASS` with
`freshly_executed: false`, never a fresh proof. Receipts and observed runtimes
live under ignored `_local/verified-probe-cache/`; outcomes differing at the
same key are reported, not automatically classified as scientific flakiness.

The key includes the verifier, manifest, declared inputs/certificates/toolchain
files, Python executable/version, package versions and controlled environment.
Dependency completeness and package-installation integrity are reviewed
assumptions, not inferred from filenames or proved by hashing. Missing/unknown
objects cannot be made cacheable by merely adding a success receipt. Inputs
changing during verification reject the result. This runner is not an operating
system sandbox: the approved manifest must name genuinely read-only probes.

**Legacy behavior remains distinct:** ordinary `reproduce_all.py` discovers
Python scripts and executes their defaults; some defaults regenerate artifacts.
Do not use that mode as a read-only cache acceptance test. The initial verified
manifest deliberately contains only the standalone tensor-Taylor verifier;
Lean and dynamic sibling-import jobs remain unsupported until their complete
safe invocation/runtime/dependency contracts are reviewed.

Acceptance tests use isolated temporary Git repositories and tiny probes:

```sh
python -m unittest discover -s tests/process-tools -v
```

`process_lint.py --require-committed <output-path>` checks explicitly named directive outputs against the committed snapshot (or warns in staged mode). The tool cannot infer all chat directives. Exact three-state tokens are required in structural results; absence/overclaim phrases remain lexical warnings. Chronology establishes prior recorded forecasts and a criteria-bearing source, not actual execution time or unchanged semantic criteria. Explicit frozen criteria hashes would be a future strengthening; no such hash is invented for old notes. No hook or CI workflow is installed automatically: call `--staged` from pre-commit and a committed range in CI.

## Signature context in claims and digest output

K77 matches now carry presentation-only references to SC-SIG-04, T02 of
`GEOMETER-VS-PHYSICS-OBJECTS.md`, and SIGNATURE-AMBIENT. JSON uses `context_refs`;
Markdown links the files and labels the record/section IDs (not fabricated anchors).
The claims query header uses the current presentation generator while retaining
the indexed basis and generator. Index rows, literal quotes and statuses remain
unchanged. Requirement-summary and state-card renders carry the same pointers.
Existing generated files are not silently rebuilt. Failure/coverage limit: literal
K77 text or filenames trigger the notice; unlabelled `(7,7)` or `Cl(7,7)` cannot
be inferred as this construction. No signature or transfer is inferred.
Self-test: `python tests/process-tools/test_signature_context.py` plus the existing
claims and digest tests. Documentary authority: Joe's 2026-12-11 pointer-only note;
scientific context remains in the referenced owners.
