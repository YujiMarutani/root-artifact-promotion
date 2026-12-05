#!/usr/bin/env python3
"""
Rain bed generator (test v0.1) — 2026-12-05
Synthesizes a stereo rain-on-surface ambient bed as WAV.
Layers:
  1. Rain body: white noise -> cascaded one-pole lowpass (dark, hissy wash),
     with a slow swell LFO so the rain breathes.
  2. Distant rumble: brown noise, very low, slow gain wander.
  3. Droplets: sparse random short sine pings with fast decay (patter on steel).
Output: 44.1 kHz / 16-bit stereo WAV, fade in/out, peak normalized to -3 dBFS.
Usage: python3 rain_bed.py [seconds] [outfile]
"""
import sys
import numpy as np
from scipy.io import wavfile

SR = 44100
rng = np.random.default_rng(20261205)


def one_pole_lowpass(x, cutoff_hz, sr=SR):
    a = 1.0 - np.exp(-2.0 * np.pi * cutoff_hz / sr)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc += a * (v - acc)
        y[i] = acc
    return y


def make_bed(seconds=60.0):
    n = int(seconds * SR)
    t = np.arange(n) / SR

    # --- Layer 1: rain body (two decorrelated channels) ---
    def rain_channel():
        w = rng.standard_normal(n)
        body = one_pole_lowpass(w, 3800)          # main wash
        body = one_pole_lowpass(body, 2400)       # darken
        fine = one_pole_lowpass(w, 9000) * 0.35   # high hiss detail
        swell = 0.82 + 0.18 * np.sin(2 * np.pi * 0.05 * t + rng.uniform(0, 6.28))
        return (body * 2.4 + fine) * swell

    left = rain_channel()
    right = rain_channel()

    # --- Layer 2: distant rumble (brown noise, shared, low) ---
    brown = np.cumsum(rng.standard_normal(n))
    brown = one_pole_lowpass(brown, 120)
    brown /= (np.max(np.abs(brown)) + 1e-9)
    wander = 0.6 + 0.4 * np.sin(2 * np.pi * 0.021 * t + 1.3)
    rumble = brown * wander * 0.22
    left += rumble
    right += rumble * 0.9

    # --- Layer 3: droplets (sparse pings, random pan) ---
    for _ in range(int(seconds * 7)):  # ~7 drops/sec average
        start = rng.integers(0, n - 4000)
        dur = rng.integers(900, 3200)
        freq = rng.uniform(1400, 3400)
        env = np.exp(-np.arange(dur) / (dur * 0.22))
        ping = np.sin(2 * np.pi * freq * np.arange(dur) / SR) * env
        amp = rng.uniform(0.03, 0.11)
        pan = rng.uniform(0.15, 0.85)
        left[start:start + dur] += ping * amp * (1 - pan)
        right[start:start + dur] += ping * amp * pan

    # --- Fades + normalize ---
    fade = int(2.5 * SR)
    env_all = np.ones(n)
    env_all[:fade] = np.linspace(0, 1, fade)
    env_all[-fade:] = np.linspace(1, 0, fade)
    left *= env_all
    right *= env_all

    stereo = np.stack([left, right], axis=1)
    peak = np.max(np.abs(stereo))
    stereo *= (10 ** (-3 / 20)) / (peak + 1e-9)  # -3 dBFS
    return (stereo * 32767).astype(np.int16)


if __name__ == "__main__":
    secs = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
    out = sys.argv[2] if len(sys.argv) > 2 else "rain-bed-test-v01.wav"
    wavfile.write(out, SR, make_bed(secs))
    print(f"wrote {out} ({secs:.0f}s, {SR} Hz, stereo 16-bit)")
