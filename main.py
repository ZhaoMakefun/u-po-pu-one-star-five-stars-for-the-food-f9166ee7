# One Star, Five Stars for the Food — a make.fun entry script.
# It saves the review line below into entry.txt under the folder
# named by MAKEFUN_OUTPUT_DIR, falling back to /output.
# Pure standard library, no network access, same output every time.

import os
from pathlib import Path

TEXT = "One star: the locals worship a glowing rectangle, queue for hours to sit in traffic, and call it freedom, but the tacos are so good I have already booked my return invasion."

if "\n" in TEXT or not TEXT.strip():
    raise SystemExit("entry must be a single non-empty line of text")

# The review is stored exactly as written: no trailing newline is added.
destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(TEXT, encoding="utf-8")
