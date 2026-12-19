"""Independent known-answer controls; no use of the implementation as oracle."""

from fractions import Fraction as F
import json
from pathlib import Path
import tempfile
import unittest

from reference import step
from run import main


class ReferenceTests(unittest.TestCase):
    def test_four_table_rows(self):
        # Literal expected values transcribed from example.md and Table 3.1.
        cases = [
            (100, 0, 1, (4, 4), 8, (4, 1), 1, 0, -1, (4, 0)),
            (50, 50, 1, (6, 2), 8, (2, 3), 3, 2, 1, (2, 0)),
            (100, 0, "1/2", (2, 2), 4, (6, 3), 3, 2, 1, (6, 0)),
            (75, 25, 1, (5, 3), 8, (3, 2), 2, 0, -1, (3, 0)),
        ]
        for ng, ns, scale, q, total, rem, intake, end, net, final in cases:
            with self.subTest(ng=ng, scale=scale):
                row = step(ng, ns, demand_scale=scale)
                self.assertEqual(row["stock_supplied"], (8, 5))
                self.assertEqual(row["resident_requested"], q)
                self.assertEqual(row["resident_total_requested"], total)
                self.assertEqual(row["resident_removed"], q)
                self.assertEqual(row["resident_consumed"], q)
                self.assertEqual(row["stock_after_resident"], rem)
                self.assertEqual(row["focal_requested"], (0, 3))
                self.assertEqual(row["stock_before_focal"], rem)
                self.assertEqual(row["focal_removed"], (0, intake))
                self.assertEqual(row["focal_consumed"], (0, intake))
                self.assertEqual(row["stock_final"], final)
                self.assertEqual(row["focal_start"], 1)
                self.assertEqual(row["focal_end"], end)
                self.assertEqual(row["net_change_per_founder"], net)
                self.assertEqual((row["residents_start"], row["residents_end"]), (100, 100))
                self.assertEqual(row["focal_share_start"], F(1, 101))
                self.assertEqual(row["focal_share_end"], F(end, 100+end))

    def test_threshold_all_101_mixtures(self):
        for ng in range(101):
            with self.subTest(ng=ng):
                row = step(ng, 100-ng)
                ql = F(ng, 25)  # independent algebraic oracle
                self.assertEqual(row["resident_requested"][1], ql)
                self.assertEqual(row["resident_total_requested"], 8)
                self.assertEqual(ql <= 2, ng <= 50)
                self.assertEqual(row["net_change_per_founder"], 1 if ng <= 50 else -1)
        self.assertEqual(step(50, 50)["focal_consumed"][1], 3)
        self.assertEqual(step(51, 49)["focal_consumed"][1], F(74, 25))

    def test_changed_supply_pair_and_threshold(self):
        original = step(100, 0, (6, 7))
        shifted = step(50, 50, (6, 7))
        self.assertEqual(original["stock_after_resident"], (2, 3))
        self.assertEqual(shifted["stock_after_resident"], (0, 5))
        for row in (original, shifted):
            self.assertEqual(row["focal_consumed"], (0, 3))
            self.assertEqual(row["focal_end"], 2)
        # For all 100-resident mixtures at stock 7, Q_l <= 4.
        for ng in range(101):
            row = step(ng, 100-ng, (6, 7))
            self.assertEqual(row["net_change_per_founder"], 1)
        # Boundary beyond 100 residents, holding stock 7 and original mapping.
        self.assertEqual(step(101, 0, (6, 7))["net_change_per_founder"], -1)

    def test_founder_first_all_four(self):
        for ng, ns, scale, q, consumed, final in [
            (100, 0, 1, (4, 4), (4, 2), (4, 0)),
            (50, 50, 1, (6, 2), (6, 2), (2, 0)),
            (100, 0, "1/2", (2, 2), (2, 2), (6, 0)),
            (75, 25, 1, (5, 3), (5, 2), (3, 0)),
        ]:
            with self.subTest(ng=ng, scale=scale):
                row = step(ng, ns, demand_scale=scale, order="founder_first")
                self.assertEqual(row["stock_before_focal"], (8, 5))
                self.assertEqual(row["focal_consumed"], (0, 3))
                self.assertEqual(row["stock_before_resident"], (8, 2))
                self.assertEqual(row["resident_requested"], q)
                self.assertEqual(row["resident_removed"], consumed)
                self.assertEqual(row["resident_consumed"], consumed)
                self.assertEqual(row["stock_final"], final)
                self.assertEqual(row["focal_end"], 2)
                self.assertEqual(row["net_change_per_founder"], 1)

    def test_shortage_and_mass_balance(self):
        row = step(100, 0, (1, 1))
        self.assertEqual(row["resident_requested"], (4, 4))
        self.assertEqual(row["resident_removed"], (1, 1))
        self.assertEqual(row["focal_consumed"], (0, 0))
        self.assertEqual(row["focal_end"], 0)
        first = step(100, 0, (1, 1), order="founder_first")
        self.assertEqual(first["focal_removed"], (0, 1))
        self.assertEqual(first["focal_consumed"], (0, 1))
        self.assertEqual(first["resident_removed"], (1, 0))
        self.assertEqual(first["focal_end"], 0)
        for result in (row, first, step(50, 50), step(100, 0, (6, 7))):
            for j in range(2):
                self.assertEqual(result["stock_supplied"][j],
                                 result["resident_removed"][j] +
                                 result["focal_removed"][j] + result["stock_final"][j])
                self.assertEqual(result["resident_removed"][j], result["resident_consumed"][j])
                self.assertEqual(result["focal_removed"][j], result["focal_consumed"][j])

    def test_half_demand_breaks_count_proxy(self):
        self.assertEqual(step(100, 0, demand_scale="1/2")["resident_requested"][1], 2)
        self.assertEqual(step(100, 0, demand_scale="1/2")["net_change_per_founder"], 1)

    def test_no_food_and_invalid_inputs(self):
        self.assertEqual(step(100, 0, (0, 0))["focal_end"], 0)
        self.assertEqual(step(100, 0, (0, 0), order="founder_first")["focal_end"], 0)
        for args, kwargs in [
            ((-1, 101), {}), ((100, 0), {"stock": (-1, 5)}),
            ((100, 0), {"stock": (8,)}), ((100, 0), {"demand_scale": 0.5}),
            ((100, 0), {"order": "random"}),
        ]:
            with self.assertRaises(ValueError):
                step(*args, **kwargs)

    def test_serialized_record(self):
        config = Path(__file__).resolve().parent.parent / "config.json"
        with tempfile.TemporaryDirectory() as tmp:
            main(config, tmp)
            summary = json.loads((Path(tmp) / "summary.json").read_text())
            rows = [json.loads(line) for line in (Path(tmp) / "raw.jsonl").read_text().splitlines()]
            self.assertEqual(len(rows), 214)
            self.assertEqual(summary["observations"], 214)
            self.assertEqual(summary["primary_positive_generalists"], list(range(51)))
            self.assertEqual(summary["changed_supply_positive_generalists"], list(range(101)))
            row = next(r for r in rows if r["case"] == "primary_mixture_51")
            self.assertEqual(row["resident_requested"][1], "51/25")
            self.assertEqual(row["focal_consumed"][1], "74/25")
            self.assertEqual(row["focal_end"], 0)


if __name__ == "__main__":
    unittest.main()
