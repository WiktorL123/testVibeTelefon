# testVibeTelefon
Experiment in phone-only, human-orchestrated Codex development.
Start in Codex Cloud with this repository and ask: Execute T001 according to AGENTS.md. Verify native subagent availability first and stop if unavailable.
After you approve the reviewed changes, the main Codex session commits them on the task branch, pushes it, and opens a pull request. Only a human may merge it. See [the workflow](docs/WORKFLOW.md).
Python CLI calculator is a deliberately small smoke test, not a product requirement.
