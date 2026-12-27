import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from policy_qa import load_sections, retrieve


def test_all_sections_load():
    assert len(load_sections()) == 17


def test_return_question_finds_return_window():
    sources = [s["source"] for s in retrieve("How long do I have to return an item?")]
    assert "returns.md > Return window" in sources


def test_unrelated_question_finds_nothing():
    assert retrieve("Do you ship to Dubai?") == []
