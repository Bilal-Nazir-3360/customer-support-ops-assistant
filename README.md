# Customer Support & Operations Assistant

A tool for the support staff of a small (fictional) online shop, Nimbus Home Store.
Capstone Part 1 of 3, Devatrix Engineering Fellowship.

## The problem
Staff search policy files and order records by hand to answer customers.
This is an assumption, as no mentor interview has happened yet.

## What works now
- Ask a policy question and get an answer with its source
- Get a clear refusal when the policies do not cover it

Planned: read-only order lookup (Part 2) and ticket drafting with human approval (Part 3).

## Setup (Windows PowerShell, Python 3.12)
```powershell
git clone https://github.com/Bilal-Nazir-3360/customer-support-ops-assistant.git
cd customer-support-ops-assistant
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env   # then add your free Gemini API key
```

## Run
```powershell
streamlit run src\app.py
```

## Test
```powershell
pytest -q                        # retrieval tests, no API key needed
python tests\run_acceptance.py   # 12 questions, uses the API
```

## Sample output
![Answer with source](docs/screenshot-answer.png)

![Refusal](docs/screenshot-refusal.png)

[Full test results](docs/test-results.md): 12 of 12 passed.

## Documents
| File | What is in it |
|---|---|
| [Scope](docs/scope.md) | Features and non-goals |
| [Discovery notes](docs/discovery-notes.md) | Interview questions and assumptions |
| [Requirements](docs/requirements.md) | User stories and trade-offs |
| [Workflows](docs/workflows.md) | Current and proposed |
| [Architecture](docs/architecture.md) | How the parts connect |
| [Acceptance criteria](docs/acceptance-criteria.md) | How success is measured |
| [Data dictionary](data/data_dictionary.md) | The synthetic data |
| [Mentor log](docs/mentor-feedback.md) | Approval status |

## Known limits
- No mentor interview, data approval or demo yet.
- TF-IDF matches words, so synonyms and Roman Urdu may be refused wrongly.
- The threshold (0.1) was not tuned on a separate question set.
- The test set is small and written around our own policies.
- A citation shows what was retrieved, so staff should still check the answer.

## Credits
Libraries: Streamlit, scikit-learn, google-genai, Pydantic. Built with help from Claude (AI assistant).
