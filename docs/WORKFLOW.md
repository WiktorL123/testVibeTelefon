# Workflow
1. Human selects task.
2. Main session checks whether native subagent tools and custom roles are available.
3. Developer implements and tests.
4. Reviewer independently inspects changes and tests.
5. Main session reports both agents' actual results, unresolved findings and diff summary. Update HANDOFF.md with observed state.
6. Stop for human approval. If reviewer finds issues, report them; human decides whether to request fixes.
