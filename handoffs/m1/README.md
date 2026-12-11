# M1 handoff for M3 and M4

`M1-forward-devtest-1012.tar.gz.enc` contains the 1,012 aligned forward baseline outputs and their run settings. The paired JSONL has `id`, `source`, `reference`, `direct`, `pivot_en`, and `pivot`. M3 can prepare the blind judging inputs from the paired candidates. M4 can use the English intermediate to trace errors.

The archive is encrypted to protect the evaluation text from automated collection. Get the passphrase separately from the project lead after accepting the [FLORES+ access terms](https://huggingface.co/datasets/openlanguagedata/flores_plus). Keep the passphrase and extracted text out of Git. Run the command in a local working directory outside the repository, with the downloaded archive in that directory. OpenSSL will prompt for the passphrase.

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -md sha256 \
  -in M1-forward-devtest-1012.tar.gz.enc -out M1-forward-devtest-1012.tar.gz
tar -xzf M1-forward-devtest-1012.tar.gz
```

- Encrypted archive SHA-256: `a21c46910b7ed2bd2153dd3392be88753e7ec5e74da95dafd40afe5d38bc8e69`
- Extracted JSONL SHA-256: `c74bd4239ba08462ce9e56a5b14278b6f29ee35ed8019f08a9601a3f7a775e48`
- Source and reference text are from [OLDI FLORES+](https://huggingface.co/datasets/openlanguagedata/flores_plus) under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), dataset revision `286d1e920e5ad8cf3a5bbbb5baac111d13d082de`. The benchmark rows were combined with generated baseline outputs.
- Aggregate results and reproduction instructions are in [submission PR #2](https://github.com/9yavi/nlp-project4-submission/pull/2).
