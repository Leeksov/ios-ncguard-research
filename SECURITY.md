# Security notice

The recovered legacy policy contains cloud credentials. They are intentionally redacted from all repository artifacts and documentation.

Do not commit:

- the original application or framework binary;
- IDA databases;
- unredacted policy files;
- iOS rootfs content;
- access keys, secret keys, tokens, or private customer data.

The exposed legacy credentials should be treated as compromised and rotated by their owner.
