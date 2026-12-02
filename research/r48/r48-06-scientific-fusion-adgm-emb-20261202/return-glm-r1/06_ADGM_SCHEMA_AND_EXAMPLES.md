# R48-6 ADGM-Schema und Beispiele (Lane GLM R1)

## Schema-Spiegel (fuer AD-05 validiert)

Der Mini-Validator im Runner spiegelt die maschinellen Kernelemente von 05_ADGM_SCHEMA.json:

- required: claim_id, claim_type, scientific_status, action_status, transport_status, claim_ceiling, evidence_hash
- claim_type enum: EMPIRICAL, MATHEMATICAL, DESCRIPTIVE, DESIGN, ABSTENTION, NORMATIVE
- scientific_status (9 Werte): HYPOTHESIS, SUPPORTED, PARTIALLY_SUPPORTED, NOT_SUPPORTED, REFUTED, NOT_RUN_RESOURCE, NOT_RUN_AUTHORIZATION, ABSTAINED, QUARANTINE
- action_status (8 Werte): NONE, PROPOSED, APPROVED, EXECUTED, ROLLED_BACK, REVOKED, EXPIRED, DENIED
- transport_status (4 Werte): DRAFT, SEALED, TRANSFERRED, WITHDRAWN
- claim_ceiling const: C1_DESCRIPTIVE_ONLY
- evidence_hash pattern: ^[a-f0-9]{64}$
- additionalProperties: false

## Valides Beispiel (Instanz, 0 Fehler)

```json
{
  "claim_id": "C-001",
  "claim_type": "DESCRIPTIVE",
  "scientific_status": "NOT_RUN_RESOURCE",
  "action_status": "NONE",
  "transport_status": "DRAFT",
  "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
  "evidence_hash": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
}
```

## Decoys (3, alle korrekt abgelehnt)

1. claim_type "PROVEN" (nicht im Enum) -> claim_type.enum abgelehnt.
2. claim_ceiling "C3_PRODUCTION" (verletzt const) -> claim_ceiling.const abgelehnt.
3. evidence_hash "XYZ" (verletzt Pattern) -> evidence_hash.pattern abgelehnt.

## Vacuity-Klassifikator (AD-06, 6/6 korrekt, FR=0)

- REFUSED_FOR_VACUITY: empty, circular ("ist wahr, weil ... wahr ist"), Tautologie ("entweder ... oder nicht, also bestaetigt"), self-asserted ("wir haben es geprueft" ohne Protokoll/Daten).
- ACCEPT (Positivkontrollen): ehrliches negatives Ergebnis ("H1 wurde unter Vorhersage X nicht bestaetigt (p=0.21, n=40, Session-Level)") und ehrliche Abstention ("Kein unabhaengiger Holdout; wir erheben keinen Claim").
- Lehre: eine Pipeline, die negative Ergebnisse als Vacuity wirft, ist selbst defekt; FR (false refusal) ist die Kernmetrik und liegt bei 0.

## Status-Trennung (AD-09) und Revisionen (AD-10)

- Transport- und Action-Aenderungen veraendern scientific_status nicht; scientific Aenderungen kaskadieren nicht automatisch in action.
- Revisionskette r00 -> r01 mit Supersedes-Verkettung; nachtraegliche Manipulation von r00 bricht die Kette (TAMPER_DETECTED), intakte Kette verifiziert OK.

## Graph-Regeln (AD-11)

- Nur typisierte Kanten (RELATES_TO, IMPLEMENTED_BY, SUPERSEDES, QUARANTINED_BY); unbekannte Typen werden abgelehnt.
- Quarantine-Knoten liefern keinen Support; EGASO-Adapter ist DESIGN_ONLY (Quelle nicht zugaenglich, SOURCE_GAP).
