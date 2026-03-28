#!/usr/bin/env python3
"""fnv_hash - Fowler-Noll-Vo hash function (FNV-1a)."""
import argparse, sys

FNV_PARAMS = {
    32: (0x811c9dc5, 0x01000193, 0xFFFFFFFF),
    64: (0xcbf29ce484222325, 0x100000001b3, 0xFFFFFFFFFFFFFFFF),
}

def fnv1a(data: bytes, bits: int = 64) -> int:
    offset, prime, mask = FNV_PARAMS[bits]
    h = offset
    for byte in data:
        h ^= byte
        h = (h * prime) & mask
    return h

def main():
    p = argparse.ArgumentParser(description="FNV-1a hash")
    p.add_argument("input", nargs="?")
    p.add_argument("-s", "--string")
    p.add_argument("-b", "--bits", type=int, choices=[32, 64], default=64)
    args = p.parse_args()
    if args.string: data = args.string.encode()
    elif args.input: data = open(args.input, "rb").read()
    else: data = sys.stdin.buffer.read()
    h = fnv1a(data, args.bits)
    print(f"0x{h:0{args.bits//4}X}")

if __name__ == "__main__":
    main()
