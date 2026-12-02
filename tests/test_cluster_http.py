import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools/compare_cluster_http.py"
REFERENCE = ROOT / "http/cluster-2026-12-02/reference.csv"
SUCCESS = [
    "[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1 s -- in io.tapstate.e2e.CloudCatalogConfigLatencyIT",
    "[INFO] BUILD SUCCESS",
]


class ClusterHttpComparisonTest(unittest.TestCase):
    def setUp(self):
        self.samples = []
        with REFERENCE.open() as source:
            for row in csv.DictReader(source):
                for key in ("ms1", "ms2", "ms3"):
                    self.samples.append(dict(path=row["route"], config_delay_ms=int(row["config_delay_ms"]),
                                             elapsed_ms=int(row[key])))

    def compare(self, samples, outcome):
        with tempfile.TemporaryDirectory() as directory:
            log = Path(directory) / "candidate.log"
            lines = ["CLOUD_CATALOG_CONFIG_SAMPLE " + json.dumps(sample) for sample in samples]
            log.write_text("\n".join(lines + outcome), encoding="utf-8")
            return subprocess.run([sys.executable, str(TOOL), str(log)], capture_output=True, text=True)

    def test_complete_run_reports_median_change_below_threshold(self):
        for sample in self.samples:
            if sample["path"] == "/api/cluster/context" and sample["config_delay_ms"] == 70:
                sample["elapsed_ms"] += 100
        result = self.compare(self.samples, SUCCESS)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("/api/cluster/context 70 696 796 +100 810 0", result.stdout)

    def test_exactly_one_second_breaches_threshold(self):
        self.samples[0]["elapsed_ms"] = 1000
        self.assertEqual(self.compare(self.samples, SUCCESS).returncode, 1)

    def test_wrong_sample_set_or_failed_build_cannot_pass(self):
        for samples, summary in [(self.samples[1:], SUCCESS), (self.samples + self.samples, SUCCESS),
                                 (self.samples, SUCCESS[:1] + ["[INFO] BUILD FAILURE"]),
                                 (self.samples, SUCCESS[1:])]:
            with self.subTest(size=len(samples), summary=summary):
                self.assertEqual(self.compare(samples, summary).returncode, 2)
