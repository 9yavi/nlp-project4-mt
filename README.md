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
