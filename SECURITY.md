# Security Policy — Supertonic STD

## Supported
- STD branch / tag `supertonic-std` only.
- FAT / other variants are separate and have their own policy when published.

## Do NOT report this way
- Do NOT open a public Issue with tokens, passwords, keys,
  emails, absolute host paths, IPs, or private logs.
- Do NOT paste secrets in Issues, PRs, or Discussions.

## How to report a vulnerability
- Report via GitHub only: open a private security advisory
  on this repo, or open an Issue with title `SECURITY: <short>`
  and NO sensitive details inside.
- Include: what version / image tag, what endpoint,
  steps to reproduce without secrets, and what you expected.

## What this server does
- Local / LAN TTS server, CPU only, port 8000 by default.
- No auth built into STD. Do NOT expose port 8000 directly
  to the public internet without your own reverse proxy,
  auth, rate limit, and firewall in front of it.
- No user data is stored by STD. Audio is generated
  on request and returned. No audio is kept on server
  unless you save it yourself.

## Scope
- This policy covers the STD wrapper in this repo.
- Owner code and owner model follow owner policy.
  See owner SECURITY.md in original-owner/source-py/.
