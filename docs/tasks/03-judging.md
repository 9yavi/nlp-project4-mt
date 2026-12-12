# Task 03 · Judging and bilingual calibration

**Branch** `task/03-judging`

**Role M3.** Deliver the three-round baseline judge, independent bilingual calibration, the council and the Jev bonus.

**Edit scope** `src/judging/`, `src/council/`, `tests/judging/`, `tests/council/`, `results/03-judging/`. Keep provider-specific dependencies under the relevant source directory.

## Update · 12 December 2026 · Baseline judgments first

Use the [protected M1 forward handoff](../../handoffs/m1/README.md) and M2’s original reverse `nllb-devtest-1012.jsonl` with its settings through authorized access. Check ID order against the frozen manifest for each direction. Work on the available direction while obtaining the other. The new training runs are independent. Keep the system key and judge votes out of the human packet. The lead has identified a bilingual reviewer. Collect independent labels before sharing any model decision.

For each direction, report sample size, decided count, coverage (decided / all), review rate, A/B swap conflicts after decoding, reference-round changes and human disagreements. A tie is a decision. A review is an abstention. Give the matched denominator for Cohen’s kappa on paired decisions, report exclusions and preserve unresolved cases. Never pool directions. Record prompt version, short source-based reasons and the outcome of each flagged case. Share traceable cases with M4 and counts with M5. If council or Jev access is unavailable, deliver the baseline first.

## Work

1. Use the offline fixture to build or verify anonymized prompts, per-item mappings and vote parsing. Declare the sampling and final-label rules before judging. Later use Task 01's paired outputs with traceable IDs from the frozen split.
2. Run round 1 with source and blind A/B candidates, round 2 with a fresh session and swapped candidates, then round 3 with the reference revealed. Keep raw votes and reasons. Decode to canonical route labels using the per-round mapping and flag conflicts and review responses.
3. Arrange independent bilingual labeling on the held-out sample. Reviewers make decisions before seeing model votes or route identities. Report matched count, labels, Cohen's kappa per direction and disagreement examples. Record reviewer access as a blocker if unavailable and keep missing measurements pending.
4. Compare providers on identical cases and document labels, ties, abstentions and agreement. Use Jev Choice to collect A/B/tie/review on the same approved items when TypeSafe access is active. For team-authored diagnostic items, report results as a separate stratum from FLORES+.

## Acceptance

- First evidence is a small round-by-round audit showing which text wins after A/B remapping and what triggers review. Label fixture or test evidence as such.
- Final evidence includes an actual judge log and audit summary with human comparison counts and kappa, or an explicit calibration blocker. Include examples Task 04 can analyze.
- Put commands, authorized evidence locations, and dependencies in `results/03-judging/README.md`. Test swap handling, tie, review, and kappa edge cases.
