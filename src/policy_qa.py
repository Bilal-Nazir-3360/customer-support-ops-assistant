import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

POLICY_DIR = Path(__file__).parent.parent / "data" / "policies"
THRESHOLD = 0.1  # below this, refuse without calling the model
REFUSAL = "The policies do not cover this. Please check with a staff member."


class Answer(BaseModel):
    answerable: bool
    answer: str
    sources: list[str]


def load_sections() -> list[dict]:
    """Split each policy file into one chunk per ## heading."""
    sections = []
    for path in sorted(POLICY_DIR.glob("*.md")):
        parts = path.read_text(encoding="utf-8").split("\n## ")
        for part in parts[1:]:  # parts[0] is the file title
            heading, body = part.split("\n", 1)
            sections.append({
                "source": f"{path.name} > {heading.strip()}",
                "text": f"{path.stem} {heading}\n{body.strip()}",
            })
    return sections


def retrieve(question: str, top_k: int = 3) -> list[dict]:
    """Return the best matching sections that pass the threshold."""
    sections = load_sections()
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([s["text"] for s in sections])
    scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
    ranked = sorted(zip(scores, sections), key=lambda pair: pair[0], reverse=True)
    return [section for score, section in ranked[:top_k] if score >= THRESHOLD]


def refusal() -> Answer:
    return Answer(answerable=False, answer=REFUSAL, sources=[])


def answer_question(question: str) -> Answer:
    found = retrieve(question)
    if not found:
        return refusal()

    context = "\n\n".join(f"[{s['source']}]\n{s['text']}" for s in found)
    prompt = (
        "Answer the question using only the policy sections below. "
        "If they do not answer it, set answerable to false. "
        "In sources, copy the bracketed names you used, without brackets.\n\n"
        f"{context}\n\nQuestion: {question}"
    )
    client = genai.Client()
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        contents=prompt,
        config={"response_mime_type": "application/json", "response_schema": Answer},
    )
    result = Answer.model_validate_json(response.text)

    # Keep only citations that were really retrieved
    allowed = {s["source"] for s in found}
    result.sources = [s for s in result.sources if s in allowed]
    if not result.answerable or not result.sources:
        return refusal()
    return result
