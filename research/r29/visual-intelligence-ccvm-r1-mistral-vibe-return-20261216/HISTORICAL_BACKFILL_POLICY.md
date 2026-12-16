# NEXUS CCVM — Historische Backfill-Politik (HISTORICAL_BACKFILL_POLICY.md)

**Objekt:** NEXUS_OMEGA_AXIOM_VISUAL_INTELLIGENCE_AND_CCVM_R1_RETURN_MISTRAL_VIBE_R0
**Mandate:** E6 (wissenschaftliche Provenienz) / E8 (adversariale Prüfung der Historie)
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY

---

## 1. Ausgangslage

Die CCVM-Historie beginnt **vor** dem ersten CCVM-Manifest: VC22, VC24 und VC25
existieren als historische Artefakte mit partiellen Befunden (identische
Versionsbezeichnung, unterschiedliche APK-Hashes beim VC25-Vergleich), aber ohne
zeitgenössisch versiegelte Manifeste. Die Historie darf nicht rückwirkend
„vollständig" erzählt werden.

## 2. Kernregeln

1. **Keine synthetische Vervollständigung.** Fehlende historische Daten werden als
   `MISSING` / `GAP_HISTORICAL` / `NOT_VERIFIED` ausgegeben — niemals als `null`
   interpretierbar als „null Befund", niemals als PASS, niemals als historische
   Gewissheit (Order Abschnitt 8, explizit).
2. **Append-only Rekonstruktion.** Ein Backfill ist ein neues Objekt der Klasse
   `LAB_CANDIDATE`, das die alten Originale referenziert und den
   Evidenzstand zum Backfill-Zeitpunkt dokumentiert. Originale werden nie
   überschrieben (R0→R1→R2-Disziplin, AGENTS-Regel 5).
3. **Zwei-Quellen-Regel.** Ein Backfill-Claim gilt erst als `BOUND_VERIFIED`,
   wenn zwei unabhängige Quellen vorliegen (z. B. APK-SHA-256 + unabhängiger
   Reproduktionsversuch) — sonst bleibt er `PARTIAL`.
4. **Dirty-Diff-Verbot.** Ein ungebundener Dirty-Diff (Arbeitsbaum ohne Commit-
   Identität) erzeugt keinen Backfill-Claim, sondern HOLD (C17).
5. **Nachträgliche Umschreibung alter Forschung** => REJECT (C20); Korrekturen
   laufen ausschließlich als neue, referenzierende Versionen.
6. **Entfernte Negativbefunde** sind als INTEGRITY_CONFLICT (C15) zu behandeln:
   Historien-divergierende Checkpoints führen zur Konflikterkennung, nicht zur
   stillen Vereinheitlichung.

## 3. Backfill-Reihenfolge (aligned mit CCVM-2/CCVM-3, Order Abschnitt XIV)

| Schritt | Objekt | Voraussetzung |
|---|---|---|
| B1 | VC25 Original-APK als Artifact-Identität (SHA-256 bekannt: `624205a0…869c`) | APK-Originalbytezugriff (derzeit NICHT im Original verfügbar) |
| B2 | VC25 Build-Provenienz nach SLSA-v1.2-Provenance-Prädikat | Build-Environment-Nachweise des Produzenten |
| B3 | VC22/VC24 Source-Ledger | Originale der historischen Runden |
| B4 | Wurzelmanifest mit `parent_manifest_ids=[]`, `binding_status=SOURCE_RECONCILIATION_REQUIRED` | B1–B3 |

Solange B1–B3 nicht erfüllt sind, bleibt die Wurzel ein Wurzelkandidat mit
explizitem `SOURCE_RECONCILIATION_REQUIRED` — exakt der Zustand, den das
Beispielmanifest `EXAMPLE_01_VC25_DRAFT` abbildet.

## 4. Quellenstrategie für historische Source Gaps (Order Abschnitt 5)

- **Software Heritage** als dedupliziertes Merkle-Archiv für öffentlich verfügbare
  Quellstände (verifiziert Runde R5); private Originale gehen nicht in externe Dienste.
- **Git-Blob-Hashes** als Content-Adressierung für private Quellstände —
  Eigenrehash (SHA-256/Git-Blob-Verfahren) ist bewährt und akzeptabel.
- Nicht wiederherstellbare Lücken bleiben dokumentierte Lücken.

## 5. Status dieser Politik

DESIGN_CANDIDATE. Sie wurde gegen keine realen historischen Objekte ausgeführt;
der einzige laborexekutierte Teil ist die Kanonisierungs-/Hash-Demonstration in
`CCVM_EXAMPLE_MANIFESTS/`.
