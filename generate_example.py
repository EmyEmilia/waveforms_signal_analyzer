"""Generate a synthetic WaveForms-style capture for trying the tool without hardware.

Channel 1: 1 kHz, 3.3 V square wave, 30% duty cycle, with noise and 2 µs edges.
Channel 2: 250 Hz, 1 V sine wave.
"""

from pathlib import Path

import numpy as np

fs = 1_000_000  # 1 MHz sample rate
t = np.arange(0, 0.02, 1 / fs)  # 20 ms: whole cycles of both signals
rng = np.random.default_rng(42)

phase = (t * 1000) % 1
edge = 2e-6 * 1000  # edge length as a fraction of the period
ch1 = np.clip(phase / edge, 0, 1) * np.clip((0.3 - phase) / edge + 1, 0, 1) * 3.3
ch1 += rng.normal(0, 0.05, size=t.shape)
ch2 = 1.0 * np.sin(2 * np.pi * 250 * t)

out = Path(__file__).with_name("square_1khz_noisy.csv")
with out.open("w") as f:
    f.write("#Digilent WaveForms Oscilloscope Acquisition (synthetic example)\n")
    f.write(f"#Sample rate: {fs} Hz\n")
    f.write("Time (s),Channel 1 (V),Channel 2 (V)\n")
    for row in zip(t, ch1, ch2):
        f.write(f"{row[0]:.7f},{row[1]:.5f},{row[2]:.5f}\n")
print(f"Wrote {out}")
