# Shared experiment contract

## Files and identity

Translation output is UTF-8 JSON Lines, one record per unique ID in one direction and split. Join by ID and direction. Keep source/reference pairs identical for all methods within a comparison.

| Field | Required value |
| --- | --- |
| `id` | Nonempty string ID from the dataset or fixture |
| `source` | Source text |
| `reference` | Target-language reference |
| `direct` | Direct translation |
| `pivot_en` | Saved English intermediate |
| `pivot` | Target-language output produced from the intermediate |

Text fields are strings. An empty candidate is a failed or empty generation to retain in the record and explain in evaluation. Source and reference must be nonempty. Additional metadata is allowed. The existing forward runner names files `runs/<split>-<count>.jsonl`; reverse runs must use a separate directory or filename. Use a settings sidecar per real run and record source, target and pivot tags, split, ordered ID manifest, dataset and model revisions, count, date, seed, beam count, max tokens and device. The current forward sidecar omits explicit tags (they are fixed in its code) and a separate manifest. Task 02 publishes `results/02-data/frozen-devtest.json` before either direction runs on the held-out set. Include `dataset`, `dataset_revision` (resolved commit), `split`, `source_lang`, `target_lang` and a nonempty ordered `ids` array of unique strings. The manifest may include metadata such as dataset fingerprints. Task 01 verifies the forward output against that order and records the manifest's Git revision in the run evidence. Task 02 records a separate manifest if the reverse experiment deliberately uses a different ordered ID set.

`tests/fixtures/translations.jsonl` is a hand-written integration fixture. It tests file handling in a clean clone and must never count as model evidence. Both repositories carry the same fixture. Local `runs/`, data and checkpoints are ignored; place shareable summaries with provenance under each task's results directory. Check dataset terms before sharing benchmark text or full records.

## Judges and human review

Use the canonical labels `direct`, `pivot`, `tie` and `review` for decoded votes. Keep a mapping keyed by direction, ID and round; judges see only A/B text and the source, plus the reference in round 3. Use a fresh context and swapped candidate positions for round 2. Declare the round 3 order before judging and record its mapping. Store raw A/B/tie/review choices, short reasons, provider/model, round and prompt version. Hold system identities back until all judgments are recorded.

Decode all rounds before comparing them. A change in the chosen route after decoding the swap is a conflict, even when the displayed A/B letter stayed the same. Flag disagreement across rounds and any review response for bilingual review. Document how a final judge label is derived, including unresolved reviews. Use that rule consistently for calibration. Bilingual reviewers record their own label before seeing judge outcomes or mappings.

For kappa, align paired annotations by ID and direction, document label and abstention handling, report the matched count and label counts, and inspect disagreements. Report an undefined score as undefined with its cause. When comparing council votes, state the aggregation rule and preserve ties or unresolved decisions.

## Evidence and PRs

Each task writes a results README in the submission clone containing input provenance, exact commands, settings, counts, conclusions, examples and pending dependencies. Keep production runs distinct from development and synthetic smoke checks. The smoke checks run with Python's standard library and do not require dataset/model downloads. Actual experiments have the dependencies in the task briefs.
