"""Write the single 2027 forecast line to the make.fun output file.

The forecast is deliberately falsifiable: it names a month, a buyer,
a size, and a year-end price threshold, so a reader in 2027 can
check every part of it against what actually happened.
"""

import os

_EVENT = "October 2027: an AI agent signs 2027's largest Bitcoin buy, $2B, no human approval. "
_VERDICT = "Software is the marginal whale — BTC closes 2027 above $280,000."
ENTRY = _EVENT + _VERDICT


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
