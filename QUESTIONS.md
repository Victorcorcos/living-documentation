---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 14
---
# Questions

> [!TIP]
> **📚 About this page.** The *blocker board*: every unresolved decision, implementation gap or
> validation need, each with an **owner**. A question nobody owns is never answered. When the
> answer arrives, it becomes a `DEC-…` in the [decision log](decisions/DECISION_LOG.md) and the
> question moves to [Closed](#closed); its ID is never reused.
> [STATUS.md](STATUS.md#open-questions-by-owner) groups the open ones by owner for meetings.

Cite a question by its ID anywhere: pages, tickets, chat, commits (`Q-002`), and link it as
`QUESTIONS.md#q-002`.

## Open

| ID | Topic | Question | Owner | Blocks |
| --- | --- | --- | --- | --- |
| <a id="q-002"></a>Q-002 | `on_hold` status | **Observed** once in the carrier sandbox ([evidence](evidence/VALIDATION.md#unknown-tracking-status-in-the-sandbox-2026-03-11)) but absent from the [contract](contract/README.md). Does the carrier send it in production, and what does it mean for the order? | Carrier support / Shipping team | DRIFT-001, R-TRK-02 |
| <a id="q-003"></a>Q-003 | Return labels after delivery | Can a return label be created for a delivered shipment, and for how many days? | Carrier support | [Return labels](requirements/RETURN_LABELS.md) |
| <a id="q-004"></a>Q-004 | Webhook signatures | How does the carrier sign tracking webhooks, and how are the keys rotated? | Carrier support | ADR-0005 |

## Closed

When a question is answered, move its row here with the decision it became, and keep its ID.

| ID | Topic | Question | Answered by |
| --- | --- | --- | --- |
| <a id="q-001"></a>Q-001 | Idempotency | Does creating the same shipment twice return the existing one? | DEC-001 |
