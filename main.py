import os
from pathlib import Path

ENTRY = (
    "I GOOGLED 'how to unsend' in the group chat. Now 23 people know "
    "about the surprise party. Act surprised anyway. MOM"
)


def main() -> None:
    if (
        not 1 <= len(ENTRY) <= 120
        or "\n" in ENTRY
        or "  " in ENTRY
        or not ENTRY.endswith("MOM")
    ):
        raise ValueError("entry must be one signed line of at most 120 characters")
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
