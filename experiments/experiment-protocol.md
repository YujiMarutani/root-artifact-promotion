# Experiment Protocol

Status: PROPOSED (draft v0.1, 2026-12-05). Purpose: run the first three proof cases under the **same evaluation criteria**, so the business-model hypothesis can be tested comparatively rather than case by case.

## The three cases

1. **Creator Case** — music/audio original → code, WAV, technical explanation. *(Partially demonstrated: suno-rain-bed.)*
2. **Research Case** — research paper → diagrams, experiment code, explanatory content.
3. **Product Case** — product introduction → demo, comparison materials, usage experience.

## Fixed procedure (every case)

1. Fix the Root Artifact (URL / file / identifier) and record it.
2. Define the input set (thread scope, attached materials, external references).
3. Run the expansion stages: Decode → Interpret → Execute → Verify → Expand.
4. Record every generated artifact with: Artifact ID, Source Reference, Generation Method, Execution Environment, Generation Date, Output Format, Validation Status.
5. Human review: the case owner checks the interpretation boundary (source-derived vs interpretation vs extension) before anything is treated as a result.

## Common evaluation criteria

| Axis | Question |
|---|---|
| Applicability | Did the same protocol run without case-specific redesign? |
| Artifact yield | How many distinct, usable artifacts came out of one Root Artifact? |
| Executability | Did any stage produce something that actually runs / plays / verifies? |
| Provenance integrity | Can every output be traced back to the Root Artifact and its generation process? |
| Boundary discipline | Were interpretation and extension kept distinct from source-derived content? |
| Human load | How much human intervention did the case require, and at which stages? |
| Reproducibility | Can a third party re-run the case from the recorded inputs and steps? |
| Conversion potential | Does the case show a plausible path to experience → trust → purchase/participation? (Judged qualitatively; no revenue claims at this stage.) |

## Recording

Each case gets a folder under `case-studies/` with: the Root Artifact record, the input set, the stage log, the artifact list with metadata, and a scorecard against the criteria above.

## Media storage policy (proposed, 2026-12-05)

- **GitHub**: code, specifications, metadata, reproduction steps.
- **External storage**: media entities (WAV, video).
- **Zenodo**: verified artifact sets, fixed-version archives.

## Completion rule

A case is complete when its scorecard is filled and reviewed. The business-model hypothesis is revised only after all three cases have scorecards — not on the strength of a single case.
