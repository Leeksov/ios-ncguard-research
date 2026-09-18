# Architecture

## Overview

`iOSWrapper` is a C++/Objective-C façade around an RASP engine. It initializes through exported `ctor_*` functions, installs anti-debug and file-loading hooks from Objective-C `+load` methods, performs local detections, and sends normalized events through a caller-supplied callback.

```text
Host application
  └─ ctor_0(publisherCode, sendHandler)
       └─ singleton callback table
            ├─ anti-debug / jailbreak / integrity checks
            ├─ policy and device metadata
            └─ serialized detection reports
```

## Startup

`+[Diresu load]` (`0x137A10`) executes before application code. It:

1. Runs anti-debug probes.
2. Invokes `sub_13CACC`, which dynamically resolves `ptrace`.
3. Installs the protected-file `NSData` hook through `sub_111A28`.
4. Starts additional RASP initialization.

`RNCryptorLoader` is misleadingly named. Its `load` method leads to `sub_12708C`, which enumerates Objective-C methods, validates implementation origins with `dladdr`, and exchanges implementations. It is primarily anti-hook plumbing rather than the decoder for the external `embedded` file.

## Major subsystems

### Anti-debug

- `sub_13CBE8`: `syscall(26, 31, 0, 0)` / `PT_DENY_ATTACH` equivalent.
- `sub_13CACC`: `dlopen`/`dlsym` resolution of `ptrace`.
- `sub_13CC30`: `sysctl(KERN_PROC_PID)` and `P_TRACED` check.
- `sub_13CD68`: `isatty(1)` probe.
- `sub_F9E88`: environment lookup.
- `sub_FA3EC`: `__NSGetEnviron` scan.

### Jailbreak

Filesystem, openability, loaded-image, symlink and URL-scheme checks cover Cydia, Sileo, Zebra, unc0ver, Electra, Frida, MobileSubstrate, Substitute, libhooker, SSLKillSwitch, Shadow, FlyJB and ABypass.

### Integrity and hooks

- dyld enumeration: `sub_130714`, `sub_13D12C`, `sub_13D9E0`, `sub_13DDEC`.
- Mach-O parsing: `sub_130588`, `sub_130868`, `sub_13D1CC`.
- image-driven integrity path: `sub_13D020`.
- checks include `__TEXT`, `__text`, `__const`, patched return instructions, SVC hooks and System API hooks.

### Network and VPN

The decoded indicator set contains `send`, `sendto`, `sendmsg`, `recv`, `recvfrom`, `recvmsg` and interface families `tap`, `ppp`, `ipsec`, `tun`, and `utun`.

### Reporting

The default policy submits through HTTPS/CloudFront to `bunnahabhain.ncsoft.com`. The legacy Gamania policy selects an S3 backend. The recovered legacy AWS credentials are intentionally retained in the private artifact.

## Interface table

`ctor_4` allocates a locked singleton table of seven pointers:

| Slots | Target | Role |
|---|---|---|
| 0–3 | `sub_6C124` | reserved ABI slots aliasing decompression implementation |
| 4 | `sub_6C124` | `decompressZRFile` |
| 5 | `sub_6C188` | `releaseZRFile` |
| 6 | `sub_6C1C0` | `setPluginPolicyHandler` |

## ZR container

`sub_53BAC` dispatches to `sub_6652C/sub_66564`:

- minimum header: `0x28` bytes;
- magic relation: `dword[1] ^ dword[0] == 0x18C85EC8`;
- output size: `dword[9] ^ dword[0]`;
- header transform: `sub_66410`;
- checksum: `sub_72CEC`, seed `415784648`.
