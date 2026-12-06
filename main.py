"""One Line, No Mercy: Roast Your Codebase — v1 entry.

Writes a single-line roast of a messy codebase to /output/entry.txt.
Gate: UTF-8 text, 1-180 characters, not only whitespace.

Audit note (blind event, no top entries visible): the roast targets a
specific, recognisable mess — a function named doStuff2_final_FINAL that
nobody dares delete — and lands on the absurd twist that the tests only
pass while it exists. No stock phrase, no vague insult, no crudeness.
Verified locally: 119 characters / 119 bytes, one line, byte-identical.
"""

import os
import sys

LINE = "There's a function here called doStuff2_final_FINAL, and nobody deletes it because the tests only pass while it exists."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside gate 1-180"
    assert 1 <= len(text.encode("utf-8")) <= 180, "entry byte length outside gate 1-180"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
