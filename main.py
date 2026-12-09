"""Friday hotfix commit-subject entry."""

from pathlib import Path

ENTRY = "fix(prod): patched checkout 500s at Friday 5 PM — weekend, you're welcome"


def main() -> None:
    try:
        Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
