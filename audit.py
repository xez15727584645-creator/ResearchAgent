import argparse
import csv
import math
from pathlib import Path


def audit(path):
    groups = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = ("model", "seed", "split", "fde")
        for row in reader:
            for field in fields:
                if not (row.get(field) or "").strip():
                    raise ValueError(f"Line {reader.line_num}: missing {field}")
            key = (row["model"].strip(), row["seed"].strip())
            split = row["split"].strip()
            score = float(row["fde"])
            if split not in ("val", "test") or not math.isfinite(score) or score < 0:
                raise ValueError(row)
            group = groups.setdefault(key, {})
            if split in group:
                raise ValueError(f"Duplicate measurement {key} {split}")
            group[split] = score

    if not groups or any(len(g) != 2 for g in groups.values()):
        raise ValueError("Every run needs validation and test measurements")
    seeds = {seed for _, seed in groups}
    models = sorted({model for model, _ in groups})
    if len(groups) != len(models) * len(seeds):
        raise ValueError("Unmatched seeds")

    def mean(model, split):
        return math.fsum(groups[model, seed][split] for seed in seeds) / len(seeds)

    winner = min(models, key=lambda model: mean(model, "val"))
    print(f"Selected by validation FDE: {winner} ({len(seeds)} seeds)")
    for model in models:
        print(f"{model}: val {mean(model, 'val'):.2f}, test {mean(model, 'test'):.2f}")
        if model != winner and mean(model, "test") < mean(winner, "test"):
            print(f"Rank reversal against {model} on test")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    try:
        audit(parser.parse_args().csv)
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
