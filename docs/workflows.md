# Workflows

Mentor approval: pending.

## Current workflow
ASSUMPTION (to be confirmed by mentor).

```mermaid
flowchart TD
    A["Customer sends a question"] --> B["Staff reads it"]
    B --> C{"What is it about?"}
    C -->|Policy| D["Search policy documents by hand"]
    C -->|Order| E["Search order sheet by hand"]
    C -->|Problem| F["Write a note or ticket by hand"]
    D --> G["Staff replies"]
    E --> G
    F --> G
```

## Proposed workflow
Policy Q&A is built in Part 1. Order lookup and ticket drafting are planned.

```mermaid
flowchart TD
    A["Customer sends a question"] --> B["Staff uses the assistant"]
    B --> C{"Request type"}
    C -->|Policy| D["Retrieve policy sections"]
    D --> E{"Enough evidence?"}
    E -->|Yes| F["Answer with citations"]
    E -->|No| G["Refuse, staff handles it"]
    C -->|Order| H["Read-only lookup"]
    C -->|Problem| I["Draft ticket"]
    I --> J{"Staff approves?"}
    J -->|Yes| K["Save approved ticket"]
    J -->|No| L["Discard draft"]
    F --> M["Staff checks and replies"]
    H --> M
```
