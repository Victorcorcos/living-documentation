---
status: accepted
date: 2026-01-12
decision-makers: "Shipping team"
consulted: ""
informed: "Ana Lima (product owner)"
affects:
  - living-documentation:decisions/adr
---
# ADR-0001: Record architecture decisions as ADRs next to the rules they explain

## Context and problem statement

The requirements and the decision log say *what* holds, not *why* a structural choice beat its
alternatives. Those reasons lived in chat threads, meetings and the heads of two developers, so
every new teammate, and every AI agent, either asked again or guessed. How should the team keep
the reasons for its architecture?

**Builds on:** [decisions/README.md](../README.md), [decision log](../DECISION_LOG.md), [requirements](../../requirements/README.md)

**Architectural significance:** construction technique (how decisions are recorded); cross-cutting: every later design choice follows it.

## Decision drivers

- A reader must find the reason for a design without archaeology in chat or Git history.
- Decisions must be citable from reviews, tickets and fitness functions by a stable ID.
- A decision that is no longer enforced must show, instead of silently becoming false.

## Considered options

1. Keep the reasons in the decision log only
2. Write MADR-based ADRs in `decisions/adr/`, cite `DEC`/`R`/`Q`, and name their fitness functions
3. Keep decisions in a wiki or in tickets

## Decision outcome

Chosen option: "Write MADR-based ADRs in `decisions/adr/`", because it keeps each reason next to
the rules it explains, reviewed in the same PRs, and lets a fitness function check that every
accepted decision is enforced. ADRs are immutable once accepted; a change is a new ADR that
supersedes the old one.

### Consequences

- Good, because a newcomer reads a decision's context, options and consequences in one file.
- Good, because the ADR index is generated, so it never lists a file that does not exist.
- Bad, because writing an ADR takes an hour that a chat message does not.

### Enforcement

| Fitness function | Status |
| --- | --- |
| FF-DOC-02 | implemented: ADR front matter (`status`, `date`, `decision-makers`) |
| FF-DOC-04 | implemented: every cited `DEC`/`R`/`Q`/`FF`/`ADR` exists |
| FF-DOC-06 | implemented: the ADR index is up to date |
| FF-DOC-09 | implemented: significance, decision order, guards, `affects` and supersession links |

## Pros and cons of the options

### Keep the reasons in the decision log only

- Good, because there is one file.
- Bad, because the log records answers, not trade-offs, and has no place for rejected options.

### Write MADR-based ADRs in `decisions/adr/`

- Good, because each decision keeps its context, options and consequences, and is checked.
- Bad, because the team must learn when a decision is significant enough for one.

### Keep decisions in a wiki or in tickets

- Good, because those tools already exist.
- Bad, because the text drifts away from the rules it explains and is not reviewed with them.

## More information

- Michael Nygard, [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (2011).
- [MADR](https://adr.github.io/madr/), the template this repository extends.
