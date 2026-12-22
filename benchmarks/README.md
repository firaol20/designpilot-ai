# DesignPilot Benchmarks

Benchmarks measure whether DesignPilot actually improves AI-generated interfaces. The methodology: run identical design tasks with and without the skill, then compare outputs against a structured rubric.

**We demonstrate improvement; we do not claim it.**

## Structure

- `tasks/` — benchmark task definitions. Each is a self-contained prompt an agent can execute.
- `evaluation/` — the rubric and evaluation methodology used to score outputs.
- `results/` — recorded runs: conditions (with/without skill), outputs, scores, and notes.
- `independent-validation/` — protocol and materials for third-party reproduction of our results.

> **Known limitation:** all recorded runs to date were produced and self-scored by the same agent. Independent validation is invited — see `independent-validation/README.md`.

## Protocol

1. Select a task from `tasks/`.
2. Run it **without** DesignPilot loaded. Save the output.
3. Run it **with** DesignPilot loaded in a fresh context. Save the output.
4. Score both against `evaluation/rubric.md` — blind where possible.
5. Record results in `results/` with conditions, model/agent versions, and screenshots where available.

## Rules

- Tasks must be identical across conditions — same prompt, same starting project state.
- Evaluators should score rendered output, not code alone.
- Record agent/model versions — results are only meaningful with context.
- Negative results are valuable; publish them.
