# XOR string obfuscation

## Decoder

The runtime chain is:

```text
sub_F9554
  └─ sub_F9388
       └─ sub_F9498
```

`sub_F9498` computes the input length and applies a repeating four-byte XOR key:

```c
for (size_t i = 0; i < strlen(buffer); i++)
    buffer[i] ^= key[i % 4];
```

`sub_ED8A0` exposes the resulting string and `sub_F9628` performs cleanup.

## Coverage

- 300 call sites resolved.
- 180 unique encrypted blob/key pairs.
- 179 distinct plaintexts.
- 0 unresolved records.

The full table is stored in `artifacts/iOSWrapper_rasp_xor_strings.json`. Every row contains the call address, containing function, encrypted blob address and bytes, key address, effective key, plaintext, and plaintext bytes.

## Representative strings

| Call | Blob | Plaintext |
|---:|---:|---|
| `0x105D20` | `0x32926C` | `/Applications/Cydia.app` |
| `0x11C614` | `0x33336C` | `/usr/sbin/frida-server` |
| `0xF9ED8` | `0x32D96C` | `DYLD_INSERT_LIBRARIES` |
| `0x13CB38` | `0x32CC6C` | `ptrace` |
| `0x10A768` | `0x32AB6C` | `Signature integrity` |
| `0x1285A8` | `0x32FD6C` | `sendmsg` |
| `0xF3E80` | `0x33496C` | `Flutter` |
| `0x123374` | `0x33136C` | `UnityFramework` |
| `0x11AECC` | `0x32F76C` | AppGuard block endpoint |

## IDA annotations

Non-repeatable comments were added at all 300 call sites and all 180 encrypted data addresses. Existing comments were preserved rather than overwritten.
