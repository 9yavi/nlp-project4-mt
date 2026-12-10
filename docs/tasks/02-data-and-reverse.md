# Task 02 · Data and held-out split

**Branch** `task/02-data-and-reverse`

**Role M2.** Freeze FLORES+ evaluation, run the reverse direction, and train a tagged adapter once data rights and compute are confirmed.

**Edit scope** `src/dataset/`, `src/reverse/`, `tests/dataset/`, `tests/reverse/`, `results/02-data/`, `results/02-reverse/`. Keep task-specific dependencies under the relevant source directory.

## Work

1. Resolve the FLORES+ dataset revision and verify the language configuration names for Northern Uzbek and Kazakh. For `devtest`, verify counts, unique IDs, matching ID sets, and deterministic alignment order. Start with a small offline check if gated dataset access is pending.
2. Freeze `results/02-data/frozen-devtest.json` using the shared contract before viewing held-out model outputs. Record the selection rule, any excluded IDs and reasons, the resolved revision, and the alignment check. Commit the identifiers and metadata for Task 01. Keep raw benchmark text within authorized storage.
3. Reverse NLLB uses `kaz_Cyrl` → `uzn_Latn` with `eng_Latn` as pivot and a separate output path. Retain both routes, separate settings and scores, and coordinate with Task 03 for any reverse judging and calibration reported. Reuse M1's M2M100 and OPUS-MT runners for the reverse tracks in the expanded matrix.
4. Pilot the tagged adapter using the candidate training corpus described in the expanded matrix. Keep its training data separate from the evaluation set. Check for overlap, document training provenance and hyperparameters, and compare with the matching baseline on the same held-out IDs. Keep weights and checkpoints local.

## Acceptance

- First evidence is the frozen manifest and a passing alignment check. If access is pending, provide the runnable offline check and report the blocker without inventing IDs.
- The manifest includes enough information for Tasks 01 and 03 to join by stable ID. Record use of `dev` versus `devtest` in `results/02-data/README.md`.
- Any claimed reverse or adapter result has its own provenance and reproducible commands under `results/02-reverse/`.
