#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Mom's Most Repeated Line.

Writes one line -- the sentence my mom has repeated ten thousand times --
to /output/entry.txt (UTF-8, no trailing newline).
"""

import os

ENTRY = "Sampai depan gang kabarin Mama, jangan ketok pagar, nanti Pak Haji sebelah kebangun. Mama belum tidur kok, cuma merem."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Guard: read back and verify byte-exact output.
    with open(out_path, "rb") as f:
        raw = f.read()
    assert raw == ENTRY.encode("utf-8"), "entry.txt does not match ENTRY"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 chars"
    assert not raw.endswith(b"\n"), "entry.txt must have no trailing newline"


if __name__ == "__main__":
    main()
