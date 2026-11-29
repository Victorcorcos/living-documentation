---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 90
---
# Fitness functions

> [!TIP]
> **📚 About this folder.** The *reconciliation mechanism*: automated checks that the pages
> agree with themselves, with the external contract and with the code, and that the code keeps
> its architecture decisions. They turn "the documentation is wrong" from something a reader
> discovers months later into a failing build at the PR that caused it.

An **architectural fitness function** "provides an objective integrity assessment of some
architectural characteristic(s)" (Ford, Parsons and Kua, *Building Evolutionary
Architectures*). Here the characteristic is often the documentation itself: that it is true.

## Commands

The checker is [fitness/livingdoc](livingdoc/__main__.py): Python 3.10+ standard library only,
nothing to install. Its own tests run with `make test`.

| Command | Runs | When |
| --- | --- | --- |
| `make check` | The `docs` and `contract` groups, offline | Before every PR, in CI and in the pre-commit hook (`make hooks`) |
| `make drift` | The `code` group, against the code repositories of [repos.json](repos.json) | In CI, and after a code change |
| `make status` | Regenerates [STATUS.md](../STATUS.md) and every generated block | After changing front matter, questions or drift |
| `make weekly` | Everything, as a Markdown report of what needs a person | The weekly ritual ([workflow](../.github/workflows/living-docs-weekly.yml)) |
| `make adrs-for WHERE=…` | The current ADRs that govern a path or a class | Before changing code or a design |

## Catalog

Generated from the registry in the code, so it lists exactly what runs.

<!-- BEGIN GENERATED: catalog (make status) -->
| ID | Fitness function | Guards | Runs |
| --- | --- | --- | --- |
| <a id="ff-doc-01"></a>FF-DOC-01 | Links, anchors and named paths resolve | A reader or an agent who follows a link, or a path named in the text, reaches it. | every PR (`make check`) |
| <a id="ff-doc-02"></a>FF-DOC-02 | Every page declares its owner, status and review cycle | Each page has an accountable owner and a known state, so nobody guesses whether it is current. | every PR (`make check`) |
| <a id="ff-doc-03"></a>FF-DOC-03 | No page is past its review date | Knowledge nobody re-checks decays silently; overdue pages are surfaced, not hidden. | every PR (`make check`) |
| <a id="ff-doc-04"></a>FF-DOC-04 | Identifiers are unique and every citation resolves | Questions, decisions, rules, drift and fitness functions can be cited from pages, tickets and reviews without dangling. | every PR (`make check`) |
| <a id="ff-doc-05"></a>FF-DOC-05 | Every page is reachable from README.md | No orphan page holds knowledge that readers and agents never find. | every PR (`make check`) |
| <a id="ff-doc-06"></a>FF-DOC-06 | Generated pages and blocks are up to date | Dashboards and indexes derived from the pages never disagree with them. | every PR (`make check`) |
| <a id="ff-doc-07"></a>FF-DOC-07 | No credentials, tracked .env or machine-specific paths | Credentials stay out of Git, and every path works on every machine and in CI. | every PR (`make check`) |
| <a id="ff-doc-08"></a>FF-DOC-08 | The glossary defines every identifier family and abbreviation in use | A new developer or agent can read any ID or abbreviation, and FF-DOC-04 resolves exactly the identifier scheme the glossary documents. | every PR (`make check`) |
| <a id="ff-doc-09"></a>FF-DOC-09 | ADRs are significant, in decision order, enforced and linked | Each ADR states its significance and the code it governs, numbers follow decision dates, each accepted ADR names the fitness functions that guard it, and a superseded ADR names its successor. | every PR (`make check`) |
| <a id="ff-con-01"></a>FF-CON-01 | The committed snapshot is the one the contract page describes | Nobody replaces the external contract silently: a new snapshot changes the contract page in the same PR. | every PR (`make check`) |
| <a id="ff-con-02"></a>FF-CON-02 | Every route of the snapshot is documented, and only those | The contract page never promises a route the provider does not have, nor hides one it has. | every PR (`make check`) |
| <a id="ff-con-03"></a>FF-CON-03 | Every carrier tracking status is mapped, and only real ones | R-TRK-01 and R-TRK-02: each status the carrier can send has exactly one meaning for Acme. | every PR (`make check`) |
| <a id="ff-code-01"></a>FF-CODE-01 | The tracking-status table equals the code | R-TRK-01: the mapping people and agents read is the mapping the code runs. | every PR (`make drift`) |
| <a id="ff-code-02"></a>FF-CODE-02 | The code each ADR declares in `affects` exists | When governed code moves or disappears, its ADR follows, so a search by code location keeps finding the decisions that govern it. | every PR (`make drift`) |
| <a id="ff-code-03"></a>FF-CODE-03 | Only the outbox worker creates shipments | ADR-0004: a carrier outage never fails a checkout, because no code that runs inside a payment calls the carrier. | every PR (`make drift`) |
| <a id="ff-code-04"></a>FF-CODE-04 | Every implemented FF-ARCH is a test in its code repository | No page claims an architecture guard the code does not have: an FF-ARCH marked implemented is a test in its code repository that names its ID. | every PR (`make drift`) |
<!-- END GENERATED: catalog -->

## Kinds of fitness function

The taxonomy of *Building Evolutionary Architectures*, with this repository's examples:

| Kind | Meaning | Here |
| --- | --- | --- |
| Atomic / holistic | Checks one characteristic, or several together | FF-DOC-01 (links) / FF-CODE-01 (docs × code × contract) |
| Triggered / continual | Runs on an event, or keeps watching | Every check runs on each PR / FF-DOC-03 surfaces overdue reviews every week |
| Static / dynamic | A fixed rule, or one that depends on context | FF-CODE-03 (one allowed caller) / FF-DOC-03 (each page's own review period) |
| Automated / manual | A program decides, or a person does | Everything in the catalog / the PR review of an ADR |

## Known drift

Sometimes the pages and the code disagree and nobody can fix it today: the answer depends on
someone else. Hiding the failure (or weakening the check) would make the build lie. Instead,
the disagreement is registered in [known_drift.json](known_drift.json) with the exact finding
it silences and the question that ends it:

```json
{
  "id": "DRIFT-001",
  "check": "FF-CODE-01",
  "key": "FF-CODE-01:on_hold",
  "summary": "acme-shop maps carrier status `on_hold`, observed once in the sandbox but absent from the contract",
  "question": "Q-002",
  "since": "2026-03-12"
}
```

The check then reports it as `KNOWN DRIFT-001` instead of failing, and [STATUS.md](../STATUS.md#known-drift)
lists it. When the drift disappears (someone fixes the code, or the carrier confirms the status
and the page follows), the build **fails** until the entry is removed: the registry can only
shrink honestly.

## Adding a fitness function

1. Find a rule that people keep breaking, or a fact that keeps drifting: a review comment you
   write twice is a candidate.
2. Write the check as a function in the module of its group, decorated with
   `@fitness('FF-GROUP-NN', group, title, guards)`, with the next free number. `guards` says what
   breaks when it fails, in one sentence.
3. Report findings with a stable key (`report.error('FF-DOC-01', key, message)`), so known
   drift can name one. Raise `SkipCheck` when the check cannot run here (no code checkout).
4. Add a test in [tests](livingdoc/tests/test_livingdoc.py), including one that proves it fails.
5. Name it in the Enforcement table of the ADR it enforces, run `make status`, and `make check`.

When a check fails, fix the page or the code. **Never weaken the check** to make it pass; if the
disagreement must stay, register it as known drift.

## Architecture fitness functions

Guards that belong in the code repositories, as tests in their own CI: they check a decision by
what the code does, where the `FF-CODE` checks read what the code says. Each one starts
`proposed`, so an ADR can cite it and the gap can become a ticket, and becomes `implemented` when
its test exists. FF-CODE-04 then fails if that test disappears, so no page claims a guard the code
does not have; whether the test passes is the code repository's own CI's job
([acme-shop's](../.github/workflows/acme-shop.yml)).

| ID | Rule | Status | Test | What it checks |
| --- | --- | --- | --- | --- |
| <a id="ff-arch-01"></a>FF-ARCH-01 | R-SHP-03: a carrier outage never fails a checkout | implemented | `acme-shop:tests/test_architecture.py` | A payment captured while the carrier is unreachable still commits: the order is paid, the outbox holds `order_paid`, and the carrier is never called; the outbox worker keeps the event for a retry. FF-CODE-03 reads call sites; this test also catches a call hidden behind an alias |
| <a id="ff-arch-02"></a>FF-ARCH-02 | A webhook whose signature fails verification changes no order | proposed | — | A test that sends an unsigned and a wrongly signed webhook and asserts both are rejected with no status change. It waits for the receiver: ADR-0005 is proposed, and the signatures depend on Q-004 |

To implement one:

1. Write the test in the code repository, with its ID in the test's name or docstring
   (`test_ff_arch_01_…`), and run it in that repository's CI.
2. Set its row to `implemented`, name the test as `repository:path`, and update the Enforcement
   table of the ADR it guards.
3. Run `make status`, then `make drift`.

## Fitness functions and ADRs

An ADR says what the team decided; a fitness function makes it true and keeps it true. Each
ADR names its guards in an Enforcement table, and FF-DOC-09 fails when an accepted ADR names
none. The map below reads the other way, generated from those tables: which decisions each
check enforces. A failing check prints the same ADRs in its output.

<!-- BEGIN GENERATED: enforcement-map (make status) -->
| Fitness function | Kind | Enforces |
| --- | --- | --- |
| [FF-DOC-01](#ff-doc-01) | implemented | [ADR-0002](../decisions/adr/0002-keep-documentation-true-with-fitness-functions.md) |
| [FF-DOC-02](#ff-doc-02) | implemented | [ADR-0001](../decisions/adr/0001-record-architecture-decisions.md) |
| [FF-DOC-03](#ff-doc-03) | implemented | — |
| [FF-DOC-04](#ff-doc-04) | implemented | [ADR-0001](../decisions/adr/0001-record-architecture-decisions.md) |
| [FF-DOC-05](#ff-doc-05) | implemented | [ADR-0002](../decisions/adr/0002-keep-documentation-true-with-fitness-functions.md) |
| [FF-DOC-06](#ff-doc-06) | implemented | [ADR-0001](../decisions/adr/0001-record-architecture-decisions.md), [ADR-0002](../decisions/adr/0002-keep-documentation-true-with-fitness-functions.md) |
| [FF-DOC-07](#ff-doc-07) | implemented | — |
| [FF-DOC-08](#ff-doc-08) | implemented | [ADR-0002](../decisions/adr/0002-keep-documentation-true-with-fitness-functions.md) |
| [FF-DOC-09](#ff-doc-09) | implemented | [ADR-0001](../decisions/adr/0001-record-architecture-decisions.md) |
| [FF-CON-01](#ff-con-01) | implemented | [ADR-0002](../decisions/adr/0002-keep-documentation-true-with-fitness-functions.md) |
| [FF-CON-02](#ff-con-02) | implemented | — |
| [FF-CON-03](#ff-con-03) | implemented | — |
| [FF-CODE-01](#ff-code-01) | implemented | — |
| [FF-CODE-02](#ff-code-02) | implemented | — |
| [FF-CODE-03](#ff-code-03) | implemented | [ADR-0004](../decisions/adr/0004-create-shipments-from-an-outbox.md) |
| [FF-CODE-04](#ff-code-04) | implemented | [ADR-0002](../decisions/adr/0002-keep-documentation-true-with-fitness-functions.md) |
| [FF-ARCH-01](#ff-arch-01) | implemented | [ADR-0004](../decisions/adr/0004-create-shipments-from-an-outbox.md) |
| [FF-ARCH-02](#ff-arch-02) | proposed | [ADR-0005](../decisions/adr/0005-receive-tracking-by-webhook.md) |
<!-- END GENERATED: enforcement-map -->
