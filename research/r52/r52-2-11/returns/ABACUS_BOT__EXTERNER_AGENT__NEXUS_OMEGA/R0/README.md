# R52.2.11 — ABACUS_BOT (externer Gutachter), Revision R0

**Order:** `NEXUS_OMEGA_AXIOM_R52_2_11_DUAL_DEVICE_APP_ACTIVATION_AND_VISUAL_BODYTWIN_RESEARCH_ORDER_20261218_R0`
**Order-SHA-256:** `2b398f359a31774f9dbffdeb0652fb44715a91bea47757cc1612d3f031f4d5f8`
**Verdikt:** `HOLD` · **Claim-Decke:** `C1_DESCRIPTIVE_ONLY` · **Gates geschlossen:** keine

## Bilanz

| Block | Ergebnis |
|---|---|
| Fälle gesamt | 32 → **21 PASS · 0 FAIL · 11 NOT_RUN** |
| A (Geräteaktivierung) | 1 PASS · 11 NOT_RUN |
| I (Integritätsvertrag) | 8/8 PASS |
| V (Bodytwin V0) | 8/8 PASS |
| G (Governance) | 4/4 PASS |
| Negativkontrollen | 4/4 erkennen Drift |
| Mutanten | 10 geplant · 10 KILLED · 0 SURVIVED |

## Drei Befunde, die den Ausschlag geben

1. **Der R10-Vertrag ist im Android-Pfad nicht vorhanden.** Der Live-Erfassungspfad schreibt gzip-NDJSON; ein 50-Byte-Codec existiert dort nicht. `r10_integration = NOT_IMPLEMENTED`.
2. **Keine Geräteaktivierung beobachtet.** Kein Gerät, kein ADB-Kanal, kein vc25-APK. Elf von zwölf Aktivierungsfällen offen.
3. **Der Bodytwin ist Ansicht, kein Twin.** Nur Schema, Mapping, Lizenzgraph und Preregistrierung; kein Renderer, kein freigegebenes Asset.

## Aufbau

- `intake/` — ACK und vollständiges RETURN (32 Fälle mit Baseline, Beobachtung, Grund)
- `audit/go/` — unabhängige Zweitimplementierung in Go (nicht die Sprache des Prüflings), Hand-Fixtures, Rohprotokoll-Auswertung
- `bodytwin/` — ViewState-Schema V0, Mapping-Tabelle, Lizenzgraph, Human-Factors-Preregistrierung
- `evidence/` — Status, Gegenbelege, Gate-Wirkung, eigene Fehler, Mutantenbilanz, Herkunftsledger, Auftragserledigungsbestätigung, Zwischenstand
- `manifest/` — Maschinenverdikt
- `harness/` — Manifest- und ZIP-Erzeugung
- `SHA256SUMS.txt`, `MANIFEST.json` — Selbstprüfung; das Manifest hasht sich nicht selbst

## Reproduktion

```text
cd audit/go
go build -o probe.exe .
./probe.exe <korpus-verzeichnis> out fixtures <arbeitsordner>
```

Die Rohkorpora sind **nicht** Teil dieser Rückgabe; ihre SHA-256 stehen im Quellenregister.
