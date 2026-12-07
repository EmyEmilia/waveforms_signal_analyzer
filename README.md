# WaveForms Signal Analyzer

A small Python tool that reads oscilloscope captures exported as CSV, for example from **Digilent WaveForms**, and calculates the measurements you'd normally read off the scope screen:

| Measurement | How it's computed |
|---|---|
| Min / Max / Peak-to-peak | From the sample values |
| Mean / RMS | Over the whole capture |
| Frequency / Period | Average time between rising edges, measured at the middle level |
| Duty cycle | Time above the middle level divided by the whole period |
| Rise time | Average 10%–90% time over all rising edges |

Edges are detected with **hysteresis** (two thresholds around the middle level), so noise near the middle doesn't get counted as extra edges. Edge times are **interpolated** between samples, which makes them more precise than the sample interval.

![Example capture: a noisy 1 kHz square wave and a 250 Hz sine wave](docs/example_plot.png)

## Quick start

```bash
git clone https://github.com/EmyEmilia/waveforms_signal_analyzer.git
cd waveforms_signal_analyzer
pip install -e ".[plot,dev]"

signal-analyzer examples/square_1khz_noisy.csv
```

Output:

```
Channel 1 (V)
-------------
Samples             20000
Sample rate         1 MHz
Min                 -219.5 mV
Max                 3.501 V
Peak-to-peak        3.721 V
Mean                990.3 mV
RMS                 1.807 V
Frequency           1 kHz
Period              1000 µs
Duty cycle          30.0 %
Rise time (10–90%)  1.801 µs
...
```

More options:

```bash
signal-analyzer capture.csv --channel "Channel 1 (V)"   # one channel only
signal-analyzer capture.csv --json                      # machine-readable output
signal-analyzer capture.csv --plot capture.png          # save a plot
```

## Using your own captures

In WaveForms, open the Oscilloscope, take a capture, then use **Export → Data** and save as CSV. The tool skips the `#` comment lines WaveForms writes at the top and reads the header row (`Time (s), Channel 1 (V), ...`). Any CSV with a time column first and one or more voltage columns works.

No hardware? `examples/square_1khz_noisy.csv` is a synthetic capture made by `examples/generate_example.py`.

## Use it from Python

```python
from signal_analyzer import read_csv, measure

cap = read_csv("capture.csv")
m = measure(cap.time, cap.channels["Channel 1 (V)"])
print(m.frequency_hz, m.duty_cycle_pct)
```

## Tests and CI

```bash
pytest -v
```

The tests check the measurements against signals with known answers (square waves with set duty cycles, noisy signals, a sine wave's RMS, a ramp's rise time) and the CSV reader against a WaveForms-style file. GitHub Actions runs them on every push (`.github/workflows/ci.yml`).

## Project layout

```
signal_analyzer/
  io.py        read CSV captures
  measure.py   the measurements
  cli.py       command-line interface
tests/         pytest tests
examples/      synthetic capture and the script that makes it
```

## About

Built by Andreea Costin as a personal project, inspired by my work on test and measurement software. It is independent and contains no code from NI or Emerson. Digilent WaveForms is a product of Digilent / NI.

MIT License.
