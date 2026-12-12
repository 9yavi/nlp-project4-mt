# Task 02 · Separate or shared LoRA for Uzbek and Kazakh

**M2 · Abdulrahman · 12 December 2026**

**Branch** `task/02-bidirectional-lora` in the [submission repository](https://github.com/9yavi/nlp-project4-submission).

**Edit scope** `src/dataset/`, `src/reverse/`, `tests/dataset/`, `tests/reverse/`, `results/02-data/`, `results/02-reverse/`. Keep dependencies in the relevant source directory.

## Bidirectional training

Can one shared adapter translate both ways as well as two separate adapters? [PR #4](https://github.com/9yavi/nlp-project4-submission/pull/4) already covers Uzbek → Kazakh on 13,485 pairs. Reuse its forward LoRA predictions. **Train reverse LoRA first, then train one shared LoRA.** Leave the forward LoRA, partial fine-tuning, baseline outputs and blind review packets intact. M3 and M4 can continue with their original translations.

### Start without waiting for PR #4

Follow the [submission workflow](../submission-workflow.md). Fetch origin in the submission clone and check for existing work. Resume the follow-up branch if present. For a new branch, run `git fetch origin` and `git branch -r --contains d1773b6`. Leave the PR #4 branch untouched.

- If the list includes `origin/main`, run `git switch --no-track -c task/02-bidirectional-lora origin/main`.
- While #4 is pending, start immediately with `git switch --no-track -c task/02-bidirectional-lora d1773b616c1b503c2da70b75f6a3907917b623ac`.

After #4 merges, fetch again and check `git diff --stat origin/main...HEAD` before opening one follow-up PR. Only the new work should appear.

### Use the same data and settings

- Verify all six split hashes against the [PR #4 report](https://github.com/9yavi/nlp-project4-submission/blob/d1773b616c1b503c2da70b75f6a3907917b623ac/results/02-reverse/adaptation-comparison.md) and its JSON. Reuse the same 13,485 OPUS Wikimedia v20260327 pairs, including the original 5,000. Keep all 250 validation pairs separate **before** creating directions. Exclude FLORES+ and the 121,138-row audit CSV from training.
- Start each run independently from `facebook/nllb-200-distilled-600M` at `f8d333a098d19b4fd9a8b18f94170487ad3f821d`. Freeze the base. Use seed 42, rank 8, alpha 16, dropout 0.05, `q_proj` and `v_proj`, learning rate 0.0002, BF16, microbatch 4 and effective batch 20. Match #4's optimizer, token weighting and 128-token limits.
- Set source and target tags for every example. Forward uses `uzn_Latn` → `kaz_Cyrl`. Reverse swaps both the texts and tags. Extend the forward-only assumptions in `src/reverse/adaptation.py` and `src/reverse/run.py` or use a separate runner. Preserve the original modes and provenance checks.

| Run in order | One pass | Updates including final batch | Validation and checkpoint |
| --- | --- | --- | --- |
| 1. Reverse only | 13,485 Kazakh → Uzbek examples | 675, last 5 examples | Every 135 steps on 250 reverse examples. Select lowest token-mean loss. |
| 2. Shared adapter | Interleave both directions evenly, once per pair per direction. 26,970 examples from 13,485 pairs. | 1,349, last 10 examples | Every 270 steps and at step 1,349 on 250 examples per direction. Record both losses and select **one** checkpoint with the lowest equal-weight mean. |

Save the reverse results before starting the shared run. Verify coverage by alignment ID and direction. Record the different update budgets. Select checkpoints using validation only.

### Compare on the frozen test set

Use the ordered 1,012 IDs in `results/02-data/frozen-devtest.json` for each direction. Verify identical sources and references within each direction. Force the correct target token for Direct decoding. Match #4's FP32 CUDA evaluation, batch 8, seed 42, four beams, no sampling, 128 new tokens and SacreBLEU signatures.

| Direction | Original Direct | Separate adapter | Shared adapter |
| --- | --- | --- | --- |
| Uzbek → Kazakh | Reuse PR #2 | Reuse PR #4 LoRA | Evaluate run 2 forward |
| Kazakh → Uzbek | Reuse PR #1 | Evaluate run 1 | Evaluate the same run 2 checkpoint in reverse |

Report BLEU, chrF and empty outputs separately per direction. Compare each adapter to Direct and shared to separate using paired 95% bootstrap intervals (2,000 draws, seed 42). Verify saved prediction hashes before reuse. Document any missing predictions or unmatched IDs. Disclose test-set reuse and the single training seed.

### Optional if time remains

Only after the two runs, try [Hy-MT3-1.8B](https://huggingface.co/tencent/Hy-MT3-1.8B) locally for inference. Check scripts on `dev` first. Use full language names in prompts, including “Kazakh in Cyrillic script” and “Northern Uzbek in Latin script”. Compare Direct and English pivot in both directions on the same 100 IDs in `results/02-data/expanded-devtest.json` as the matched NLLB subset. Pin the revision and record prompts, settings, runtime and script failures. Keep the intermediate English local. Skip this if it would delay the main PR.

## Acceptance

- Test both sets of tags, disjoint splits, complete coverage, short final updates, shared checkpoint selection and predictions after a fresh reload. Run the submission test suite.
- Add `results/02-reverse/bidirectional-comparison.md` and `bidirectional-comparison.json`. Include commands, hashes, actual counts, settings, selected steps, validation losses, trainable parameters, device, runtime, peak memory, scores and tests. Link the report from the results README.
- Push one focused follow-up under your own account. If a run fails, preserve the completed results and document the blocker. Keep all raw text, predictions, checkpoints and credentials local. No new judging or error-analysis work is required.

[Earlier Task 02 instructions](https://github.com/9yavi/nlp-project4-mt/blob/b4bdcde545fc8a447398b1c763436250dd3941f2/docs/tasks/02-data-and-reverse.md) cover the frozen split, reverse baseline and previous training runs.
