---
status: accepted
date: 2026-01-12
decision-makers: "Shipping team"
consulted: ""
informed: "Ana Lima (product owner)"
affects:
  - living-documentation:fitness
  - living-documentation:.github/workflows
  - living-documentation:Makefile
  - living-documentation:.claude/hooks
---
# ADR-0002: Keep the documentation true with fitness functions, a known-drift registry and generated pages

## Context and problem statement

The previous wiki described a checkout that no longer existed: nothing told anyone when a page
stopped matching the code or the carrier's contract. Reviews caught some of it, people forgot
the rest. How does documentation stay true without depending on everyone's memory?

**Builds on:** ADR-0001, [Contributing](../../CONTRIBUTING.md), [the contract](../../contract/README.md)

**Architectural significance:** construction technique (how documentation is verified); quality attribute (reliability of the knowledge people and agents act on); cross-cutting.

## Decision drivers

- A page that contradicts the contract or the code must fail a check, not wait for a reader.
- A disagreement the team cannot fix today must stay visible, tied to the question that ends it.
- Indexes and dashboards must never be edited by hand, so they cannot drift.

## Considered options

1. Periodic manual review only
2. Fitness functions in CI, a known-drift registry and generated pages
3. Generate all documentation from the code

## Decision outcome

Chosen option: "Fitness functions in CI, a known-drift registry and generated pages", because it
turns "the docs are wrong" from a discovery into a failing build, while keeping the parts only
people can write (answers, reasons, rules) as prose.

### Consequences

- Good, because the contract, the code and the pages are compared on every PR.
- Good, because accepted disagreements stay listed in `STATUS.md` until their question closes.
- Bad, because the checks are code to maintain, and a page's shape (its headings and tables)
  becomes part of what they read.

### Enforcement

| Fitness function | Status |
| --- | --- |
| FF-DOC-01 | implemented: links, anchors and named paths resolve |
| FF-DOC-05 | implemented: every page is reachable from README.md |
| FF-DOC-06 | implemented: generated pages and blocks are up to date |
| FF-DOC-08 | implemented: the glossary defines every identifier family and abbreviation |
| FF-CON-01 | implemented: the committed contract snapshot is the one the contract page describes |
| FF-CODE-04 | implemented: an architecture guard the pages call implemented is a test in its code repository |

## Pros and cons of the options

### Periodic manual review only

- Good, because nothing to build.
- Bad, because a review finds what the reviewer happens to check, months after the drift.

### Fitness functions in CI, a known-drift registry and generated pages

- Good, because drift is caught at the PR that causes it, and accepted drift stays visible.
- Bad, because each check needs an owner when it fails.

### Generate all documentation from the code

- Good, because generated reference cannot drift.
- Bad, because code cannot hold a client's answer, a rejected option or an open question.

## More information

- Cyrille Martraire, *Living Documentation* (2019): reconciliation mechanisms and generated documents.
- Neal Ford, Rebecca Parsons, Patrick Kua and Pramod Sadalage, *Building Evolutionary Architectures*: fitness functions.
