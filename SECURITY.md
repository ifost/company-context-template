# Security

This repository must contain access **processes**, not access credentials.

If a credential or sensitive source-system export is committed:

1. stop copying or quoting it;
2. notify the repository owner through the company's approved security channel;
3. revoke or rotate the credential in its source system;
4. preserve the incident record outside this repository; and
5. remove the material from Git history using the organisation's approved
   incident procedure.

Deleting the visible file is not sufficient once a credential has been pushed.
