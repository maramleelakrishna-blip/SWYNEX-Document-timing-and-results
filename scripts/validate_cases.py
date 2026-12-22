import csv
import sys
import shutil
import tempfile
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"

with (ROOT / "data/practice-data.csv").open(
    newline="", encoding="utf-8-sig"
) as file:
    reader = csv.DictReader(file)
    fields = reader.fieldnames
    original = list(reader)

def run_case(test_id, description, field_value, expected):

    rows = [row.copy() for row in original]

    if field_value is not None:
        rows[0]["input_a"] = field_value

    with tempfile.TemporaryDirectory() as directory:

        work = Path(directory)

        for folder in ["data", "scripts", "results"]:
            (work / folder).mkdir()

        shutil.copy(
            ROOT / "scripts/prepare_vectors.py",
            work / "scripts/prepare_vectors.py"
        )

        with (work / "data/practice-data.csv").open(
            "w", newline=""
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

        result = subprocess.run(
            [sys.executable, "scripts/prepare_vectors.py"],
            cwd=work,
            capture_output=True,
            text=True
        )

        observed = (
            "Accepted" if result.returncode == 0
            else "Rejected"
        )

        evidence = f"{test_id}_validation.txt"

        (RESULTS / evidence).write_text(
            f"Test: {description}\n"
            f"Exit code: {result.returncode}\n"
            f"{result.stdout}\n{result.stderr}"
        )

        status = "PASS" if observed == expected else "FAIL"

        print(f"{test_id}: {description}")
        print(f"Expected: {expected}")
        print(f"Observed: {observed}")
        print(f"Result: {status}\n")

        return [
            test_id, description, expected,
            observed, status, evidence
        ]

tests = [
    run_case("V01", "Normal supplied dataset",
             None, "Accepted"),

    run_case("V02", "Synthetic missing input_a",
             "", "Rejected"),

    run_case("V03", "Synthetic invalid input_a=2",
             "2", "Rejected")
]

with (RESULTS / "validation-results.csv").open(
    "w", newline=""
) as file:
    writer = csv.writer(file)
    writer.writerow([
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ])
    writer.writerows(tests)

passed = sum(row[4] == "PASS" for row in tests)

print(f"Validation passed: {passed}/{len(tests)}")

if passed != len(tests):
    sys.exit(1)
