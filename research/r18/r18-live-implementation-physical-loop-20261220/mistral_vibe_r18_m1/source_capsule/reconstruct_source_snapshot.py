from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = json.loads((ROOT / "SOURCE_CAPSULE_MANIFEST.json").read_text(encoding="utf-8"))
OUTPUT = ROOT / MANIFEST["output"]["filename"]

with OUTPUT.open("wb") as dst:
    for part in MANIFEST["parts"]:
        path = ROOT / part["path"]
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if len(data) != part["bytes"] or digest != part["sha256"]:
            raise SystemExit(f"part mismatch: {part['path']}")
        dst.write(data)

data = OUTPUT.read_bytes()
digest = hashlib.sha256(data).hexdigest()
expected = MANIFEST["output"]
if len(data) != expected["bytes"] or digest != expected["sha256"]:
    raise SystemExit("SOURCE_SNAPSHOT.zip mismatch")
print(f"MATCH {len(data)} {digest} {OUTPUT}")
