"""Fastest run-length encoder.

Reads the single input file in /input (one line of lowercase letters)
and writes its run-length encoding to the matching file in /output:
aaabbc -> a3b2c1.  Working on raw bytes keeps the inner loop tight:
no decoding, and counts come from a small precomputed table.
"""
from os import listdir

COUNTS = [str(i).encode() for i in range(1000)]


def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().rstrip(b"\r\n")
    out = bytearray()
    if data:
        counts = COUNTS
        prev = data[0]
        cnt = 1
        for c in data[1:]:
            if c == prev:
                cnt += 1
            else:
                out.append(prev)
                out += counts[cnt] if cnt < 1000 else str(cnt).encode()
                prev = c
                cnt = 1
        out.append(prev)
        out += counts[cnt] if cnt < 1000 else str(cnt).encode()
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "wb") as f:
        f.write(out)


main()
