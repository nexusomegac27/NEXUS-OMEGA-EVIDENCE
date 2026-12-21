# R18-M1 source capsule

`SOURCE_SNAPSHOT.zip` was extracted byte-for-byte from the sealed R52.2.14-R1 custody return. It excludes `.git`, build outputs, local properties and signing material.

Reconstruct from the GitHub-hosted chunks:

```bash
python3 reconstruct_source_snapshot.py
```

Expected result:

```text
bytes  = 4292684
sha256 = ce151d28d9659da28e2ecee7f378763e3fc83264121ea2e8fb42742b3e269c18
```

No 166 MB parent is required.
