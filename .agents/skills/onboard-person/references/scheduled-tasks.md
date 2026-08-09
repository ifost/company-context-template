# Scheduled tasks

Create two separate tasks so updating organisational instructions is auditable
and happens before the person's work brief.

## 1. Update and review Company Context

- Suggested cadence: weekdays at 07:45 in the person's local time.
- Project: the local Company Context checkout.
- Execution: local project, because this task intentionally updates that clone.
- Prompt: use the prompt in `automations/repository-update.md`.

Require the updater to stop on local edits, a non-default branch, divergence or
conflict. It must use a fast-forward-only update and must never reset, clean,
rebase, force, delete or discard work.

## 2. Prepare the morning work brief

- Suggested cadence: weekdays at 08:00 in the person's local time.
- Projects: Company Context and the person's private work-to-do repository.
- Execution: isolated worktree if the task may edit files.
- Prompt: use the prompt in `automations/morning-brief.md`.

The task may perform only work explicitly listed under approved automatic
actions. It should offer other agent-doable work and separate human-only
decisions or access steps.

## Verification

Test each prompt in a normal chat. After scheduling, inspect the Scheduled view
and review the first few runs. Local-file tasks require the computer and
ChatGPT desktop app to be running.
