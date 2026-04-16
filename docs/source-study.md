# Source Study: Karpathy's Agent-Coding Notes and the `andrej-karpathy-skills` Repo

## Sources
- Andrej Karpathy, X post from Jan 26, 2026: `https://x.com/karpathy/status/2015883857489522876`
- Forrest Chang repo: `https://github.com/forrestchang/andrej-karpathy-skills`

## What Karpathy is actually saying
Karpathy's post is not "agents solve coding now, everyone go full swarm mode." It is more specific and more useful:

1. **Agentic coding crossed a practical threshold.**
   He describes a real workflow shift: from mostly manual coding with autocomplete to mostly agent-driven coding with human review and touch-ups.

2. **The models still fail in recognizably junior ways.**
   The failure mode is no longer syntax. It is incorrect assumptions, hidden confusion, overconfident execution, bloated abstractions, and edits outside the requested scope.

3. **Humans still need strong review surfaces.**
   Karpathy explicitly argues against abandoning the IDE. He wants agents in one place and a good code-reading environment beside them.

4. **The highest leverage comes from declarative goals.**
   One of the sharpest lines in the thread is effectively: do not micromanage the model; give it success criteria and let it loop until verified.

5. **The speedup is partly real speed and partly scope expansion.**
   He can do more work, including work that would not have been worth starting before.

## The four upstream principles
The Forrest Chang repo translates Karpathy's post into four reusable rules:

### 1. Think Before Coding
Address the tendency to guess, hide uncertainty, and silently choose an interpretation.

### 2. Simplicity First
Push back against overengineering, speculative flexibility, and abstraction for its own sake.

### 3. Surgical Changes
Constrain the diff. Fix the task, not the whole neighborhood.

### 4. Goal-Driven Execution
Turn vague instructions into explicit success criteria, ideally backed by tests.

## What the upstream repo does well

### It packages the guidance cleanly
The repo supports both a direct `CLAUDE.md` drop-in and a Claude Code plugin shape. That is pragmatic and low-friction.

### It makes the anti-patterns concrete
`EXAMPLES.md` is the strongest asset in the repo. The side-by-side "wrong vs right" examples show exactly how hidden assumptions and scope drift appear in code.

### It focuses on code review pain, not just prompting style
The most distinctive idea is `Surgical Changes`. Many prompt guides talk about reasoning. Fewer focus on the practical misery of noisy diffs.

## What the upstream repo does not solve yet

### It is guidance, not enforcement
The repo tells the model how to behave, but it does not check whether the model complied.

### It does not measure outcomes
The README says the guidance is working if diffs get cleaner and clarifying questions arrive earlier, but there is no eval or metric harness.

### It leaves execution structure to the operator
The repo says "define success criteria," but it does not give you a concrete local tool that turns a rough request into a repeatable execution brief.

## Design takeaway for a new project
A good follow-on project should not just repeat the guidance. It should encode a repeatable behavior that makes the guidance harder to skip.

That is the rationale for `karpathy-task-brief`: a small local-first tool that forces a request into assumptions, scope boundaries, verification steps, and success criteria before implementation begins.
