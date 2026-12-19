# R15 Expert Return Instructions

Each AI-1 through AI-8 return is a separate sealed ZIP with a detached lowercase SHA-256 sidecar. Retain the original bytes until AXIOM has independently rehashed them.

Required ZIP members are listed in the canonical order. The handshake must additionally declare:

```text
ORDER_OBJECT = NEXUS_OMEGA_AXIOM_R52_2_15_R15_EXTERNAL_EXPERT_IMPLEMENTATION_AND_PHYSICAL_CALIBRATION_ADJUDICATION_ORDER_20261219_R0
ORDER_BYTES = <exact GitHub order bytes>
ORDER_SHA256 = <exact GitHub order SHA-256>
SOURCE_REPO = nexusomegac27/NEXUS-OMEGA-EVIDENCE
SOURCE_COMMIT = <full immutable commit containing the order>
SOURCE_PATH = research/r15/r52-2-15-physical-app-calibration-adjudication-20261219/orders/NEXUS_OMEGA_AXIOM_R52_2_15_R15_EXTERNAL_EXPERT_IMPLEMENTATION_AND_PHYSICAL_CALIBRATION_ADJUDICATION_ORDER_20261219_R0.md
EXPERT_ROLE = <AI-1..AI-8 plus provider/model>
GITHUB_ACTOR = NOT_ESTABLISHED
TRANSPORT_CLASS = OPERATOR_TO_AXIOM_BRIDGE
RECEIVER = NEXUS_OPERATOR_AXIOM
RECEIVER_INBOX = https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/issues/93
RECEIVER_ACK = PENDING_AXIOM_INDEPENDENT_REHASH
WORK_EXECUTED = <exact reproducible operations>
WORK_NOT_EXECUTED = <explicit list>
NEGATIVE_EVIDENCE = <preserved counterevidence and source gaps>
COPYRIGHT_PRIVACY = <source licenses and public-safety state>
CHILDREN = <relative path, bytes, SHA-256 for every return member>
```

The GitHub commit and exact order bytes are supplied by the R15 start receipt after publication. A sender receipt is not an AXIOM receive acknowledgment. No expert may write a direct GitHub R15 return while the write slot remains unallocated.
