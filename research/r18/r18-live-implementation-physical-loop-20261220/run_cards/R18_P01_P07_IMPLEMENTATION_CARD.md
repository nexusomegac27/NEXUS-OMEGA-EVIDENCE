# R18 P01–P07 Implementation Card

1. Bind exact source and current baseline before editing.
2. Apply only P01/P02 first; build and run automated tests.
3. Produce an installable debug candidate, hash and signer inventory.
4. Perform non-destructive dual-device T01–T06.
5. If causal evidence supports the patch, proceed to P03/P04 concurrency and lifecycle hardening.
6. Repeat the physical minimum set after every behavior-changing patch.
7. Execute P05 physical acceptance, P06 real writer/replay and P07 security gates separately.
8. Retain every negative result, rollback reference and pre-patch data digest.

No patch may bundle unrelated refactoring. Every candidate must identify predecessor commit, patch digest, build digest, APK digest and applicable physical run IDs.

