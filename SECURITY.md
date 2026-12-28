# Security Policy

This policy covers the portfolio repository, its documentation, project snapshots and published workflow templates. A project's canonical upstream repository may have a separate policy; check it as well.

## Reporting
Do not publish exploitable details, credentials or private information in a public issue. Use GitHub private vulnerability reporting for this repository when enabled. Otherwise, contact the maintainer through the private contact options on the [GitHub profile](https://github.com/Farhanillahiclass).

Include the affected path or workflow, a concise description, impact, conditions needed to reproduce and a safe proof-of-concept. Do not include live credentials, cookies, private identifiers or customer data.

## Safe testing
- Test only systems and data you own or are explicitly authorized to assess.
- Review every workflow node, expression, URL and permission before importing or activating.
- Treat workflow exports as templates; they do not include usable credentials.
- Do not claim production security based only on a static diagram or screenshot.

If a secret is exposed, revoke or rotate it at the issuing service immediately. Removing it in a later commit does not invalidate the exposed credential.
