"""Run the deterministic reference controls and serialize exact observations."""

import json
from fractions import Fraction
from pathlib import Path
import sys

from reference import step


def encode(value):
    if isinstance(value, Fraction):
        return str(value)
    raise TypeError(type(value).__name__)


def dump(data):
    return json.dumps(data, default=encode, sort_keys=True)


def observations(config):
    for case in config["cases"]:
        name = case["name"]
        inputs = {key: val for key, val in case.items() if key != "name"}
        yield {"case": name, **step(**inputs)}
        yield {"case": name + "_founder_first",
               **step(**inputs, order="founder_first")}
    for case in config["cases"][:2]:
        inputs = {key: val for key, val in case.items() if key != "name"}
        inputs["stock"] = config["changed_supply"]
        yield {"case": case["name"] + "_changed_supply", **step(**inputs)}
    n = config["mixture_residents"]
    for label, stock in (("primary", config["cases"][0]["stock"]),
                         ("changed_supply", config["changed_supply"])):
        for g in range(n + 1):
            yield {"case": f"{label}_mixture_{g}", **step(g, n-g, stock)}
    for order in ("resident_first", "founder_first"):
        yield {"case": f"shortage_{order}",
               **step(n, 0, config["shortage_stock"], order=order)}


def main(config_path, output_directory=None):
    config = json.loads(Path(config_path).read_text())
    rows = list(observations(config))
    summary = {
        "run_id": config["run_id"],
        "randomness": "none; configured seed unused",
        "units": "divisible food units (rational strings), birds (integer counts)",
        "observations": len(rows),
        "named_cases": [r for r in rows if "_mixture_" not in r["case"]],
        "primary_positive_generalists": [
            r["generalists"] for r in rows
            if r["case"].startswith("primary_mixture_")
            and r["net_change_per_founder"] > 0],
        "changed_supply_positive_generalists": [
            r["generalists"] for r in rows
            if r["case"].startswith("changed_supply_mixture_")
            and r["net_change_per_founder"] > 0],
    }
    if output_directory is None:
        print("Case                      Requests (s,l)   Large before L   L eaten   F(1)   g")
        for r in summary["named_cases"]:
            req = ",".join(map(str, r["resident_requested"]))
            print(f"{r['case']:26} {req:15} {str(r['stock_before_focal'][1]):16} "
                  f"{str(r['focal_consumed'][1]):9} {r['focal_end']:4} "
                  f"{r['net_change_per_founder']:+3}")
        return
    out = Path(output_directory)
    out.mkdir(parents=True, exist_ok=True)
    (out / "raw.jsonl").write_text("".join(dump(row) + "\n" for row in rows))
    (out / "summary.json").write_text(dump(summary) + "\n")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 0:
        main(Path(__file__).resolve().parent.parent / "config.json")
    elif len(args) == 2:
        main(*args)
    else:
        sys.exit("Usage: run.py [CONFIG OUTPUT_DIRECTORY]")
