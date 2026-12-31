"""
Digital controller logic - SWYNEX VLSI Design Internship Task 1

Logic inferred from the 16 supplied practice-data rows:
output = (NOT reset) AND enable AND input_a AND input_b

All four signals are expected to be binary (0 or 1).
Missing or out-of-range values are rejected; they are not silently replaced.
"""

import csv
from pathlib import Path

def validate_binary(name, value):
    if value is None or value == "":
        raise ValueError(f"{name} is missing")
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be 0 or 1; received {value!r}")
    if number not in (0, 1):
        raise ValueError(f"{name} must be 0 or 1; received {number}")
    return number

def controller_output(reset, enable, input_a, input_b):
    reset = validate_binary("reset", reset)
    enable = validate_binary("enable", enable)
    input_a = validate_binary("input_a", input_a)
    input_b = validate_binary("input_b", input_b)
    return int((not reset) and enable and input_a and input_b)

def process_csv(input_file, output_file):
    with open(input_file, newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        required = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
        if reader.fieldnames != required:
            raise ValueError(f"Unexpected columns. Expected {required}; got {reader.fieldnames}")
        rows = list(reader)

    results = []
    for row in rows:
        observed = controller_output(
            row["reset"], row["enable"], row["input_a"], row["input_b"]
        )
        expected = validate_binary("expected_output", row["expected_output"])
        results.append({
            **row,
            "observed_output": observed,
            "match_expected": observed == expected
        })

    with open(output_file, "w", newline="", encoding="utf-8") as target:
        fields = required + ["observed_output", "match_expected"]
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

    return results

if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    results = process_csv(
        here / "practice-data-original.csv",
        here / "truth_table_and_results_rerun.csv"
    )
    passed = sum(row["match_expected"] for row in results)
    print(f"Processed {len(results)} supplied cases.")
    print(f"Expected-output matches: {passed}/{len(results)}")
    print(f"Output written to: {here / 'truth_table_and_results_rerun.csv'}")

    # Validation examples
    print("V01 normal:", controller_output(0, 1, 1, 1))
    for label, values in [
        ("V02 missing input", (0, 1, 1, None)),
        ("V03 constraint violation", (0, 1, 2, 1)),
    ]:
        try:
            print(label, controller_output(*values))
        except ValueError as error:
            print(label, "REJECTED:", error)
