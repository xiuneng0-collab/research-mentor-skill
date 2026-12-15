"""Summarize equal-weight, pre-aligned CSV pairs without interpreting validation level."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path


def summarize(path, *, reference, observed, group, keys, expected=None):
    """Identify samples by (group, *keys). The caller checks units and alignment."""
    names = [group, *keys, reference, observed]
    if not keys or len(set(names)) != len(names):
        raise ValueError("Specify distinct group, key, reference and observed columns")
    groups = defaultdict(list)
    seen = set()
    with Path(path).open("r", newline="", encoding="utf-8-sig") as stream:
        reader = csv.reader(stream)
        headers = [x.strip() for x in next(reader, [])]
        if headers:
            headers[0] = headers[0].removeprefix("#").strip()
        if len(set(headers)) != len(headers) or not set(names).issubset(headers):
            raise ValueError(f"Missing or ambiguous columns, need {names}")
        for cells in reader:
            if not cells:
                continue
            if len(cells) != len(headers):
                raise ValueError(f"Malformed row {reader.line_num}")
            row = dict(zip(headers, (x.strip() for x in cells)))
            identity = tuple(row[k] for k in [group, *keys])
            if not all(identity) or identity in seen:
                raise ValueError(f"Missing or duplicate observation key at row {reader.line_num}: {identity}")
            seen.add(identity)
            try:
                delta = float(row[observed]) - float(row[reference])
            except ValueError as exc:
                raise ValueError(f"Non-numeric pair at row {reader.line_num}") from exc
            if not math.isfinite(delta * delta):
                raise ValueError(f"Non-finite pair or squared residual at row {reader.line_num}")
            groups[row[group]].append(delta)
    n = len(seen)
    if not n or (expected is not None and expected < n):
        raise ValueError("No paired rows or paired count exceeds expected reference count")

    def stats(values):
        size = len(values)
        sse = math.fsum(v * v for v in values)
        return dict(n=size, bias=math.fsum(values) / size, mae=math.fsum(map(abs, values)) / size,
                    rmse=math.sqrt(sse / size), sse=sse)

    total = stats([d for values in groups.values() for d in values])
    parts = {}
    for label, values in groups.items():
        entry = stats(values)
        entry["sse_fraction"] = entry["sse"] / total["sse"] if total["sse"] else None
        parts[label] = entry
    return dict(reference=reference, observed=observed, group=group, keys=list(keys),
                expected=expected, unpaired_count=None if expected is None else expected - n,
                overall=total, by_group=parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    for arg in ("reference", "observed", "group"):
        parser.add_argument("--" + arg, required=True)
    parser.add_argument("--key", dest="keys", nargs="+", required=True, help="ID columns within each group")
    parser.add_argument("--expected", type=int, help="Reference count before exclusions")
    args = vars(parser.parse_args())
    try:
        result = summarize(args.pop("csv_path"), **args)
        print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    except (OSError, ValueError, csv.Error, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
