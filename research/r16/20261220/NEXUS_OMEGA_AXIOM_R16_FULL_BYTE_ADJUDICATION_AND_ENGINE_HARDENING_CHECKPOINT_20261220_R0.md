# Ω NEXUS OMEGA — R16 Full-byte Adjudication and Engine-Hardening Checkpoint

> [!IMPORTANT]
> **NEXUS Ω — ADJUDICATION**  
> `Ω-ID NEXUS_OMEGA_AXIOM_R16_FULL_BYTE_ADJUDICATION_AND_ENGINE_HARDENING_CHECKPOINT_20261220_R0`  
> `PARENT NEXUS_OMEGA_AXIOM_R16_AUTONOMOUS_EXPERT_CONTRACT_ENGINE_MAXI_ORDER_20261220_R0`  
> `CLAIM_CEILING C1_DESCRIPTIVE_ONLY`  
> `HASH ≠ SCIENTIFIC TRUTH · CLAIM_PROMOTION NO`

## Terminal decision

```text
STATE = PASS_WITH_MATERIAL_CAVEATS_C1_R16_FULL_BYTE_ADJUDICATED_ENGINE_HARDENED
WORKFLOW_ROOT_CAUSE = ESTABLISHED
R16_EXPERT_CONSENSUS = PARTIAL_CONVERGENCE_WITH_IDENTITY_CONFLICTS
IMPLEMENTATION_READINESS = VALIDATION_ONLY_CANDIDATE
PROVIDER_EXECUTION = NOT_AUTHORIZED_BY_THIS_CHECKPOINT
DEVICE_IO = NO
CALIBRATION_ADOPT = FALSE
CURSOR_ACTION = NONE
NEXT = GITHUB_VALIDATION_ONLY_RUN_THEN_SEPARATED_PROVIDER_RUN
```

R16 establishes the cause of the pre-job GitHub Actions failures and supplies enough independent negative evidence to harden the contract engine. It does **not** establish provider-inclusive end-to-end operation, physical calibration, 90% automation or scientific independence of any single multi-role return.

## Byte custody

The operator-supplied full stack and every directly adjudicated inner return were independently rehashed.

| Subject | Bytes | SHA-256 | Disposition |
|---|---:|---|---|
| R16 order | 15,265 | `a29dfd768749051ee2aaafd7d4dcad29edb3c852220bb125546cc18eb31a5785` | canonical parent |
| Full interim date stack | 5,360,456 | `67ef1730bd202c3072ba5a0e876dbf0527be437ffd9487588937d93919cffbfb` | transport MATCH |
| Expert return instance `R0:1` | 81,560 | `7166cd408f3f8249b578f8d0e5e849c5dcc1e48cc3bcb08c521ee9d6e39b597f` | usable with caveats |
| Mistral single-instance return | 92,171 | `857a7f05d9be51226d47a447fcf36d3a2c1c2d48487ad19156155b1ce949e5e2` | non-canonical parent binding |
| ABACUS return | 19,279 | `0d353a2da16f1d4b163687fb21fb3bfa5fd9a4afb57582db63052d3b80723353` | negative-gate findings accepted |
| Conservative adversarial return | 21,900 | `c92f6e59aeadc2a8bf1deb431f40ec5ad8479ceaae9535df9732cbb69b906e2c` | fail-open probes accepted |

The two different R16 ZIPs using the same semantic object ID are not collapsed. Object identity is unique only when object ID, instance, subject bytes and subject digest agree.

## Adjudication of the expert returns

### Accepted findings

1. The zero-job failure is caused by `${{ runner.temp }}` in `jobs.contract-run.env`. The `runner` context is unavailable at that scope; paths must be exported from a step through `$GITHUB_ENV`.
2. The bundle manifest included its own output path during generation and required an explicit self-exclusion.
3. Seven evidence gates were fail-open: header-only patch, empty closure claims, unrestricted claim enums, duplicate provider instances, one-byte logs, unbound subject paths and a non-PASS terminal state yielding a passing gate.
4. Independence based only on a caller-selected instance label is insufficient; provider-family separation is mandatory.
5. A detached self-hash verifies subject integrity but cannot prove parent custody unless the exact parent bytes are supplied and rehashed.
6. Provider HTTP 503 and local profile permission errors remain operational incidents, not scientific counterevidence.

### Rejected or bounded claims

- `R0:8` binds its parent digest to a 4,949-byte abbreviated repository order rather than the 15,265-byte canonical order. It is not a canonical child of this R16 order.
- The same object ID was used for byte-distinct returns. Neither supersedes the other without a distinct instance identity and explicit parent relation.
- A single provider/model instance cannot perform AI-1 through AI-8 and then certify its own independence.
- `24/24`, `25/25`, or local reference-engine tests do not establish the real provider-inclusive GitHub run.
- Automation `A ≥ 0.90` is not established; the reported conservative sample was `0.8824` with `n=1`.
- The ABACUS statement that the full contract chain is functionally established is narrowed to local validation/reference behavior. The live workflow had not completed a job at the adjudicated commit.

## Implemented hardening

The canonical candidate closes the accepted defects directly:

- runner-scoped directories are initialized inside a step;
- `SHA256SUMS.txt` is excluded from its own manifest;
- official GitHub actions and provider actions are pinned to full commit SHAs;
- source patches require headers, a real hunk and a changed line;
- build and test logs require bounded minimum content;
- source-bearing proof paths must resolve to real files under the bound workspace;
- closure claims are mandatory and enums are restricted;
- provider instances must match the declared ordered list without duplicates;
- AI-8 must differ by provider family and provider instance;
- non-PASS terminal states cannot receive `PASS_EVIDENCE_GATES_C1`;
- seals validate producer/time and require parent bytes whenever a parent digest exists;
- `EXPERT_RETURN` is an explicit Ω document class;
- schema enforces first-stage/no-parent and subsequent-stage/one-parent causal shape; the engine continues to enforce exact predecessor identity.

## Remaining gates

1. Merge only after repository tests, schema validation and workflow-context regression are green.
2. Execute one GitHub `workflow_dispatch` with `execute_providers=false`; require a real job, uploaded sealed bundle and no pre-job annotation.
3. Do not execute provider lanes until the private R1 parent asset, credentials and exact contract asset declaration are present.
4. The first provider-inclusive run must use Gemini-family AI-1…AI-7 and OpenAI-family AI-8, preserve failed attempts and produce a single uniquely identified return.
5. Physical app implementation and Soft/Hard calibration remain separate, unchanged scientific gates.

No Cursor repair handoff is created. The confirmed repairs are carried by the GitHub implementation itself.
