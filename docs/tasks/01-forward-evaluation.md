# Task 01 · Forward experiment and evaluation

**Branch** `task/01-forward-evaluation`

**Goal** Deliver the required Northern Uzbek → Kazakh comparison, including baseline judging and bilingual calibration.

**Edit scope** `src/translate.py`, `src/forward/`, `tests/forward/`, and `results/01-forward/`. Put any extra dependency list in `src/forward/`. Shared files require coordination.

## Work

1. Inspect `src/translate.py` and the shared contract. Add a command that reads one translation JSONL and computes corpus BLEU and chrF for both routes against the same references. Report score scale, implementation version, metric signatures, and item count. Test that both routes map to the reference for the same ID.
2. Score the offline fixture first, then use `runs/dev-10.jsonl` if available. Otherwise generate it with the README command after obtaining FLORES+ access.
3. Before looking at held-out outputs, save the resolved dataset revision and ordered `devtest` ID manifest. Run both routes with the same pinned checkpoint and four beams. Retain outputs, intermediate English, and run settings.
4. Choose and record a held-out judging sample and sampling rule. Save blind prompts and round mappings for the original order, fresh-session swap, and reference-visible comparison. Use the shared conflict rules. Coordinate Task 03 using the same sample and prompts.
5. Obtain independent bilingual labels before revealing model results. Report paired counts, Cohen's kappa, and concrete disagreements. Bring the maintainer a blocking dependency if a reviewer or provider is missing. Record a score only when real labels are available.

## Acceptance

- First PR evidence includes the runnable scoring command and its fixture output, clearly marked synthetic. Include the separate development output if the real dev run is available.
- Final evidence includes a frozen manifest, published summary of actual devtest scores, judge and reviewer methods and outcomes, and at least two sourced examples for the presentation.
- `results/01-forward/README.md` records commands and links to authorized evidence. Run the repository checks and tests for scoring and vote handling in your PR.
