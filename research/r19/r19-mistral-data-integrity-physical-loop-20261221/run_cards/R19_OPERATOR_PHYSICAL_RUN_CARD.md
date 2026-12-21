# R19 operator physical run card

Physical movement begins only after Mistral reports `G5_STATIONARY_INTEGRITY=PASS`, both devices show `OWNER_RUNNING` and `FIRST_SAMPLE`, and a unique run/block ID is visible.

The operator may stop any block at any time. No pain, hazardous movement, running, stairs or traffic exposure is part of this protocol.

1. **B1 Rest:** hold/place the device stationary as instructed.
2. **B2 Orientation:** perform three slow 90° orientation changes, pausing between positions.
3. **B3 Figure eight:** slow, controlled hand motion.
4. **B4 Walk:** short normal walk in a safe indoor area.
5. **B5 Lifecycle:** only the explicitly requested Start/Stop/Restart interaction; no settings or security-dialog bypass.
6. **B6 Rest:** return device to the initial rest condition.

Mistral must announce device alias, block ID, start, stop and expected duration before each block. No physical evidence may be inferred from an unannounced interval.
