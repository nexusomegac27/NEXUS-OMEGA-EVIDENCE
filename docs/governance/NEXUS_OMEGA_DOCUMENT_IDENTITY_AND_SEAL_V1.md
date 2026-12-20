# NEXUS Ω Document Identity and Detached Seal V1

> [!IMPORTANT]
> **NEXUS Ω — GOVERNANCE STANDARD**  
> `PROFILE NEXUS_OMEGA_DOCUMENT_IDENTITY_AND_SEAL_V1`  
> `CLAIM_CEILING C1_DESCRIPTIVE_ONLY`  
> `HASH ≠ SCIENTIFIC TRUTH · SEAL ≠ DIGITAL SIGNATURE`

## Purpose

Every new substantial NEXUS OMEGA order, contract, execution plan, provider return, gate receipt, incident record and final bundle must be recognizable without opening an unrelated archive or reconstructing context from chat. Human recognition and machine identity are two views of the same object.

The design follows four stable principles:

1. every entity, activity and agent has an explicit identifier;
2. each emitted document instance is distinct from its continuing lineage;
3. exact subject bytes are bound by byte count and SHA-256 in a detached record;
4. transport integrity, execution provenance and scientific adjudication remain separate decisions.

## Visible Ω header

Every human-facing Markdown document starts with this compact block:

```markdown
> [!IMPORTANT]
> **NEXUS Ω — <DOCUMENT_CLASS>**  
> `Ω-ID <OBJECT_ID>`  
> `INSTANCE <OBJECT_ID>:<REVISION>:<SEQUENCE>`  
> `PARENT <PARENT_OBJECT_ID>`  
> `SUBJECT SHA256 <64 lowercase hex>`  
> `SEAL SHA256 <64 lowercase hex>`  
> `C1_DESCRIPTIVE_ONLY · HASH ≠ SCIENTIFIC TRUTH`
```

The glyph is a display mark. Canonical filenames and machine identifiers use ASCII `NEXUS_OMEGA` for cross-platform stability.

## Canonical document classes and filenames

| Sequence | Class | Canonical filename |
|---:|---|---|
| 00 | ORDER | `00_NEXUS_OMEGA_ORDER.md` |
| 01 | RUN_CONTRACT | `01_NEXUS_OMEGA_RUN_CONTRACT.json` |
| 02 | ASSET_MANIFEST | `02_NEXUS_OMEGA_ASSET_MANIFEST.json` |
| 03 | EXECUTION_PLAN | `03_NEXUS_OMEGA_EXECUTION_PLAN.json` |
| 04 | HEARTBEAT | `04_NEXUS_OMEGA_HEARTBEAT.jsonl` |
| 05 | PROVIDER_RETURN / EXPERT_RETURN | `05_NEXUS_OMEGA_PROVIDER_RETURN.json` |
| 06 | EVIDENCE_GATE | `06_NEXUS_OMEGA_EVIDENCE_GATE.json` |
| 07 | FINAL_SEAL | `07_NEXUS_OMEGA_FINAL_SEAL.json` |
| 08 | RUN_BUNDLE | `08_NEXUS_OMEGA_RUN_BUNDLE.zip` |

Additional prose and evidence files may exist, but these names are the navigation spine. Generic names such as `03_RESULT.json` are allowed only inside a legacy-bound archive and must be mapped in the new asset manifest.

## Identity model

- `object_id`: semantic object and document class.
- `lineage_id`: stable family across revisions.
- `revision`: append-only revision number.
- `sequence`: causal position inside one run.
- `instance_id`: exact `object_id:revision:sequence` tuple.
- `parent.object_id` and `parent.sha256`: predecessor identity and exact bytes.
- `subject`: filename, bytes and SHA-256 of the sealed file.
- `seal_sha256`: digest of the canonical seal body without its own digest field.

The seal JSON uses a restricted canonical JSON profile containing strings, integers, booleans, nulls, arrays and objects. Keys are UTF-8 encoded in lexicographic order without insignificant whitespace. This is intentionally bounded so repeatable hashing does not depend on a provider's JSON formatting.

## Separation of states

The following states must never be collapsed:

- `TRANSPORT_MATCH`: bytes arrived intact;
- `IDENTITY_VALID`: identifiers, lineage and 64-hex bindings are well formed;
- `ENVIRONMENT_READY`: required workspace and toolchain access passed preflight;
- `PROVIDER_AVAILABLE`: model invocation completed without transient capacity failure;
- `EVIDENCE_GATES_PASS`: declared proofs passed deterministic checks;
- `SCIENTIFIC_ADJUDICATION`: AXIOM decision under the active claim ceiling.

HTTP 429/500/502/503/504 and provider `UNAVAILABLE` are execution incidents, not scientific counterevidence. Access denial to global Gradle or GitHub CLI profiles is an environment incident. False hashes, placeholders and replacement-model proofs are evidence failures. Each receives a different receipt class.

## Independence

Provider family, provider name, model name, session identity and role are separate fields. A provider family executing AI-1 through AI-7 may not certify AI-8 for the same contract. A retry or fallback model from the same provider family remains non-independent even when its model or caller-selected instance label changes.

## Verification

`scripts/nexus_omega_seal.py` creates and verifies detached seals. Verification fails on malformed identifiers, empty producers, invalid UTC timestamps, non-64-hex digests, subject mutation, seal mutation or claim-boundary changes. Whenever `parent.sha256` is non-null, the verifier also requires the exact parent bytes via `--parent-subject` and rehashes them; a self-recomputed seal cannot substitute for parent custody. GitHub artifact attestations may additionally bind a bundle to a workflow invocation, but do not replace scientific adjudication.

## Standards basis

- W3C PROV-DM identifiers for entities, activities and agents: <https://www.w3.org/TR/prov-dm/>
- RFC 8785 JSON Canonicalization Scheme rationale for repeatable cryptographic hashing: <https://www.rfc-editor.org/info/rfc8785/>
- in-toto layout/link model for ordered functionaries and their evidence: <https://in-toto.io/docs/getting-started/>
- SLSA separation of build definition, dependencies, builder and invocation metadata: <https://slsa.dev/spec/v1.2/build-provenance>

This NEXUS profile is inspired by those sources but does not claim certification, conformance to a SLSA level or a digital signature.
