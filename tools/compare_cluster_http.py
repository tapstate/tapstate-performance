"""Compare a CloudCatalogConfigLatencyIT Maven log with the recorded serial run."""

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

REFERENCE = Path(__file__).resolve().parents[1] / "http/cluster-2026-12-02/reference.csv"
SAMPLE = "CLOUD_CATALOG_CONFIG_SAMPLE "
CLASS = "io.tapstate.e2e.CloudCatalogConfigLatencyIT"


def read_reference():
    groups = {}
    with REFERENCE.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            key = row["route"], int(row["config_delay_ms"])
            if key in groups:
                raise ValueError(f"duplicate reference group: {key}")
            groups[key] = [int(row[name]) for name in ("ms1", "ms2", "ms3")]
    return groups


def compare(path):
    reference = read_reference()
    samples = defaultdict(list)
    outcomes = []
    class_results = []
    with path.open(encoding="utf-8") as log:
        for number, raw in enumerate(log, 1):
            line = re.sub(r"\x1b\[[0-9;]*m", "", raw).strip()
            if line in ("[INFO] BUILD SUCCESS", "[INFO] BUILD FAILURE"):
                outcomes.append(line)
            if "Tests run:" in line and line.endswith(" -- in " + CLASS):
                class_results.append("Tests run: 1, Failures: 0, Errors: 0, Skipped: 0," in line)
            if line.startswith(SAMPLE):
                record = json.loads(line[len(SAMPLE):])
                route, delay, elapsed = (record[key] for key in ("path", "config_delay_ms", "elapsed_ms"))
                if not isinstance(route, str) or type(delay) is not int or type(elapsed) is not int or elapsed < 0:
                    raise ValueError(f"invalid sample on line {number}")
                samples[route, delay].append(elapsed)

    if reference.keys() != samples.keys() or any(len(samples[k]) != len(v) for k, v in reference.items()):
        raise ValueError("incomparable workload: expected three samples per reference route and delay")

    print("route delay_ms reference_median_ms candidate_median_ms delta_ms max_ms at_or_over_1s")
    breaches = 0
    for (route, delay), base in sorted(reference.items()):
        values = samples[route, delay]
        old, new = median(base), median(values)
        count = sum(value >= 1000 for value in values)
        print(route, delay, old, new, f"{new-old:+}", max(values), count)
        breaches += count
    if outcomes != ["[INFO] BUILD SUCCESS"] or class_results != [True]:
        raise ValueError("expected one complete Maven build and one successful, unskipped fixture")
    return int(breaches > 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="complete Maven output for one fixture run")
    args = parser.parse_args()
    try:
        sys.exit(compare(args.log))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
