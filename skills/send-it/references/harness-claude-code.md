# Claude Code (terminal) — what babysit-pr does not already say

- Ask a blocking question with `AskUserQuestion`.
- Start a sub-agent on a tier: the `Agent` tool with `model` (the alias in `tiers.yaml`) and `effort`. Several in one message run at the same time.
- Continue a running or finished sub-agent with an answer: `SendMessage` to its agent id.
- No answer comes in headless mode (`claude -p`): take the safe path in send-it "Asking".
