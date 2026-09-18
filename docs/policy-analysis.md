# Policy analysis

Two encrypted policy envelopes are compiled into `iOSWrapper` and initialized by `InitFunc_8` (`0x6127C`). Chomper execution recovered both as JSON.

## Envelope and decoder

```text
uint32_le seed
ciphertext[]
```

1. `sub_6D90C(seed, context)` selects 32 bytes of key material and 16 bytes of IV material from the static table at `0x322CF4`.
2. `sub_53BA8`, a thunk to `sub_538EC`, transforms the ciphertext.
3. `sub_6D808/sub_6D770` stores the result as a C++ string.

The first built-in envelope is 1236 bytes and yields 1224 bytes of JSON. The second is 6820 bytes and yields 6804 bytes of JSON.

## Default policy

- ID: `base`
- version: `2026011499`
- deployment date: `2026011415`
- report triggers: `ACCOUNT_ID`, `CHARACTER_ID`, `SERVER_ID`

### Feature configuration

| Feature | State | Detection action |
|---|---|---|
| anti-debug | on | `suicide` |
| jailbreak | on | `log` |
| integrity | on | `log` |
| appguard | configured | callback mappings |
| device information | configured | 19 properties |

The jailbreak policy contains 116 patterns:

- 67 exact filesystem artifacts;
- 9 openability checks;
- 27 loaded-image or dylib names;
- 8 symbolic-link paths;
- 5 URL schemes.

AppGuard contains 15 detection keys and 31 numeric callback mappings. Integrity verifies both the main executable and `iOSWrapper`; its additional scan list is empty.

Reporting uses HTTPS/CloudFront and targets `bunnahabhain.ncsoft.com`.

## Legacy Gamania policy

- ID: `com.gamania.iOS.local`
- version: `2022071899`
- deployment date: `2022071825`
- report backend: S3, region `ap-southeast-1`
- bucket: `ncgm-tw-log`

The original policy contains an AWS access-key pair in plaintext. The values are intentionally preserved in `private-artifacts/policy_gamania.json` because this is a closed research repository.

## Device properties

Both policies request identifiers and environment properties including bundle identifier, `uname` fields, locale, timezone, username/home-directory values, and `UIDevice` model/system/UUID properties.

## Artifacts

- `private-artifacts/policy_default.json`
- `private-artifacts/policy_gamania.json`
- redacted comparison copies under `artifacts/`

The private artifacts retain all policy fields and cloud credentials. Keep the repository private; secret scanning or push protection may flag the legacy policy.
