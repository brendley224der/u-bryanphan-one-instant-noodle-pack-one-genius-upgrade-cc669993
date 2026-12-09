"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (max 180 characters) describing the
single best real-world upgrade for a packet of instant noodles to
/output/entry.txt. Pure standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "Drop a jammy soft-boiled egg into the steaming broth and watch its "
    "golden yolk melt into the soup, turning one cheap packet into a rich, "
    "silky bowl of ramen worth savouring."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} characters"
    # One sentence only: no sentence-ending period before the final one,
    # no line breaks, no trailing newline — the gate counts every character.
    body = text[:-1] if text.endswith(".") else text
    assert "." not in body, "entry must be a single sentence"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    output_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    main()
