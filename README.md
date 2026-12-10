# NLP Project 4: Uzbek to Kazakh Translation

Team Wolves compares direct translation with translation through English. Both routes use the same NLLB checkpoint, four beams, and identical Uzbek inputs.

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

The first run downloads the model and datasets. CPU is the default. Use `--device mps` or `--device cuda` if supported. Run the full evaluation split with `python src/translate.py --split devtest --limit 0` after the experimental settings are fixed. `--model-revision` and `--dataset-revision` accept a commit or tag for repeat runs.

This starter records translation outputs. Corpus BLEU, chrF, judge decisions, and bilingual calibration are subsequent evaluation steps.

## Verified development run

The ten-sentence `dev` run completed with four beams and seed 42. All ten records contain a source, reference, direct output, English intermediate, and pivot output. This run checks the pipeline before final evaluation on `devtest`.

## Join the team

Clone the repository, open it in your coding agent, and say:

> I am Task 03. Read AGENTS.md and start.

Replace `03` with your assigned task number. [AGENTS.md](AGENTS.md) maps task numbers to branches, briefs and verification commands. To check a clean clone without a model download:

```sh
python3 scripts/check_repo.py --task 03
python3 -m unittest discover -s tests -p 'test_*.py'
```

The checked-in fixture is synthetic. The verified NLLB development outputs were generated locally under `runs/`. Follow the [experiment contract](docs/contracts/experiment.md) when producing results for evaluation.
