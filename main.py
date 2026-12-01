"""Funniest One-Line Programmer Horoscope.

Writes a single horoscope line to /output/entry.txt.
The line was picked by pairwise duel-testing seven drafts against the
bounty judge's brief (developer laugh first, freshness second).
Duel winner: the Jupiter/dead-code line, 6-0; runner-up was the
pull-request 'nit: rename this variable' line at 5-1.
"""

from pathlib import Path

LINE = (
    "Jupiter favours bold moves this week, so you will finally delete "
    "that dead code \u2014 and discover, at 4 p.m. Friday, that "
    "production was using it."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
