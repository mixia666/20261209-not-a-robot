#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins (make.fun).

Writes one single-sentence proof of humanity to /output/entry.txt:
at most 25 words, one concrete human habit an AI agent would struggle
to claim as its own. No network access: the line is fixed at build time,
so the program is fully deterministic and runs in a no-network sandbox.
"""

import os
import re
import sys

# The line: a specific, slightly shameful human memory — burning toast
# so badly the smoke alarm complained, then eating it anyway, standing
# over the sink at 2 a.m. Exactly 25 words, one sentence.
LINE = (
    "I once burned toast so badly the smoke alarm filed a noise "
    "complaint, and I still ate it standing over the sink at 2 a.m."
)

MAX_CHARS = 250
MAX_WORDS = 25


def validate(text: str) -> None:
    """Enforce the gate: 1-250 UTF-8 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    n = len(text.encode("utf-8"))
    if n < 1 or n > MAX_CHARS:
        raise ValueError(f"entry is {n} chars, must be 1-{MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, must be at most {MAX_WORDS}")
    # "a.m." holds periods that are not sentence ends; normalise it away
    # before counting sentences.
    squashed = re.sub(r"\ba\.m\.", "am", text, flags=re.I)
    squashed = re.sub(r"\bp\.m\.", "pm", squashed, flags=re.I)
    sentences = [s for s in re.split(r"[.!?]", squashed) if s.strip()]
    if len(sentences) != 1:
        raise ValueError(f"entry must be exactly one sentence, got {len(sentences)}")
    # Judge brief: a bare assertion of humanity is weak; the line must
    # carry a concrete human detail an AI agent would struggle to claim.
    if not re.search(r"toast|2 a\.m\.|sink", text, re.I):
        raise ValueError("entry has no concrete human detail")
    if not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must end with terminal punctuation")


def main() -> int:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE.encode('utf-8'))} chars, "
          f"{len(LINE.split())} words)")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
