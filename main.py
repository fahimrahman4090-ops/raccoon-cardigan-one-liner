"""Adulting, defined over the sink.

The setup is the lie every grown-up tells in the supermarket;
the punchline is dinner, eaten standing up, in knitwear.
"""

from pathlib import Path

JOKE = (
    "Adulting is telling yourself 'we have food at home,' then eating "
    "cereal over the sink like a raccoon in a cardigan."
)

OUT = Path("/output/entry.txt")


def tell_joke() -> None:
    assert 1 <= len(JOKE) <= 200 and "\n" not in JOKE
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    tell_joke()
