# Task 03 · Additional judges

**Branch** `task/03-judge-council`

**Goal** Compare multiple judges on the same translation pairs. Coordinate sample IDs and prompts with Task 01, which owns the required judge and bilingual calibration.

**Edit scope** `src/council/`, `tests/council/`, and `results/03-council/`. Store provider-specific dependencies in `src/council/`.

## Work

1. Read the judge contract. Start from the fixture and build a repeatable prompt export, mapping and vote parser. Use the same IDs, source, candidates and round policy for every judge.
2. Use existing authorized provider access or manual fresh sessions. Publish no provider credentials. Record provider, model, prompt version, sample and vote reason. Run Jev separately if accessible and record access as pending if needed.
3. Decode A/B using the round mapping. Compute pairwise Cohen's kappa on explicitly matched IDs. Use the modal choice for the council and document ties, review responses, and the case count. Keep Task 01's baseline independent of the council.

## Acceptance

- First evidence shows judgments from two different providers on the same examples where access is available. Fixture-based parser and swap tests are independently runnable without those providers.
- Final evidence includes decoded vote table, pairwise kappa, council decisions, counts and notes on disagreements and Jev availability.
- Record reproduction steps in `results/03-council/README.md` and run tests covering swapped order, tie, review, and agreement edge cases.
