import sys
from pathlib import Path

LINE = (
    "Friday deploy diary: 4:58 confidence, 5:04 rollback, "
    "2 a.m. Slack asking if the rollback needs a rollback."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
