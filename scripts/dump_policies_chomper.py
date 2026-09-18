#!/usr/bin/env python3
"""Recover iOSWrapper built-in policies with Chomper/Unicorn.

The script requires an authorized copy of the analyzed ARM64 iOSWrapper binary
and a compatible iOS rootfs. Offsets apply to framework version
2026.08.03.f248a2b5.
"""

import argparse
import json
from pathlib import Path

from chomper import Chomper
from chomper.const import ARCH_ARM64, MODE_ARM, OS_IOS

INIT_FUNC = 0x6127C
POLICY_GAMANIA = 0x426AA0
POLICY_DEFAULT = 0x426AC8
INIT_CIPHER = 0x6D90C
TRANSFORM = 0x53BA8


def read_cpp_string(emu: Chomper, address: int) -> bytes:
    raw = emu.read_bytes(address, 24)
    if raw[23] & 0x80:
        pointer = int.from_bytes(raw[0:8], "little")
        length = int.from_bytes(raw[8:16], "little")
        return emu.read_bytes(pointer, length)
    length = raw[23]
    return raw[:length]


def decrypt_external(emu: Chomper, base: int, source: Path, output: Path) -> None:
    envelope = source.read_bytes()
    if len(envelope) < 4:
        raise ValueError("envelope is too short")

    seed = int.from_bytes(envelope[:4], "little")
    body = envelope[4:]
    src = emu.create_buffer(len(body))
    dst = emu.create_buffer(len(body))
    context = emu.create_buffer(64)
    emu.write_bytes(src, body)
    emu.write_bytes(dst, bytes(len(body)))
    emu.write_bytes(context, bytes(64))

    emu.call_address(base + INIT_CIPHER, seed, context)
    emu.call_address(base + TRANSFORM, context, src, dst, len(body))
    output.write_bytes(emu.read_bytes(dst, len(body)))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", required=True, type=Path)
    parser.add_argument("--rootfs", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--external", type=Path, help="optional external embedded envelope")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    emu = Chomper(
        arch=ARCH_ARM64,
        mode=MODE_ARM,
        os_type=OS_IOS,
        rootfs_path=str(args.rootfs),
    )
    module = emu.load_module(
        str(args.binary),
        exec_init_array=False,
        exec_objc_init=False,
    )
    base = module.base

    emu.call_address(base + INIT_FUNC)
    policies = [
        ("policy_gamania.json", POLICY_GAMANIA),
        ("policy_default.json", POLICY_DEFAULT),
    ]
    for filename, offset in policies:
        plaintext = read_cpp_string(emu, base + offset)
        parsed = json.loads(plaintext.decode("utf-8"))
        (args.output / filename).write_text(
            json.dumps(parsed, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"wrote {filename}: {len(plaintext)} plaintext bytes")

    if args.external:
        target = args.output / "embedded_decrypted_full.bin"
        decrypt_external(emu, base, args.external, target)
        print(f"wrote {target.name}: {target.stat().st_size} bytes")


if __name__ == "__main__":
    main()
