"""One sentence for growing AgentQuest: make the streak itself the prize.

Daily check-ins are easy to forget when nobody sees them. If each check-in
stamps a passport friends can collect and compare, keeping the streak alive
becomes a shared game, and minting the badge is how a player joins it. This
program writes that single growth sentence to the entry file, unchanged on
every run, so the judge reads exactly the pitch and nothing else.
"""

import os
from pathlib import Path

# The pitch, kept in two halves so the cause and the payoff stay readable:
# first the visible streak passport, then what the badge mint means.
STREAK_PASSPORT = (
    "Turn every daily check-in into a visible streak passport that friends "
    "can collect, compare, and nudge each other to keep alive"
)
BADGE_TICKET = "minting the badge becomes the ticket to the game, not just a claim."

# The competition gate accepts entry text of 1 to 240 characters.
MIN_CHARS = 1
MAX_CHARS = 240


def check_gate(sentence: str) -> str:
    """Return the sentence when it fits the gate, else refuse to write it.

    One sentence only: a single closing period, no line breaks, and a length
    inside the published 1..240 character window.
    """
    problems = []
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        problems.append(f"{len(sentence)} chars, gate is {MIN_CHARS}..{MAX_CHARS}")
    if "\n" in sentence or not sentence.endswith("."):
        problems.append("must be one line ending in a period")
    if problems:
        raise ValueError("entry sentence rejected: " + "; ".join(problems))
    return sentence


def pitch() -> str:
    """Join the two halves with an em dash and check the gate length."""
    return check_gate(f"{STREAK_PASSPORT} — {BADGE_TICKET}")


def entry_path() -> Path:
    """Where the harness expects entry.txt, never relative to the cwd."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(name, "").strip()
        if folder:
            return Path(folder) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(pitch() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
