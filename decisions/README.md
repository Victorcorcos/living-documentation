---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 90
---
# Decisions

> [!TIP]
> **📚 About this folder.** Two kinds of decision, two records, both permanent and append-only.
> Mixing them is the most common mistake teams make, so this page explains the difference
> and the criterion for each.

## Decision log or ADR

| | [Decision log](DECISION_LOG.md) (`DEC-…`) | [Architecture Decision Records](adr/README.md) (`ADR-…`) |
| --- | --- | --- |
| Records | *What* was decided, and by whom: answers, commitments, agreements, as given. Mostly business rules | *How* the system is built to meet its requirements: an architecturally significant design choice, why it beat the alternatives, and how it is enforced |
| Decided by | Its responder: a client, a partner, the product owner, sometimes the team | The development team |
| Comes from | A conversation, so only the person who received the answer can record it | A design discussion; the ADR is its record, reviewed in a PR |
| Format | One table row: topic, answer in quotes, boundary, source | One file from the [template](adr/TEMPLATE.md): context, options, outcome, consequences, Enforcement, `affects` |
| Changed by | A new `DEC-…` that supersedes the old one | A new ADR that supersedes the old one ([changing a decision](adr/README.md#changing-a-decision)) |
| Checked by | The requirements that carry it, and the fitness functions that compare them with the code | The fitness functions in its Enforcement table |
| Example | DEC-003: "Only paid orders ship." | ADR-0004: create shipments from an outbox, after the payment commits |

**Neither is generated from the other, and each fact is written once.** A conversation adds
`DEC-…` rows. A design choice that needs one adds an ADR, which cites the `DEC-…`, `R-…` and
`Q-…` entries it rests on under **Builds on** instead of copying them. Most decision-log
entries never need an ADR.

> [!NOTE]
> **Naming.** In the ADR literature, a *decision log* (or *architectural decision log*) means
> the collection of a project's ADRs ([adr.github.io](https://adr.github.io/)). Here that
> collection is the generated [ADR index](adr/README.md#index); `DECISION_LOG.md` is the
> other record. Rename it if the clash confuses your team, but keep the two records apart.

## From conversation to decision

```mermaid
flowchart LR
    C([Conversation]) --> Q["Q-… question<br/>QUESTIONS.md"]
    Q -->|answered| D["DEC-… answer<br/>decisions/DECISION_LOG.md"]
    D --> R["R-… rule<br/>requirements/"]
    R --> K[Code]
    K --> E["Evidence<br/>evidence/"]
    E --> F["FF-… fitness function<br/>fitness/"]
    R -.->|architecturally significant| A["ADR-…<br/>decisions/adr/"]
    A --> F
```

The step-by-step workflow, with issue forms, is in
[CONTRIBUTING.md](../CONTRIBUTING.md#record-an-answer-or-decision).

## What belongs in an ADR

**In short:** a behavior rule goes to `requirements/` and the decision log; an ADR records an
architecturally significant design choice, and cites the rules that drive it.

An ADR does not record a business rule. A business rule says *what* the system must do and is
decided by its owner: it is a requirement. An architectural decision is "a justified design
choice that addresses a functional or non-functional requirement that is architecturally
significant" ([adr.github.io](https://adr.github.io/)). The rule is the ADR's input, cited
under **Builds on**; the ADR records *how* the system satisfies it.

Write an ADR when all four hold:

1. **It is a design choice the team makes**: how the system is built, not what it must do (a
   requirement), an answer from someone else (a decision-log entry), or how an external system
   behaves (the contract or evidence).
2. **It is architecturally significant.** It affects the structure, non-functional
   characteristics, dependencies, interfaces or construction techniques (Michael Nygard, 2011),
   or meets one of Olaf Zimmermann's criteria: high business value or risk, a key stakeholder
   concern, a new quality level, an external dependency, a cross-cutting effect, a first of its
   kind, or a past source of trouble.
3. **There were real alternatives**, with consequences worth recording, the rejected ones too.
4. **It is costly to reverse.** Architecture is the set of decisions that are "important and
   hard to change" (Ralph Johnson, quoted by Martin Fowler).

| Knowledge | Decided by | Home | Example here |
| --- | --- | --- | --- |
| A business rule: what the system must do | The product owner, the client | `requirements/` (`R-…`) | R-SHP-01: only a paid order ships |
| An answer, commitment or agreement | Its responder | [Decision log](DECISION_LOG.md) (`DEC-…`) | DEC-002: cancel only before pickup |
| How an external system behaves | Its provider | `contract/`, `evidence/` | A repeated `Idempotency-Key` returns 200 |
| An architecturally significant design choice | The team | `decisions/adr/` (`ADR-…`) | ADR-0004: shipments from an outbox |
| A local design choice: names, classes, file layout | The developer | The code and its review | — |
| A decision still open | Its owner | [QUESTIONS.md](../QUESTIONS.md) (`Q-…`) | Q-004: webhook signatures |

One subject can produce several records. "Only paid orders ship" is a product rule (DEC-003,
R-SHP-01). *How* the system guarantees that a carrier outage never blocks a payment is
architecture: [ADR-0004](adr/0004-create-shipments-from-an-outbox.md).
