# Instructions for agents

## Purpose and authority

- Use this repository to locate company systems, data, access processes, skills
  and governing rules.
- Treat registry entries as maintained pointers, not proof of current service
  state, entitlement, approval or data accuracy.
- Read `company/overview.md`, the applicable role in `registry/roles.yaml`, and
  `governance/information-boundaries.md` before onboarding or accessing data.

## Safety boundaries

- Never add passwords, tokens, API keys, private keys, recovery codes,
  connection strings, personal identity documents or source-system exports.
- Never infer that a person has access because their role normally receives it.
  Check the recorded request and approval process.
- Never grant access, invite users, create accounts, clone restricted
  repositories or open restricted data without the authority required by the
  relevant registry entry.
- Treat `needs-confirmation` as unknown. Ask a human owner rather than guessing.
- Preserve data classifications and public/private boundaries when moving or
  summarising information.

## Changes

- Make factual changes through a pull request.
- Cite the source or human owner used to verify a changed fact in the PR body.
- Update `last_reviewed` only for entries actually checked.
- Run `uv run scripts/validate_context.py` before requesting review.
- Follow `governance/change-control.md` for reviewer and label requirements.

## Scheduled work

- Use fast-forward-only repository updates.
- Stop on a dirty worktree, wrong branch, divergence or conflict. Never reset,
  clean, rebase, force-push or discard someone else's work.
- Keep automated changes isolated and reviewable. Report anything needing human
  attention instead of broadening permissions.
