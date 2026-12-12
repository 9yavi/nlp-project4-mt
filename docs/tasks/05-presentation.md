# Task 05 · Final report and presentation

**Branch** `task/05-presentation`

**Role M5.** Prepare the final report, tables, and slides, and run the subtitle experiment. The team lead presents.

**Edit scope** `presentation/`, `results/final/`, `results/05-subtitles/`, `src/subtitles/`, `tests/subtitles/`. The maintainer owns `SUBMISSION.md` and `CONTRIBUTIONS.md`; send evidence links for those files.

## Update · 12 December 2026 · Report the evidence already available

Start with the merged results under `results/01-forward/` and `results/02-reverse/`, including `expanded-training.md`. Keep full 1,012-pair results separate from matched 100-item model comparisons. Explain the travel or transit user need, the scripts and evidence of limited usable parallel data. FLORES+ is a general benchmark. Explain why the 121,138-row CSV was audited, why the training source changed to OPUS Wikimedia, and how 18,537 aligned rows yielded 13,485 eligible training pairs plus 250 held out for validation. Only 5,000 were used in PR #3. Keep the 39/112 Apertium pilots separate. Include the two 13,485-pair runs only when measured.

Use M3’s coverage, kappa and disagreement evidence per direction and M4’s success and failure with glosses and highlighted error spans. Explain where the English step helped or lost meaning, uncertainty and the effect on the recommendation. Include the run and judgment records from the project brief when available, using Week 12 study slides 41, 43 and 44 as checks. Deliver the core report and slides before optional subtitles. Hand the maintainer the final paths for the manifest.

## Work

1. Outline the use case, the two routes, the held-out test and why the English intermediate matters. Link each planned claim to a deliverable from Tasks 01–04. Label pending evidence and start with the verified development run.
2. Assemble the final report at `results/final/report.md`. Include the split and item count, actual BLEU and chrF, judging method, bilingual calibration and example errors. Explain obstacles, limitations and outcomes in the slides. Record shareable inputs, paths, and exact commands in the report.
3. The subtitle trial compares lines translated alone with aligned outputs translated with scene context. Mark the source reveal line in advance and document whether the contextual approach uses future lines. Compare reveal timing and meaning on up to three shareable scenes; document the model and reviewer limits.

## Acceptance

- First evidence is a slide outline with each claim linked to the result that will support it. A skeleton can leave unresolved values pending.
- Final evidence includes the actual presentation and final report, traceable metrics and errors, and any unresolved limitations. Supply the maintainer the paths for the final manifest.
- Any subtitle claim has replayable examples, line IDs and contextual versus isolated reveal judgments under `results/05-subtitles/`.
