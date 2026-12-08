# Project instructions
Human is the orchestrator and final decision maker. Main Codex session coordinates only as requested.
Read TASKS.md, docs/WORKFLOW.md and docs/HANDOFF.md before work.
Spawn developer, wait for its result, then spawn reviewer to independently inspect the actual diff and run relevant checks. Report actual delegation evidence. If custom agents are unavailable, try native subagents with the role instructions from .codex/agents; if no subagent tool exists, stop and report the blocker rather than impersonating agents.
Create a dedicated branch from the target branch for each task. Keep task changes local while awaiting human approval.
Once the human approves the reviewed task, the main Codex session must commit the approved changes on the task branch, push that branch, and open a pull request against the target branch. Report the PR link. Only a human may merge a pull request. Codex stops after opening the PR and waits for separate authorization to deploy or start another task.
Never commit secrets. Report tests actually run and limitations. Ask before changing scope or adding dependencies.
