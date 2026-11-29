---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 90
---
# Architecture Decision Records

> [!TIP]
> **📚 About this folder.** One file per architecturally significant decision, numbered
> `NNNN-kebab-title.md` (`0004-create-shipments-from-an-outbox.md` is `ADR-0004`). Start from
> the [template](TEMPLATE.md), which follows [MADR](https://adr.github.io/madr/) with five
> additions: the records the decision builds on, its architectural significance, the code it
> governs (`affects`), the fitness functions that enforce it, and explicit supersession links.

Only architecturally significant design choices belong here
([what belongs in an ADR](../README.md#what-belongs-in-an-adr)). Answers and agreements go to
the [decision log](../DECISION_LOG.md) instead, and an ADR cites them.

## Rules

- **Numbered in decision order.** A higher number never has an earlier `date` (FF-DOC-09). A
  new ADR takes the next free number and the date it is decided. Published numbers never move.
- **Significant, and saying why.** Each ADR states its **Architectural significance** (FF-DOC-09).
- **Immutable once accepted.** The decision never changes in place. Change it with a new ADR
  that supersedes it ([changing a decision](#changing-a-decision)). Only the Enforcement table
  and `affects` are updated in place, as guards are implemented or code moves, because they
  record how and where the decision is checked, not what was decided.
- **Declare the code it governs.** `affects` lists `repository:path` entries; this repository
  is `living-documentation:`. FF-DOC-09 requires them; FF-CODE-02 fails when a path is gone.
- **Statuses:** `proposed` (under discussion), `accepted` (in force), `rejected` (considered
  and turned down), `deprecated` (dropped without a replacement), `superseded` (replaced by a
  newer ADR). Checked by [FF-DOC-02](../../fitness/README.md#ff-doc-02).
- **Cite, don't copy.** Link the `DEC-…`, `R-…` and `Q-…` the decision rests on; FF-DOC-04
  verifies every cited ID exists.
- **Enforce.** An accepted ADR names at least one fitness function, implemented or proposed
  (`FF-ARCH-…`). A decision without a guard is documentation that can silently become false.
- Review it in a PR like any other change; its decision-makers approve it.

## Index

The generated index of every ADR: what the literature calls the architectural decision log.

<!-- BEGIN GENERATED: adr-index (make status) -->
| ADR | Status | Date | Enforced by |
| --- | --- | --- | --- |
| [ADR-0001: Record architecture decisions as ADRs next to the rules they explain](0001-record-architecture-decisions.md) | `accepted` | 2026-01-12 | **FF-DOC-02**, **FF-DOC-04**, **FF-DOC-06**, **FF-DOC-09** |
| [ADR-0002: Keep the documentation true with fitness functions, a known-drift registry and generated pages](0002-keep-documentation-true-with-fitness-functions.md) | `accepted` | 2026-01-12 | **FF-CODE-04**, **FF-CON-01**, **FF-DOC-01**, **FF-DOC-05**, **FF-DOC-06**, **FF-DOC-08** |
| [ADR-0003: Create the carrier shipment inside the checkout request](0003-create-shipments-inside-checkout.md) | `superseded` | 2026-01-20 | — |
| [ADR-0004: Create shipments from an outbox, after the payment commits](0004-create-shipments-from-an-outbox.md) | `accepted` | 2026-03-05 | **FF-ARCH-01**, **FF-CODE-03** |
| [ADR-0005: Receive tracking statuses by webhook instead of polling](0005-receive-tracking-by-webhook.md) | `proposed` | 2026-11-20 | FF-ARCH-02 |
<!-- END GENERATED: adr-index -->

## Finding the decisions that govern code

Nobody should read every ADR to learn whether a change breaks one. Three things point to them:

1. **The build.** A failing fitness function prints the ADRs it enforces, and the
   [enforcement map](../../fitness/README.md#fitness-functions-and-adrs) lists them for every check.
2. **A lookup.** `make adrs-for WHERE=<repository:path | path | ClassName>` prints the current
   ADRs whose `affects` covers it: `make adrs-for WHERE=OutboxWorker` finds
   `acme-shop:shipments/outbox_worker.py`.
3. **The index below**, generated from `affects`. Superseded ADRs are left out: they are
   history, and their successors carry the current decision.

<!-- BEGIN GENERATED: adr-by-code (make status) -->
| Code (`repository:path`) | Governed by |
| --- | --- |
| `acme-shop:checkout/payment.py` | [ADR-0004](0004-create-shipments-from-an-outbox.md) |
| `acme-shop:shipments/outbox_worker.py` | [ADR-0004](0004-create-shipments-from-an-outbox.md) |
| `acme-shop:shipments/parcel_client.py` | [ADR-0004](0004-create-shipments-from-an-outbox.md) |
| `acme-shop:shipments/tracking_poller.py` | [ADR-0005](0005-receive-tracking-by-webhook.md) |
| `living-documentation:.claude/hooks` | [ADR-0002](0002-keep-documentation-true-with-fitness-functions.md) |
| `living-documentation:.github/workflows` | [ADR-0002](0002-keep-documentation-true-with-fitness-functions.md) |
| `living-documentation:Makefile` | [ADR-0002](0002-keep-documentation-true-with-fitness-functions.md) |
| `living-documentation:decisions/adr` | [ADR-0001](0001-record-architecture-decisions.md) |
| `living-documentation:fitness` | [ADR-0002](0002-keep-documentation-true-with-fitness-functions.md) |
<!-- END GENERATED: adr-by-code -->

## Writing an ADR

Copy the [template](TEMPLATE.md) to `NNNN-kebab-title.md` with the next free number, fill every
part, delete the guidance comments, then run `make status` and `make check`.

**Front matter**

| Field | Required | Meaning | Checked by |
| --- | --- | --- | --- |
| `status` | Yes | One of the [statuses](#rules) | FF-DOC-02 |
| `date` | Yes | The day it was decided, `YYYY-MM-DD`; never earlier than the previous ADR's | FF-DOC-02, FF-DOC-09 |
| `decision-makers` | Yes | Who decided | FF-DOC-02 |
| `consulted`, `informed` | No | Who was asked, and who was told | — |
| `affects` | When `proposed` or `accepted` | `repository:path` of the code it governs, with a repository of [repos.json](../../fitness/repos.json) | FF-DOC-09, FF-CODE-02 |

**Body**

| Part | Rule | Checked by |
| --- | --- | --- |
| Title | `# ADR-NNNN: …`, the number of the file | FF-DOC-09 |
| Context | The forces in tension, and the question being decided | Review |
| **Builds on** | The `DEC-…`, `R-…` and `Q-…` that drive the decision | FF-DOC-04 |
| **Architectural significance** | Which structure, quality attributes, dependencies, interfaces or construction techniques it affects | FF-DOC-09 |
| Considered options | Every real alternative, the rejected ones too | Review |
| Enforcement | The fitness functions that guard it | FF-DOC-09, the enforcement map |
| `Supersedes:` / `Superseded by:` | `ADR-NNNN` on both ADRs when one replaces another | FF-DOC-09 |

## Changing a decision

An accepted ADR is never rewritten to say something else, and never deleted: it stays as the
record of why the team once chose differently. To move to another option, even one the ADR
rejected, record a new decision that supersedes it (Nygard; MADR). ADR-0004 superseding
ADR-0003 is the worked example.

```mermaid
flowchart LR
    O["ADR-0003<br/>accepted"] -->|a new force appears| N["ADR-0004<br/>proposed"]
    N -->|reviewed in a PR| A["ADR-0004<br/>accepted"]
    A -->|same PR| S["ADR-0003<br/>superseded"]
```

1. **Write a new ADR** with the next number and today's date, status `proposed`. Its context
   says what changed since the old decision and cites the old ADR; its options include both.
2. **Review it in a PR** with the decision-makers of the old ADR. Accepting it sets `accepted`.
3. **Link both ways.** The new ADR says `Supersedes: ADR-NNNN`. The old one gets
   `status: superseded` and `Superseded by: ADR-NNNN`; nothing else in it changes. FF-DOC-09
   checks both links.
4. **Move the guards in the same PR.** A fitness function that enforced the old decision now
   fails the new design. Change or retire it, and name the new guards in the new ADR.
5. **Update what cites the decision** (requirements, architecture fitness functions,
   `affects`), then run `make status`.

A decision dropped without a replacement becomes `deprecated`, with the reason in its context.
