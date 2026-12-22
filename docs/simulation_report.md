# Digital Controller - Simulation and Timing Report

**SWYNEX VLSI Design Internship - Task 04**

**Author:** Maram Leelakrishna

## 1. Objective

Document functional simulation results, waveform
transitions and timing assumptions without physical signoff.

## 2. Design Description

Logic equation: Y = (~Reset) & Enable & A & B

The controller is a single-bit combinational RTL design.

## 3. Tools

- Verilog HDL
- Icarus Verilog
- GTKWave
- Python
- Visual Studio Code

## 4. Assumptions and Decisions

- Reset and enable are active-high.
- Inputs and outputs are single-bit binary values.
- The design has no clock or storage elements.
- Each test vector is applied for 10 ns.
- The testbench uses a 1 ns / 1 ps timescale.
- Original supplied inputs are preserved.
- Invalid and missing inputs are synthetic test cases.
- Task 03 RTL and testbench are reused.
- EOF handling is corrected for simulation termination.

## 5. Functional Simulation Results

- Total test cases: 16
- Passed: 16
- Failed: 0

| Case | Reset | Enable | A | B | Expected | Observed | Result |
|---|---|---|---|---|---|---|---|
| T01 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| T02 | 0 | 0 | 0 | 1 | 0 | 0 | PASS |
| T03 | 0 | 0 | 1 | 0 | 0 | 0 | PASS |
| T04 | 0 | 0 | 1 | 1 | 0 | 0 | PASS |
| T05 | 0 | 1 | 0 | 0 | 0 | 0 | PASS |
| T06 | 0 | 1 | 0 | 1 | 0 | 0 | PASS |
| T07 | 0 | 1 | 1 | 0 | 0 | 0 | PASS |
| T08 | 0 | 1 | 1 | 1 | 1 | 1 | PASS |
| T09 | 1 | 0 | 0 | 0 | 0 | 0 | PASS |
| T10 | 1 | 0 | 0 | 1 | 0 | 0 | PASS |
| T11 | 1 | 0 | 1 | 0 | 0 | 0 | PASS |
| T12 | 1 | 0 | 1 | 1 | 0 | 0 | PASS |
| T13 | 1 | 1 | 0 | 0 | 0 | 0 | PASS |
| T14 | 1 | 1 | 0 | 1 | 0 | 0 | PASS |
| T15 | 1 | 1 | 1 | 0 | 0 | 0 | PASS |
| T16 | 1 | 1 | 1 | 1 | 0 | 0 | PASS |

## 6. Timing Analysis

```text
DIGITAL CONTROLLER - TIMING ANALYSIS
SWYNEX Internship - Task 04

VCD timescale: 1 ps
Total simulation duration: 160 ns
Configured test vector interval: 10 ns

Observed output transitions:
0 ns : Output = 0
70 ns : Output = 1
80 ns : Output = 0

Observed HIGH intervals:
70 ns to 80 ns | Duration: 10 ns

Limitations:
Functional RTL simulation only.
No physical propagation delay measurement.
No setup or hold timing analysis.
No physical timing signoff.
```

## 7. Waveform Evidence

![Waveform](../screenshots/digital_controller_waveform.png)

## 8. Validation Results

| Test | Description | Expected | Observed | Result | Evidence |
|---|---|---|---|---|---|
| V01 | Normal supplied dataset | Accepted | Accepted | PASS | V01_validation.txt |
| V02 | Synthetic missing input_a | Rejected | Rejected | PASS | V02_validation.txt |
| V03 | Synthetic invalid input_a=2 | Rejected | Rejected | PASS | V03_validation.txt |

Validation passed: 3/3

## 9. Original-to-Output Workflow

1. Preserve the supplied practice dataset.
2. Generate working test vectors using Python.
3. Compile the RTL and self-checking testbench.
4. Execute functional simulation.
5. Generate CSV results and VCD waveform.
6. Extract timing transitions from the VCD.
7. Execute normal, missing and invalid input tests.
8. Generate this simulation report.

## 10. Limitations

- Functional RTL simulation only.
- No physical propagation delay measurement.
- No gate-level timing or parasitic extraction.
- No setup or hold timing verification.
- No maximum operating frequency estimation.
- No physical timing signoff.
- Input rejection tests are software-level tests.
- Pulse width is determined by testbench stimulus.

## 11. Conclusion

Functional and validation status: **PASS**

Results describe simulated controller behavior,
not physical semiconductor performance.