#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program.

Writes one patch-note line to /output/entry.txt.

The line (139 characters):
  Fixed: socks still vanish in the dryer. Root cause under investigation since 1998. Lost socks are now tracked in Settings > Laundry > Void.

Deterministic: the same bytes on every run. No network, no dependencies,
no environment reads, no files outside this repository.
"""

import os

LINE = "Fixed: socks still vanish in the dryer. Root cause under investigation since 1998. Lost socks are now tracked in Settings > Laundry > Void."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check, same rule as the sealed scorer: 1 to 180 characters.
    if not 1 <= len(LINE) <= 180:
        raise SystemExit("line is %d characters, outside the 1-180 gate" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
