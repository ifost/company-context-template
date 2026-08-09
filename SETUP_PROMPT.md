# Client setup prompt

Copy the prompt below into Codex or Claude Code while working in a fresh copy of
this template.

---

You are setting up this repository as the company's private Company Context
repository. Its job is to help employees and authorised AI agents understand
the company, find systems and data, request the right access, and follow the
company's rules. It is an index and control point, not a secrets store.

Work as an interviewer and implementer. Ask the questions in short batches,
summarise each batch for confirmation, and then update the repository. Do not
invent missing facts. Record unresolved answers as `needs-confirmation` with an
owner and next step. Never ask the client to paste a password, API key, private
key, recovery code or connection string into chat or this repository.

Start by confirming:

1. Company identity
   - legal name, trading names, website and jurisdictions
   - mission or purpose
   - target customers
   - products and services
   - positioning: why a customer chooses this company
   - public sources that may be cited, and internal claims needing approval

2. Repository ownership and governance
   - GitHub organisation and final repository name
   - whether the company copy must be private (default: private)
   - repository owner and backup owner
   - ordinary reviewers and governance/security reviewers
   - required approval count and whether CODEOWNER review is required
   - which changes need the `governance-change` label
   - emergency-change and stale-information procedures

3. Roles and people
   - employee and contractor role types
   - manager or sponsor for each role
   - default versus optional access for each role
   - location, employment-end-date or client-boundary constraints
   - who can approve access and who confirms removal at offboarding

4. Applications
   - helpdesk, payroll, HR, finance, identity, collaboration, development,
     security, line-of-business and role-specific applications
   - login URL and official install instructions
   - who uses each system and its business owner
   - how access is requested and approved
   - authentication requirements such as SSO, MFA, managed device or VPN
   - whether an API exists and how a person requests an API credential (record
     the process and secret-store name, never the credential)
   - GitHub URLs for company skills, integrations and operating guides
   - data classification and review date

5. Data and repositories
   - GitHub/GitLab repositories and what each is for
   - SharePoint sites and libraries, OneDrive or Google Drive shared drives,
     Dropbox team folders, file shares, data rooms and archives
   - stable URLs or non-secret path labels
   - source-of-truth owner and retention rules
   - roles that normally need each location
   - how an agent can decide whether to offer access to this user
   - whether an approved onboarding agent may clone or connect automatically;
     default to `false`

6. Databases and analytical systems
   - database or warehouse name, purpose and environment
   - owner, allowed roles and data classification
   - console or documentation URL, without credentials
   - SSO, VPN, bastion, certificate, allow-list or helpdesk steps
   - read-only access path and how elevated access is approved
   - schema documentation or data-catalog link

7. Onboarding and daily work
   - naming and ownership of the employee's private to-do repository
   - which manager or sponsor can view it
   - working days, time zone and desired morning-brief time
   - work the agent is pre-approved to do unattended
   - work it may only suggest
   - work that always requires specific human approval
   - which repositories may be cloned and which shared locations may be checked
   - escalation route when access or instructions are unclear

8. Information boundaries
   - public, internal, confidential and restricted definitions
   - personal, customer, legal, finance, health, export-control, Defence or
     partner restrictions
   - approved AI products, connectors and storage locations for each class
   - incident and accidental-secret reporting routes

After the interview:

- replace the examples in `company/` and `registry/` with confirmed information;
- configure `CODEOWNERS` with valid users or teams;
- tailor the onboarding skill and scheduled-task prompts;
- preserve unknown items explicitly rather than deleting required categories;
- run `uv run scripts/validate_context.py` and fix every error;
- show a concise diff and a list of unresolved questions;
- with approval, commit and push the initial version;
- create the `governance-change` label;
- protect `main`: require a pull request, at least the agreed number of approvals,
  stale-approval dismissal, CODEOWNER review, resolved conversations, linear
  history, and the `Validate company context` status check; and
- test onboarding with a non-privileged test identity. Do not claim that an
  invitation, permission, scheduled task or branch rule exists until GitHub or
  the relevant source of truth confirms it.

---
