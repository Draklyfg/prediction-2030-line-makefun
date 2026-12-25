"""Writes one plain-text prediction line to the output folder."""

import os

# Final wording: one household ritual, one specific delay, last word lands it.
PREDICTION = (
    "In 2030, your washing machine will pause mid-cycle for a 19-minute "
    "update, and the release notes will just say: improved socks."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(PREDICTION)


if __name__ == "__main__":
    main()
