"""Name the Final Boss -- make.fun entry.

Writes one original final-boss name to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints the same name to stdout.

The name: "Malachar the Unending" -- three words, 23 characters,
inside the gate's 1-60 character limit. An invented name, spoken as
a title: Malachar, a sovereign who cannot end, so the last encounter
is not a fight to win but an ending that refuses to arrive.

Deterministic: no network, no randomness, no clock.
"""

import os
import stat

NAME = "Malachar the Unending"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(NAME + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(NAME)


if __name__ == "__main__":
    main()
