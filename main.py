"""One-Line Tech Roast entry.

Writes a single roast line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Pure standard library.
"""

import os
from pathlib import Path

ROAST = (
    "My smart lock won't open until its app updates "
    "\u2014 my front door has a loading screen."
)


def entry_text() -> str:
    text = ROAST.strip()
    if not text:
        raise ValueError("roast must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("roast must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("roast must be 1 to 160 characters")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = entry_text()
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
