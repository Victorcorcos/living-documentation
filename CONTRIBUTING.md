---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 90
---
# Contributing

> [!TIP]
> **📚 About this page.** The *how-to* of the repository: how knowledge enters, how it is
> reviewed, and how it stays true. Documentation becomes collaborative when contributing is
> cheap and the path is obvious, for people and for AI agents alike.

Knowledge starts in conversations: meetings, chat, emails, reviews. This repository is where
those conversations become shared, checked knowledge: the conversation comes first, and what
it settled is written down here, once. Anyone who learns something about the system adds it
here, in a PR, with its source.

## Who contributes

| Role | Contributes | How |
| --- | --- | --- |
| Developers | Implemented behavior, evidence of runs, drift fixes | A PR here next to the code PR, linked both ways |
| Product owner, clients, partners | Answers and decisions | They need no Git: whoever received the answer records it with the [record-an-answer form](.github/ISSUE_TEMPLATE/2-record-an-answer.yml), naming them as responder |
| AI agents | Drafts, audits, drift reports | They follow [AGENTS.md](AGENTS.md); a person reviews and merges every PR |
| Page owners (front matter `owner`, [CODEOWNERS](.github/CODEOWNERS)) | Review, re-verification, weekly triage | Approve PRs on their pages; run the [rituals](#rituals) |

## Knowledge states

Every statement says how much it is backed. Keep the five states distinct: a passing test is not
a deployment, and a repeated statement is not an agreement.

| State | Means | Backed by |
| --- | --- | --- |
| **Confirmed** | The person who decides said so | A `DEC-…` with its source |
| **Implemented** | The code does it | A repository and a revision or file |
| **Observed** | Someone saw it happen | A dated record in [evidence](evidence/README.md), naming the environment |
| **Proposed** | Someone suggests it; nobody decided | A PR, a ticket, a proposed ADR |
| **Open** | Nobody knows yet | A `Q-…` with an owner |

> [!WARNING]
> Never promote a state without new evidence. "Implemented" never becomes "Observed in
> production" because the code merged, and "Observed in the sandbox" never becomes "Confirmed".

## The knowledge lifecycle

```mermaid
flowchart LR
    C([Conversation]) --> Q[Q-… question] --> D[DEC-… answer] --> R[R-… rule] --> K[Code] --> E[Evidence] --> F[FF-… check]
    R -.-> A[ADR-… if architecturally significant]
```

Each step has one home ([where knowledge lives](AGENTS.md#where-knowledge-lives)), and each
link is an ID that [FF-DOC-04](fitness/README.md#ff-doc-04) checks resolves.

## Ask a question

1. Search [QUESTIONS.md](QUESTIONS.md) and [STATUS.md](STATUS.md#open-questions-by-owner) first.
2. Open the [open-question form](.github/ISSUE_TEMPLATE/1-open-question.yml), or add a row with
   the next free `Q-…` in a PR. **An owner is required**: a question nobody owns is never answered.
3. Link the question where it blocks: the requirement, the feature, the ADR or the drift.

## Record an answer or decision

1. Capture it **within one working day**, with the
   [record-an-answer form](.github/ISSUE_TEMPLATE/2-record-an-answer.yml) or directly in a PR:
   responder, date, channel, scope, and the answer in their words.
2. Add a `DEC-…` to the [decision log](decisions/DECISION_LOG.md) and preserve the original in
   [evidence/sources](evidence/README.md#sources).
3. In the same PR, update every page the answer changes. Update the current statement; do not
   stack a correction under it.
4. Move the answered question to [QUESTIONS.md › Closed](QUESTIONS.md#closed) with the `DEC-…`.
5. If satisfying the answer needs an architecturally significant design choice, propose an ADR
   that cites the `DEC-…` ([decision log or ADR](decisions/README.md#decision-log-or-adr)).

## Change a rule, a contract or the code

- Read the page's sources first: the requirement, the contract, the decision, the evidence.
- Keep each fact in its one home, and update the pages that link to it in the same PR.
- A code change that alters a documented rule needs a PR here too. Link the two PRs.
- Run `make check` (and `make drift` when the code changed). When a fitness function fails, fix
  the page or the code. **Never weaken the check**; if the disagreement must stay,
  [register drift](#register-drift).
- To change an architecture decision, supersede its ADR; never edit an accepted one
  ([changing a decision](decisions/adr/README.md#changing-a-decision)). To find the decisions
  that govern some code, run `make adrs-for WHERE=<repository:path | ClassName>`.
- A new term, ID family or abbreviation gets a [glossary](GLOSSARY.md) row in the same PR.

## Record evidence

Add a dated section to [evidence/VALIDATION.md](evidence/VALIDATION.md): the environment, the
code revision, what was done and observed, what it does not prove, and what was cleaned up. Keep
examples sanitized: no credentials, tokens or raw private responses. Never rewrite an old run.

## Register drift

When a check finds a disagreement that cannot be fixed today:

1. Open a `Q-…` for whatever would resolve it, with an owner.
2. Add an entry to [fitness/known_drift.json](fitness/known_drift.json) with the next `DRIFT-…`,
   the check, the finding's exact `key` (as the check prints it), a summary and the question.
3. Run `make status`. The drift now shows in [STATUS.md](STATUS.md#known-drift) until it ends.

## Page metadata

Every page except the entry points starts with front matter, checked by
[FF-DOC-02](fitness/README.md#ff-doc-02):

```yaml
---
owner: "@your-handle"        # who answers for this page
status: current              # current | draft | historical (features: proposed, blocked, in-progress, released, not-planned)
last_reviewed: 2026-11-28    # the last day someone re-checked it against its sources
review_every_days: 90        # how often it must be re-checked
---
```

Change `last_reviewed` only after actually re-checking the page against its sources. A feature
page adds `ticket` and `summary`; an ADR uses its own fields ([writing an ADR](decisions/adr/README.md#writing-an-adr)).

## Review and approval

Every change is a PR. The [PR template](.github/pull_request_template.md) asks for the knowledge
state of each new statement, the IDs it touches and the checks it ran. The page owner approves.
A statement attributed to someone outside the team needs that person named as its source.

## Rituals

Short, recurring habits keep the documentation alive. Skip them and it slowly dies.

| When | Ritual | Who |
| --- | --- | --- |
| Every PR | `make check`; update the pages the change affects | The author |
| Within a day | Record answers from conversations as `DEC-…` | Whoever received them |
| Weekly (15 min) | Read the [weekly report](.github/workflows/living-docs-weekly.yml): failures, overdue pages, open questions by owner | Page owners |
| Monthly | Review known drift, and ADRs guarded only by proposed checks | Page owners |
| After each release | Re-verify the pages the release touched; update `last_reviewed` | The release owner |

## Local setup

```sh
make check   # the pages and the contract (offline)
make drift   # the pages against the code
make test    # the fitness functions' and the agent gate's own tests
make hooks   # run `make check` before every commit
```
