# R15 returns

```text
EXTERNAL_DIRECT_WRITE = DENY
WRITE_SLOT = NOT_ALLOCATED
TRANSPORT = OPERATOR_TO_AXIOM_BRIDGE
RECEIVER = NEXUS_OPERATOR_AXIOM
RECEIVER_ACK = PENDING_AXIOM_INDEPENDENT_REHASH
```

This directory is owner-provisioned for future operator/AXIOM-mediated, independently rehashed public-safe intake only. It is not an external-agent write slot.

Until `docs/governance/EXTERNAL_AGENT_WRITE_SLOTS_V1.json` is changed in a separate owner-controlled governance action that binds an exact GitHub principal and exact create-only filenames, experts must not create, edit, rename or delete files here. They retain their original sealed ZIP and sidecar and deliver them through the operator bridge. A role/model name, sender receipt, hash match or CI PASS is not GitHub authorization or AXIOM acceptance.
