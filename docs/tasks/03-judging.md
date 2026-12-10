# Task 03 · Judging and bilingual calibration

**Branch** `task/03-judging`

**Goal** Deliver the required three-round baseline judge and independent bilingual calibration. A council or Jev is optional.

**Edit scope** `src/judging/`, `src/council/`, `tests/judging/`, `tests/council/`, `results/03-judging/`. Keep provider-specific dependencies under the relevant source directory.

## Work

1. Use the offline fixture to build or verify anonymized prompts, per-item mappings and vote parsing. Declare the sampling and final-label rules before judging. Later use Task 01's paired outputs with traceable IDs from the frozen split.
2. Run round 1 with source and blind A/B candidates, round 2 with a fresh session and swapped candidates, then round 3 with the reference revealed. Keep raw votes and reasons. Decode to canonical route labels using the per-round mapping and flag conflicts and review responses.
3. Arrange independent bilingual labeling on the held-out sample. Reviewers make decisions before seeing model votes or route identities. Report matched count, labels, Cohen's kappa per direction and disagreement examples. Record reviewer access as a blocker if unavailable and keep missing measurements pending.
4. Optional council compares additional providers on the same cases. Report pairwise agreement and predeclare how the council handles ties and abstentions. Try Jev if authorized access is available.

## Acceptance

- First evidence is a small round-by-round audit showing which text wins after A/B remapping and what triggers review. Label fixture or test evidence as such.
- Final evidence includes an actual judge log and audit summary with human comparison counts and kappa, or an explicit calibration blocker. Include examples Task 04 can analyze.
- Put commands, authorized evidence locations, and dependencies in `results/03-judging/README.md`. Test swap handling, tie, review, and kappa edge cases.
