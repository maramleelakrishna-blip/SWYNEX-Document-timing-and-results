import re
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"

vcd = RESULTS / "waveform.vcd"
content = vcd.read_text()

match = re.search(
    r"\$timescale\s+(\d+)\s*(fs|ps|ns|us|ms|s)\s+\$end",
    content
)

if not match:
    raise ValueError("VCD timescale not found")

scale, unit = match.groups()

conversion = {
    "fs": 0.000001,
    "ps": 0.001,
    "ns": 1,
    "us": 1000,
    "ms": 1000000,
    "s": 1000000000
}

factor = int(scale) * conversion[unit]

output_id = None

for line in content.splitlines():
    parts = line.split()

    if len(parts) >= 6 and parts[0] == "$var":
        if parts[4] == "out" and parts[2] == "1":
            output_id = parts[3]
            break

if output_id is None:
    raise ValueError("Output signal not found")

time = 0
previous = None
high_start = None
intervals = []
transitions = []

for line in content.splitlines():
    line = line.strip()

    if line.startswith("#"):
        time = int(line[1:]) * factor

    elif line and line[0] in "01xz":
        if line[1:] == output_id:
            value = line[0]

            if value != previous:
                transitions.append((time, value))

                if value == "1":
                    high_start = time

                elif high_start is not None:
                    intervals.append((high_start, time))
                    high_start = None

                previous = value

if high_start is not None:
    intervals.append((high_start, time))

with (RESULTS / "timing_transitions.csv").open(
    "w", newline=""
) as file:
    writer = csv.writer(file)
    writer.writerow(["time_ns", "output"])
    writer.writerows(transitions)

report = [
    "DIGITAL CONTROLLER - TIMING ANALYSIS",
    "SWYNEX Internship - Task 04",
    "",
    f"VCD timescale: {scale} {unit}",
    f"Total simulation duration: {time:g} ns",
    "Configured test vector interval: 10 ns",
    "",
    "Observed output transitions:"
]

for timestamp, value in transitions:
    report.append(f"{timestamp:g} ns : Output = {value}")

report.append("")
report.append("Observed HIGH intervals:")

for start, end in intervals:
    report.append(
        f"{start:g} ns to {end:g} ns"
        f" | Duration: {end-start:g} ns"
    )

report.extend([
    "",
    "Limitations:",
    "Functional RTL simulation only.",
    "No physical propagation delay measurement.",
    "No setup or hold timing analysis.",
    "No physical timing signoff."
])

text = "\n".join(report)

(RESULTS / "timing_report.txt").write_text(text)

print(text)
print("\nTiming report generated successfully.")
