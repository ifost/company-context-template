# Company Context

This repository is a maintained map of a company: what it does, which systems it
uses, where work and data live, how access is requested, and which rules people
and AI agents must follow.

It is an **index and control point**, not a password store and not a replacement
for the source systems it describes. It can also serve as a lightweight CMDB.

## What belongs here

- a short company overview: website, mission, customers, products and positioning
- applications, including helpdesk, payroll, HR and role-specific tools
- application URLs or install instructions, user groups, access and API-key
  request processes, and links to relevant guides or skills
- GitHub repositories, shared drives, document libraries and other data locations
- databases and the human, network and authentication steps needed to use them
- roles, so an onboarding agent can determine which access a person should be
  offered without granting it automatically
- governance, ownership, review rules and onboarding automation

Do not store passwords, API keys, private keys, recovery codes, connection
strings, personal identity documents, customer data or exports from the systems
listed here.

## Start a company repository

1. Use this repository as a GitHub template. Create the company copy as
   **private** unless its contents are intentionally public.
2. Open [SETUP_PROMPT.md](SETUP_PROMPT.md) in Codex or Claude Code and run the
   prompt from the new repository.
3. Answer the interview questions. Record unknown facts as
   `needs-confirmation`; do not guess.
4. Run `uv run scripts/validate_context.py`.
5. Push the initial version, configure the `governance-change` label, then protect
   `main` using the settings in [governance/change-control.md](governance/change-control.md).
6. Test [the onboarding skill](.agents/skills/onboard-person/SKILL.md) with a
   non-privileged test user before using it for a real starter.

## Use the repository on a new computer

The intended onboarding workflow uses Codex or Claude Code. Humans can read the
repository without either tool.

Ask the agent to:

1. detect the operating system;
2. check for Git, and ask before installing it (on Windows, Git for Windows is
   the command-line prerequisite and TortoiseGit is an optional graphical client);
3. help the user add a GitHub SSH key without displaying or copying the private
   key;
4. clone the private company repository;
5. install `uv` from its official instructions, with approval if the installation
   changes the machine;
6. run the validation command above; and
7. invoke `$onboard-person`.

Useful starting points are the [Git downloads](https://git-scm.com/downloads),
[GitHub SSH guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh),
[TortoiseGit downloads](https://tortoisegit.org/download/) and
[`uv` installation guide](https://docs.astral.sh/uv/getting-started/installation/).

## Repository map

| Path | Purpose |
| --- | --- |
| `company/` | Mission, customers, products and positioning |
| `registry/` | Applications, data locations, databases and roles |
| `governance/` | Change control and information boundaries |
| `.agents/skills/` | Repo-scoped agent workflows |
| `automations/` | Scheduled-task specifications |
| `schemas/`, `scripts/` | Deterministic validation and policy checks |

## Working rule

Treat every entry as a pointer with an owner and review date. Before acting on a
fact that can change—access, system status, install steps, permissions or legal
requirements—verify it in the named source of truth.
