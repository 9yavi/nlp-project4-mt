# Task 04 · Error analysis and fact preservation

**Branch** `task/04-error-analysis`

**Role M4.** Trace translation errors, implement fact graphs, and coordinate a cross-group test.

**Edit scope** `src/facts/`, `tests/facts/`, `results/04-errors/`. Keep any exchange template in the results directory.

## Update · 12 December 2026 · Trace one success and one failure

Start with the [protected M1 forward handoff](../../handoffs/m1/README.md) and request M2’s reverse records privately. Use the existing Direct and English-pivot baseline. Select at least one success and one failure with IDs, direction, a short English gloss, the critical words and the fact preserved or changed. Trace where the change first appears in the source → English → target route. Check names, quantities, negation, script and roles. Ask the bilingual reviewer about ambiguous examples and reconcile with M3’s flags. Avoid frequency claims from selected examples.

Send M5 a shareable case table with evidence locations, error spans where permitted and limitations. Keep restricted sentences private. For the graph bonus, record source facts before translating fresh cases and retain the timing evidence. Label analysis of existing translations as retrospective. Record an exchange only after a partner returns results.

## Work

1. Choose a development example and mark facts such as participants, dates, numbers and relationships from the source evidence. Compare the reference, direct candidate, English intermediate and pivot candidate. If the pivot loses a fact, distinguish a loss in the English hop from a loss when producing Kazakh. Mark uncertain cases for bilingual review.
2. Build a compact error taxonomy from observed examples. With Task 03, inspect disagreements and possible reference ambiguity. Select held-out examples with a documented rule and retain their IDs. Give Task 05 the cases, their evidence and scope limits.
3. Encode source facts as entities and relations before translation and score preservation in both outputs. Document verified script, name and morphology failures for the hard-language bonus. Exchange a language-pair-neutral test and rubric with a partner and record the actual returned evidence.

## Acceptance

- First evidence is one traceable example of a changed name, number or relationship, including which hop changed it or why that is uncertain. A synthetic example can demonstrate the format while actual outputs are pending.
- Final evidence distinguishes observed error categories and includes representative cases with sources and reasons. A chosen case illustrates an error; report prevalence only from a suitable sample.
- Record the provenance, selection rule, and reproducible checks in `results/04-errors/README.md`.
