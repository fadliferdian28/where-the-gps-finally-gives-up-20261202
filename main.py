# SPDX-License-Identifier: MIT
"""Where the GPS Finally Gives Up — one line, spoken by the device itself."""

import os

# The device gives up in its own voice: it doubts the road, then doubts you.
LINE = "I am no longer confident this road exists. Neither, frankly, am I confident you do."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.txt")
    with open(dest, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
