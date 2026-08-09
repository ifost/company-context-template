# Change control

## Ownership

- Repository owner: replace with a named role and GitHub owner.
- Backup owner: needs-confirmation.
- CODEOWNERS: replace `@solresol` in `.github/CODEOWNERS` with valid company
  users or teams before protecting the branch.

## Pull requests

All changes go through a pull request. Require:

- at least one approving review;
- review from CODEOWNERS;
- dismissal of stale approvals after new commits;
- resolution of all review conversations;
- linear history;
- the `Validate company context` status check; and
- no force pushes or deletion of `main`.

Require the `governance-change` label and a governance-owner review when a pull
request changes:

- `governance/` or information classifications;
- `.github/CODEOWNERS`, workflows or pull-request requirements;
- `schemas/` or validation scripts;
- onboarding skills, access rules or automation permissions; or
- branch protection itself.

## Evidence

The pull request must identify the human owner or authoritative source used to
verify changed facts. A review approves the repository change; it does not by
itself grant application, data or database access.

## Stale entries

The validator warns when an entry has not been reviewed for 180 days. Owners
should verify or mark the entry `needs-confirmation`; they must not advance the
date without checking the source.

## Emergency changes

Record the emergency reason and reviewer. Do not weaken branch protection or
skip secret rotation to make an incident easier to close.
