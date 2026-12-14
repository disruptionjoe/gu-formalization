# GU Formalization contributor instructions

This public repository owns Geometric Unity / Observerse research truth:
claims, grades, derivations, corrections, exact computations, proof artifacts,
source records, papers, and branch-relative current state.

## Start here

0. **Research priority.** Read `program_focus` at the top of
   `CURRENT-STATE.yaml` first and follow its `run_selection` exactly. Write
   the preflight fields (target, tier, expected delta, kill condition) before
   doing any work, and the postflight fields after. Every run names a matrix
   cell, intersection, bet or LB-CLASS task as its target; work not attached to a
   target is out of scope, and step 5 of `run_selection` always supplies one,
   so this never authorizes zero work. External
   review is not a pathway for research or a waiting condition. The source-level
   negative-claim publication flag in `program_focus` applies before release only;
   it does not authorize contact or submission or pause research. Older steering text in NEXT-STEPS, RESEARCH-STATUS and the
   agenda's `latest_result_*` keys is history, not instruction.
1. Read `GEOMETER-VS-PHYSICS-OBJECTS.md` before identifying same-named
   geometric and physics constructions.
2. Before reading particle-physics verdicts in `CURRENT-STATE.yaml`, read
   `lab/methods/source-native-comparator-routing.md`. For Higgs/VEV,
   family-index, chirality, Majorana/126, anomaly, symmetry-breaking or
   vector-mass reasoning, also read the source-native pointers it names. A
   conventional comparator binds only the conventional model it states. It is
   not evidence against Weinstein's source-native mechanism, may not move a
   hypothesis vote or
   become the default successor, and may be reused only after an explicit
   typed bridge is proved. New or materially revised comparator artifacts must
   carry the routing notice required by that method. Its “Registration scope”
   table states when `lab/process/source-native-comparator-routing-registry.json`
   registration is required, including explicit entries outside automatic discovery
   (Joe direct chat 2026-12-11 process-efficiency directive).
3. Read `CURRENT-STATE.yaml` for the branch-relative result, evidence, exact
   next condition, contribution path, and `what_needs_joe`. Start from
   `python scripts/research_context.py` or the top-level keys you need; the
   file is large and most of it is dated history, not steering.
4. Read `lab/specifications/six-axis/six-axis-template.md`; Layer 0 semantic
   alignment precedes L1--L7.
5. Follow `RESEARCH-POSTURE.md`, `VERIFICATION.md`, and `CONTRIBUTING.md`.

## Current process pointers

- Forecast timing, attempts, three-state outcomes and panel limits live in
  `lab/methods/research-reuse-and-calibration.md#statistical-discipline-joe-direction-2026-12-03`.
- Use the active packet's declared criteria and adoption limits, linked by
  `program_focus.priority_packets`; this pointer grants no datum-adoption authority
  (Joe direct chat 2026-12-08, post-e9d7edbf reprioritization, Cross-packet rules).
- Preserve UNDETERMINED outcomes in normal validated commits; unproven is not
  “absent” (Joe direct chat 2026-12-08, Governance currency audit, Hard constraints
  and Deliverables; durability remains under Validation and durability below).

## Scientific integrity

- Preserve the distinction among source-confirmed, repository-derived,
  reconstructed, conditional, speculative, negative, and open claims.
- Never infer a count from a multiplicity or decomposition without the required
  index/grade map.
- State the carrier, pairing or form, real structure, grading, action owner,
  target object, assumptions, controls, and claim ceiling for a new result.
- A null or kill read from finite differences is not citable until certified
  analytically, exactly, by interval arithmetic, or by another stated rigorous
  bound.
- Preserve negative results, counterexamples, superseded routes, and correction
  history. Apply `lab/methods/claim-status-consistency.md` to status changes.
- Before writing a verdict about a registered claim, apply
  `explorations/claim-indexed-verdict-doctrine-2026-08-12.md`. Never say a
  critic, critique, or objection is "correct" or "sound" without binding that
  judgment to the exact object analyzed; a correct computation on one object
  does not settle a differently scoped claim.
- Before assuming a fork horn or citing a blocker, check
  `lab/process/path-dependencies.md` for a chain covering it.
- New findings do not promote themselves to `canon/` or `CANON.md`. A later
  independent verification must check both the result and proposed wording.
- No publication, account action, submission, or other external effect occurs
  without the maintainer's exact authorization.

## Standing independent review request

For routine scientific acceptance, the maintainer explicitly requests and
authorizes read-only specialist subagents with relevant mathematical or physical
expertise to independently review concrete candidate results. This standing
request does not require renewed chat approval for each review. Review depth
follows `program_focus.review_tiers`: Tier 1 (decides a matrix cell, moves a
ledger row, changes class C, or is a kill) gets two specialists, one hostile
reviewer and a Lean check; Tier 2 (lane-C results, newly constrained cells)
gets one specialist; Tier 3 (scaffolding, probes, bookkeeping) gets exact
probes and gates only. Reviewers load
the applicable source-native prerequisites above, challenge the strongest
overclaim and counterconstruction, and inspect the weakest reproducibility seam.
They do not edit owner truth, change governance, or take external actions; the
lead agent integrates findings and serializes local verification.

Permission to review is not acceptance. Keep a candidate provisional until its
required independent review and native checks pass; internal agent review is
not external-expert or proof-assistant certification. An unavailable review
restricts acceptance and claims that depend on it, not safely separable research.

## Repository boundary

The repository contains only native research truth and the procedures needed
to interpret, reproduce, validate, critique, and contribute to it. Research
priority and work eligibility are set in-repo by `program_focus` and the
method contract. Scheduling, orchestration, model choice, private review
composition, and service history are external and are not authority for a
scientific claim.

## Validation and durability

Run the narrow exact probes named by the affected artifact, the relevant
`process_gates/` checks, and `git diff --check`. Keep scratch and generated
caches in `_local/`. A coherent authorized change is committed and pushed to
`main` (see Git workflow below) only after native validation passes.

## Git workflow (shared, v1)
Canonical: system-canon#contracts/execution/git-workflow.md. This block is
identical in every repo. Repo-specific rules go only in "Repo override".

- `main` on GitHub is the single source of truth. Start from a fresh
  `origin/main`; push when you finish. Never leave work only on a machine.
- Roles. Claude Code (Mac or cloud) executes. Chat sessions read freely and
  write nothing, unless Joe says "make this change here": make exactly that
  change, then return to read-only. Other findings go in a markdown
  directive box for Claude Code.
- Mac: commit directly to `main` (a fresh worktree from `origin/main` is
  fine) and push non-force.
- Cloud (interactive sessions): work on your own branch if useful, then merge
  onto a fresh `origin/main` and push `main` non-force yourself; delete the
  branch when done. No pull request or review is required (Joe, 2026-12-13).
- Unattended scheduled runs write only from the Mac launcher (see
  system-runtime `kernel/automation/shared-rules.md`).
- Agents may commit, push and merge to `main` without approval, after every
  coherent change. This is versioning, not publishing. CapacityOS governance
  still applies: owner claims, session-sync, approval stops and
  external-action gates.
- Before pushing `main`: fetch. If `main` moved, put your work on top
  locally. Clean → push. Same-line conflict → stop, push your work to
  `conflict/<topic>`, and tell Joe what conflicts, what each side wanted,
  and your recommendation.
- Never force-push. Never rewrite `main`'s history.
- Commit messages: an imperative summary naming the card (`WI-123: …`).
  Commits made from a cloud session add the trailer `Surface: cloud`.
- At session end, remove the branches and worktrees you created. Anything
  left is named with its owner and reason.

## Repo override
None. A card that needs different rules for this repo writes them here, with
the card ID and reason. This section wins for this repo only.
