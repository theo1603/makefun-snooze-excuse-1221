"""Write a one-line snooze excuse for the make.fun bounty.

The gate wants UTF-8 text of 1 to 200 characters at /output/entry.txt:
one English sentence asking an alarm for five more minutes of sleep.
"""

from pathlib import Path

# Revised after v1 ("dreaming I had my life together") read as a stock
# trope: the paradox of having "only" slept eight hours plus a punchline
# that only makes sense said to the alarm itself is fresher and keeps the
# sleepy bargaining voice the judge brief asks for.
LINE = (
    "Please, five more minutes — I only fell asleep eight hours ago, "
    "and I need time to remember why I set you."
)


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
