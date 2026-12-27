# Requirements

Mentor approval: pending.

## User stories
| ID | As support staff, I want to... | So that... | Planned |
|---|---|---|---|
| US1 | ask a policy question and see the source section | I can trust and check the answer | Part 1 |
| US2 | be told when the policies do not cover a question | I do not pass on a made-up rule | Part 1 |
| US3 | look up an order by ID | I can report its status | Part 2 |
| US4 | get a drafted ticket and approve or reject it | nothing is submitted without me | Part 3 |

## Functional requirements
- FR1: Retrieve policy sections relevant to a question.
- FR2: Answer only from retrieved sections and cite file and heading.
- FR3: Refuse when retrieval score is too low or the sections do not answer the question.
- FR4: Order lookup is read-only.
- FR5: A ticket needs explicit human approval before submission.

## Non-functional requirements
- Free tools only, runs on CPU.
- API key is read from .env and never committed.
- Synthetic data only.

## Privacy
Policy Q&A sends the question and the retrieved policy sections to the Gemini API. Free-tier inputs may be used by Google to improve its products, so never type real customer details.

## Trade-offs
| Choice | Why | Cost |
|---|---|---|
| TF-IDF instead of embeddings | Free, fast, easy to explain, enough for 4 small files | Misses synonyms and Roman Urdu |
| Staff-facing instead of customer-facing | A person checks every answer | Customers get no self-service |
| Policy Q&A before order lookup | Builds on my earlier RAG work | Lookup waits until Part 2 |
