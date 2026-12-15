"""Pair archived SU2 pressure predictions with NASA-hosted Test 2308 measurements."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import tempfile
from pathlib import Path
from urllib.request import urlopen

CASE = Path(__file__).resolve().parent
sys.path.insert(0, str(CASE.parents[1] / "scripts"))
from grouped_residuals import summarize

EXPERIMENT_URL = "https://www.grc.nasa.gov/www/wind/valid/m6wing/ONERAb114.tec"
EXPERIMENT_HASH = "1e99e2ba5b70c2988c3a12b3daeaf1d31ebeed5a4241f15a77af5f95d49ba0ea"
PREDICTIONS = CASE / "su2_predictions.csv"


def predictions():
    matched = {}
    with PREDICTIONS.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            key = (float(row["span"]), row["side"], float(row["x_over_c"]))
            if key in matched:
                raise ValueError(f"Duplicate prediction at {key}")
            matched[key] = float(row["su2_cp"])
    return matched


def verify(experiment):
    experiment_hash = hashlib.sha256(experiment).hexdigest()
    normalized_hash = hashlib.sha256(experiment.replace(b"\r\n", b"\n")).hexdigest()
    if EXPERIMENT_HASH not in {experiment_hash, normalized_hash}:
        raise ValueError("The experiment file does not match the pinned ONERA M6 Test 2308 download.")
    predicted = predictions()
    observations = []
    unpaired = []
    for line in experiment.decode("ascii").splitlines():
        fields = line.split()
        if not fields or not fields[0].isdigit():
            continue
        point, x, span, z, measured = map(float, fields)
        side = "upper" if z > 0 else "lower" if z < 0 else "unassigned"
        value = predicted.pop((span, side, x), None)
        if value is None:
            reason = "z/L is zero; neither surface is assigned" if z == 0 else "no stored prediction at this key"
            unpaired.append(dict(point=int(point), span=span, x_over_c=x, z_over_l=z, reason=reason))
        else:
            observations.append((span, side, x, measured, value))
    if predicted:
        raise ValueError("The prediction file contains keys absent from the experiment.")
    with tempfile.TemporaryDirectory() as temp:
        paired_csv = Path(temp) / "paired.csv"
        with paired_csv.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["span", "side", "x_over_c", "experiment_cp", "su2_cp"])
            writer.writerows(observations)
        results = summarize(
            paired_csv, reference="experiment_cp", observed="su2_cp", group="span",
            keys=["side", "x_over_c"], expected=len(observations) + len(unpaired),
        )
    return dict(
        scope="Post-processing of saved SU2 predictions",
        experimental_source=EXPERIMENT_URL,
        experiment_sha256=experiment_hash,
        predictions_sha256=hashlib.sha256(PREDICTIONS.read_bytes()).hexdigest(),
        unpaired=unpaired,
        **results,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--experiment", type=Path, help="Use a saved ONERAb114.tec instead of downloading it")
    parser.add_argument("--output", type=Path, help="Write JSON to a new file, in addition to the text summary")
    args = parser.parse_args()
    try:
        if args.experiment:
            data = args.experiment.read_bytes()
        else:
            with urlopen(EXPERIMENT_URL, timeout=20) as response:
                data = response.read(100_000)
        result = verify(data)
        if args.output:
            with args.output.open("x", encoding="utf-8") as stream:
                json.dump(result, stream, indent=2, allow_nan=False)
                stream.write("\n")
    except (OSError, ValueError, csv.Error, OverflowError) as error:
        parser.error(f"{error} Supply --experiment with the original file for an offline run.")
    total = result["overall"]
    print(f"ONERA M6 Test 2308: {total['n']}/{result['expected']} pressure measurements paired")
    print(f"Overall Cp RMSE: {total['rmse']:.5f}; MAE: {total['mae']:.5f}")
    print("y/b       points     Cp RMSE    Share of squared error")
    for span, row in sorted(result["by_group"].items(), key=lambda entry: float(entry[0])):
        share = row["sse_fraction"]
        label = f"{share:>9.2%}" if share is not None else "       NA"
        print(f"{float(span):.2f}      {row['n']:>6}     {row['rmse']:.5f}    {label}")
    for missing in result["unpaired"]:
        print(f"Unpaired at y/b={missing['span']}, x/c={missing['x_over_c']}: {missing['reason']}.")
    print("Scope: saved predictions and measured Cp; validation of the solver and mesh is outside this check.")


if __name__ == "__main__":
    main()
