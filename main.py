"""SOL Tomorrow entry: write the one-line call to /output/entry.txt."""

from pathlib import Path

CALL = (
    "SOL closes tomorrow, Dec 11, at $142.50: ETF-inflow headlines pull "
    "spot bids through the $140 wall while shorts cover into thin books."
)
MAX_CHARS = 160


def render() -> str:
    text = CALL.strip()
    assert text, "call must not be empty"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars over {MAX_CHARS}"
    return text


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = render()
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
