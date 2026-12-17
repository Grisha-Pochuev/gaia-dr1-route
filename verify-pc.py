#!/usr/bin/env python3
"""Verify a gaia2079471 tour from the Waterloo XYZ input. No dependencies."""
import argparse
import gzip
import re
from array import array
from math import isqrt

N = 2_079_471
SCALE = 1_000_000
DECIMAL = re.compile(rb"-?[0-9]+\.[0-9]{6}")
ID = re.compile(rb"[0-9]+")


def read(path):
    return gzip.open(path, "rb") if path.endswith(".gz") else open(path, "rb")


def coordinates(path):
    xyz = array("q")
    with read(path) as stream:
        for row, line in enumerate(stream, 1):
            fields = line.split()
            if len(fields) != 3 or any(not DECIMAL.fullmatch(x) for x in fields):
                raise ValueError(f"invalid XYZ row {row}")
            xyz.extend(int(x.replace(b".", b"")) for x in fields)
    if len(xyz) != 3 * N:
        raise ValueError(f"expected {N} coordinate triples")
    return xyz


def score(xyz, path):
    seen = bytearray(N)
    first = previous = None
    length = visits = 0

    def distance(i, j):
        a, b = 3 * i, 3 * j
        dx, dy, dz = (xyz[a + k] - xyz[b + k] for k in range(3))
        q = dx * dx + dy * dy + dz * dz
        # floor(sqrt(q) / SCALE + 1/2), without floating-point arithmetic.
        return (isqrt(4 * q) + SCALE) // (2 * SCALE)

    with read(path) as stream:
        for row, line in enumerate(stream, 1):
            field = line.strip()
            if not ID.fullmatch(field):
                raise ValueError(f"expected one vertex ID at row {row}")
            current = int(field) - 1
            if not 0 <= current < N or seen[current]:
                raise ValueError(f"out-of-range or duplicate vertex at row {row}")
            seen[current] = 1
            visits += 1
            if previous is None:
                first = current
            else:
                length += distance(previous, current)
            previous = current
    if visits != N:
        raise ValueError(f"expected {N} visits, got {visits}")
    return length + distance(previous, first)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", help="Official XYZ input, plain or .gz")
    parser.add_argument("tour", help="One 1-based vertex ID per line, plain or .gz")
    parser.add_argument("--expect-parsecs", help="Expected decimal length in parsecs")
    args = parser.parse_args()
    try:
        length = score(coordinates(args.coordinates), args.tour)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Verification failed: {exc}\n")
    parsecs = f"{length // 10}.{length % 10}"
    print(f"vertices={N}\nparsecs={parsecs}")
    if args.expect_parsecs is not None:
        from decimal import Decimal, InvalidOperation
        try:
            expected = Decimal(args.expect_parsecs)
        except InvalidOperation:
            parser.exit(1, f"Invalid decimal length: {args.expect_parsecs}\n")
        if Decimal(parsecs) != expected:
            parser.exit(1, f"Expected length {expected} parsecs\n")


if __name__ == "__main__":
    main()
