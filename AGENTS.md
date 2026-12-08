# Project instructions
Human is the orchestrator and final decision maker. Main Codex session coordinates only as requested.
Read TASKS.md, docs/WORKFLOW.md and docs/HANDOFF.md before work.
Spawn developer, wait for its result, then spawn reviewer to independently inspect the actual diff and run relevant checks. Report actual delegation evidence. If custom agents are unavailable, try native subagents with the role instructions from .codex/agents; if no subagent tool exists, stop and report the blocker rather than impersonating agents.
Do not merge, deploy, push or start another task without human approval. Never commit secrets. Report tests actually run and limitations. Ask before changing scope or adding dependencies.
