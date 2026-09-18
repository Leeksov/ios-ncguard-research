# iOSWrapper RASP Research

Reverse engineering notes for the ARM64 iOS framework `iOSWrapper` (`corp.ncsoft.iOSWrapper`, version `2026.08.03.f248a2b5`). The work covers string obfuscation, anti-debugging, jailbreak checks, Mach-O integrity verification, network-hook detection, policy recovery, and the public wrapper ABI.

Analyzed framework SHA-256: `04d5adfda4dcfa97874aeddf20276e4c5bdd3fa3c16591868f06ade75d334049`.

> Defensive research only. The original application, framework binary, IDA database, and live credentials are intentionally not included.

## Key findings

- Recovered **300/300** runtime XOR-string call sites.
- Recovered **180** unique encrypted blob/key pairs and **179** unique plaintexts.
- Identified the XOR pipeline: `sub_F9554 → sub_F9388 → sub_F9498`.
- Recovered both embedded RASP policies with Chomper/Unicorn.
- Mapped anti-debug, jailbreak, integrity, hook, VPN, and reporting subsystems.
- Recovered the public `ctor_0..ctor_4` ABI and `IOSWRAPPER_INTERFACE` table.
- Identified hardcoded AWS credentials in the legacy Gamania policy; public artifacts are redacted.
- Tested the external `embedded` resource with the recovered custom decoder. Its output remains high-entropy and apparently requires another key table or processing layer.

## Repository layout

```text
artifacts/
  iOSWrapper_rasp_analysis.json       structured analysis report
  iOSWrapper_rasp_xor_strings.json    complete address → plaintext table
  policy_default.redacted.json        recovered default policy
  policy_gamania.redacted.json        recovered legacy policy

docs/
  architecture.md
  embedded-resource.md
  function-map.md
  policy-analysis.md
  string-obfuscation.md
scripts/
  dump_policies_chomper.py
  xor_decode.py
```

## Recovered components

### XOR strings

```c
plaintext[i] = encrypted[i] ^ key[i % 4];
```

Only the first four key bytes are effective. IDA comments were added at all 300 call sites and all 180 encrypted blob addresses.

### Policy decoder

The policy envelope is:

```text
uint32_le seed
byte encrypted_payload[]
```

- `sub_6D90C`: derives cipher state from the seed and table at `0x322CF4`.
- `sub_53BA8` / `sub_538EC`: transforms the remaining payload.
- `InitFunc_8` (`0x6127C`): recovers the built-in default and Gamania policies.

### Public ABI

| Export | Address | Meaning |
|---|---:|---|
| `ctor_0` | `0x6BF58` | `exported_initialize` |
| `ctor_1` | `0x6BED0` | `exported_addData` |
| `ctor_2` | `0x6BFA4` | `exported_receivedHandler` |
| `ctor_3` | `0x6BFF8` | `exported_addGameInteraction` |
| `ctor_4` | `0x6C04C` | `exported_getInterface` |

## Reproduction

Requirements:

- Python 3
- Chomper 0.3.8
- Unicorn 2.x
- a compatible iOS rootfs
- an authorized copy of `iOSWrapper`

```bash
pip install -r requirements.txt
python scripts/dump_policies_chomper.py \
  --binary /path/to/iOSWrapper \
  --rootfs /path/to/ios/rootfs \
  --output ./recovered
```

The original binary is not redistributed by this repository.

## Documentation

Start with [architecture.md](docs/architecture.md), then review the detailed [policy analysis](docs/policy-analysis.md) and [function map](docs/function-map.md).

## Limitations

The analysis is static plus bounded emulation. Runtime-only server behavior is not proven. The external `embedded` resource did not decrypt under the internal policy key table and remains an opaque high-entropy blob.
