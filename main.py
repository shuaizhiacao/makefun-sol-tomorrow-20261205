"""Write the SOL tomorrow call to /output/entry.txt. Stdlib only; no network."""

from pathlib import Path

# Locked baseline: 2026-12-06 point forecast, dump mean-reversion, named invalidation.
ENTRY = (
    "SOL/USD 62 on 2026-12-06: after a -16.6% dump to ~57.5, "
    "mean-reversion and short covering bounce toward 62. "
    "Invalidation: if 54 breaks, continuation new low."
)


def main() -> None:
    text = ENTRY.strip()
    if not text or text.isspace():
        raise SystemExit("entry is empty")
    n = len(text)
    if not 1 <= n <= 300:
        raise SystemExit(f"entry length {n} outside 1..300")
    if "62" not in text or "54" not in text:
        raise SystemExit("entry missing price 62 or invalidation 54")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"{n} {text}")


if __name__ == "__main__":
    main()
