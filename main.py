#!/usr/bin/env python3
"""Five-minute high-protein snack bowl (<=180 chars) -> /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Hot microwave rice, 90-second scrambled eggs, torn rotisserie chicken, "
    "frozen peas, soy + chili crisp + sesame: salty-spicy, steamy, "
    "~36g protein in 5 minutes."
)
MAX_CHARS = 180


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"char cap exceeded: {len(LINE)} > {MAX_CHARS}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
