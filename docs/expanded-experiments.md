# Expanded experiments and evidence status

## Translation matrix

Each row is a separate evaluation per direction. Keep the NLLB comparison on the full frozen FLORES+ devtest set. If the expanded matrix uses a frozen subset, rerun the NLLB metrics on exactly that subset. Commit settings and aggregate metrics. Retain the intermediate English locally for every pivot run.

| Model | Routes in each direction | Evidence |
| --- | --- | --- |
| [NLLB-200 distilled 600M](https://huggingface.co/facebook/nllb-200-distilled-600M) | Direct and English pivot | Full forward and reverse runs completed on 1,012 frozen pairs per direction, using revision `f8d333a098d19b4fd9a8b18f94170487ad3f821d`. Forward metrics are under preparation for Task 01. Reverse evidence is in submission PR #1. |
| [M2M100-418M](https://huggingface.co/facebook/m2m100_418M) | Direct and English pivot | The forward and reverse comparisons ran on the matched 100-ID subset. Report script checks and quality limits alongside aggregate scores. |
| [OPUS-MT Turkic→English](https://huggingface.co/Helsinki-NLP/opus-mt-trk-en) and [English→Turkic](https://huggingface.co/Helsinki-NLP/opus-mt-en-trk) | English pivot | Model metadata confirms `uzb_Latn` and `kaz_Cyrl` coverage. Prefix the second hop with its target token (`>>kaz_Cyrl<<` or `>>uzb_Latn<<`). The forward and reverse pivot comparisons ran on the matched 100-ID subset. |
| NLLB + LoRA | Forward direct | [Author corpus](https://huggingface.co/datasets/Sanatbek/uzbek-kazakh-parallel-corpora) is public and viewer samples show Uzbek Latin and Kazakh Cyrillic. The 112-pair Apertium LoRA run is in submission PR #1. See the expanded training status below for the larger corpus. |

Record direction, model and resolved revision(s), route, split, ordered IDs, beam size, seed, date, device and latency method. Report corpus BLEU and chrF. For extra routes, keep separate per-system artifacts with `id`, `source`, `reference` and `translation`, plus `pivot_en` for two-hop routes. Join against the same manifest; the existing paired baseline JSONL remains valid for judge handoff. Never combine judgments from different directions, route pairs or data strata without labeling them.

## Expanded training status

- **Training source:** [Uzbek–Kazakh Parallel Corpora](https://huggingface.co/datasets/Sanatbek/uzbek-kazakh-parallel-corpora), [full CSV](https://huggingface.co/datasets/Sanatbek/uzbek-kazakh-parallel-corpora/blob/d13f750950ca7a5cf0f2931a6e315b0ea3fc30e3/parallel_data/uz_kz_full.csv). The retrieved file has 121,138 rows and 121,138 unique IDs. The initial screen retained 120,489 pairs after dropping 397 normalized duplicate pairs and 252 rows below the expected-script threshold. No rows had an exact normalized match on either language against FLORES+ dev or devtest. Near-match screening and final training eligibility are pending. The [dataset paper](https://doi.org/10.1016/j.dib.2024.110194) describes training use; the dataset card does not specify a corpus-wide license. Record the terms and source provenance before using the selected subset for training.
- **Execution:** M2 and the maintainer own the expanded experiment. Start with a target of 5,000 eligible training pairs and a separate validation split. Measure throughput before deciding whether to scale to 20,000 or add partial fine-tuning. Evaluate on the existing frozen 1,012 pairs against unadapted NLLB Direct. Treat the 112-pair run as earlier context from a different corpus. Both proposed training sizes are targets. Expanded training has not started.
- **Task handoff:** M1 packages the current baseline evidence and paired-output handoff. M3 continues three-round judging and bilingual calibration on the original Direct/Pivot comparison. M4 continues baseline error tracing and fact graphs. M5 assembles the report and adds the adaptation comparison once measured. Existing task numbers, branches, and onboarding prompts apply.
- **Delivery:** Keep the raw CSV and sentence-level artifacts in authorized local storage. Put training code, provenance, final filtered counts, and measured aggregate results on the expanded-training branch in the submission repository. The team repository links to the upstream source.

## Confirmed and pending dependencies

- **FLORES+**. The cached Uzbek and Kazakh files have matching unique ID order for all 997 `dev` and 1,012 `devtest` rows. Matching IDs were checked before generating any held-out outputs in this preflight. The pinned manifest is available in submission PR #1. The [dataset card](https://huggingface.co/datasets/openlanguagedata/flores_plus) lists gated access and evaluation-only use. Check the applicable terms before provider submission or redistribution.
- **GPU**. CPU NLLB inference is verified. M2 completed the 112-pair adapter run on CUDA. Measure throughput on the device intended for the expanded run before scheduling the larger job. Free Colab is a fallback with variable GPU allocation.
- **Jev and council**. [TypeSafe documents Jev Choice](https://docs.typesafe.ai/introduction) as returning choices, probabilities and confidence. An authorized account/key and one real test decision are still needed. Log the provider/model and the actual approved evaluation inputs.
- **Bilingual calibration**. Need a named Uzbek–Kazakh reviewer and independent blind judgments. Record the actual set size and decision labels for kappa. Translation assistance alone is not an independent human judgment.
- **Cross-group exchange**. [CH2TR](https://github.com/afel6/CH2TR) is a candidate partner for a shared, language-pair-neutral rubric. Participation and an actual returned test are pending.
- **Hard language**. Record concrete script, named entity and morphological failure cases with bilingual review where available. The course award depends on instructor evaluation.
- **Other targeted bonuses**. M4 publishes source fact graphs and route-level preservation evidence. M5 uses short original scenes with declared reveal positions and compares line-by-line against contextual translation. Every claimed bonus needs its own run evidence.
