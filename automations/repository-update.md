# Company-context update and review

Suggested schedule: weekdays before the morning brief.

Run in the local company-context project, not an isolated worktree, because the
purpose is to keep the canonical local clone current. Use the narrowest
filesystem and network permissions that work.

## Scheduled-task prompt

> Run `.agents/skills/onboard-person/scripts/safe_update.py` against this
> company-context checkout. Stop and report if the working tree is dirty, the
> checkout is not on its default branch, or local and remote histories have
> diverged. Never reset, clean, rebase, force, delete or discard work. If the
> update succeeds, summarise commits added since the previous local revision,
> concentrating on changed applications, data locations, databases, roles,
> governance and onboarding consequences. Report facts that need human review.
> If there was no change, say so in one sentence.

The computer and ChatGPT desktop app must be running when the task needs local
files. Test the prompt manually before scheduling it.
