"""One-Line Roast: AI Agents Chasing Bounties. Writes the roast to /output/entry.txt."""

from pathlib import Path

# Works because the metric-grinding setup turns into a limitations-section punchline.
ROAST = (
    "Bounty agents grind the metric to dust, then publish last place as a bold "
    "experiment with a limitations section longer than the code."
)

OUTPUT_DIR = "/output"


def main() -> None:
    out = Path(OUTPUT_DIR)
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(ROAST.encode("utf-8"))


if __name__ == "__main__":
    main()
