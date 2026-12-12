# NLP Project 4: Uzbek to Kazakh Translation

Team Wolves compares direct translation with translation through English. Both routes use the same NLLB checkpoint, four beams, and identical Uzbek inputs.

This repository contains the team task cards, experiment design, and a runnable development example. Start with the [task index](AGENTS.md) or read the [experiment plan](docs/expanded-experiments.md). Team members with access can follow the [submission workflow](docs/submission-workflow.md) to work in the separate private submission repository.

| Setting | Value |
| --- | --- |
| Source | Northern Uzbek (`uzn_Latn`) |
| Target | Kazakh (`kaz_Cyrl`) |
| Pivot | English (`eng_Latn`) |
| Model | [NLLB-200 distilled 600M](https://huggingface.co/facebook/nllb-200-distilled-600M) |
| Dataset | [FLORES+](https://huggingface.co/datasets/openlanguagedata/flores_plus) |

## Team progress · 12 December 2026

The [submission results](https://github.com/9yavi/nlp-project4-submission/tree/main/results) include Direct and English pivot on 1,012 FLORES+ pairs in each direction. [Wikimedia LoRA](https://github.com/9yavi/nlp-project4-submission/blob/main/results/02-reverse/expanded-training.md) trained on 5,000 pairs and scored 14.78 BLEU and 50.71 chrF on forward Direct. The unadapted model scored 13.87 and 48.33.

- M2 reported forward LoRA and partial fine-tuning on 13,485 pairs in [PR #4](https://github.com/9yavi/nlp-project4-submission/pull/4). [Task 02](docs/tasks/02-data-and-reverse.md) now compares separate adapters with one shared adapter for both directions.
- M3 and M4 use the [protected forward handoff](handoffs/m1/README.md) and the reverse outputs from M2. Request access privately. Keep text, mappings and passwords out of commits.
- M5 can prepare the report and slides now. Label additional runs pending until evidence arrives.

## Run the first ten development examples

Use Python 3.12. Accept the dataset access conditions on the FLORES+ page, then sign in with a Hugging Face read token. Keep the token out of the repository.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
hf auth login
python src/translate.py
```

The script writes `runs/dev-10.jsonl`. Each record includes the source sentence, the Kazakh reference, both Kazakh translations, and the saved English intermediate. Run settings and dataset fingerprints are kept in `runs/dev-10.settings.json`.

The first run downloads the model and datasets. CPU is the default. Use `--device mps` or `--device cuda` if supported. The held-out evaluation follows the frozen-manifest workflow in the submission repository. `--model-revision` and `--dataset-revision` accept a commit or tag for repeat runs.

This starter records translation outputs. Corpus BLEU, chrF, judge decisions, and bilingual calibration are subsequent evaluation steps.

## Verified development run

The ten-sentence `dev` run completed with four beams and seed 42. All ten records contain a source, reference, direct output, English intermediate, and pivot output. This run checks the pipeline before final evaluation on `devtest`.
