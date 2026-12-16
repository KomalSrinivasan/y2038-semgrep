# Security policy

## Reporting a vulnerability

Report privately through GitHub: https://github.com/KomalSrinivasan/y2038-semgrep/security/advisories/new

Please don't open a public issue for security problems. I aim to reply within 7 days and to ship a fix or a clear answer within 30 days.

## Scope

This repo ships Semgrep rules and two small scripts (`scan/`), so its own attack surface is small. In scope: anything in `scan/` that could run untrusted code, leak a credential, or write outside its working folder.

## Bugs found in other projects

If these rules lead you to a Year 2038 bug with security impact in someone else's project (expired tokens accepted, sessions that never expire), report it to that project privately first.

## Supported versions

Only the latest release gets fixes.
