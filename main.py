import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my toddler hid one of my shoes in the fridge, "
    "and the investigation took longer than the commute."
)


def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
