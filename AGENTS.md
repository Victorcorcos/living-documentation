# Agent instructions

This file follows the open [AGENTS.md](https://agents.md/) format, read by many AI coding
agents. `CLAUDE.md` is a symlink to it, so every agent reads the same instructions.

This repository is a tutorial **and** a working living documentation of a small fictional
project, Acme Shop. Keep both true: the tutorial text in `README.md` and each page's "About this
page" note, and the example knowledge in every folder. People own the knowledge; agents draft,
audit and keep it consistent, and a person merges every change.

## Before editing

- Read the page's sources first: the requirement, the contract, the decision, the evidence.
- Sources of truth: the [contract snapshot](contract/parcel-api.openapi.json) for routes and
  shapes; the [decision log](decisions/DECISION_LOG.md) for answers and business rules; the code
  (`example-code/acme-shop`, or your sibling repositories) for implemented behavior.
- Before proposing a change to code or a design, list the decisions that govern it:
  `make adrs-for WHERE=<repository:path | path | ClassName>`.

## Rules

- Keep **Confirmed**, **Implemented**, **Observed**, **Proposed** and **Open** statements
  distinct ([knowledge states](CONTRIBUTING.md#knowledge-states)). Never promote a state without
  new evidence. Never infer an agreement, a deployment or a mapping from a repeated statement,
  a passing test or a merged branch.
- Write each fact once, in its home ([below](#where-knowledge-lives)); link to it elsewhere.
  Update related pages and summaries in the same change.
- Cite IDs: `Q-…`, `DEC-…`, `R-…`, `DRIFT-…`, `FF-…`, `ADR-…`. Take the next free number for a
  new one; never renumber or reuse an ID. The glossary defines every ID family and abbreviation
  ([identifiers](GLOSSARY.md#identifiers), [abbreviations](GLOSSARY.md#abbreviations)); add a row
  when you introduce one.
- Never hand-edit `STATUS.md` or a `BEGIN GENERATED` block: run `make status`.
- Never change the outcome of an accepted ADR, or delete one. To change a decision, draft a new
  ADR that supersedes it ([changing a decision](decisions/adr/README.md#changing-a-decision)).
- A client answer is a `DEC-…`, recorded by the person who received it; an agent never invents
  or paraphrases one into a decision.
- When a fitness function fails, fix the page (or report the code). **Never weaken a check.** A
  disagreement that must stay goes in `fitness/known_drift.json` with its `Q-…`.
- Use sanitized examples. Keep credentials, tokens, personal data and raw private responses out
  of Git. Never write machine-specific absolute paths.

## Where knowledge lives

| Knowledge | Home |
| --- | --- |
| What the system must do (`R-…`) | `requirements/README.md`; one page per feature in `requirements/` |
| The external API: routes, shapes, lifecycle | `contract/README.md` and its snapshot |
| Answers, commitments, agreements (`DEC-…`) | `decisions/DECISION_LOG.md` |
| Architecture decisions (`ADR-…`) | `decisions/adr/` |
| Open questions (`Q-…`) | `QUESTIONS.md` |
| Observations and originals | `evidence/` |
| Fitness functions, known drift (`FF-…`, `DRIFT-…`) | `fitness/` |
| Terms, ID families, abbreviations | `GLOSSARY.md` |
| How to contribute | `CONTRIBUTING.md` |

## Verify

```sh
make check   # must pass before a PR: links, metadata, IDs, glossary, ADRs, contract
make drift   # the pages and ADRs against the code
make status  # after changing front matter, questions, ADRs or known drift
make test    # after changing fitness/livingdoc or .claude/hooks
```

Also run `git diff --check`, and re-read changed examples for consistency with the pages they
illustrate.

In Claude Code, the [agent gate](README.md#the-agent-gate) runs what CI runs when you finish a turn
that changed something. When it blocks, fix the page (or report the code) and finish again; if it
still fails, stop and say what only a person can decide.
