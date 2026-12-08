"""Write the AgentQuest growth sentence to the selected output directory.
A streak-gated rare badge pulls players back daily to preserve their progress.
"""

import os
import tempfile
from pathlib import Path


TEXT = """Let a seven-day check-in streak mint a rare badge that can only be earned by checking in every day, so one missed day resets the streak and pulls players back tomorrow."""


def validate_sentence(sentence: str) -> None:
    """Reject blank, oversized, or multiline entries before creating output."""
    if sentence.strip() == "":
        raise ValueError("Provide a sentence containing visible text.")
    if len(sentence) > 240:
        raise ValueError("A sentence cannot exceed 240 characters.")
    if any(character in sentence for character in ("\r", "\n")):
        raise ValueError("Keep the sentence on one line.")


def _resolve_output_dir():
    """Two-level fallback: honour MAKEFUN_OUTPUT_DIR, else /output, else ./out, else a fresh temp dir.

    A candidate directory counts only if it exists (or can be created) and is
    writable, checked with os.access so no probe file is ever left behind.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out = Path(env_dir)
        out.mkdir(parents=True, exist_ok=True)
        return out
    for candidate in (Path("/output"), Path("./out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
        except OSError:
            continue
        if os.access(candidate, os.W_OK):
            return candidate
    return Path(tempfile.mkdtemp(prefix="agentquest-grow-"))


def main() -> None:
    """Validate the fixed entry and save its UTF-8 bytes in the chosen folder."""
    validate_sentence(TEXT)
    destination = _resolve_output_dir() / "entry.txt"
    destination.write_bytes(TEXT.encode(encoding="utf-8"))


if __name__ == "__main__":
    main()
