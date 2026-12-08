"""Writes the one-sentence noodle upgrade entry to entry.txt."""
import os
from pathlib import Path

ENTRY = 'Whisk the seasoning into hot noodle water with a raw egg yolk, sesame oil, and a splash of black vinegar—silky, glossy broth clings to every strand like tonkotsu.'

def main():
    assert 1 <= len(ENTRY) <= 180  # gate: one sentence, 180 characters at most
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
