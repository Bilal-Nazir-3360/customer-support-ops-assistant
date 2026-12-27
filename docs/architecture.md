# Architecture

```mermaid
flowchart LR
    U["Support staff"] --> UI["Streamlit app"]
    UI --> R["Retriever: TF-IDF + cosine similarity"]
    P[("4 policy files")] --> R
    R --> T{"Score above threshold?"}
    T -->|No| X["Refusal"]
    T -->|Yes| G["Gemini API: answer from sections only"]
    G --> V["Pydantic check of answer and citations"]
    V --> UI
    UI -.->|planned| O["Order lookup, read-only"]
    O -.-> CSV[("orders.csv")]
    UI -.->|planned| D["Ticket draft"]
    D -.-> H{"Human approval"}
    H -.-> S[("Saved tickets")]
```

## Why this design
- **Threshold before the model:** weak matches are refused without an API call.
- **Citation check after the model:** the app only accepts sources that were actually retrieved.
- **No write access to orders:** lookup can only read.
- **Approval in code, not in the prompt:** the model cannot submit a ticket by itself.
