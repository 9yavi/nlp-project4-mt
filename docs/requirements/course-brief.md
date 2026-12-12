# COE025 Project 4 requirements

Sources: instructor YİĞİT BEKİR KAYA's Blackboard announcement, “Project 4: baselines and bonus points”, and the Week 12 lecture (slides 15 and 19 in particular). The lecture refers to `PROJECT_4_BRIEF.md` for recording templates. Obtain the original brief from the course materials before the final submission audit.

| Course requirement | Owner | Evidence |
| --- | --- | --- |
| Select a rare direction with two non-English endpoints and a concrete user need. Register languages and dataset in the shared Project 4 sheet. Pair exclusivity applies in both orders. | Maintainer, 01 | Registration confirmation; problem statement and evidence of data scarcity |
| Compare direct translation and English pivot on the same frozen held-out inputs. The baseline uses NLLB-200 distilled 600M, source and target language/script tags, and four beams for all legs. Save the English intermediate, date, seed and settings. Explain any deviations. | 02 freezes IDs; 01 runs translation | Frozen ID manifest, settings and paired outputs |
| Report corpus BLEU and go beyond it. | 01 | Corpus BLEU and chrF table with metric signatures |
| LLM judging uses blind A/B, a fresh session with positions swapped, and a reference-visible round. Allow tie and review, keep system mapping hidden during judging, and flag conflicts for bilingual review. | 03 | Prompts, logs, decoded votes and conflict list |
| Calibrate against independent bilingual judgments on held-out items. Report Cohen's kappa separately for each evaluated direction and inspect disagreements. | 03; 02 provides reverse output if available | Human and model label counts, kappa, and disagreement analysis |
| Presentation explains the problems encountered and how the team dealt with them. | 04 provides error analysis; 05 assembles presentation | Reproducible results and concrete examples |

## Course bonuses targeted by Team Wolves

| Bonus | Owner |
| --- | --- |
| Reverse direction and its pivot baseline; tagged fine-tuning or adapter comparison | 02 |
| Jev and a council of judges from different providers | 03 |
| Facts as a graph and cross-group test exchange | 04 |
| Subtitle translation that preserves the dramatic reveal | 05 |
| A difficult language, with demonstrated failure modes | 04 documents real failures; maintainer checks eligibility |

## Team decisions and open checks

- Team Wolves selected Northern Uzbek (`uzn_Latn`) → Kazakh (`kaz_Cyrl`) with English (`eng_Latn`) as pivot. Travel and transit examples motivate preserving names, numbers and relationships. FLORES+ provides a general benchmark, so report separately on any travel examples.
- Use FLORES+ `dev` for pipeline checks and freeze eligible `devtest` IDs and the dataset revision before viewing its model outputs. Record any earlier exposure if relevant. Separate adapter data from evaluation data.
- The earlier submission notice was recorded as Monday 14 December 2026 at 09:00 Istanbul time, one group upload of code and presentation. Check the current Blackboard notice before final handoff.
- The live [P4 registration tab](https://docs.google.com/spreadsheets/d/1FDTt9pfkruE6YimAbV49zm6UlXDQ3rbI4VSbHtUozcc/edit#gid=1419673972) lists Wolves in row 11. On 12 December 2026 the row was updated with FLORES+, OPUS Wikimedia and Apertium counts. The 13,485 figure is the eligible training pool. The completed Wikimedia run used 5,000. Reconcile after any further runs. Check the original brief when available and use Week 12 study slides 41, 43 and 44 to review per-direction coverage and record fields.
