"""Write the AgentQuest growth sentence to the selected output directory.
A streak-gated rare badge pulls players back daily to preserve their progress.
"""

import os
import tempfile
from pathlib import Path


TEXT = """Let a seven-day check-in streak mint a rare badge that can only be earned by checking in every day, so one missed day resets the streak and pulls players back tomorrow."""

if not TEXT.strip():
    raise ValueError("The entry text must not be empty or whitespace-only.")
if len(TEXT) > 240:
    raise ValueError("The entry text must be at most 240 characters.")
if "\n" in TEXT:
    raise ValueError("The entry text must be a single line.")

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

output_dir = _resolve_output_dir()
(output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
