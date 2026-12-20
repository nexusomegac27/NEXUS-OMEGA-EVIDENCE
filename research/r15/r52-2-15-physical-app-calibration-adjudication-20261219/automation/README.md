# R15 GitHub-only agent-contract automation

> [!IMPORTANT]
> **NEXUS Ω — RUN CONTRACT FAMILY**  
> `Ω-ID NEXUS_OMEGA_R15_AGENT_CONTRACT_LINEAGE`  
> `PROFILE NEXUS_OMEGA_DOCUMENT_IDENTITY_AND_SEAL_V1`  
> `C1_DESCRIPTIVE_ONLY · HASH ≠ SCIENTIFIC TRUTH`

This directory turns the Antigravity R15 episode into a deterministic negative fixture and a reusable one-order execution contract.

The operator supplies one committed contract path. GitHub Actions then validates the order bytes, fetches every declared input only from GitHub, independently checks bytes and SHA-256, compiles the causal run plan, runs Gemini expert stages, runs a separate Codex AI-8 synthesis, validates the return against real source/build/test evidence, seals one artifact and produces a GitHub provenance attestation on a passing run.

Every generated navigation document now uses the stable NEXUS Ω spine: `00_NEXUS_OMEGA_ORDER.md`, `01_NEXUS_OMEGA_RUN_CONTRACT.json`, `02_NEXUS_OMEGA_ASSET_MANIFEST.json`, `03_NEXUS_OMEGA_EXECUTION_PLAN.json`, `06_NEXUS_OMEGA_EVIDENCE_GATE.json`, `07_NEXUS_OMEGA_FINAL_SEAL.json` and `08_NEXUS_OMEGA_RUN_BUNDLE.zip`. The detached seal binds exact bytes while preserving the explicit boundary that a hash is not scientific truth.

The default workflow mode is validation-only. Provider execution is enabled by one `workflow_dispatch` or `repository_dispatch` event with `execute_providers=true`. The workflow is intentionally fail-closed when a required GitHub asset, provider credential, required return file or evidence gate is absent.

The provider policy retries only transient 429/500/502/503/504 or `UNAVAILABLE` capacity incidents, with two bounded backoffs and an optional configured Gemini fallback. A fallback from the same provider is never counted as an independent expert. Gradle, GitHub CLI and XDG configuration are redirected to runner-temporary writable paths; global user profiles are not reused. Environment denial, provider capacity and scientific evidence failure produce different states.

R16 hardening makes provider-family separation explicit (`GOOGLE_GEMINI` versus `OPENAI_CODEX`) and closes the observed fail-open cases: header-only patches, empty closure claims, unknown claim enums, duplicate provider instances, one-byte execution logs, unbound source paths and non-PASS terminal states. A detached Ω seal with a non-null parent digest verifies only when the exact parent bytes are supplied as well.

## One-time repository configuration

Add these GitHub Actions secrets once:

- `GEMINI_API_KEY` for the official Gemini CLI action;
- `OPENAI_API_KEY` for the independent Codex action;
- `NEXUS_EVIDENCE_TOKEN` only when a contract fetches assets from a private GitHub evidence repository.

Large or non-public parent evidence belongs in a private GitHub Release or another GitHub-native artifact store, never in the public Git tree. Bind its exact GitHub URL, filename, byte count and SHA-256 in the contract. Workflow artifacts are execution transport and expire; durable canonical parents should use release assets.

## Single start event

```json
{
  "event_type": "nexus-agent-contract-v1",
  "client_payload": {
    "contract_path": "research/r15/r52-2-15-physical-app-calibration-adjudication-20261219/automation/R15_AGENT_CONTRACT_BLUEPRINT.json",
    "execute_providers": "true"
  }
}
```

The blueprint itself binds only the public R15 order and proves the orchestration/evidence-gate mechanism. A scientific R15 rerun must publish the 166,902,614-byte R1 parent in an access-controlled GitHub asset store and add it as a required contract asset; summaries are not a substitute.

Passing transport, CI and attestation gates establishes provenance and reproducibility signals only. It does not promote the `C1_DESCRIPTIVE_ONLY` claim ceiling or establish physical calibration truth.
