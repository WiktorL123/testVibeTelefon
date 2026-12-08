# T001 — Initial agent smoke test
Build a tiny Python CLI calculator with add and subtract operations using only the standard library.
Acceptance criteria:
- calculator.py exposes add(a,b) and subtract(a,b).
- Running python calculator.py add 2 3 prints 5; subtract 2 3 prints -1.
- Invalid arguments exit nonzero with a helpful message.
- unittest tests cover both operations and CLI behavior; python -m unittest discover -v passes.
- Developer implements; reviewer independently checks the diff and tests.
- Report actual agent invocation evidence and pause for human approval. After approval, the main session commits and pushes the task branch and opens a pull request as described in docs/WORKFLOW.md.
No external dependencies, deployment or merge.
