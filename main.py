import os
from pathlib import Path

ENTRY = "Make every check-in mint progress toward an evolving limited badge, grant a streak freeze every seven days, and let four-person squads unlock a rare animated edition only if everyone shows up all week."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
