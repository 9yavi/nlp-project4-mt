# Expanded experiments and evidence status

## Translation matrix

Each row is a separate evaluation per direction. Keep the NLLB comparison on the full frozen FLORES+ devtest set. If the expanded matrix uses a frozen subset, rerun the NLLB metrics on exactly that subset. Commit settings and aggregate metrics. Retain the intermediate English locally for every pivot run.

| Model | Routes in each direction | Evidence |
| --- | --- | --- |
| [NLLB-200 distilled 600M](https://huggingface.co/facebook/nllb-200-distilled-600M) | Direct and English pivot | Full forward and reverse runs completed on 1,012 frozen pairs per direction, using revision `f8d333a098d19b4fd9a8b18f94170487ad3f821d`. Forward results merged in PR #2 and reverse results in PR #1. |
| [M2M100-418M](https://huggingface.co/facebook/m2m100_418M) | Direct and English pivot | The forward and reverse comparisons ran on the matched 100-ID subset. Report script checks and quality limits alongside aggregate scores. |
| [OPUS-MT Turkic→English](https://huggingface.co/Helsinki-NLP/opus-mt-trk-en) and [English→Turkic](https://huggingface.co/Helsinki-NLP/opus-mt-en-trk) | English pivot | Model metadata confirms `uzb_Latn` and `kaz_Cyrl` coverage. Prefix the second hop with its target token (`>>kaz_Cyrl<<` or `>>uzb_Latn<<`). The forward and reverse pivot comparisons ran on the matched 100-ID subset. |
| NLLB + LoRA | Forward direct | Apertium pilots (39 and 112) and OPUS Wikimedia (5,000) completed. Wikimedia LoRA on 13,485 pairs is planned. |
| NLLB partial fine-tuning | Forward direct | Planned comparison of the final two decoder blocks with LoRA on the same 13,485 pairs. |

Record direction, model and resolved revision(s), route, split, ordered IDs, beam size, seed, date, device and latency method. Report corpus BLEU and chrF. For extra routes, keep separate per-system artifacts with `id`, `source`, `reference` and `translation`, plus `pivot_en` for two-hop routes. Join against the same manifest; the existing paired baseline JSONL remains valid for judge handoff. Never combine judgments from different directions, route pairs or data strata without labeling them.

## Expanded training status · 12 December 2026

[PR #3](https://github.com/9yavi/nlp-project4-submission/pull/3) merged the [training report](https://github.com/9yavi/nlp-project4-submission/blob/main/results/02-reverse/expanded-training.md). The team audited 121,138 rows from the [candidate CSV](https://huggingface.co/datasets/Sanatbek/uzbek-kazakh-parallel-corpora) and could not establish rights across the collection. The expanded training run used OPUS Wikimedia v20260327 instead. The 18,537 aligned rows left 13,485 eligible training pairs after filtering and reserving 250 validation pairs. The first run trained on 5,000 pairs for one pass.

On 1,012 frozen forward examples, direct NLLB scored 13.87 BLEU and 48.33 chrF. The adapter scored 14.78 and 50.71. Both paired intervals for the differences were positive for this training seed.

[Task 02](tasks/02-data-and-reverse.md) now compares two fresh runs on all 13,485 eligible pairs. M3 and M4 use the original paired translations. M5 can use the merged evidence now.

## Confirmed and pending dependencies

- **FLORES+**. The cached Uzbek and Kazakh files have matching unique ID order for all 997 `dev` and 1,012 `devtest` rows. Matching IDs were checked before generating any held-out outputs in this preflight. The pinned manifest is available in submission PR #1. The [dataset card](https://huggingface.co/datasets/openlanguagedata/flores_plus) lists gated access and evaluation-only use. Check the applicable terms before provider submission or redistribution.
- **GPU**. CPU NLLB inference is verified. M2 completed the 112-pair adapter run on CUDA. Measure throughput on the device intended for the expanded run before scheduling the larger job. Free Colab is a fallback with variable GPU allocation.
- **Jev and council**. [TypeSafe documents Jev Choice](https://docs.typesafe.ai/introduction) as returning choices, probabilities and confidence. An authorized account/key and one real test decision are still needed. Log the provider/model and the actual approved evaluation inputs.
- **Bilingual calibration**. The lead has identified an Uzbek–Kazakh reviewer. Independent blind judgments are still pending. Record the actual set size and decision labels for kappa. Translation assistance alone is not an independent human judgment.
- **Cross-group exchange**. [CH2TR](https://github.com/afel6/CH2TR) is a candidate partner for a shared, language-pair-neutral rubric. Participation and an actual returned test are pending.
- **Hard language**. Record concrete script, named entity and morphological failure cases with bilingual review where available. The course award depends on instructor evaluation.
- **Other targeted bonuses**. M4 publishes source fact graphs and route-level preservation evidence. M5 uses short original scenes with declared reveal positions and compares line-by-line against contextual translation. Every claimed bonus needs its own run evidence.
