import os
from pathlib import Path

# Revised from "so I died of sheer embarrassment for both of us." to cut the
# vague ending and land on a sharper, dryer deadpan kicker.
ENTRY = (
    "While you were away, your neighbor lovingly watered the plastic fern "
    "beside me every morning, and frankly I died just to stop watching."
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 200:
        raise ValueError(f"entry too long: {len(text)} chars (max 200)")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
