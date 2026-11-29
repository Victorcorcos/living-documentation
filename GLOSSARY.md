---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 90
---
# Glossary

> [!TIP]
> **📚 About this page.** The *living glossary*: one meaning per term, shared by the people and
> the AI agents that work here. It is the project's *ubiquitous language* (Eric Evans,
> *Domain-Driven Design*). The fitness functions read its tables, so it cannot drift from the
> rest of the repository. Keep the domain sections first; this repository's own nomenclature
> (method, identifiers, abbreviations) comes last.

What the build reads from this page:

- [FF-DOC-04](fitness/README.md#ff-doc-04) resolves every cited ID with the
  [Identifiers](#identifiers) table, so the scheme documented here is the one enforced.
- [FF-DOC-08](fitness/README.md#ff-doc-08) fails when a page cites an ID family with no row,
  or uses an abbreviation on two or more pages without one.

Several names for one thing share a row, separated by `/`.

## Acme Shop: the example domain

| Term | Meaning | See |
| --- | --- | --- |
| Order | A customer's purchase in Acme Shop. It ships once it is paid. | R-SHP-01 |
| Paid order | An order whose payment was captured and committed. Only a paid order ships. | R-SHP-01 |
| Shipment | The carrier's record of one order's parcels, created through the Parcel API. | [Contract](contract/README.md) |
| Carrier | The fictional delivery company whose Parcel API Acme uses. | [Contract](contract/README.md) |
| Parcel API | The carrier's HTTP API for shipments and tracking. Its committed snapshot is the contract. | [Contract](contract/README.md) |
| Idempotency key / `Idempotency-Key` | The header that makes a repeated create return the existing shipment. Acme sends the order ID. | DEC-001 |
| Outbox | A table written in the same transaction as the payment. A worker turns its events into carrier calls after the commit. | ADR-0004 |
| Tracking status | The carrier's state of a shipment: `created`, `picked_up`, `in_transit`, `delivered` or `returned`. | R-TRK-01 |
| Order status | Acme's state of an order: `paid`, `processing`, `shipped`, `delivered` or `returned`. | R-TRK-01 |
| Pickup | The moment the carrier collects the parcels. A shipment can be cancelled only before it. | DEC-002 |
| Return label | A shipping label the customer uses to send a parcel back. | [Return labels](requirements/RETURN_LABELS.md) |

## People and organizations

All fictional, like the rest of the example.

| Term | Meaning | See |
| --- | --- | --- |
| Acme Shop | The online store whose documentation fills this repository's examples. | [The example project](README.md#the-example-project-) |
| Shipping team | The Acme developers who own `acme-shop` and these pages. | [Who contributes](CONTRIBUTING.md#who-contributes) |
| Carrier support | The carrier's integration team, who answer questions about the Parcel API. | DEC-001 |
| Pat Morgan | Carrier support engineer who answered the idempotency and cancellation questions. | DEC-001, DEC-002 |
| Ana Lima | Acme's product owner, who decides the shipping rules. | DEC-003, DEC-004 |

## Documentation method

| Term | Meaning | See |
| --- | --- | --- |
| Living documentation | Documentation that stays true because checks, generated pages and shared ownership keep it next to the system it describes. Term from Gojko Adzic (*Specification by Example*, 2011); method by Cyrille Martraire (*Living Documentation*, 2019). | [What is it?](README.md#what-is-living-documentation-) |
| Docs as code | Writing documentation as plain text in Git, reviewing it in pull requests and checking it in CI, like code. | [Contributing](CONTRIBUTING.md) |
| Single home | The one page where a fact is written. Every other page links to it instead of copying it. | [One home per fact](README.md#1-one-home-per-fact) |
| Knowledge state | How much a statement is backed: **Confirmed**, **Implemented**, **Observed**, **Proposed** or **Open**. | [Knowledge states](CONTRIBUTING.md#knowledge-states) |
| Traceability | The chain of links from a question to its answer, rule, code, evidence and check. | [Stable IDs](README.md#2-stable-ids-and-traceability) |
| Decision log / `DEC-…` | The record of answers, commitments and agreements, as they were given, one row each. Written by hand by whoever received the answer; not generated from ADRs. | [Decision log](decisions/DECISION_LOG.md) |
| ADR / Architecture Decision Record | One architecturally significant design choice: its context, options, consequences, the code it `affects` and the fitness functions that enforce it. | [ADRs](decisions/adr/README.md) |
| Architectural decision log | The collection of a project's ADRs; here, the generated ADR index. | [ADR index](decisions/adr/README.md#index) |
| Fitness function / architectural fitness function | An automated, objective check that a documented characteristic or decision still holds (Ford, Parsons and Kua). | [Fitness functions](fitness/README.md) |
| Known drift | A disagreement a fitness function observes and the team accepted until a named question resolves it. | [Known drift](fitness/README.md#known-drift) |
| Generated page | A page or block that a command writes from other pages, such as `STATUS.md` and the ADR index. Never edited by hand. | [Generated pages](README.md#9-generated-pages) |
| Ubiquitous language | One vocabulary shared by the code, the documentation and the conversations (Eric Evans). This glossary. | [Living glossary](README.md#8-living-glossary) |
| Evolutionary architecture | Architecture that changes incrementally under guidance: fitness functions fail the build when the system drifts from its decisions. | [Fitness functions and ADRs](fitness/README.md#fitness-functions-and-adrs) |
| Ritual | A recurring, short habit that keeps the documentation alive, such as the weekly triage. | [Rituals](CONTRIBUTING.md#rituals) |
| Agent / AI agent | A coding assistant that reads and edits the repository. It follows [AGENTS.md](AGENTS.md); a person merges its work. | [Working with AI agents](README.md#working-with-ai-agents-) |
| Agent gate | A Claude Code Stop hook that runs what CI runs when an agent finishes a turn that changed something, hands the failures back to it once, then leaves them to a person. | [The agent gate](README.md#the-agent-gate) |

## Identifiers

Every record that others cite has a permanent ID. Read `R-SHP-02` as requirement (`R`),
area shipments (`SHP`), number 02. Take the next free number for a new ID; never renumber or
reuse one. A new family needs a row here first: "Defined in" is where its IDs must be
defined, and an external link marks IDs that live outside this repository.

| Identifier | Meaning | Defined in | Example |
| --- | --- | --- | --- |
| `Q-NNN` | Question, open or closed, with its owner | [QUESTIONS.md](QUESTIONS.md) | Q-002 |
| `DEC-NNN` | Decision-log entry: an answer, commitment or agreement, as given | [Decision log](decisions/DECISION_LOG.md) | DEC-001 |
| `R-SHP-NN` | Requirement: shipments | [Requirements](requirements/README.md#shipments) | R-SHP-01 |
| `R-TRK-NN` | Requirement: tracking | [Requirements](requirements/README.md#tracking) | R-TRK-01 |
| `DRIFT-NNN` | Known drift: a disagreement accepted until a question resolves it | [known_drift.json](fitness/known_drift.json) | DRIFT-001 |
| `FF-DOC-NN` | Fitness function: the pages agree with themselves | [checks_docs.py](fitness/livingdoc/checks_docs.py) | FF-DOC-04 |
| `FF-CON-NN` | Fitness function: the pages agree with the contract snapshot | [checks_contract.py](fitness/livingdoc/checks_contract.py) | FF-CON-02 |
| `FF-CODE-NN` | Fitness function: the pages and ADRs agree with the code | [checks_code.py](fitness/livingdoc/checks_code.py) | FF-CODE-03 |
| `FF-ARCH-NN` | Architecture fitness function: a test in a code repository's own CI, `proposed` until it exists | [Architecture fitness functions](fitness/README.md#architecture-fitness-functions) | FF-ARCH-01 |
| `ADR-NNNN` | Architecture Decision Record, one file each, numbered in decision order | [decisions/adr/](decisions/adr/) | ADR-0004 |
| `SHOP-NNN` | Ticket in Acme's tracker | [Tracker](https://tracker.example.com/) | SHOP-142 |

## Abbreviations

| Abbreviation | Stands for | See |
| --- | --- | --- |
| `ADR` | Architecture Decision Record | [Documentation method](#documentation-method) |
| `API` | Application programming interface; here, usually the carrier's Parcel API | [Contract](contract/README.md) |
| `CI` | Continuous integration: the checks GitHub Actions runs on every pull request | [Fitness functions](fitness/README.md) |
| `DDD` | Domain-Driven Design (Eric Evans, 2003) | [Ubiquitous language](#documentation-method) |
| `DEC` | Decision, as in a decision-log entry (`DEC-NNN`) | [Identifiers](#identifiers) |
| `FF` | Fitness function (`FF-…`) | [Documentation method](#documentation-method) |
| `MADR` | Markdown Architectural Decision Records: the template the ADR template follows | [ADRs](decisions/adr/README.md) |
| `PR` | Pull request: the review through which every change is merged | [Review and approval](CONTRIBUTING.md#review-and-approval) |
| `SHOP` | The project key of Acme's ticket tracker (`SHOP-NNN`) | [Identifiers](#identifiers) |

**Used without a definition:** well-known computing abbreviations `AI`, `CSV`, `DELETE`,
`GET`, `HTTP`, `ID`, `JSON`, `LLM`, `PATCH`, `PDF`, `POST`, `PUT`, `SQL`, `UI`, `URL`, `UTC`,
`UUID` and `YAML`, and the names of files such as `README` or `AGENTS`. Any other
abbreviation that appears on two or more pages needs a row above
([FF-DOC-08](fitness/README.md#ff-doc-08)).
