#!/usr/bin/env python3
"""Decode an iOSWrapper four-byte XOR string."""

import argparse


def decode(data: bytes, key: bytes) -> bytes:
    if len(key) < 4:
        raise ValueError("key must contain at least four bytes")
    return bytes(value ^ key[index % 4] for index, value in enumerate(data))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--hex", required=True, help="encrypted bytes as hexadecimal")
    parser.add_argument("--key", required=True, help="ASCII key; only first four bytes are used")
    parser.add_argument("--raw", action="store_true", help="write decoded bytes to stdout")
    args = parser.parse_args()

    plaintext = decode(bytes.fromhex(args.hex), args.key.encode())
    if args.raw:
        import sys
        sys.stdout.buffer.write(plaintext)
    else:
        print(plaintext.decode("utf-8", errors="backslashreplace"))


if __name__ == "__main__":
    main()
