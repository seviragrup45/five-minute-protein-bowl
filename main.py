import os
from pathlib import Path

ENTRY = (
    "Molten pizza bowl: blanket cottage cheese in garlicky marinara, "
    "oregano, and mozzarella; "
    "microwave 90 sec until bubbly; "
    "scatter chili flakes, dunk buttery crackers (~32g protein)."
)


def main() -> None:
    if not isinstance(ENTRY, str):
        raise SystemExit("ENTRY must be a string.")
    if not ENTRY.strip():
        raise SystemExit("ENTRY must be non-blank.")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("ENTRY must be a single line.")
    if len(ENTRY) > 180:
        raise SystemExit(
            f"ENTRY exceeds 180 characters ({len(ENTRY)} characters)."
        )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
