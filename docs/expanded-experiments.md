# Expanded experiments and evidence status

## Translation matrix

Each row is a separate evaluation per direction. Keep the NLLB comparison on the full frozen FLORES+ devtest set. If the expanded matrix uses a frozen subset, rerun the NLLB metrics on exactly that subset. Commit settings and aggregate metrics. Retain the intermediate English locally for every pivot run.

| Model | Routes in each direction | Evidence |
| --- | --- | --- |
| [NLLB-200 distilled 600M](https://huggingface.co/facebook/nllb-200-distilled-600M) | Direct and English pivot | Actual forward ten-item development run. All four forward/reverse routes completed a source-script smoke example on cached revision `f8d333a098d19b4fd9a8b18f94170487ad3f821d`. |
| [M2M100-418M](https://huggingface.co/facebook/m2m100_418M) | Direct and English pivot | Model card lists Uzbek `uz` and Kazakh `kk`; inference and target-script smoke remain pending. |
| [OPUS-MT Turkic→English](https://huggingface.co/Helsinki-NLP/opus-mt-trk-en) and [English→Turkic](https://huggingface.co/Helsinki-NLP/opus-mt-en-trk) | English pivot | Model metadata confirms `uzb_Latn` and `kaz_Cyrl` coverage. Prefix the second hop with its target token (`>>kaz_Cyrl<<` or `>>uzb_Latn<<`). Runtime inference and script verification remain pending. |
| NLLB + LoRA | Forward direct | [Author corpus](https://huggingface.co/datasets/Sanatbek/uzbek-kazakh-parallel-corpora) is public and viewer samples show Uzbek Latin and Kazakh Cyrillic. Its current dataset card does not specify a clear corpus-wide license. Confirm terms and audit normalized exact/near overlap before training. Pin the actual revision and report filtered rows. |

Record direction, model and resolved revision(s), route, split, ordered IDs, beam size, seed, date, device and latency method. Report corpus BLEU and chrF. For extra routes, keep separate per-system artifacts with `id`, `source`, `reference` and `translation`, plus `pivot_en` for two-hop routes. Join against the same manifest; the existing paired baseline JSONL remains valid for judge handoff. Never combine judgments from different directions, route pairs or data strata without labeling them.

## Confirmed and pending dependencies

- **FLORES+**. The cached Uzbek and Kazakh files have matching unique ID order for all 997 `dev` and 1,012 `devtest` rows. Matching IDs were checked before generating any held-out outputs in this preflight. M2 owns publication of the pinned manifest. The [dataset card](https://huggingface.co/datasets/openlanguagedata/flores_plus) lists gated access and evaluation-only use. Check the applicable terms before provider submission or redistribution.
- **GPU**. CPU NLLB inference is verified. This execution session exposed neither CUDA nor MPS. A member must run a short pilot on the intended training device before budgeting the adapter run. Free Colab is a fallback with variable GPU allocation.
- **Jev and council**. [TypeSafe documents Jev Choice](https://docs.typesafe.ai/introduction) as returning choices, probabilities and confidence. An authorized account/key and one real test decision are still needed. Log the provider/model and the actual approved evaluation inputs.
- **Bilingual calibration**. Need a named Uzbek–Kazakh reviewer and independent blind judgments. Record the actual set size and decision labels for kappa. Translation assistance alone is not an independent human judgment.
- **Cross-group exchange**. [CH2TR](https://github.com/afel6/CH2TR) is a candidate partner for a shared, language-pair-neutral rubric. Participation and an actual returned test are pending.
- **Hard language**. Record concrete script, named entity and morphological failure cases with bilingual review where available. The course award depends on instructor evaluation.
- **Other targeted bonuses**. M4 publishes source fact graphs and route-level preservation evidence. M5 uses short original scenes with declared reveal positions and compares line-by-line against contextual translation. Every claimed bonus needs its own run evidence.
