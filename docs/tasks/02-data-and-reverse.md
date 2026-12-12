# Task 02 · Data and held-out split

**Branch** `task/02-adaptation-comparison` from submission `origin/main` including merge `70ae359`.

**Role M2.** Maintain the frozen baselines and compare LoRA with partial fine-tuning on the same Wikimedia pairs.

**Edit scope** `src/dataset/`, `src/reverse/`, `tests/dataset/`, `tests/reverse/`, `results/02-data/`, `results/02-reverse/`. Keep task-specific dependencies under the relevant source directory.

## Update · 12 December 2026 · Compare adaptation methods

[PR #1](https://github.com/9yavi/nlp-project4-submission/pull/1) and [PR #3](https://github.com/9yavi/nlp-project4-submission/pull/3) are merged. Keep the existing metrics and checkpoints intact. Start from the [5,000-pair run instructions](https://github.com/9yavi/nlp-project4-submission/blob/main/results/02-reverse/expanded-training.md) and change the following for the new experiment.

1. Prepare a new split directory using `python3 -m src.dataset.expanded` with the recorded inputs, seed 42, `--train-count 13485 --validation-count 250`. Use OPUS Wikimedia v20260327. The 121,138-row candidate CSV is an audit input only. Keep both FLORES+ splits outside training. Verify both file hashes for the 250 validation pairs against `expanded-training.json`, that the original 5,000 alignment IDs are included, and that the training count is exactly 13,485 after screening. These 13,485 include the 5,000. Do not append the old sample.
2. Start **two independent runs** from the same original NLLB checkpoint `f8d333a098d19b4fd9a8b18f94170487ad3f821d`. Train forward Uzbek to Kazakh. Use the same shuffled training pairs, one pass, validation split and checkpoint selection by lowest validation loss. Record actual examples seen, optimizer steps, seed, effective batch, learning rate, precision, GPU, peak memory, time and hashes. With effective batch 20, plan 675 updates including the last short batch and evaluate every 135 updates. Verify actual coverage, including the last five examples. Adjust the training loop if needed.
3. **LoRA** uses the existing adapter settings (rank 8, alpha 16, dropout 0.05, q_proj/v_proj, learning rate 0.0002). Pass the new count to both preparation and training. Reusing the old 250-step cap would cover only part of the split.
4. **Partial fine-tuning** updates only the final two decoder blocks of the original checkpoint. Freeze the encoder, all earlier blocks, embeddings, output head and all other parameters. Use no LoRA weights. Add a separate training and loading path under `src/reverse/`. Verify trainable names and counts, unchanged frozen weights and reloadable predictions. Start with a lower learning rate such as 0.00001 and document any differences. If memory is tight, reduce the microbatch and increase accumulation to preserve effective batch size. Record any blocker and deliver the completed comparison independently.
5. Evaluate both selected models on the same ordered 1,012 FLORES+ devtest IDs as the saved forward Direct baseline. Keep the forced Kazakh token, seed 42, four beams, deterministic decoding, 128 new tokens and scoring signatures fixed. Reuse the verified Direct baseline. Report corpus BLEU and chrF, deltas against baseline, paired intervals, empty outputs and the difference between methods. Compare 5,000 vs 13,485 within Wikimedia LoRA only. The Apertium pilots used different sources. Disclose the earlier devtest comparisons and avoid choosing checkpoints by test scores.
6. Save separate summaries and reproducible commands in `results/02-reverse/adaptation-comparison.md` and `adaptation-comparison.json`. Test the selector, parameter freezing and checkpoint loading. Keep private inputs, outputs and weights local. Open one new submission PR from the branch above and provide M5 the summary. Keep the original reverse paired outputs and settings ready for authorized M3/M4 access through the team lead, independently of training.

## Completed work · original scope

1. Resolve the FLORES+ dataset revision and verify the language configuration names for Northern Uzbek and Kazakh. For `devtest`, verify counts, unique IDs, matching ID sets, and deterministic alignment order. Start with a small offline check if gated dataset access is pending.
2. Freeze `results/02-data/frozen-devtest.json` using the shared contract before viewing held-out model outputs. Record the selection rule, any excluded IDs and reasons, the resolved revision, and the alignment check. Commit the identifiers and metadata for Task 01. Keep raw benchmark text within authorized storage.
3. Reverse NLLB uses `kaz_Cyrl` → `uzn_Latn` with `eng_Latn` as pivot and a separate output path. Retain both routes, separate settings and scores, and coordinate with Task 03 for any reverse judging and calibration reported. Reuse M1's M2M100 and OPUS-MT runners for the reverse tracks in the expanded matrix.
4. Pilot the tagged adapter using the candidate training corpus described in the expanded matrix. Keep its training data separate from the evaluation set. Check for overlap, document training provenance and hyperparameters, and compare with the matching baseline on the same held-out IDs. Keep weights and checkpoints local.

## Acceptance

For the new PR, link both runs or explain a specific blocker. Include split hashes, exact counts, training and evaluation commands, parameter counts, checkpoint selection, test output and the matched comparison. Keep the original frozen set and published results intact.

### Original acceptance

- First evidence is the frozen manifest and a passing alignment check. If access is pending, provide the runnable offline check and report the blocker without inventing IDs.
- The manifest includes enough information for Tasks 01 and 03 to join by stable ID. Record use of `dev` versus `devtest` in `results/02-data/README.md`.
- Any claimed reverse or adapter result has its own provenance and reproducible commands under `results/02-reverse/`.
