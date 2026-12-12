"""Write the router's one-line excuse to the entry file."""

from pathlib import Path

LINE = (
    "I dropped at 'I do': 214 guests on VenueGuest, one livestream, "
    "and I never agreed to be best man."
)


def main() -> None:
    # Gate: one line, 1-200 characters. Fail loudly rather than ship a dud.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path.cwd()
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
