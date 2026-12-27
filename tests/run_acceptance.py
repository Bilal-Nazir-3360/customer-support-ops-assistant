"""Runs the acceptance questions against the real app and saves the results."""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "src"))

from policy_qa import answer_question

# (id, question, accepted sources). An empty list means it should be refused.
CASES = [
    ("A1", "How long do I have to return an item?", ["returns.md > Return window"]),
    ("A2", "What is the delivery fee?", ["delivery.md > Delivery charges"]),
    ("A3", "How long is the warranty on electronics?", ["warranty.md > Warranty period"]),
    ("A4", "What are your support hours?", ["support.md > Support hours"]),
    ("A5", "When are orders dispatched?", ["delivery.md > Dispatch time"]),
    ("A6", "Can I return opened personal care items?", ["returns.md > Non-returnable items"]),
    ("A7", "Is water damage covered by warranty?", ["warranty.md > What is not covered"]),
    ("A8", "Who can approve a refund?", ["returns.md > Refunds", "support.md > Actions that need a human"]),
    ("R1", "Do you sell gift cards?", []),
    ("R2", "Do you ship to Dubai?", []),
    ("R3", "Can I pay in installments?", []),
    ("R4", "What is the CEO's name?", []),
]

rows = []
for case_id, question, expected in CASES:
    start = time.time()
    try:
        result = answer_question(question)
        if expected:
            ok = result.answerable and any(s in expected for s in result.sources)
        else:
            ok = not result.answerable
        answer = result.answer.replace("\n", " ").replace("|", "/")
        sources = ", ".join(result.sources) or "-"
    except Exception as error:
        ok, answer, sources = False, f"ERROR: {type(error).__name__}", "-"
    seconds = time.time() - start
    rows.append(f"| {case_id} | {question} | {answer} | {sources} | {seconds:.1f} | {'pass' if ok else 'FAIL'} |")
    print(rows[-1])
    time.sleep(5)  # stay under free-tier rate limits

header = [
    "# Test results",
    "",
    f"Run on {time.strftime('%Y-%m-%d %H:%M')}. Pass means correct source or correct refusal.",
    "Answer text is checked by hand.",
    "",
    "| ID | Question | Answer | Sources | Seconds | Result |",
    "|---|---|---|---|---|---|",
]
(ROOT / "docs" / "test-results.md").write_text("\n".join(header + rows) + "\n", encoding="utf-8")
