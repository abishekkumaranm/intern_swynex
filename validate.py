import csv
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUTS = ("reset", "enable", "input_a", "input_b")


def calculate_output(values):
    if any(value is None or value == "" for value in values):
        return "Missing input"
    if any(value not in ("0", "1") for value in values):
        return "Invalid input"
    reset, enable, input_a, input_b = map(int, values)
    return str(int(not reset and enable and input_a and input_b))


def main():
    with (ROOT / "practice-data.csv").open(newline="") as source:
        reader = csv.DictReader(source)
        fieldnames = reader.fieldnames
        rows = list(reader)
    vectors = [tuple(row[name] for name in INPUTS) for row in rows]
    if len(vectors) != 16 or set(vectors) != set(product(("0", "1"), repeat=4)):
        raise ValueError("Expected exactly one row for each binary input combination")

    results = []
    log = []
    with (ROOT / "truth-table.csv").open("w", newline="") as output:
        writer = csv.DictWriter(
            output, fieldnames=[*fieldnames, "calculated_output", "pass_fail"]
        )
        writer.writeheader()
        for row, vector in zip(rows, vectors):
            observed = calculate_output(vector)
            expected = row["expected_output"]
            status = "PASS" if observed == expected else "FAIL"
            writer.writerow({**row, "calculated_output": observed, "pass_fail": status})
            log.append(
                f"{row['case_id']} {vector}: expected={expected}, "
                f"observed={observed}, {status}"
            )
            results.append(status == "PASS")

    validation_cases = [
        ("T01", "Normal input (practice case T08)", ("0", "1", "1", "1"), "1"),
        ("T02", "Missing input (synthetic blank input_b)", ("0", "1", "1", ""), "Missing input"),
        ("T03", "Constraint violation (synthetic input_a=2)", ("0", "1", "2", "1"), "Invalid input"),
    ]
    with (ROOT / "validation.csv").open("w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(("test_id", "test_case", "expected", "observed", "pass_fail", "evidence"))
        for test_id, label, values, expected in validation_cases:
            observed = calculate_output(values)
            status = "PASS" if observed == expected else "FAIL"
            writer.writerow((test_id, label, expected, observed, status, f"evidence/validation-log.txt ({test_id})"))
            log.append(f"Validation {test_id} {values}: expected={expected}, observed={observed}, {status}")
            results.append(status == "PASS")

    summary = f"{sum(results)}/{len(results)} checks passed (16 truth-table rows + 3 validation tests)."
    log.append(summary)
    evidence = ROOT / "evidence"
    evidence.mkdir(exist_ok=True)
    (evidence / "validation-log.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
    print(summary)
    if not all(results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
