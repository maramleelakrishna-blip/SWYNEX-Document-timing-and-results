
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "practice-data.csv"
OUTPUT = ROOT / "results" / "test_vectors.txt"

fields = [
    "reset",
    "enable",
    "input_a",
    "input_b",
    "expected_output"
]

vectors = []
seen = set()

with SOURCE.open(newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        case_id = row["case_id"]

        for field in fields:
            if row.get(field) not in ("0", "1"):
                raise ValueError(
                    f"{case_id}: Invalid or missing {field}"
                )

        values = [row[field] for field in fields]
        inputs = tuple(values[:4])

        if inputs in seen:
            raise ValueError(f"{case_id}: Duplicate inputs")

        seen.add(inputs)
        vectors.append(" ".join([case_id] + values))

if len(vectors) != 16:
    raise ValueError("Expected 16 unique binary input combinations")

OUTPUT.parent.mkdir(exist_ok=True)
OUTPUT.write_text("\n".join(vectors) + "\n")

print("Test vector generation successful")
print(f"Total test vectors: {len(vectors)}")
print(f"Output file: {OUTPUT}")
