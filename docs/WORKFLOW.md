# Workflow
1. Human selects task.
2. Main session checks whether native subagent tools and custom roles are available and creates a dedicated task branch from the target branch.
3. Developer implements and tests.
4. Reviewer independently inspects changes and tests.
5. Main session reports both agents' actual results, unresolved findings and diff summary. Update HANDOFF.md with observed state.
6. Pause for human approval with the changes local. If the reviewer finds issues, report them and let the human decide whether to request fixes.
7. After approval, the main session commits the approved changes on the task branch, pushes that branch, and opens a pull request against the target branch. Include verification results in the PR and share its link with the human.
8. The human handles the merge. Codex waits for separate authorization to deploy or start another task.
