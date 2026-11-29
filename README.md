# Living Documentation 🌱

<div align="center">
  <img src="https://i.imgur.com/rXNNAfM.gif" alt="LivingDocumentation" width="50%" />
</div>

<p align="center">
  <b>Documentation that evolve hard and stay true.</b><br>
  AI ready Software Evolution for teams that build software with care.
</p>

A didactic repository about **Living Documentation**: why documentation dies, what keeps it
alive, and how to build and maintain a documentation repository your team, and the AI agents
that now read and write your code, can trust. From junior to senior developers, for any
software team or software house.

> [!IMPORTANT]
> **This repository is also the example.** Every folder is a working part of the living
> documentation of a small fictional project, *Acme Shop*. Its fitness functions really run:
> `make check` proves the pages agree with each other, `make drift` proves they agree with the
> code. Break something on purpose and watch the build catch it ([try it](#try-it-break-it-on-purpose-)).
>
> **Want your own?** Click **Use this template** at the top of this page
> ([how it works](#start-from-the-template)).

<!-- Contents -->
<table>
  <tr><td>
    <details open>
      <summary>Contents</summary>
        <ol>
          <li><a href="#what-is-living-documentation-">What is Living Documentation?</a> and <a href="#the-four-principles">its four principles</a></li>
          <li><a href="#where-did-it-come-from-">Where did it come from?</a></li>
          <li><a href="#signs-that-your-documentation-is-dying-">Signs that your documentation is dying</a></li>
          <li><a href="#why-it-matters-even-more-in-the-ai-era-">Why it matters even more in the AI era</a></li>
          <li><a href="#the-cure-">The cure</a></li>
          <li><a href="#the-building-blocks-">The building blocks</a></li>
          <li><a href="#the-repository-structure-%EF%B8%8F">The repository structure</a></li>
          <li><a href="#the-example-project-">The example project</a></li>
          <li><a href="#how-to-create-one-step-by-step-%EF%B8%8F">How to create one, step by step</a></li>
          <li><a href="#how-to-maintain-it-">How to maintain it</a></li>
          <li><a href="#working-with-ai-agents-">Working with AI agents</a></li>
          <li><a href="#anti-patterns-%EF%B8%8F">Anti-patterns</a></li>
          <li><a href="#try-it-break-it-on-purpose-">Try it: break it on purpose</a></li>
          <li><a href="#use-it-in-your-project-">Use it in your project</a></li>
          <li><a href="#faq-">FAQ</a></li>
          <li><a href="#references-">References</a></li>
          <li><a href="#license-">License</a></li>
        </ol>
    </details>
  </td></tr>
</table>


# What is Living Documentation? 🌱

It is documentation that **evolves at the same pace as the system it describes**, because it
is checked against that system, generated from it where possible, and written by everyone who
learns something about it.

In practice, a living documentation repository is **docs as code** (plain text, in Git, reviewed
in pull requests) plus **fitness functions** (checks that fail the build when a page stops being
true) plus **habits** (owners, review dates, short rituals).

> [!NOTE]
> "A small set of fresh and accurate docs is better than a large assembly of 'documentation' in
> various states of disrepair."
>
> — Google, *Documentation Best Practices*

## The four principles

Cyrille Martraire built the method on four principles. Documentation is *living* when it is
insightful, collaborative, reliable and low effort, all four at once:

<table>
  <tr>
    <td align="center" width="25%">💡<br><b>Insightful</b><br>Shows what matters, including what is still uncertain.</td>
    <td align="center" width="25%">👥<br><b>Collaborative</b><br>Born from conversations, kept by everyone.</td>
    <td align="center" width="25%">✅<br><b>Reliable</b><br>Correct, and in sync with the code.</td>
    <td align="center" width="25%">⚡<br><b>Low effort</b><br>Little manual work to stay current.</td>
  </tr>
</table>

> [!NOTE]
> A living documentation "revolves around 4 principles that we'll keep in mind at all times":
>
> - **Insightful**: "By drawing attention to each aspect of the work, it offers opportunities for
>   feedback and encourages deeper thinking. It helps reflect over the on-going work and guides
>   towards better decisions".
> - **Collaborative**: "it promotes conversations and knowledge sharing between everyone involved."
> - **Reliable** "by making sure all documentation is accurate and in sync with the software being
>   delivered, at any point in time."
> - **Low-Effort** "by minimizing the amount of work to be done on documentation even in case of
>   changes, deletions or additions. It only requires a minimal additional effort, and only once."
>
> — Cyrille Martraire, *Living Documentation*, section "Core Principles of Living Documentation":
> chapter 1, "Rethinking Documentation", of the 2019 Addison-Wesley edition, which lists them in
> another order. Quoted from the book's
> [public manuscript](https://github.com/cyriux/livingdocumentation-thebook/blob/master/manuscript/Introduction/DocumentationReboot.txt),
> first published on [Leanpub](https://leanpub.com/livingdocumentation).

Each principle comes with the means to achieve it. This repository applies every one:

| Principle | How Martraire says to achieve it | How this repository applies it |
| --- | --- | --- |
| 💡 **Insightful** | Deliberate design; learning embedded in the work; feedback when reality differs from what was expected | [ADRs](#5-architecture-decision-records) that make each decision deliberate; [knowledge states](#3-knowledge-states) and open questions that expose uncertainty; failing checks that show the gap |
| 👥 **Collaborative** | Conversations over documentation; keeping only the knowledge that lasts; accessible knowledge; collective ownership | Answers recorded within a day in the [decision log](#4-the-decision-log); [questions](QUESTIONS.md) with owners; issue forms for people without Git; [owners and rituals](#10-owners-review-dates-and-rituals) |
| ✅ **Reliable** | A *single source of truth*, where "each element of knowledge is declared in exactly one single place"; or a *reconciliation mechanism* that fails when two places disagree | [One home per fact](#1-one-home-per-fact); [fitness functions](#6-fitness-functions) that compare the pages with the contract and the code; [known drift](#7-known-drift) |
| ⚡ **Low effort** | Simplicity; standards over custom solutions; knowledge that rarely changes; knowledge that survives refactoring | [Generated pages](#9-generated-pages); standard formats (Markdown, MADR, OpenAPI, `AGENTS.md`); checks with nothing to install; links and IDs instead of copies |


# Where did it come from? 📘

Living Documentation is not one invention. It is where several well-established ideas meet:

| Year | Idea | Who | What it brings here |
| --- | --- | --- | --- |
| 1984 | Literate programming | Donald Knuth | Write for the human reader first |
| 1999 | DRY: one representation of each piece of knowledge | Andy Hunt and Dave Thomas, *The Pragmatic Programmer* | [One home per fact](#1-one-home-per-fact) |
| 2003 | Ubiquitous language | Eric Evans, *Domain-Driven Design* | [The living glossary](#8-living-glossary) |
| 2011 | "Living documentation": specifications that stay in sync with the software | Gojko Adzic, *Specification by Example* | The name, and the idea of checked documentation |
| 2011 | Architecture Decision Records | Michael Nygard | [ADRs](#5-architecture-decision-records) |
| 2017 | Docs like code | Anne Gentle | Git, pull requests and CI for documentation |
| 2017 | Architectural fitness functions | Neal Ford, Rebecca Parsons, Patrick Kua (2nd ed. with Pramod Sadalage) | [Fitness functions](#6-fitness-functions) |
| 2017+ | Diátaxis: tutorials, how-to guides, reference, explanation | Daniele Procida | [Who each page is for](#the-repository-structure-%EF%B8%8F) |
| 2019 | *Living Documentation: Continuous Knowledge Sharing by Design* | Cyrille Martraire | [The four principles](#the-four-principles) and the method |
| 2025 | `AGENTS.md`, an open format for instructions to AI coding agents | Created by OpenAI and others; now stewarded by the Agentic AI Foundation (Linux Foundation) | [Working with AI agents](#working-with-ai-agents-) |


# Signs that your documentation is dying 💀

<!-- Documentation smells -->
<table>
  <tr><td>
    <details open>
      <summary>Documentation smells</summary>
        <ol>
          <li><a href="#stale">Stale</a>: it describes a system that no longer exists.</li>
          <li><a href="#scattered">Scattered</a>: the same fact lives in many places, each slightly different.</li>
          <li><a href="#tribal">Tribal</a>: the truth lives in someone's head or in a chat thread.</li>
          <li><a href="#reasonless">Reasonless</a>: it says what, never why.</li>
          <li><a href="#unverifiable">Unverifiable</a>: you cannot tell a fact from a guess.</li>
          <li><a href="#orphan">Orphan</a>: nobody owns it, nobody finds it.</li>
          <li><a href="#write-only">Write-only</a>: written once, never read or updated again.</li>
        </ol>
    </details>
  </td></tr>
</table>

## Stale

It's when the wiki says the checkout creates the shipment, but the code moved that to a
background worker six months ago, and nobody updated the page.

Stale documentation is worse than none: it is **confidently wrong**. In GitHub's 2017 Open Source
Survey, 93% of respondents had run into incomplete or outdated documentation, and 60% of
contributors said they rarely or never contribute to it.

### Didactic Example 👨‍💻

A new developer reads the wiki, sees "the carrier is called during checkout", and "fixes" a bug by
adding the call back. The next carrier outage fails every payment.

> [!NOTE]
> "Dead docs are bad. They misinform, they slow down, they incite despair in engineers and
> laziness in team leads."
>
> — Google, *Documentation Best Practices*

<p align="right">(<a href="#signs-that-your-documentation-is-dying-">back to smells</a>)</p>

## Scattered

It's when the idempotency window is "30 days" in the partner's email, "24 hours" in the wiki and
"7 days" in a code comment. Which one is true? Each copy was true once.

### Didactic Example 👨‍💻

```markdown
<!-- ❌ the same fact, copied into three pages -->
wiki/Carrier.md:      Repeated requests are ignored for 24 hours.
README.md:            The carrier deduplicates requests for 7 days.
docs/checkout.md:     Idempotency lasts 30 days.

<!-- ✅ one home, linked everywhere else -->
decisions/DECISION_LOG.md:   DEC-001 | "Repeating it within 30 days returns the existing shipment" (source: email)
contract/README.md:          A repeated key within 30 days returns the existing shipment (DEC-001).
```

> [!NOTE]
> "Every piece of knowledge must have a single, unambiguous, authoritative representation within
> a system."
>
> — Andy Hunt and Dave Thomas, *The Pragmatic Programmer*

<p align="right">(<a href="#signs-that-your-documentation-is-dying-">back to smells</a>)</p>

## Tribal

It's when the answer to "does the carrier really send `on_hold`?" is "ask Pat", and Pat is on
vacation. The knowledge exists; it just is not shared. Your *bus factor* is one.

### Didactic Example 👨‍💻

The answer to a key question was given in a call, three months ago. Two people remember it
differently. Nobody wrote it down with its source, so it gets asked again, and answered
differently.

> [!NOTE]
> "Documentation is a love letter that you write to your future self."
>
> — Damian Conway

<p align="right">(<a href="#signs-that-your-documentation-is-dying-">back to smells</a>)</p>

## Reasonless

It's when the documentation says *what* the system does, but never *why*. The next person sees an
odd design, does not know the fence was built for a reason, and removes it (Chesterton's fence).

### Didactic Example 👨‍💻

"Why do we have an outbox table? Let's simplify and call the carrier directly." Nobody wrote down
that the outbox exists because a carrier outage once failed every checkout for 40 minutes. An
[ADR](decisions/adr/0004-create-shipments-from-an-outbox.md) would have said so.

<p align="right">(<a href="#signs-that-your-documentation-is-dying-">back to smells</a>)</p>

## Unverifiable

It's when "the carrier sends `on_hold`" sits in the docs, and nobody can say whether the carrier
*confirmed* it, someone *saw* it once in a test, or a developer *assumed* it.

### Didactic Example 👨‍💻

```markdown
<!-- ❌ a fact, a guess and a test result look identical -->
The carrier sends `on_hold` when a parcel waits at a depot.

<!-- ✅ every statement says how much it is backed -->
**Observed** once in the sandbox on 2026-03-11 (evidence). **Open**: does production send it? (Q-002)
```

<p align="right">(<a href="#signs-that-your-documentation-is-dying-">back to smells</a>)</p>

## Orphan

It's when a page sits three links deep in a wiki, was last edited two years ago by someone who
left, and nobody knows whether it is still true. Nobody owns it, so nobody fixes it.

<p align="right">(<a href="#signs-that-your-documentation-is-dying-">back to smells</a>)</p>

## Write-only

It's when a 60-page architecture document was written for the kickoff, or an audit, or a handover,
and never opened again. It was correct for one day.

> [!NOTE]
> "Let us change our traditional attitude to the construction of programs: Instead of imagining
> that our main task is to instruct a computer what to do, let us concentrate rather on explaining
> to human beings what we want a computer to do."
>
> — Donald Knuth, *Literate Programming* (1984)

<p align="right">(<a href="#signs-that-your-documentation-is-dying-">back to smells</a>)</p>


# Why it matters even more in the AI era 🤖

AI coding agents changed the economics of documentation, in both directions:

- **Agents read everything, literally, and fast.** A stale page is no longer a trap for one
  newcomer a month: it is context for every task an agent performs. Wrong context produces
  confident, plausible, wrong code, at the speed of generation.
- **Agents write documentation fast too.** Without rules, they produce pages that duplicate,
  paraphrase and slowly contradict each other. Rot now arrives faster than people can review it.
- **Agents can maintain documentation**, if the repository tells them how: where each fact lives,
  which words mean what, how sure each statement is, and which checks must pass.

| An agent working with… | Dead documentation | Living documentation |
| --- | --- | --- |
| Where to start | Guesses from file names | Reads [AGENTS.md](AGENTS.md) (and [CLAUDE.md](CLAUDE.md), the same file) |
| Vocabulary | Infers meanings, inconsistently | Uses the [glossary](GLOSSARY.md), checked by the build |
| A fact vs a guess | Cannot tell; treats both as truth | Reads the [knowledge state](CONTRIBUTING.md#knowledge-states) of each statement |
| Changing a design | Does not know why it exists | Runs `make adrs-for` and reads the governing ADRs |
| Its own mistakes | Nothing catches them | The [agent gate](#the-agent-gate) hands them back before it finishes; CI fails at the PR, with the decision it would break |

> [!TIP]
> The rule of thumb: **anything you would tell a new teammate on their first day belongs in the
> repository**, because your agents start every day as new teammates.


# The cure 💊

Each smell has a cure, and each cure is a building block of this repository:

| Smell | Cure | Building block |
| --- | --- | --- |
| Stale | Fitness functions fail the build when a page stops matching the contract or the code | [6. Fitness functions](#6-fitness-functions), [7. Known drift](#7-known-drift) |
| Scattered | Each fact has one home; everything else links to it | [1. One home per fact](#1-one-home-per-fact), [9. Generated pages](#9-generated-pages) |
| Tribal | Conversations become recorded decisions, with their source, within a day | [4. The decision log](#4-the-decision-log) |
| Reasonless | Architecture decisions keep their context, options and consequences | [5. Architecture Decision Records](#5-architecture-decision-records) |
| Unverifiable | Every statement carries a knowledge state and a citable ID | [2. Stable IDs](#2-stable-ids-and-traceability), [3. Knowledge states](#3-knowledge-states) |
| Orphan | Every page has an owner and a review date; every page is reachable | [10. Owners, review dates and rituals](#10-owners-review-dates-and-rituals) |
| Write-only | Small pages, updated in the same PR as the change, read every week | [10. Owners, review dates and rituals](#10-owners-review-dates-and-rituals), [11. AGENTS.md](#11-agentsmd-and-claudemd) |


# The building blocks 🧱

<!-- Building blocks -->
<table>
  <tr><td>
    <details open>
      <summary>Building blocks</summary>
        <ol>
          <li><a href="#1-one-home-per-fact">One home per fact</a></li>
          <li><a href="#2-stable-ids-and-traceability">Stable IDs and traceability</a></li>
          <li><a href="#3-knowledge-states">Knowledge states</a></li>
          <li><a href="#4-the-decision-log">The decision log</a></li>
          <li><a href="#5-architecture-decision-records">Architecture Decision Records</a></li>
          <li><a href="#6-fitness-functions">Fitness functions</a></li>
          <li><a href="#7-known-drift">Known drift</a></li>
          <li><a href="#8-living-glossary">Living glossary</a></li>
          <li><a href="#9-generated-pages">Generated pages</a></li>
          <li><a href="#10-owners-review-dates-and-rituals">Owners, review dates and rituals</a></li>
          <li><a href="#11-agentsmd-and-claudemd">AGENTS.md and CLAUDE.md</a></li>
        </ol>
    </details>
  </td></tr>
</table>

## 1. One home per fact

Every kind of knowledge has exactly one home. Other pages **link** to it; they never copy it.
A copy is a future contradiction.

| Knowledge | Home |
| --- | --- |
| What the system must do | [requirements/](requirements/README.md) |
| How an external system behaves | [contract/](contract/README.md) and [evidence/](evidence/README.md) |
| What someone answered or decided | [decisions/DECISION_LOG.md](decisions/DECISION_LOG.md) |
| Why the architecture is the way it is | [decisions/adr/](decisions/adr/README.md) |
| What nobody knows yet | [QUESTIONS.md](QUESTIONS.md) |
| What words and IDs mean | [GLOSSARY.md](GLOSSARY.md) |

### Didactic Example 👨‍💻

```markdown
<!-- ❌ the tracking-status mapping, retyped in the contract page -->
contract/README.md:   created → processing, picked_up → shipped, ...

<!-- ✅ the contract page links to the one table, which the build compares with the code -->
contract/README.md:   How each status maps to an order is a requirement: [tracking statuses](../requirements/README.md#tracking-statuses).
```

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 2. Stable IDs and traceability

Every record that others cite gets a **permanent ID**: questions `Q-002`, decisions `DEC-001`,
requirements `R-SHP-02`, drift `DRIFT-001`, fitness functions `FF-CODE-03`, ADRs `ADR-0004`.
IDs never change and are never reused, so a ticket, a commit or a chat message from last year
still points at the right thing. The [glossary](GLOSSARY.md#identifiers) defines every family,
and [FF-DOC-04](fitness/README.md#ff-doc-04) fails when a citation points at nothing.

IDs turn scattered knowledge into a **chain you can follow**, from the conversation where a
question came up to the check that keeps the answer true:

```mermaid
flowchart LR
    Q["Q-001<br/>Idempotency?"] --> D["DEC-001<br/>carrier's answer"]
    D --> R["R-SHP-02<br/>one shipment per order"]
    R --> C["parcel_client.py<br/>Idempotency-Key"]
    C --> E["Evidence<br/>sandbox, 2026-03-10"]
    D --> A["ADR-0004<br/>outbox"]
    A --> F["FF-CODE-03<br/>only the outbox calls the carrier"]
```

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 3. Knowledge states

Every statement says **how much it is backed**. Five states, never mixed up:

| State | Means | Backed by |
| --- | --- | --- |
| **Confirmed** | The person who decides said so | A `DEC-…` with its source |
| **Implemented** | The code does it | A repository and a revision or file |
| **Observed** | Someone saw it happen | A dated record in [evidence](evidence/README.md), naming the environment |
| **Proposed** | Someone suggests it; nobody decided | A PR, a ticket, a proposed ADR |
| **Open** | Nobody knows yet | A `Q-…` with an owner |

### Didactic Example 👨‍💻

```markdown
<!-- ❌ promoted without evidence: a sandbox test became a production fact -->
Repeated requests never create a second shipment.

<!-- ✅ each claim at its real strength (requirements/README.md, R-SHP-02) -->
**Confirmed** (DEC-001). **Observed** in the sandbox on 2026-03-10 (evidence).
```

> [!WARNING]
> The most expensive mistake in documentation is **promotion without evidence**: "the code merged"
> becoming "it is in production", or "it worked in the sandbox" becoming "the client confirmed".
> Agents are especially prone to it. The [AGENTS.md](AGENTS.md) of this repository forbids it.

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 4. The decision log

Answers and agreements from conversations (with the client, a partner, the product owner) are
recorded **within a day**, in the answerer's own words, with their source, as `DEC-…` entries in
[the decision log](decisions/DECISION_LOG.md). The original message is preserved in
[evidence/sources](evidence/README.md#sources).

### Didactic Example 👨‍💻

```markdown
| ID      | Topic       | Answer                                                     | Boundary                      |
| ------- | ----------- | ---------------------------------------------------------- | ----------------------------- |
| DEC-001 | Idempotency | "Repeating it within 30 days returns the existing shipment | Observed in the sandbox only. |
|         |             | with 200 instead of creating a new one." (Pat, 2026-02-10) | Answers Q-001.                |
```

> [!IMPORTANT]
> **The decision log is not where architecture decisions go.** It records *what* was decided and
> by *whom*, mostly business rules. *How* the system is built is an ADR, which **cites** the
> decision instead of copying it ([decision log or ADR](decisions/README.md#decision-log-or-adr)).

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 5. Architecture Decision Records

An ADR records **one architecturally significant decision**: its context, the options considered
(the rejected ones too), the chosen one, its consequences, the code it governs (`affects`) and
the fitness functions that enforce it. Michael Nygard's criterion: decisions that "affect the
structure, non-functional characteristics, dependencies, interfaces, or construction techniques".

Three rules make ADRs work:

1. **Numbered in decision order**, one file each, from a [template](decisions/adr/TEMPLATE.md) ([MADR](https://adr.github.io/madr/)-based).
2. **Immutable once accepted.** To change a decision, write a new ADR that **supersedes** it.
   The old one stays, as the record of why the team once chose differently.
   [ADR-0004](decisions/adr/0004-create-shipments-from-an-outbox.md) superseding
   [ADR-0003](decisions/adr/0003-create-shipments-inside-checkout.md) is the worked example.
3. **Enforced.** An accepted ADR names at least one fitness function. A decision without a guard
   is documentation that can silently become false.

> [!NOTE]
> "Architecture is about the important stuff. Whatever that is."
>
> — Ralph Johnson, quoted by Martin Fowler in *Who Needs an Architect?*

With hundreds of ADRs, nobody reads them all before changing code. Each ADR declares the code it
governs, so the right ones are found by location:

```console
$ make adrs-for WHERE=OutboxWorker
ADR-0004: Create shipments from an outbox, after the payment commits [accepted]
    decisions/adr/0004-create-shipments-from-an-outbox.md  (affects acme-shop:shipments/outbox_worker.py)
```

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 6. Fitness functions

A **fitness function** is an automated, objective check that a documented characteristic still
holds (Ford, Parsons and Kua). Here they check four things, on every pull request:

| Group | Checks that… | Examples |
| --- | --- | --- |
| `FF-DOC` | the pages agree with themselves | links resolve, every page has an owner, every cited ID exists |
| `FF-CON` | the pages agree with the external contract | every route of the API snapshot is documented |
| `FF-CODE` | the pages agree with the code, and the code keeps its decisions | the status table equals the code; only the outbox calls the carrier |
| `FF-ARCH` | the code keeps its decisions by what it does: tests in the code repository's own CI | a checkout succeeds while the carrier is down ([FF-ARCH-01](fitness/README.md#ff-arch-01)) |

When a check fails, it says **which decision it protects**:

```console
$ make drift
✗ FF-CODE-03 Only the outbox worker creates shipments
    ERROR: acme-shop checkout/payment.py:9 calls create_shipment outside the outbox worker
    Enforces ADR-0004: Create shipments from an outbox, after the payment commits. To change a decision, supersede its ADR (decisions/adr/README.md#changing-a-decision).
```

The [catalog](fitness/README.md#catalog) lists every check; [fitness/README.md](fitness/README.md)
explains their kinds and how to add one.

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 7. Known drift

Sometimes the documentation and the system disagree and nobody can fix it today, because the
answer depends on someone else. Turning the check off would make the build lie. Instead, the
disagreement is **registered**, with the question that ends it:

```json
{ "id": "DRIFT-001", "check": "FF-CODE-01", "key": "FF-CODE-01:on_hold", "question": "Q-002" }
```

The build then reports it as known instead of failing, and [STATUS.md](STATUS.md#known-drift)
lists it. When the drift disappears, the build **fails until the entry is removed**: the registry
can only shrink honestly.

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 8. Living glossary

One meaning per term, for people and agents: the domain's words, and the repository's own
nomenclature (its ID families and abbreviations). It is *living* because the build reads it:
[FF-DOC-04](fitness/README.md#ff-doc-04) resolves IDs with its Identifiers table, and
[FF-DOC-08](fitness/README.md#ff-doc-08) fails when an abbreviation appears on two pages without a
definition. See [GLOSSARY.md](GLOSSARY.md).

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 9. Generated pages

Anything that can be derived is **generated, never typed**: the [STATUS.md](STATUS.md) dashboard,
the [ADR index](decisions/adr/README.md#index), the [feature table](requirements/README.md#features),
the [fitness-function catalog](fitness/README.md#catalog). A generated block sits between markers:

```markdown
<!-- BEGIN GENERATED: adr-index (make status) -->
...written by `make status`; FF-DOC-06 fails when it is stale...
<!-- END GENERATED: adr-index -->
```

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 10. Owners, review dates and rituals

Every page starts with front matter: an **owner**, a **status**, when it was **last reviewed** and
how often it **must be**. [FF-DOC-02](fitness/README.md#ff-doc-02) requires it;
[FF-DOC-03](fitness/README.md#ff-doc-03) reports pages past their review date.

```yaml
---
owner: "@your-handle"
status: current
last_reviewed: 2026-11-28
review_every_days: 90
---
```

Then a few **rituals**, each short: update the docs in the same PR as the change; record answers
within a day; read the weekly report for 15 minutes; review known drift monthly
([all rituals](CONTRIBUTING.md#rituals)).

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>

## 11. AGENTS.md and CLAUDE.md

[AGENTS.md](AGENTS.md) is the entry point for AI agents, in the open [AGENTS.md](https://agents.md/)
format: what the repository is, the rules, where each kind of knowledge lives, and the checks to
run. [CLAUDE.md](CLAUDE.md) is a **symlink** to it, so Claude Code and every other agent read the
same instructions, and they can never drift apart:

```sh
ln -s AGENTS.md CLAUDE.md
```

<p align="right">(<a href="#the-building-blocks-">back to building blocks</a>)</p>


# The repository structure 🗂️

```text
living-documentation/
├── README.md              ← start here: what this is, the map, how it stays alive
├── AGENTS.md              ← instructions for AI agents
├── CLAUDE.md -> AGENTS.md ← the same file, for Claude Code
├── CONTRIBUTING.md        ← how knowledge enters and stays true: workflows, states, rituals
├── GLOSSARY.md            ← the living glossary: terms, ID families, abbreviations
├── QUESTIONS.md           ← the blocker board: open questions, each with an owner (Q-…)
├── STATUS.md              ← generated dashboard: features, questions, drift, page freshness
├── Makefile               ← make check · drift · status · weekly · adrs-for · test · hooks
├── requirements/          ← what the system must do (R-…) and one page per feature
├── contract/              ← optional: an external API, with its committed snapshot
├── decisions/
│   ├── DECISION_LOG.md    ← answers and agreements, as given (DEC-…)
│   └── adr/               ← architecture decisions (ADR-…), template and generated index
├── evidence/              ← dated observations, and client originals in sources/
├── fitness/               ← the checks (livingdoc/), known drift, code repositories
├── .github/               ← CI gate, weekly report, issue forms, PR template, CODEOWNERS
├── .githooks/             ← pre-commit: make check
├── .claude/               ← the agent gate: a Claude Code hook that runs what CI runs
└── example-code/          ← not part of the structure: stand-in code so the checks have code to read
```

Each page serves one kind of reader. The [Diátaxis](https://diataxis.fr/) framework names four
kinds of documentation, and every page here is one of them:

| Path | Role | Diátaxis type | Required? |
| --- | --- | --- | --- |
| [README.md](README.md) | Orientation and the map | Tutorial | Core |
| [AGENTS.md](AGENTS.md) | Rules for agents | How-to guide | Core |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Workflows and rituals | How-to guide | Core |
| [GLOSSARY.md](GLOSSARY.md) | Terms, IDs, abbreviations | Reference | Core |
| [QUESTIONS.md](QUESTIONS.md) | What nobody knows yet | Reference | Core |
| [STATUS.md](STATUS.md) | The generated dashboard | Reference | Core |
| [requirements/](requirements/README.md) | Rules and features | Reference | Core |
| [decisions/](decisions/README.md) | Decision log and ADRs | Explanation | Core |
| [evidence/](evidence/README.md) | Observations and originals | Reference | Core |
| [fitness/](fitness/README.md) | The checks that keep it true | Reference | Core |
| [contract/](contract/README.md) | An external API and its snapshot | Reference | Optional: when you integrate with an external system |

Add modules only when you need them: `mappings/` for data translations between systems,
`runbooks/` for operational procedures, `diagrams/` for diagrams as code (C4, Mermaid). Each new
module gets a README, an owner, and a row in the "where knowledge lives" table of
[AGENTS.md](AGENTS.md#where-knowledge-lives).

> [!TIP]
> **Its own repository, or a `docs/` folder?** Keep it next to the code (`docs/`) when one
> repository holds the whole system: the PR that changes the code changes the docs. Give it its
> own repository when the knowledge spans several code repositories, clients or teams, as an
> integration usually does; the `FF-CODE` checks then read the code repositories as sibling checkouts.


# The example project 🛒

**Acme Shop** (fictional) sells online. When an order is paid, it books a shipment with a carrier
through the carrier's **Parcel API**, then follows the parcel's tracking status until delivery.
Small, but it has everything a real project has: an external contract, a client who answers
questions, architecture decisions, a decision that was replaced, and one disagreement nobody can
fix yet. Its code is a tiny stand-in, [example-code/acme-shop](example-code/acme-shop/README.md),
so the code checks have something real to read.

### Follow one fact

1. The team asked whether creating the same shipment twice is safe: [Q-001](QUESTIONS.md#closed).
2. Pat, at the carrier, answered by email, [preserved verbatim](evidence/sources/2026-02-10-carrier-email.md).
3. The answer became [DEC-001](decisions/DECISION_LOG.md#dec-001), in Pat's words.
4. The rule [R-SHP-02](requirements/README.md#r-shp-02) cites it: one shipment per order.
5. The code sends the order ID as `Idempotency-Key` ([parcel_client.py](example-code/acme-shop/shipments/parcel_client.py)).
6. A sandbox run [observed it](evidence/VALIDATION.md#idempotency-in-the-sandbox-2026-03-10).
7. [ADR-0004](decisions/adr/0004-create-shipments-from-an-outbox.md) relies on it to retry safely,
   and FF-CODE-03 enforces that ADR.

### Follow one disagreement

1. The sandbox once returned a status, `on_hold`, that the contract does not list
   ([evidence](evidence/VALIDATION.md#unknown-tracking-status-in-the-sandbox-2026-03-11)).
2. A developer added it to the code. The documentation did not follow, because nobody confirmed it.
3. FF-CODE-01 sees the code and the [tracking table](requirements/README.md#tracking-statuses) disagree.
4. The disagreement is registered as DRIFT-001, tied to the open question [Q-002](QUESTIONS.md#q-002).
5. [STATUS.md](STATUS.md#known-drift) shows it until the carrier answers.


# How to create one, step by step 🛠️

You do not need everything on day one. Grow it in four levels; each one is useful alone.

### 🌱 Level 1: Start (day one)

*Anyone can do this, including a junior developer on their first week.*

- [ ] A `README.md` with a **"start here"** table: "I want to… → read…".
- [ ] A `GLOSSARY.md` with the twenty words newcomers ask about.
- [ ] A `QUESTIONS.md` with what blocks the team today, each with an owner.
- [ ] `CONTRIBUTING.md`: how to propose a change (a PR) and who approves it.
- [ ] `AGENTS.md`, with `CLAUDE.md` as a symlink to it.
- [ ] Front matter on every page: owner, status, last reviewed, review period.

**Done when** a newcomer, or an agent, finds where things are without asking.

### 🌿 Level 2: Make it trustworthy (first two weeks)

- [ ] Stable IDs for questions, decisions and requirements, defined in the glossary.
- [ ] A decision log, and the habit of recording answers within a day, with their source.
- [ ] Knowledge states on every important statement.
- [ ] An `evidence/` folder: dated runs and preserved originals.
- [ ] The first fitness functions in CI: links, front matter, IDs resolve (`make check`).
- [ ] A generated `STATUS.md`.

**Done when** every important statement can be traced to who said it or what showed it.

### 🌳 Level 3: Reconcile with reality (first month)

- [ ] A committed snapshot of every external contract, compared with the pages (`FF-CON`).
- [ ] Checks that compare the pages with the code (`FF-CODE`), in CI (`make drift`).
- [ ] A known-drift registry, so accepted disagreements stay visible.
- [ ] The weekly report, read by the page owners.

**Done when** a change that makes a page false fails a build, instead of waiting for a reader.

### 🏛️ Level 4: Govern the architecture (ongoing)

*For senior developers and tech leads.*

- [ ] ADRs for the architecturally significant decisions, recovered from history first.
- [ ] Each ADR declares the code it governs (`affects`) and its guards (Enforcement).
- [ ] Architecture fitness functions in the code repositories' own CI (`FF-ARCH`, such as [FF-ARCH-01](fitness/README.md#ff-arch-01)).
- [ ] `make adrs-for` before any design change; supersede, never edit, an accepted ADR.

**Done when** breaking an architecture decision fails the build and names the decision.


# How to maintain it 🔁

Maintenance is not a project; it is a few habits attached to things that already happen:

| When this happens | Do this | The build checks |
| --- | --- | --- |
| Someone answers a question | Record a `DEC-…` within a day; close the `Q-…` | IDs resolve (FF-DOC-04) |
| A rule changes | Update its one home, and the pages that link to it, in one PR | Links and anchors (FF-DOC-01) |
| The code changes a documented behavior | A docs PR next to the code PR, linked both ways | Docs vs code (`FF-CODE`) |
| The external contract changes | Commit the new snapshot; read the diff; update the contract page | Snapshot and routes (`FF-CON`) |
| A design decision changes | A new ADR that supersedes the old one | Supersession links (FF-DOC-09) |
| A disagreement cannot be fixed today | Register drift with its question | Stale drift fails the build |
| A page's review date passes | Re-check it against its sources; update `last_reviewed` | Review dates (FF-DOC-03) |

When a fitness function fails, follow one rule:

```mermaid
flowchart TD
    F([A fitness function fails]) --> W{Which side is wrong?}
    W -->|the page| P[Fix the page]
    W -->|the code| C[Fix the code, or report it]
    W -->|nobody can tell yet| Q[Open a Q-… and register known drift]
    P --> G([Build passes])
    C --> G
    Q --> G
    F -.->|never| X[Weaken the check]
```

> [!TIP]
> **The Boy Scout Rule** works for documentation too: leave every page you touch a little truer
> than you found it. See it applied to code in [Clean Code](https://github.com/victorcorcos/clean-code#boy-scout-rule).


# Working with AI agents 🤖

Agents are excellent at the tedious half of documentation: drafting, cross-checking, finding
drift, keeping links and indexes consistent. People are needed for the other half: deciding, and
knowing what was actually said.

| Agents do | People do |
| --- | --- |
| Draft a `DEC-…` from a pasted message, for the recorder to check | Receive answers, and record them as their recorder |
| Audit a page against the code or the contract | Decide which side is wrong |
| Update every page a change affects, in one PR | Review and merge every PR |
| Propose an ADR, with options and consequences | Accept or reject it |
| Run the fitness functions and fix what fails | Decide what becomes a new fitness function |

### What goes in AGENTS.md

Keep it short and point to the details; agents read it at the start of every task:

1. What the repository is, in two sentences, and who owns the knowledge.
2. The sources of truth, in order.
3. The rules: knowledge states, one home per fact, IDs, generated blocks, ADR immutability,
   never weaken a check, no secrets.
4. A "where knowledge lives" table.
5. The commands that verify a change.

This repository's [AGENTS.md](AGENTS.md) is a complete example.

### CLAUDE.md as a symlink

Claude Code reads `CLAUDE.md`; many other agents read `AGENTS.md`. A symlink gives them one
source. On Windows, Git needs `core.symlinks=true` (and Developer Mode) to create symlinks; where
that is not possible, a `CLAUDE.md` whose only line is `@AGENTS.md` imports the same file.

### The agent gate

CI catches an agent's mistake at the PR. The agent gate catches it one step earlier, before the
agent says it is done. A Claude Code [Stop hook](https://code.claude.com/docs/en/hooks)
([.claude/settings.json](.claude/settings.json)) runs
[living_docs_gate.py](.claude/hooks/living_docs_gate.py) every time the agent finishes a turn
that left changes behind. The gate runs what CI runs, in the checkout the agent works in:

1. **Everything passes**: the agent stops.
2. **A step fails**: the gate blocks the stop and hands the agent only the failing lines, such as
   `✗ FF-CODE-03 … Enforces ADR-0004`. The agent fixes the page or the code, and finishes again.
3. **It still fails**: the gate lets the agent stop and tells the person. Some failures need
   someone else's answer, and an agent must never weaken a check or invent a decision to get
   past one.

The steps are written once, in the gate's `CHECKS`, and a test fails when they differ from the CI
workflows. Other coding agents have their own hook systems; until you wire one, CI stays their gate.

### Prompts that work

- *"Record this email from the carrier as a DEC entry. Quote it, preserve it in evidence/sources,
  update every page it changes, and close the question it answers."*
- *"Audit requirements/README.md against example-code/acme-shop. List every statement whose
  knowledge state is wrong, with the evidence."*
- *"I want to change how shipments are created. Which ADRs govern `checkout/payment.py`? Draft a
  superseding ADR if needed."*
- *"Run make check and make drift, and fix the failures by fixing the pages, never the checks."*


# Anti-patterns ⚠️

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| The wiki graveyard | Pages outside Git are not reviewed with the change that makes them false | Docs as code, next to the change |
| Copying a fact "for convenience" | Each copy drifts on its own | Link to its one home |
| Weakening a check to make CI pass | The build starts lying, and nobody notices | Fix the page or the code, or register drift |
| Editing an accepted ADR | History disappears; reasons are rewritten after the fact | Supersede it with a new ADR |
| A business rule written as an ADR | Rules and design choices get tangled | Rules in `requirements/` and the decision log; ADRs cite them |
| Hand-editing a generated page | It disagrees with its source at the next run | Change the source, run `make status` |
| "The agent will remember" | Agents start every task with no memory of the last one | Write it in the repository |
| Documenting everything | Nobody maintains what nobody reads | Minimum viable documentation: small, fresh, accurate |


# Try it: break it on purpose 🧪

Requirements: Python 3.10+ and `make`. Nothing to install.

```sh
git clone https://github.com/victorcorcos/living-documentation.git
cd living-documentation
make check     # the pages and the contract
make drift     # the pages and the ADRs against the code
make test      # the checks' own tests
```

Then break one thing at a time, run the command, read the failure, and undo it (`git checkout .`):

| # | Break this | Run | What fails | The lesson |
| --- | --- | --- | --- | --- |
| 1 | Rename the heading "Tracking statuses" in `requirements/README.md` | `make check` | FF-DOC-01: links to `#tracking-statuses` break | Anchors are an interface |
| 2 | Change a `DEC-001` citation in `requirements/README.md` to a number nobody took | `make check` | FF-DOC-04: cites an ID that is not defined | Citations cannot dangle |
| 3 | Add a `"lost": "cancelled"` line to `shipments/status_map.json` | `make drift` | FF-CODE-01: the code maps a status the docs do not list | Docs and code are compared |
| 4 | Call `parcel_client.create_shipment(...)` in `checkout/payment.py` | `make drift` | FF-CODE-03, naming ADR-0004 | The build protects decisions |
| 5 | Delete the `on_hold` line from `status_map.json` | `make drift` | DRIFT-001 is no longer observed | The drift registry must shrink |
| 6 | Add `"TBD"` to two pages | `make check` | FF-DOC-08: an abbreviation without a definition | The glossary stays complete |
| 7 | Change a `summary` in a feature page's front matter | `make check` | FF-DOC-06: `STATUS.md` is out of date | Generated pages are never stale |
| 8 | In `checkout/payment.py`, import `parcel_client` and call the carrier through an alias inside the payment: `ship = parcel_client.create_shipment`, then `ship(...)` | `make drift`, then `cd example-code/acme-shop && python3 -m unittest` | Nothing in `make drift`: FF-CODE-03 reads call sites. FF-ARCH-01 fails in acme-shop's own tests | Check behavior, not only names |


# Use it in your project 🚀

### Start from the template

This repository is a **GitHub template**: you can get your own copy with one click.

1. At the top of [this repository's page](https://github.com/victorcorcos/living-documentation),
   click the green **Use this template** button, then **Create a new repository**.
2. Choose who owns it and give it a name, for example `acme-docs`, then click **Create repository**.
3. GitHub creates a brand-new repository with all of these files. It starts with a clean history
   and no link back to this one: it is yours.
4. Clone it and run `make check`. It passes from the first minute, because the example comes along.

> [!TIP]
> **Template or fork?** Use the template to start your own documentation. Fork this repository
> only to propose an improvement to the tutorial itself.

Prefer to keep the documentation inside your code repository? Copy these files into a `docs/`
folder instead ([its own repository, or a `docs/` folder?](#the-repository-structure-%EF%B8%8F)).

### Make it yours

1. **Rewrite README.md** as your project's front door: what the system is, a "start here" table
   ("I want to… → read…") and how the documentation stays alive. Link back here for the tutorial.
2. **Replace the example**: delete `example-code/` with its stand-in CI
   ([acme-shop.yml](.github/workflows/acme-shop.yml) and its step in the agent gate's `CHECKS`), the
   Acme pages' content and the example checks you do not need (`FF-CON` and `FF-CODE` are examples
   to adapt to your own contract and code).
3. **Point at your code**: list your repositories in [fitness/repos.json](fitness/repos.json),
   and `THIS_REPO` in [common.py](fitness/livingdoc/common.py).
4. **Define your IDs**: edit the [Identifiers](GLOSSARY.md#identifiers) table with your requirement
   areas and your ticket prefix, and `TICKET_URL` in [status.py](fitness/livingdoc/status.py).
5. **Name the owners**: set `owner` in every page's front matter and in [CODEOWNERS](.github/CODEOWNERS).
6. **Adapt AGENTS.md** to your sources of truth.
7. **Turn on the gate**: keep [the CI workflow](.github/workflows/living-docs.yml), run `make hooks`,
   and protect `main` so `make check` must pass. Keep
   [.claude/settings.json](.claude/settings.json), so Claude Code runs the
   [agent gate](#the-agent-gate) too.
8. **Choose your license**: the copied [LICENSE](LICENSE) is this tutorial's (MIT). Keep it, or
   replace it with your organization's.
9. **Start recording**: today's open questions, the last month's decisions, and ADR-0001.


# FAQ ❓

**Isn't this a lot of process?** Level 1 is six files and an afternoon. Each next level pays for
itself the first time it catches a wrong page before a person, or an agent, acts on it.

**Why not a wiki?** Because a wiki is reviewed separately from the change that makes it false. In
Git, the same PR changes the code and the documentation, and the same CI checks both.

**Does this replace tests?** No. Tests check that the code does what the code intends; fitness
functions check that the documentation, the contract and the code agree, and that the code keeps
its architecture decisions.

**Who writes the documentation?** Everyone who learns something: developers in their PRs, the
person who received an answer, agents as drafters. Page owners review.

**Can agents just generate all of it from the code?** They can generate the reference that the code
holds. They cannot generate a client's answer, a rejected option or an open question; that is the
knowledge most worth keeping.


# Conclusion 👨‍⚖️

Documentation dies the same way everywhere: silently, one unrecorded answer and one uncaught
contradiction at a time. Living Documentation does not ask people to be more careful; it makes
the truth cheap to record and the drift loud to the build. In an era where AI agents read your
repository before every change, that is no longer a nice-to-have: it is the context your software
is built from.

> [!TIP]
> Start with Level 1 today. Add one fitness function every time the same documentation mistake
> happens twice.


# References 📚

1. Cyrille Martraire, [*Living Documentation: Continuous Knowledge Sharing by Design*](https://www.oreilly.com/library/view/living-documentation-continuous/9780134689418/) (Addison-Wesley, 2019), and its [public manuscript](https://github.com/cyriux/livingdocumentation-thebook).
2. Gojko Adzic, [*Specification by Example*](https://www.manning.com/books/specification-by-example) (Manning, 2011).
3. Michael Nygard, [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (2011).
4. [adr.github.io](https://adr.github.io/) and [MADR](https://adr.github.io/madr/).
5. Neal Ford, Rebecca Parsons, Patrick Kua and Pramod Sadalage, [*Building Evolutionary Architectures*](https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/), 2nd ed. (O'Reilly, 2022).
6. Eric Evans, *Domain-Driven Design* (Addison-Wesley, 2003).
7. Andy Hunt and Dave Thomas, *The Pragmatic Programmer* (Addison-Wesley, 1999).
8. Anne Gentle, *Docs Like Code* (2017).
9. Daniele Procida, [Diátaxis](https://diataxis.fr/).
10. Google, [Documentation Best Practices](https://google.github.io/styleguide/docguide/best_practices.html).
11. GitHub, [Open Source Survey 2017](https://opensourcesurvey.org/2017/).
12. [AGENTS.md](https://agents.md/), and the [Agentic AI Foundation](https://openai.com/index/agentic-ai-foundation/).
13. Martin Fowler, [Who Needs an Architect?](https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf) (IEEE Software, 2003).
14. Chris Richardson, [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html).
15. Donald Knuth, *Literate Programming* (The Computer Journal, 1984).


# License 📄

[MIT](LICENSE): use it, copy it and adapt it for any project, keeping the copyright notice.


# Contact 📞

* [Victor Cordeiro Costa](https://www.linkedin.com/in/victorcorcos/)
