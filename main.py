#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Mom's Most Repeated Line.

Writes one line -- the sentence my mom has repeated ten thousand times --
to /output/entry.txt (UTF-8, no trailing newline).
"""

import os

ENTRY = "Udah makan belum? Jangan bohong, Mama udah intip magic com, nasinya masih rata, belum ada bekas centong!"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
