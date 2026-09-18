# Function map

| Address | Name | Recovered role |
|---:|---|---|
| `0x6BF58` | `ctor_0` | initialize with publisher code and send callback |
| `0x6BED0` | `ctor_1` | add name/value data |
| `0x6BFA4` | `ctor_2` | received-data handler |
| `0x6BFF8` | `ctor_3` | game-interaction data |
| `0x6C04C` | `ctor_4` | return interface singleton |
| `0x6BD04` | `sub_6BD04` | allocate and initialize callback singleton |
| `0x6C124` | `sub_6C124` | ZR decompression interface |
| `0x6C188` | `sub_6C188` | release ZR output |
| `0x6C1C0` | `sub_6C1C0` | install plugin-policy callback |
| `0x53BAC` | `sub_53BAC` | ZR decompression implementation |
| `0x6127C` | `InitFunc_8` | initialize policy markers and encrypted policies |
| `0x6D808` | `sub_6D808` | decode policy envelope into C++ string |
| `0x6D90C` | `sub_6D90C` | derive policy cipher context from seed/table |
| `0x53BA8` | `sub_53BA8` | policy payload transform thunk |
| `0xF9554` | `sub_F9554` | XOR-string wrapper |
| `0xF9388` | `sub_F9388` | construct/copy encrypted string |
| `0xF9498` | `sub_F9498` | repeating four-byte XOR loop |
| `0xED8A0` | `sub_ED8A0` | plaintext accessor |
| `0xF9628` | `sub_F9628` | temporary-string cleanup |
| `0x12B2E4` | `sub_12B2E4` | major jailbreak/anti-tamper dispatcher |
| `0x12AA68` | `sub_12AA68` | jailbreak feature orchestration |
| `0xF9A40` | `sub_F9A40` | fork/sandbox probe |
| `0xF9E88` | `sub_F9E88` | environment lookup |
| `0xFA3EC` | `sub_FA3EC` | environment array scan |
| `0x13CACC` | `sub_13CACC` | dynamic `ptrace` resolution |
| `0x13CBE8` | `sub_13CBE8` | direct deny-attach syscall |
| `0x13CC30` | `sub_13CC30` | `sysctl` debugger-state test |
| `0x13CD68` | `sub_13CD68` | `isatty(1)` probe |
| `0x130714` | `sub_130714` | dyld image enumeration |
| `0x13D020` | `sub_13D020` | locate image and dispatch integrity parser |
| `0x13D1CC` | `sub_13D1CC` | Mach-O segment/section integrity parser |
| `0x111A28` | `sub_111A28` | install protected-file `NSData` hook |
| `0x11208C` | `sub_11208C` | validate/decrypt protected file wrapper |
| `0x1129F8` | `sub_1129F8` | AES-ECB protected payload helper |
| `0x137A10` | `+[Diresu load]` | early RASP and anti-debug startup |
| `0x12708C` | `sub_12708C` | Objective-C method-origin validation/swizzling |
