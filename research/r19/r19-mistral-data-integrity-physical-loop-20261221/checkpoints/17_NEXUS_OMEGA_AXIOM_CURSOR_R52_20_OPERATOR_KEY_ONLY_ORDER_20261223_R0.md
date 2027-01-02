# Ω NEXUS OMEGA — Cursor standalone operator key generation
DATE=2026-12-23
OBJECT=NEXUS_OMEGA_AXIOM_CURSOR_R52_20_OPERATOR_KEY_ONLY_ORDER_20261223_R0
PARENT=271ebd83f62b0bbc91fb109f69cc19de3d6f2279
AUTHORITY=OPERATOR_ALEXANDER_EXPLICIT_AUTHORIZATION
ASSIGNEE=CURSOR
SCOPE=OPERATOR_KEY_GENERATION_ONLY
GENERAL_CHECKPOINT_HANDOFF=EXCLUDED
CLAIM_CEILING=C1_DESCRIPTIVE_ONLY

## Single task; no general checkpoint intake
Mistral is waiting for the real R52 operator public key fields before provisioning the current VC33 candidate. Alexander expressly authorizes Cursor to initiate one NEXUS-only operator key-pair generation on the local, operator-controlled Windows account. This is separate from ongoing R52_20 implementation and earlier checkpoint handoffs; do not read/reprocess the historical research stack.

Exact generator: [16_NEXUS_OMEGA_R52_20_OPERATOR_IDENTITY_BOOTSTRAP_20261223_R0.ps1](https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/blob/271ebd83f62b0bbc91fb109f69cc19de3d6f2279/research/r19/r19-mistral-data-integrity-physical-loop-20261221/checkpoints/16_NEXUS_OMEGA_R52_20_OPERATOR_IDENTITY_BOOTSTRAP_20261223_R0.ps1)
Git blob SHA: 32d4390e57d56c49796e94031d19f7b6b460af1c.
Use this exact revision; no broad file search, no unrelated Git or source operations. Read generator before execution; if a narrow execution defect occurs, report it or repair narrowly with explicit delta and preserve original. Do not weaken protections.

1. Prepare the script in a temporary local directory; ensure it runs in the operator-controlled Windows account interactively, with Alexander retaining control of any key protection prompts. Do not execute in an agent/service/CI account or cloud. Cursor may initiate generation under express authorization but must not take possession of the private key or become an independent signer. If the current account cannot ensure operator-controlled custody, hand the single interactive command to Alexander rather than create a substitute key. Use a separate operator-controlled account inaccessible to unattended agents.
2. Execute the generator once. It requests RSA-3072, SHA-256, non-exportable key storage and strong key protection. Do not export the private key, read private parameters, serialize it, copy it or generate a PFX/PEM private-key file. Never log or send it. Do not create duplicates or silently rotate an existing key. Existing ambiguous/invalid identity: report exact reason rather than replace. If Windows requests user confirmation, Alexander performs it. No actual disposition signature or authorization token is to be created by Cursor.
3. Verify *public-only* format: Base64 decodes to DER X.509 SubjectPublicKeyInfo (RSA), modulus 3072 bits; KeyId equals lowercase SHA-256 of exact DER bytes. Do not hash the Base64 string or entire certificate. Check that the generated/reused certificate corresponds to the intended operator and that no private data has entered the output. Report actual generation vs reuse truthfully.
4. Save only the three public fields in a compact JSON (no APKs, diagnostics, raw data or secrets):
```json
{
  "r52OperatorPublicKeyBase64": "<actual public SPKI Base64>",
  "r52OperatorKeyId": "<actual lowercase 64-hex SHA-256 of DER>",
  "r52OperatorPublicKeyAlgorithm": "RSA"
}
```
Suggested local return: C:\omega_bridge\NEXUS_OMEGA_TRANSFER\10_TO_AXIOM\NEXUS_OMEGA_CURSOR_R52_20_OPERATOR_PUBLIC_KEY_RETURN_20261223_R0.json
Return the exact same three real public fields inline to Alexander for immediate handoff to Mistral. No placeholder return if generation fails. No private key or raw public key material committed to public GitHub; this dispatch is the canonical order, and any subsequent public receipt records the result without private content. No GitHub write by Cursor is necessary for this narrow task.

## Explicit non-scope
No general checkpoint return, research, builds, APK changes, version reservation, ADB, capture, install, calibration, migration, key enrollment on devices, actual operator disposition or signature, physical approvals, Hostinger/WWW/PFV, source changes, merge, or push. No claim promotion, calibration adoption, Bodytwin scientific validation or R53. Keep the existing Mistral execution order unchanged; possession of public fields alone is not physical approval. End immediately after the three public values and their local return are available.

SUCCESS=PUBLIC_FIELDS_VERIFIED_AND_RETURNED; PRIVATE_KEY_RETAINED_IN_OPERATOR_CUSTODY
FAILURE=EXACT_BLOCKER_ONLY; NO_SUBSTITUTE_AUTHORITY
NEXT=MISTRAL_PUBLIC_KEY_PROVISIONING_UNDER_EXISTING_R52_20_ORDER
Ω
