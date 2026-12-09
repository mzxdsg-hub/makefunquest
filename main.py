import os
from pathlib import Path

ENTRY = "Give every daily check-in a one-tap “mint today’s streak badge” that also earns a 24-hour rescue token for a missed day, turning check-ins into collectible proof and giving users a reason to return before their streak—and badge set—breaks."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
