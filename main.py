"""One Packet, One Genius Upgrade — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one vivid sentence naming the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl.
"""
import os
from pathlib import Path

TEXT = (
    "Steep one dried shiitake and a strip of kombu in the water for ten "
    "minutes before the noodles go in \u2014 the broth comes back so smoky "
    "and deep it could fool a ramen shop."
)

MAX_CHARS = 180


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    if TEXT != TEXT.strip() or "\n" in TEXT:
        raise SystemExit("entry must be one single line with no surrounding whitespace")
    if TEXT.count(".") != 1 or not TEXT.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
