import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"

simulation_log = (RESULTS / "simulation_log.txt").read_text()
timing = (RESULTS / "timing_report.txt").read_text()

with (RESULTS / "simulation_results.csv").open(
    newline=""
) as file:
    simulation = list(csv.DictReader(file))

with (RESULTS / "validation-results.csv").open(
    newline=""
) as file:
    validation = list(csv.DictReader(file))

passed = sum(r["result"] == "PASS" for r in simulation)
failed = len(simulation) - passed

validated = sum(
    r["pass_fail"] == "PASS" for r in validation
)

complete = (
    "TESTBENCH PASSED" in simulation_log
    and "FATAL" not in simulation_log
    and len(simulation) == 16
    and failed == 0
    and len(validation) == 3
    and validated == 3
)

status = "PASS" if complete else "REVIEW REQUIRED"

report = [
    "# Digital Controller - Simulation and Timing Report",
    "",
    "**SWYNEX VLSI Design Internship - Task 04**",
    "",
    "**Author:** Maram Leelakrishna",
    "",
    "## 1. Objective",
    "",
    "Document functional simulation results, waveform",
    "transitions and timing assumptions without physical signoff.",
    "",
    "## 2. Design Description",
    "",
    "Logic equation: Y = (~Reset) & Enable & A & B",
    "",
    "The controller is a single-bit combinational RTL design.",
    "",
    "## 3. Tools",
    "",
    "- Verilog HDL",
    "- Icarus Verilog",
    "- GTKWave",
    "- Python",
    "- Visual Studio Code",
    "",
    "## 4. Assumptions and Decisions",
    "",
    "- Reset and enable are active-high.",
    "- Inputs and outputs are single-bit binary values.",
    "- The design has no clock or storage elements.",
    "- Each test vector is applied for 10 ns.",
    "- The testbench uses a 1 ns / 1 ps timescale.",
    "- Original supplied inputs are preserved.",
    "- Invalid and missing inputs are synthetic test cases.",
    "- Task 03 RTL and testbench are reused.",
    "- EOF handling is corrected for simulation termination.",
    "",
    "## 5. Functional Simulation Results",
    "",
    f"- Total test cases: {len(simulation)}",
    f"- Passed: {passed}",
    f"- Failed: {failed}",
    "",
    "| Case | Reset | Enable | A | B | Expected | Observed | Result |",
    "|---|---|---|---|---|---|---|---|"
]

for row in simulation:
    report.append("| " + " | ".join([
        row["case_id"],
        row["reset"],
        row["enable"],
        row["input_a"],
        row["input_b"],
        row["expected"],
        row["observed"],
        row["result"]
    ]) + " |")

report.extend([
    "",
    "## 6. Timing Analysis",
    "",
    "```text",
    timing,
    "```",
    "",
    "## 7. Waveform Evidence",
    ""
])

if (ROOT / "screenshots/digital_controller_waveform.png").exists():
    report.append(
        "![Waveform](../screenshots/digital_controller_waveform.png)"
    )
else:
    report.append("Waveform screenshot pending.")

report.extend([
    "",
    "## 8. Validation Results",
    "",
    "| Test | Description | Expected | Observed | Result | Evidence |",
    "|---|---|---|---|---|---|"
])

for row in validation:
    report.append("| " + " | ".join([
        row["test_id"],
        row["test_case"],
        row["expected"],
        row["observed"],
        row["pass_fail"],
        row["evidence"]
    ]) + " |")

report.extend([
    "",
    f"Validation passed: {validated}/{len(validation)}",
    "",
    "## 9. Original-to-Output Workflow",
    "",
    "1. Preserve the supplied practice dataset.",
    "2. Generate working test vectors using Python.",
    "3. Compile the RTL and self-checking testbench.",
    "4. Execute functional simulation.",
    "5. Generate CSV results and VCD waveform.",
    "6. Extract timing transitions from the VCD.",
    "7. Execute normal, missing and invalid input tests.",
    "8. Generate this simulation report.",
    "",
    "## 10. Limitations",
    "",
    "- Functional RTL simulation only.",
    "- No physical propagation delay measurement.",
    "- No gate-level timing or parasitic extraction.",
    "- No setup or hold timing verification.",
    "- No maximum operating frequency estimation.",
    "- No physical timing signoff.",
    "- Input rejection tests are software-level tests.",
    "- Pulse width is determined by testbench stimulus.",
    "",
    "## 11. Conclusion",
    "",
    f"Functional and validation status: **{status}**",
    "",
    "Results describe simulated controller behavior,",
    "not physical semiconductor performance."
])

output = ROOT / "docs/simulation_report.md"
output.write_text("\n".join(report), encoding="utf-8")

print("Simulation report generated successfully.")
print(f"Functional tests: {passed}/{len(simulation)}")
print(f"Validation tests: {validated}/{len(validation)}")
print(f"Overall test status: {status}")
print(f"Report: {output}")
