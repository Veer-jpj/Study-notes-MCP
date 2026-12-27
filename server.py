import json
import random
from pathlib import Path

from fastmcp import FastMCP

mcp = FastMCP("study-notes")

FOLDER = Path(__file__).parent
NOTES = FOLDER / "notes.txt"
MISTAKES = FOLDER / "mistakes.json"


def read_notes() -> dict:
    """Return notes as {topic: note}."""
    if not NOTES.exists():
        return {}
    notes = {}
    for line in NOTES.read_text(encoding="utf-8-sig").splitlines():
        if ":" in line:
            topic, note = line.split(":", 1)
            notes[topic.strip()] = note.strip()
    return notes


def read_mistakes() -> dict:
    """Return mistakes as {topic: times still to get right}."""
    if not MISTAKES.exists():
        return {}
    return json.loads(MISTAKES.read_text(encoding="utf-8"))


@mcp.tool()
def save_note(topic: str, note: str) -> str:
    """Save a study note about a topic."""
    text = NOTES.read_text(encoding="utf-8") if NOTES.exists() else ""
    start = "" if text == "" or text.endswith("\n") else "\n"
    with open(NOTES, "a", encoding="utf-8") as file:
        file.write(start + topic + ": " + note + "\n")
    return "Saved"


@mcp.tool()
def get_quiz(count: int = 5) -> dict:
    """Get notes to quiz the student on, weak topics first.

    Ask ONE question at a time and do not show the note before the student answers.
    After each answer, say if it is right or wrong, explain briefly,
    then call save_result.
    """
    notes = read_notes()
    mistakes = read_mistakes()
    topics = list(notes)
    random.shuffle(topics)
    topics.sort(key=lambda t: mistakes.get(t, 0), reverse=True)
    return {t: notes[t] for t in topics[:count]}


@mcp.tool()
def save_result(topic: str, correct: bool) -> str:
    """Record whether the student answered a topic correctly."""
    mistakes = read_mistakes()
    if not correct:
        mistakes[topic] = mistakes.get(topic, 0) + 1
    elif topic in mistakes:
        mistakes[topic] -= 1
        if mistakes[topic] <= 0:
            del mistakes[topic]
    MISTAKES.write_text(json.dumps(mistakes, indent=2), encoding="utf-8")
    with open(FOLDER / "results.txt", "a", encoding="utf-8") as file:
        file.write(topic + ": " + ("right" if correct else "wrong") + "\n")
    return "Result saved"


@mcp.tool()
def get_weak_topics() -> dict:
    """List the topics the student still gets wrong."""
    return read_mistakes()


if __name__ == "__main__":
    mcp.run()
