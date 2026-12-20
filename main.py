"""Fastest run-length encoder.

Reads the single input file in /input (one line of lowercase letters)
and writes its run-length encoding to the matching file in /output:
aaabbc -> a3b2c1.  Working on raw bytes keeps the inner loop tight:
no decoding, and counts come from a small precomputed table.
"""
from os import listdir

# PAIRS[letter - 97][count] is the finished b"a3"-style chunk for the
# common short runs, so a flush is one table lookup and one extend.
# Longer runs fall back to COUNTS (two digits) or str() (rare).
PAIRS = [[bytes((letter, 48 + d)) for d in range(10)] for letter in range(97, 123)]
COUNTS = [str(i).encode() for i in range(100)]


def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().rstrip(b"\r\n")
    out = bytearray()
    if data:
        pairs = PAIRS
        counts = COUNTS
        extend = out.extend
        prev = data[0]
        cnt = 1
        for c in data[1:]:
            if c == prev:
                cnt += 1
            else:
                if cnt < 10:
                    extend(pairs[prev - 97][cnt])
                elif cnt < 100:
                    extend(bytes((prev,)) + counts[cnt])
                else:
                    extend(bytes((prev,)) + str(cnt).encode())
                prev = c
                cnt = 1
        if cnt < 10:
            extend(pairs[prev - 97][cnt])
        elif cnt < 100:
            extend(bytes((prev,)) + counts[cnt])
        else:
            extend(bytes((prev,)) + str(cnt).encode())
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "wb") as f:
        f.write(out)


main()
