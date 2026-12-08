import os
from pathlib import Path

ENTRY = 'Whisk the seasoning into hot noodle water with a raw egg yolk, sesame oil, and a splash of black vinegar—silky, glossy broth clings to every strand like tonkotsu.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
