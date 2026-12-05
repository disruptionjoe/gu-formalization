---
title: Native John finite-coupling specialist review
status: review
doc_type: specialist-review
created: '2026-12-05'
---

# T2 independent read-only review

Native AGENTS standing request applied. One mathematical specialist reviewed concrete proofs and code, without child writes or heavy jobs. Internal review is not an outside-expert or Lean certificate.

## Findings incorporated

- Rejected minimum spectral separation or numerical eigenbasis alone: these nonnormal/Jordan systems need inverse bounds.
- Accepted the128-power Sylvester inverse theorem and a posteriori power defects; uncertainty in D inverse and floating diagonal shift must be included. Exact shifted-D entry checks now cover it.
- Accepted compensated TwoSum/TwoProd residual arithmetic with explicit low-part errors. Required safe nonzero operand ranges and bounded accumulation counts; global H/v/native-entry guards and at most512 accumulation checks now enforce them. Fraction controls test cancellation and separated exponents.
- Accepted anisotropic eigenpair contraction with q=delta+2a||R||r. Numerical argmax is discovery only; final claim is existence and simplicity, not global maximality.
- Required fresh derivative certification at this run's base root: overlap of scalar boxes is insufficient for root identity. The current root's derivative is now independently enclosed in[-.91,-.90].
- Accepted local fixed-point ball, contraction and Taylor bound using K19000,L110,Rv60000,Rlambda130,g5630. The explicit shift bounds are[-1.19899,-.61101]rho for0<rho<=1e-11; growth remains positive.
- Accepted the exact harmonic residual bookkeeping and fourth-order sensitivity control. No all-order parity, semigroup, physical positivity or native completion conclusion follows.

Final report/code coherence review found no material correction remaining, conditional on fresh generation and replay passing. Fixed-sample branch and full-transfer forecasts remain UNDETERMINED despite useful partial results. Tight execution diagnostics are not substituted for the conservative asserted result intervals.

## Implementation history and acceptance

A direct eigenbasis path was discarded for poor conditioning. Naive recursive power-error bounds were replaced by the proved a posteriori telescoping bound. The host's longdouble is binary64, so it was not used as a higher-precision certificate. A numerical normalization was set exactly to one before checking the full residual. Conservative inverse-row constants were widened from122 to130 after computation; these are proof bounds, not changes to the scientific pass criterion. Final acceptance requires the fresh native replay, forecast and relevant process gates; inherited audit issues are reported separately.

## Acceptance checks

Fresh full generation and a separate fresh `--verify` replay passed, rebuilding all native inputs. The fixed result intervals and local inequalities were asserted on both runs. Forecast, program-focus, conditional-evidence, frontmatter and whitespace checks passed. Routing retains five inherited UNCLASSIFIED entries. The typed-carrier scan retains the same three Nov29 RED defects; neither new artifact introduced a new typed defect. No clean global audit is claimed.
