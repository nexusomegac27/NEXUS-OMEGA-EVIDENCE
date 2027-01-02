# Ω WAKE NEXUS — CP50 / IRP v0.1
Trigger phrase: WAKE NEXUS MISTRAL (or AXIOM, CURSOR, GLM).
Use the exact pinned checkout, working directory this research directory.
The operator or trusted canonical handoff supplies manifest digest; this
README is a convenience, not an independent trust root.
```bash
python experiments/wake_irp_v01/wake.py --root . --manifest experiments/wake_irp_v01/manifest_cp50.json --expected-sha256 bdaa86f9d6a7802a29f671c3974a267afdb9223329bb5260590e3ae3a58ce56d --node MISTRAL
```
Read the referenced order afterward and check actual capabilities, source and
authority. Successful output means context bytes match the pin, NOT execution
authorization, latest-head proof, authenticated identity or verified clock.
An updated checkpoint requires a new pinned manifest; never silently refresh
its hash. No writes, network, provider restart or access rights from WAKE.
Use in a stable read-only checkout; no defense against privileged concurrent
filesystem replacement is claimed. Provider event/trigger adapter not yet
implemented; a real fresh-session trial remains required.
Tests: from this directory run `python -m unittest -q`. 13 synthetic tests
passed independently. If Python unavailable, manually read the same pinned
refs; do not block R7. No private data.
