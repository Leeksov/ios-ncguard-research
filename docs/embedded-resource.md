# External `embedded` resource

## Observed file

- size: 6820 bytes
- SHA-256: `36341c30dc4b8bfb955f468e792870eed5ce4d8f43056fdaa6d3a5d7e492464f`
- entropy: approximately 7.978 bits/byte
- no stable ASCII strings or standard compression/container signature

It is not a direct ZR container: the first two little-endian words XOR to `0xDE2CCB5C`, not the required `0x18C85EC8`.

## Relationship to built-in policy data

`InitFunc_8` embeds another 6820-byte envelope at `0x32000F`. That internal envelope decrypts correctly into the default policy. Despite the identical size, the external file is bytewise independent from the internal envelope.

## Chomper test

The recovered policy algorithm was executed over the external file:

```text
seed = 0xCE099903
sub_6D90C(seed, context)
sub_53BA8(context, encrypted + 4, output, 6816)
```

Result:

- size: 6816 bytes
- SHA-256: `df7354c36d60a3ae9fa4ae785fecdcaea2516bab3191c10e471f5bc8cbe5e6d8`
- entropy: approximately 7.974 bits/byte
- not JSON, DER, plist, ZIP, gzip, or recognizable Mach-O data

The same emulated path correctly decrypts the internal envelope, validating the implementation and emulation setup. Therefore the external resource likely uses a different key table/version, an additional encryption layer, or a host-side loader not present in this framework.

## Other rejected paths

- bytewise XOR against the same-sized internal envelope;
- direct ZR decompression;
- the `NSData` AES-ECB hook at `sub_11208C/sub_1129F8`, which expects a different 76-byte protected-file header;
- the short-string AES-CBC helper at `sub_F4320`;
- standard RNCryptor envelope parsing.

No plaintext or XOR-decoded reference to the filename `embedded` exists in `iOSWrapper`. Runtime tracing in the host executable is the strongest remaining approach.
