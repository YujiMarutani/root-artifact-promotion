# Case Study: Suno → Python → WAV (Rain Bed)

Status: demonstrated 2026-12-05 (Creator Case, partial). 

## Chain

- **Root Artifact**: a Suno music share (music line, OAOL Research).
- **Executable Artifact**: `rain_bed.py` — a Python rain-bed generator written for the track's bed layer.
- **Execution**: white noise → cascaded one-pole low-pass filters; brown-noise rumble; LFO amplitude swell; random droplet pings with stereo placement; fades; peak normalization.
- **Audio Artifact**: `rain-bed-test-v01.wav` — 44.1 kHz, 16-bit PCM, stereo, 60 s, peak −3 dBFS.
- **Publication form**: X thread — Suno share as Root Artifact, with the Python source and the WAV hung below it as replies, plus translated lyrics where relevant.

## What this demonstrates

An executable input (Python) was not merely explained: it was run, and produced a non-text artifact (WAV) that joins the thread as a first-class artifact with provenance (source code → execution → audio).

## Files

- `rain_bed.py` — the generator (in this folder).
- The generated WAV is held in the OAOL workspace (`rain-bed-test-v01-2026-12-05.wav`); to be added here or linked once the repository's media policy is set.
