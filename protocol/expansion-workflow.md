# Expansion Protocol (summary)

Status: PROPOSED (draft v0.1, 2026-12-05). Full protocol: X-THREAD-EXPANSION-POSTING-001 v1.1 (OAOL Research, Declared).

## Stages

1. **Decode** — read the structure, meaning, and relations from the input format.
2. **Interpret** — interpret what was read. Distinguish information present in the source from inference or hypothesis added by the AI.
3. **Execute** — for executable inputs, run them in an appropriate environment (code execution, numeric computation, data processing, audio synthesis, graph generation). Non-executable inputs are routed to analysis, interpretation, or transformation.
4. **Verify** — check execution success, output format, data integrity, conformance to the expected specification, artifact completeness. Execution success does not by itself prove theoretical validity.
5. **Expand & Transform** — explain and extend the results; convert into other formats as needed.

> Decode what can be interpreted. Execute what can be executed. Verify what can be tested.

## Input handling

Format-agnostic, structure-aware: Markdown / TeX / Python / JSON / WAV / images / datasets are all admissible; the processing is chosen by the input's structure, meaning, and executability — with fidelity to that structure.

## Boundaries

- Source-derived content, interpretation, extension, execution results, and human-approved publication are distinct categories; AI-added content is never presented as source-derived.
- AI generation, execution, and verification confer neither publication authority nor canonicalization authority.
- Publication decisions are human. Canonicalization requires explicit approval.
