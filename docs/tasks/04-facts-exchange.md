# Task 04 · Facts as a graph and cross-group exchange

**Branch** `task/04-facts-exchange`

**Goal** Test whether translations preserve the relevant facts from the source and provide a small test another group can reuse.

**Edit scope** `src/facts/`, `tests/facts/`, and `results/04-facts/`. Put the exchange template and instructions in the results directory.

## Work

1. Pick a travel example or use the offline fixture. Before inspecting candidate translations, identify entities, counts, times and relationships in the source. Record these as nodes and edges or triples, each with an ID and source evidence.
2. For each candidate mark each relevant fact preserved, changed, missing or unclear. Explain judgments about transliteration and legitimate paraphrase. Keep item IDs and route labels when reporting.
3. Add cases that exercise different facts. Create an exchange template with language metadata, source text, source facts, both outputs, and a reviewer rubric. Document how another group can run it independently. Arrange any exchange through the maintainer.

## Acceptance

- First evidence has one source graph and a scored example for both routes, with a reason for every marked fact.
- Final evidence has multiple cases, a reusable test, and actual exchange evidence if completed.
- `results/04-facts/README.md` includes input provenance and how to reproduce the checks. Test the graph representation or any scorer you implement.
