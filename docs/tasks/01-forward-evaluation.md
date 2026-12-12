# Task 01 · Forward translation and metrics

**Branch** `task/01-forward-evaluation`

**Role M1.** Deliver the required Northern Uzbek → Kazakh comparison and corpus scores, then coordinate the expanded model matrix with M2.

**Edit scope** `src/translate.py`, `src/forward/`, `tests/forward/`, `results/01-forward/`. Put task-specific dependencies under `src/forward/`. Coordinate edits to shared files with the maintainer.

## Update · 12 December 2026 · Integration

Forward results are merged in PR #2. Keep the frozen baseline and the [protected handoff](../../handoffs/m1/README.md) intact. Confirm authorized M3/M4 access to both directions. Before submission, check the run records against the instructor’s templates, reconcile actual team contributions and the P4 sheet, then verify the final manifest in a clean submission clone.

## Work

1. Add a CLI that reads the paired JSONL and computes corpus BLEU and chrF for both routes using the same references. Report item count, score scale, metric signatures and dependency versions. Use the fixture for smoke checks.
2. Score the existing `runs/dev-10.jsonl` if available, or regenerate the sample with the submission README and authorized FLORES+ access. Record the development results separately.
3. Read Task 02's frozen ID manifest. Pin the dataset revision and verify the source/reference alignment and output ID order. Pin the resolved NLLB checkpoint revision. Run both routes with four beams and record the English intermediate, seed, date, and settings. Retain failures and document how they are scored.
4. Implement forward M2M100 direct and English-pivot and OPUS-MT English-pivot. Follow the [matrix](../expanded-experiments.md) and run a small development smoke for each route first. Record checkpoint revisions, script tags, and route latency, separating model loading from generation. For any matched-subset comparison, recompute NLLB scores on the same frozen IDs. Share the runnable entry point and compatible output format with M2.
5. Hand off the paired outputs to Task 03 and Task 04 through an approved channel for the data. Send the shareable aggregate scores and run provenance to Task 05. Publish benchmark text only when the dataset terms and sharing rules allow it.

## Acceptance

- First evidence is a runnable scorer, a test against the paired fixture, and actual development scores when model and data access permit.
- Final evidence includes BLEU and chrF for both routes on the same frozen test IDs, evaluation signatures, a settings record, and the location of the intermediate English. Summaries must include the actual sample count.
- Record commands, evidence, and pending dependencies in `results/01-forward/README.md`; run the submission repository tests and your scoring tests.
