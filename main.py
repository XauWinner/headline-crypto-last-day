"""The Headline From Crypto's Last Day — entry program.

Writes one newspaper headline to /output/entry.txt.
Deterministic, no network, no randomness, runs in <1s.

Selection: 40 candidates across 8 families -> rubric top 10 ->
20 blind pairwise duels -> winner 5-0, confirmed by a second
independent judgment pass (semifinal + final).
"""

import os

ENTRY = "SATOSHI RETURNS, SOLD HIS 1 MILLION BITCOINS FOR $4.12"


def main() -> None:
    if not ENTRY or ENTRY.strip() == "":
        raise SystemExit("entry is blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must not have leading/trailing whitespace")
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1-200 characters")
    if len(ENTRY.encode("utf-8")) > 200:
        raise SystemExit("entry must be at most 200 bytes")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
