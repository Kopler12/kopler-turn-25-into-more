"""Turn $25 Into More in 7 Days: One Line.

Entry point for the make.fun one-line competition entry.

Running this module writes the single entry line to /output/entry.txt.
The line itself is one concrete, lawful 7-day plan: flip five $5
thrift-store phone chargers on Facebook Marketplace, relist whatever
does not sell at a lower price on day 3, and reinvest every dollar of
profit into more chargers so the stake compounds within the week.
"""

from pathlib import Path

ENTRY = (
    "Buy five $5 thrift-store phone chargers, list each at $12 on Facebook "
    "Marketplace today; relist unsold ones at $9 on day 3 and reinvest all "
    "profit into more chargers \u2014 $25 becomes $60, and unsold stock "
    "resells at cost."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_text = ENTRY.strip()
    assert entry_text, "entry line must not be empty"
    assert 1 <= len(entry_text) <= 240, (
        f"entry must be 1-240 chars, got {len(entry_text)}"
    )
    (output_dir / "entry.txt").write_text(entry_text, encoding="utf-8")
    print(f"Wrote /output/entry.txt ({len(entry_text)} characters)")


if __name__ == "__main__":
    main()
