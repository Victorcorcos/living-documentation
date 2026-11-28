---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 60
---
# Decision log

> [!TIP]
> **📚 About this page.** *What* was decided, by *whom*: answers, commitments and agreements,
> recorded as they were given, each with its source. Mostly business rules. It is written by
> hand by the person who received the answer, never generated, and it is **not** where
> architecture decisions go: those are [ADRs](adr/README.md), which cite these entries
> ([decision log or ADR](README.md#decision-log-or-adr)).

Every entry has a permanent ID (`DEC-…`) so requirements, ADRs, tickets and fitness functions
can cite it. An entry is never edited into a different decision: record a new one that says
which entry it supersedes. The client's own words go in quotes; the original message is
preserved in [evidence/sources](../evidence/README.md#sources).

## Carrier answers, 2026-02-10

**Source:** email from Pat Morgan (carrier support) to the shipping team,
[preserved verbatim](../evidence/sources/2026-02-10-carrier-email.md). Recorded by @Victorcorcos.

| ID | Topic | Answer | Boundary |
| --- | --- | --- | --- |
| <a id="dec-001"></a>DEC-001 | Idempotency | "Send a unique value per shipment in `Idempotency-Key`. Repeating it within 30 days returns the existing shipment with 200 instead of creating a new one." Acme sends the order ID. | Stated for sandbox and production; **observed** in the sandbox only ([evidence](../evidence/VALIDATION.md#idempotency-in-the-sandbox-2026-03-10)). Answers Q-001. |
| <a id="dec-002"></a>DEC-002 | Cancellation | "A shipment can be cancelled until pickup. After pickup, cancel returns 409." | Pickup is the carrier's `picked_up` status. |

## Shipping review, 2026-02-18

**Source:** shipping review meeting with Ana Lima (product owner); notes in SHOP-101.
Recorded by @Victorcorcos.

| ID | Topic | Answer | Boundary |
| --- | --- | --- | --- |
| <a id="dec-003"></a>DEC-003 | What ships | Only paid orders ship. An order whose payment fails is never sent to the carrier. | Applies to every payment method. |
| <a id="dec-004"></a>DEC-004 | Returns | A returned parcel sets the order to `returned`. Refunds stay manual. | Until return labels exist (SHOP-142). |

## Recording a new decision

1. Record it within one working day of the conversation, with the
   [record-an-answer form](../.github/ISSUE_TEMPLATE/2-record-an-answer.yml) or directly in a PR.
2. Add the next free `DEC-…` under a section named after its source: who answered, when,
   through which channel, and who recorded it. Quote the answer; put your reading of it in
   "Boundary", marked as yours.
3. Preserve the original message in [evidence/sources](../evidence/README.md#sources).
4. Update every page the answer changes, in the same PR, and move the question it answers to
   [Closed](../QUESTIONS.md#closed).
