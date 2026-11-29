---
# Copy to NNNN-kebab-title.md with the next free number (README.md, "Writing an ADR").
# Delete these comment lines when done.
# status: proposed, accepted, rejected, deprecated or superseded.
status: proposed
# date: the day the decision is made. A higher number never has an earlier date.
date: YYYY-MM-DD
decision-makers: "@handle, @handle"
consulted: ""
informed: ""
# affects: the code this decision governs, as repository:path (a repository of fitness/repos.json).
affects:
  - "{repository:path}"
---
<!-- Only an architecturally significant design choice belongs here; a business rule goes to
requirements/ and the decision log (decisions/README.md, "What belongs in an ADR"). -->
# ADR-NNNN: {short title of the solved problem and solution}

## Context and problem statement

{The forces at play, in two or three sentences, and the question being decided.}

**Builds on:** {DEC-…, R-…, Q-… and contract sections this decision rests on}

**Architectural significance:** {the structure, quality attributes, dependencies, interfaces or construction techniques it affects}

## Decision drivers

- {driver, for example "a carrier outage must never fail a checkout (R-SHP-03)"}

## Considered options

1. {option}
2. {option}

## Decision outcome

Chosen option: "{option}", because {justification}.

### Consequences

- Good, because {…}
- Bad, because {…}

### Enforcement

<!-- An accepted ADR names at least one fitness function. A guard that is a test in a code repository is an FF-ARCH-… in fitness/README.md. -->

| Fitness function | Status |
| --- | --- |
| {FF-… or FF-ARCH-…} | {implemented / proposed}: {what it checks} |

## Pros and cons of the options

### {option}

- Good, because {…}
- Bad, because {…}

## More information

{Links to evidence and tickets.}

Supersedes: {ADR-NNNN, or —}
Superseded by: {—, until a newer ADR replaces this one}

<!-- When this ADR replaces another, the old one gets status: superseded and "Superseded by: ADR-NNNN" (README.md, "Changing a decision"). -->
