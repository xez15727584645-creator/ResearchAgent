# ResearchAgent

A deterministic experiment audit tool for research workflows. Supply a CSV like `demo.csv` with one validation and one test FDE per model and seed. The tool rejects duplicates, incomplete runs and unmatched seeds. It selects the lowest mean validation FDE, breaking ties alphabetically, and flags test ranking reversals. The example is synthetic.

## Run with Python 3.10+

```sh
python audit.py demo.csv
```

## Example output

```text
Selected by validation FDE: ridge (2 seeds)
mlp: val 24.00, test 24.00
Rank reversal against mlp on test
ridge: val 22.00, test 26.00
```
