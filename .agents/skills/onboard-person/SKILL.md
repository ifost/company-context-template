---
name: onboard-person
description: Onboard a company employee or contractor using the Company Context registries. Use for role and access planning, workstation prerequisites, approved repository or shared-data setup, creation of a private work-to-do repository, and safe scheduled company-context updates and morning briefs. Do not use to grant unapproved access or store credentials.
---

# Onboard a person

## Establish authority and scope

1. Read the repository `AGENTS.md`, `company/overview.md`, all four registry
   files, and the information-boundary and change-control documents.
2. Gather the person's name, employee or contractor status, GitHub username,
   manager or sponsor, role IDs, start and end dates, time zone, working days,
   device ownership, operating system and approved AI product.
3. Treat role defaults as access to offer, not evidence of entitlement.
4. Produce an access and automation plan. Ask the sponsor to confirm any
   account creation, invitation, permission change, repository creation or
   scheduled task before making external changes.

## Prepare the workstation

1. Detect existing Git, SSH and `uv` installations.
2. Ask before installing or changing system software. Use official install
   sources. On Windows, use Git for Windows for the command-line tools;
   TortoiseGit is optional.
3. Help the person generate and register a GitHub SSH key. Never display, copy,
   transmit or commit the private key.
4. Verify GitHub authentication without recording credentials.
5. Clone the Company Context repository and only those locations where
   `bot_access.auto_clone` is true, the person's role is listed, and access is
   confirmed. Ask about all other locations.
6. Run `uv run scripts/validate_context.py` in the Company Context repository.

## Set up role access

Build a checklist from the person's confirmed roles. For every application,
location and database, record one of: confirmed, requested, declined,
not-applicable or blocked. Follow each entry's request and approval route. Do
not work around helpdesk, SSO, MFA, VPN, device or sponsor requirements.

Read [references/onboarding-checklist.md](references/onboarding-checklist.md)
for the completion record.

## Create the private work-to-do repository

1. Confirm its organisation, name, owner, sponsor visibility and retention.
2. Create it as private and initialise it from `assets/work-todo-repository/`.
3. Protect its main branch if more than one person will write to it.
4. Clone it only onto an approved device.
5. Record automatic, suggest-only and human-only work explicitly. An unchecked
   task is not an authorisation.

## Create scheduled tasks

Read [references/scheduled-tasks.md](references/scheduled-tasks.md). Test both
prompts manually, then create them in ChatGPT Scheduled when that capability is
available and approved. Select the actual local projects. Use an isolated
worktree for tasks that may edit the to-do repository.

If the selected product cannot manage scheduled tasks, provide the prompts and
an administrator handoff. Do not claim a schedule exists until the product's
Scheduled view or equivalent source confirms it.

## Finish

Report the confirmed access, pending human actions, declined access, cloned
locations, repository URLs, scheduled-task names and first-run evidence. Do not
describe an invitation, clone, permission or task as complete from a draft or
command alone; verify it in the relevant source of truth.
