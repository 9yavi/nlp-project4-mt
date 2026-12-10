# Task 05 · Subtitles and dramatic reveal

**Branch** `task/05-subtitles`

**Goal** Measure whether translation context affects when a viewer can infer a reveal.

**Edit scope** `src/subtitles/`, `tests/subtitles/`, and `results/05-subtitles/`. Keep shareable scenes with their provenance in the results directory.

## Work

1. Write or use shareable short scenes with numbered/time-coded lines. Mark the source reveal line and define what a viewer would need to infer it before translating.
2. Translate each line alone and translate using scene context. Document how the contextual method works, including whether it uses future lines and how its outputs align back to subtitle line IDs. Use the same model and settings where feasible and document any deviations. An offline stub can check alignment before model access is available.
3. For each output record the first line that reveals the information, whether it matches the source, and reviewer reasoning. Track losses in meaning and cases where using context introduces a spoiler.

## Acceptance

- First evidence contains one complete source scene, marked reveal, and both candidate versions if the model is available. Keep synthetic pipeline demonstrations clearly labeled.
- Final evidence compares three scenes and includes an aligned table with reveal positions, reasoning and model settings.
- Reproduction steps, evidence and reviewer limitations go in `results/05-subtitles/README.md`. Verify subtitle line IDs and timing survive the workflow.
