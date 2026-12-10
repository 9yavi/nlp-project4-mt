# Task 02 · Reverse direction and optional adapter

**Branch** `task/02-reverse-adapter`

**Goal** Compare Kazakh → Northern Uzbek directly and through English. Run an adapter experiment if suitable training data and compute are available.

**Edit scope** `src/reverse/`, `tests/reverse/`, and `results/02-reverse/`. Dependencies specific to this task live in `src/reverse/`. Reuse direction-agnostic baseline logic where possible. Coordinate any shared refactor with Task 01.

## Work

1. Use `kaz_Cyrl` as source, `uzn_Latn` as target and `eng_Latn` as pivot. Keep the baseline checkpoint and four beams. Write to a separate path and record the reverse direction in its settings.
2. Make an offline check with a stub translator for all three calls and the contract's six fields. Then save one real reverse translation record with source, reference and English intermediate if model and data access are ready.
3. Freeze the evaluation IDs before inspecting held-out outputs. Assess both routes on those IDs using Task 01's scoring protocol. Report separate judging and calibration for the reverse direction if it is being presented as an evaluated direction.
4. For the adapter option, document training data provenance, check for held-out overlap, record language tags, hyperparameters and compute, and evaluate on the same frozen set as the reverse baseline. Keep checkpoints local. Record a data or compute blocker if applicable.

## Acceptance

- First evidence proves the direct and pivot calls use the intended language tags, with an offline test and a real example when access is available.
- The final comparison names direction, split, item count and run settings. Any adapter claim has a matching baseline, provenance and reproducible run configuration.
- Record commands and pending dependencies in `results/02-reverse/README.md`. Run offline tests and validate the reverse JSONL using the translation validator in the submission workflow.
