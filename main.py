import os
from pathlib import Path

LINE = (
    "At 6:30 you were drooling on the pillow like it owed you money, "
    "so I hit snooze on myself; I've seen your calendar: "
    "today wasn't going to save you."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
