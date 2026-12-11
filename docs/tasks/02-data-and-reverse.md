# Task 02 · Data and held-out split

**Branch** `task/02-data-and-reverse`

**Role M2.** Freeze FLORES+ evaluation, run the reverse direction, and train a tagged adapter once data rights and compute are confirmed.

**Edit scope** `src/dataset/`, `src/reverse/`, `tests/dataset/`, `tests/reverse/`, `results/02-data/`, `results/02-reverse/`. Keep task-specific dependencies under the relevant source directory.

## Update · 11 December 2026 · Expanded adapter run

Start here if you are continuing Task 02. The original reverse results and 112-pair adapter are in [submission PR #1](https://github.com/9yavi/nlp-project4-submission/pull/1). Start the expanded run on `task/02-expanded-training` in the private submission repository, using the reviewed Task 02 code and frozen manifest. Open a separate PR when the new experiment is ready. The task scope above applies.

1. Obtain the pinned [Uzbek–Kazakh CSV](https://huggingface.co/datasets/Sanatbek/uzbek-kazakh-parallel-corpora/resolve/d13f750950ca7a5cf0f2931a6e315b0ea3fc30e3/parallel_data/uz_kz_full.csv). Expected SHA-256: `66c7d2ca0071392b1a18d6a4560512f39a204f33da1088dbacc8cce4bde4ccec`. The local audit found 121,138 rows, 120,489 pairs after initial filtering, and no normalized exact matches against either FLORES+ split. Verify source terms for the selected training data, run near-match screening against both FLORES+ splits, and record the final counts. The dataset card does not specify a clear corpus-wide license. Keep the CSV, sentence-level outputs, and weights in authorized storage.
2. Build a deterministic training subset targeting 5,000 eligible pairs and a disjoint validation split. Start LoRA from the original pinned NLLB checkpoint. Log split hashes, seed, device, throughput, checkpoint selection, and training settings. Consider scaling to 20,000 only after measuring the first run.
3. Score the adapted forward Direct model on the same frozen 1,012 FLORES+ devtest IDs as the unadapted NLLB Direct model, holding decoding settings constant. Report BLEU, chrF, and the measured deltas. Commit reproducible code and the aggregate report under the existing Task 02 paths. If data eligibility or compute blocks the run, report the exact blocker. The 5,000 and 20,000 counts are targets.

M3 and M4 can continue with the original baseline outputs while this experiment runs.

## Work

1. Resolve the FLORES+ dataset revision and verify the language configuration names for Northern Uzbek and Kazakh. For `devtest`, verify counts, unique IDs, matching ID sets, and deterministic alignment order. Start with a small offline check if gated dataset access is pending.
2. Freeze `results/02-data/frozen-devtest.json` using the shared contract before viewing held-out model outputs. Record the selection rule, any excluded IDs and reasons, the resolved revision, and the alignment check. Commit the identifiers and metadata for Task 01. Keep raw benchmark text within authorized storage.
3. Reverse NLLB uses `kaz_Cyrl` → `uzn_Latn` with `eng_Latn` as pivot and a separate output path. Retain both routes, separate settings and scores, and coordinate with Task 03 for any reverse judging and calibration reported. Reuse M1's M2M100 and OPUS-MT runners for the reverse tracks in the expanded matrix.
4. Pilot the tagged adapter using the candidate training corpus described in the expanded matrix. Keep its training data separate from the evaluation set. Check for overlap, document training provenance and hyperparameters, and compare with the matching baseline on the same held-out IDs. Keep weights and checkpoints local.

## Acceptance

- First evidence is the frozen manifest and a passing alignment check. If access is pending, provide the runnable offline check and report the blocker without inventing IDs.
- The manifest includes enough information for Tasks 01 and 03 to join by stable ID. Record use of `dev` versus `devtest` in `results/02-data/README.md`.
- Any claimed reverse or adapter result has its own provenance and reproducible commands under `results/02-reverse/`.
