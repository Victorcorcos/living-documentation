---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 90
---
# Evidence

> [!TIP]
> **📚 About this folder.** What was *observed*, where and when, and the *originals* every
> answer came from. Evidence is what lets a page say **Observed** instead of "we think". It is
> append-only: a newer run supersedes an older one by saying so, never by rewriting it.

| Page | Holds |
| --- | --- |
| [VALIDATION.md](VALIDATION.md) | Dated runs: environment, code revision, what was observed, what was cleaned up |
| [sources/](#sources) | Client and partner originals, preserved verbatim |

## What counts as evidence

A statement becomes **Observed** when a dated record names:

- **the environment** (sandbox, staging, production) and the system's version or code revision;
- **what was done and what was seen**, with sanitized identifiers;
- **what it does not prove**: a sandbox run is not a production observation, and a passing test
  is not a deployment.

## Sources

Originals are kept as they arrived, so a `DEC-…` can always be checked against the words it
quotes. Sanitize them (no credentials, no personal data beyond names), and never edit one.

| Source | Recorded as |
| --- | --- |
| [2026-02-10-carrier-email.md](sources/2026-02-10-carrier-email.md) | DEC-001, DEC-002 |

## Recording a run

Add a new dated section to [VALIDATION.md](VALIDATION.md), newest last, using the shape of the
existing ones. Link it from the pages whose statements it backs, and update their knowledge state.
