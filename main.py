"""Even-square sum (pure Python, standard library only).

Reads the single file in /input: one line of integers separated by
spaces, each up to 1,000 digits, negatives allowed. Writes the sum of
the squares of the even integers to the matching file in /output.

Parity comes from each token's last digit byte, checked before any
conversion, so a giant odd number is skipped without ever building the
big integer. Even tokens go through Python's exact integers, so squares
of 1,000-digit numbers stay exact. Revision note: zero is even and
contributes nothing, so it needs no special case beyond the digit gate.
"""

import os

_EVEN_LAST = frozenset(b"02468")


def solve(data: bytes) -> int:
    total = 0
    even_last = _EVEN_LAST
    for token in data.split():
        if token[-1] in even_last:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "wb") as fh:
        fh.write(str(solve(data)).encode() + b"\n")


if __name__ == "__main__":
    main()
