# Digital Controller - Timing and Results

## SWYNEX VLSI Design Internship - Task 04

**Author:** Maram Leelakrishna

## Project Overview

Documentation of functional simulation, waveform
transitions, timing assumptions and validation results
for a simulated Digital Controller.

This project continues the RTL and testbench
implementation from Task 03.

## Main Deliverable

[Simulation and Timing Report](docs/simulation_report.md)

## Tools Used

- Verilog HDL
- Icarus Verilog
- GTKWave
- Python
- Visual Studio Code

## Controller Logic

Y = (~Reset) & Enable & A & B

## Observed Timing Results

| Parameter | Value |
|---|---|
| Simulation duration | 160 ns |
| Test vector interval | 10 ns |
| VCD time resolution | 1 ps |
| Output rising edge | 70 ns |
| Output falling edge | 80 ns |
| Output HIGH duration | 10 ns |

## Waveform

![Digital Controller Waveform](screenshots/digital_controller_waveform.png)

## Reproduction

Place the supplied practice dataset in the data folder.

```powershell
python scripts/prepare_vectors.py
iverilog -g2012 -Wall -s digital_controller_tb -o results/controller_tb.vvp rtl/digital_controller.v testbench/digital_controller_tb.v
vvp results/controller_tb.vvp
python scripts/analyze_timing.py
python scripts/validate_cases.py
python scripts/generate_report.py
gtkwave results/waveform.vcd
```

## Validation

- Normal supplied dataset
- Synthetic missing input
- Synthetic invalid binary input

Refer to the simulation report and validation logs
for actual observed results.

## Data Usage

Original supplied datasets are preserved locally.
Additional validation inputs are synthetic.

## Limitations

This is functional RTL simulation only.

The documented timing values do not represent
physical propagation delay, hardware operating
frequency or physical timing signoff.

## Internship

SWYNEX Technologies - VLSI Design Internship
